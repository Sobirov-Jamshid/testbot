import threading
import time
import commands
import utils
import random, json
from telebot import TeleBot, types
from django.utils import timezone
from django.db.models import Sum, Count, F, ExpressionWrapper, fields
from call_types import CallTypes
from backend.models import BotUser, Groups, Test, UserTest, UserTestSession, Questions
from backend.templates import Messages, Smiles, Keys


def language_callback_query_handler(bot: TeleBot, call):
    call_type = CallTypes.parse_data(call.data)
    lang = call_type.lang



def start_test_admin(bot: TeleBot, call):
    chat_id = call.message.chat.id
    keyboard = types.InlineKeyboardMarkup(row_width=2)
    keyboard.add(
        utils.make_inline_button(
            text="Tanlanganlar",
            CallType=CallTypes.Selected
        ),
        utils.make_inline_button(
            text="Testni Boshlash",
            CallType=CallTypes.TestStart
        ),
        utils.make_inline_button(
            text="Jadvalni tozalash",
            CallType=CallTypes.DeleteDB
        )        
    )
    text = Messages.START_COMMANDS
    bot.edit_message_text(
            text=text, chat_id=chat_id, message_id=call.message.id, reply_markup=keyboard
        )

def selected_students(bot: TeleBot, call):
    chat_id = call.message.chat.id
    test_sessions = UserTestSession.objects.filter(is_completed=False)
    if not test_sessions.exists():
        bot.answer_callback_query(callback_query_id=call.id, text="Talabalar ro'yxatdan o'tmagan")
        return

    text = ''
    for test_session in test_sessions:
        text += f"{test_session.user.get_full_name()} {test_session.user.group.name}\n"

    keyboard = types.InlineKeyboardMarkup(row_width=2)
    keyboard.add(
        utils.make_inline_button(
            text="Testni Boshlash",
            CallType=CallTypes.TestStart
        )
    )

    bot.edit_message_text(
            text=text, chat_id=chat_id, message_id=call.message.id, reply_markup=keyboard
        )

def start_test_commands(bot: TeleBot, call):
    chat_id = call.message.chat.id
    test_sessions = UserTestSession.objects.filter(is_completed=False)
    if not test_sessions.exists():
        bot.answer_callback_query(callback_query_id=call.id, text="Talabalar ro'yxatdan o'tmagan")
        return

    questions = Questions.objects.all()
    keyboard = types.InlineKeyboardMarkup(row_width=3)
    button = []
    for num in range(5, 51, 5):
        button.append(utils.make_inline_button(
            text=f"{num}",
            CallType=CallTypes.SelectedNum,
            num=num
        ))
    keyboard.add(*button)
    text = Messages.QUESTION_TEXT.body_uz.format(test_count=questions.count())
    bot.edit_message_text(
            text=text, chat_id=chat_id, message_id=call.message.id, reply_markup=keyboard
        )

    
def choice_secund_test(bot: TeleBot, call):
    call_type = CallTypes.parse_data(call.data)
    num = call_type.num
    chat_id = call.message.chat.id
    test_sessions = UserTestSession.objects.filter(is_completed=False)
    test_sessions.update(total_questions=num)
    keyboard = types.InlineKeyboardMarkup(row_width=3)
    button = []
    for num in range(5, 61, 5):
        button.append(utils.make_inline_button(
            text=f"{num}",
            CallType=CallTypes.SelectedSec,
            num=num
        ))
    keyboard.add(*button)
    text = Messages.SELECT_SECUND
    bot.edit_message_text(
            text=text, chat_id=chat_id, message_id=call.message.id, reply_markup=keyboard
        )

def assign_random_questions(num_questions=50, time_limit=30):
    # Barcha savollarni bazadan olish
    all_questions = list(Questions.objects.all())
    
    if len(all_questions) < num_questions:
        num_questions = len(all_questions)  # Agar yetarlicha savol bo‘lmasa, borini beramiz
    
    # Bazada mavjud bo'lgan va tugallanmagan test sessiyalarini olish
    test_sessions = UserTestSession.objects.filter(is_completed=False)
    
    for test_session in test_sessions:
        selected_questions = random.sample(all_questions, num_questions)  # Tasodifiy savollar tanlash
        
        # Test sessiyasiga savollarni bog'lash
        test_session.questions.set(selected_questions)
        test_session.total_questions = num_questions
        test_session.time_limit = time_limit
        test_session.start_time = timezone.now()  # Testni qayta boshlash vaqtini yangilash
        test_session.save()
    
    return test_sessions


# def succesfull_test(bot: TeleBot, call):
#     call_type = CallTypes.parse_data(call.data)
#     num = call_type.num
#     chat_id = call.message.chat.id
#     test_sessions = UserTestSession.objects.filter(is_completed=False)
#     test_sessions.update(time_limit=num)
#     assign_random_questions(num_questions=test_sessions.first().total_questions, time_limit=num)
    

#     keyboard = types.InlineKeyboardMarkup(row_width=3)
#     keyboard.add(utils.make_inline_button(
#         text="Natijalarni yuborish",
#         CallType=CallTypes.Result,
#         res_id=test_sessions.first().id
#     ))
#     text = Messages.SEND_TEST_QUESTION.body_uz.format(user_count=test_sessions.count())
#     bot.edit_message_text(
#             text=text, chat_id=chat_id, message_id=call.message.id, reply_markup=keyboard
#         )

def student_start_test(bot: TeleBot, call):
    chat_id = call.message.chat.id
    assign_random_questions(num_questions=50, time_limit=60)
    user = BotUser.objects.get(chat_id=chat_id)
    test_session = UserTestSession.objects.filter(user=user, is_completed=False).first()
    UserTest.objects.create(user=user, test_session=test_session)
    bot.delete_message(chat_id=chat_id, message_id=call.message.id)
    send_next_question(bot, user, test_session)

def send_next_question(bot: TeleBot, user, test_session):
    chat_id = user.chat_id
    user_test = UserTest.objects.filter(user=user, test_session=test_session).first()

    # Javob berilgan savollarni topish
    answered_questions = Test.objects.filter(user_test=user_test)
    last_answered = answered_questions.last()
    if last_answered and last_answered.message_id:
        try:
            bot.delete_message(chat_id=chat_id, message_id=last_answered.message_id)
        except Exception as e:
            send_next_question(bot, user, test_session)

    # Yangi javob berilmagan savolni olish
    if test_session:
        next_question = test_session.questions.exclude(id__in=answered_questions.values_list("question_id", flat=True)).first()
    else:
        next_question = None

    # Agar savollar tugagan bo‘lsa
    if not next_question:
        check_test = Test.objects.filter(user_test=user_test, is_correct=True).count()
        text = Messages.FINISH_TEST.body_uz.format(all_test=test_session.total_questions, check_test=check_test)
        bot.send_message(chat_id, text)
        test_session.is_completed = True
        test_session.save()
        user_test.completed_at = timezone.now()
        user_test.is_completed = True
        user_test.save()
        return

    # ❗️Savol matni 300 belgidan uzun bo‘lsa, keyingi savolga o‘tamiz
    if len(next_question.question) > 300:
        print("Savol 300 belgidan oshgan, o‘tkazib yuborilmoqda...")
         # Javob berilgan deb qo‘lda belgilab qo‘yamiz (ya'ni Test modeliga yozamiz)
        Test.objects.create(
            user_test=user_test,
            question=next_question,
            is_correct=False  # yoki `None` bo‘lishi mumkin
        )
        send_next_question(bot, user, test_session)
        return

    # ✅ Variantlarni shuffle qilish va to‘g‘ri javobning indexini aniqlash
    options_raw = [
        (next_question.a_answer, "A"),
        (next_question.b_answer, "B"),
        (next_question.c_answer, "C"),
        (next_question.d_answer, "D"),
    ]
    random.shuffle(options_raw)
    options = [opt[0] for opt in options_raw]
    correct_option_id = next(i for i, (_, label) in enumerate(options_raw) if label == next_question.t_answer)

    # Hozirgi vaqtning Unix timestamp qiymatini olamiz
    current_time = int(time.time())
    close_time = current_time + test_session.time_limit

    try:
        # Poll yuborish
        poll_msg = bot.send_poll(
            chat_id,
            question=next_question.question,
            options=options,
            type="quiz",
            correct_option_id=correct_option_id,
            is_anonymous=False,
            close_date=close_time
        )
    except:
        send_next_question(bot, user, test_session)
        return
    # 🔐 Shuffle qilingan variantlar tartibini saqlash (keyin tekshirishda ishlatamiz)
    Test.objects.create(
        user_test=user_test,
        question=next_question,
        selected_answer=None,
        is_correct=False,
        message_id=poll_msg.message_id,
        variants=json.dumps(options)  # Variantlar tartibini saqlaymiz
    )

    # Avtomatik javobsiz qolgan testni keyingisiga o'tkazish
    def check_unanswered():
        test_entry = Test.objects.filter(message_id=poll_msg.message_id).first()
        test_entry.refresh_from_db()
        if test_entry.selected_answer is None:
            new_test_session = UserTestSession.objects.filter(user=user, is_completed=False).first()
            send_next_question(bot, user, new_test_session)

    threading.Timer(test_session.time_limit, check_unanswered).start()

def get_test_results():
    results = (
        UserTest.objects
        .select_related('user', 'test_session__group')
        .annotate(
            correct_answers=Sum('test__is_correct'),
            total_questions=Count('test__question'),
            duration=ExpressionWrapper(
                F('completed_at') - F('created_at'),
                output_field=fields.DurationField()
            )
        )
        .values(
            'user__first_name', 'user__last_name', 'user__group__name', 
            'created_at', 'correct_answers', 'total_questions', 'duration'
        )
        .order_by('-correct_answers')
    )

    if not results:
        return "Hozircha natijalar yo‘q."

    header_format = "{:<3} | {:<7} | {:<10} | {:<10} | {:<20}"
    row_format = "{:<3} | {:<7} | {:<10} | {:<10} | {:<20}"

    table_header = header_format.format("№", "Natija", "Vaqt (sek)", "Guruh", "Ism familiya")
    table_header += "\n" + "-" * 60 +'\n' # Pastiga chiziq qo‘shamiz

    formatted_results = []
    for idx, res in enumerate(results, start=1):
        duration_seconds = res['duration'].total_seconds() if res['duration'] else None
        duration_seconds = round(float(duration_seconds), 1) if duration_seconds is not None else "Noma’lum"

        formatted_results.append(
            row_format.format(
                idx, res['correct_answers'], duration_seconds, 
                res['user__group__name'] or 'Noma’lum', 
                f"{res['user__first_name']} {res['user__last_name']}"
            )
        )

    return table_header + "\n".join(formatted_results)


def result(bot: TeleBot, call):
    chat_id = call.message.chat.id
    results = get_test_results()
    bot.send_message(chat_id, f"📊 Test natijalari:\n\n{results}", parse_mode="HTML")


def clear_data_base(bot: TeleBot, call):
    test_session = UserTestSession.objects.all().delete()
    bot.answer_callback_query(callback_query_id=call.id, text=Messages.DELETE_DATA)




