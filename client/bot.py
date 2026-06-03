from telebot import TeleBot
import time
import config
import commands
import handlers
from call_types import CallTypes

from backend.models import BotUser, Test, UserTest, UserTestSession


message_handlers = {
    '/start': commands.start_command_handler,
}

key_handlers = {

}

state_handlers = {
    1: commands.enter_the_student_id
}

bot = TeleBot(
    token=config.TOKEN,
    num_threads=3,
    parse_mode='HTML',
)

print(bot.get_me())
def create_user(message) -> BotUser:
    return BotUser.objects.create(
        chat_id=message.chat.id,
        first_name=message.chat.first_name,
        last_name=message.chat.last_name,
        username=message.chat.username,
    )


@bot.message_handler()
def message_handler(message):
    chat_id = message.chat.id
    if not BotUser.objects.filter(chat_id=chat_id).exists():
        create_user(message)

    user = BotUser.objects.get(chat_id=chat_id)
    if user.bot_state:
        state_handlers[user.bot_state](bot, message)
        return

    for text, handler in message_handlers.items():
        if message.text == text:
            handler(bot, message)
            break

    for key, handler in key_handlers.items():
        if message.text in key.getall():
            handler(bot, message)
            break


@bot.poll_answer_handler()
def handle_poll_answer(poll_answer):
    user = BotUser.objects.filter(chat_id=poll_answer.user.id).first()
    if not user:
        return

    last_test = Test.objects.filter(user_test__user=user, selected_answer=None).order_by('-user_test__created_at').first()
    if not last_test:
        return

    # Variantlar tartibini yangilangan testdan olamiz
    import json
    if last_test.variants:
        option_texts = json.loads(last_test.variants)
    else:
        option_texts = []
    selected_index = poll_answer.option_ids[0]

    if selected_index < len(option_texts):
        selected_text = option_texts[selected_index]
    else:
        print(f"⚠️ Indeks {selected_index} ro'yxat uzunligidan katta ({len(option_texts)}). Bo'sh qiymat olindi.")
        selected_text = None

    # Asl to‘g‘ri javob matni (bazadan)
    correct_text = getattr(last_test.question, f"{last_test.question.t_answer.lower()}_answer")

    is_correct = selected_text == correct_text

    last_test.selected_answer = ["A", "B", "C", "D"][selected_index]
    last_test.is_correct = is_correct
    last_test.save()

    # Keyingi savolni yuborish
    test_session = UserTestSession.objects.filter(user=user, is_completed=False).first()
    time.sleep(2)
    handlers.send_next_question(bot, user, test_session)


callback_query_handlers = {
    CallTypes.Language: handlers.language_callback_query_handler,
    CallTypes.Groups: commands.groups_call_handler,
    CallTypes.StartTest: handlers.start_test_admin,
    CallTypes.Selected: handlers.selected_students,
    CallTypes.TestStart: handlers.start_test_commands,
    CallTypes.SelectedNum: handlers.choice_secund_test,
    # CallTypes.SelectedSec: handlers.succesfull_test,
    CallTypes.StudentTest: handlers.student_start_test,
    CallTypes.Result: handlers.result,
    CallTypes.DeleteDB: handlers.clear_data_base
}


@bot.callback_query_handler(func=lambda call: True)
def callback_query_handler(call):
    call_type = CallTypes.parse_data(call.data)
    for CallType, handler in callback_query_handlers.items():
        if CallType == call_type.__class__:
            handler(bot, call)
            break


if __name__ == "__main__":
    # bot.polling()
    bot.infinity_polling()
