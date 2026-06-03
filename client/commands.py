from telebot import TeleBot, types

from backend.templates import Messages, Smiles, Keys
from backend.models import BotUser, Groups, UserTestSession

import utils
from call_types import CallTypes




def make_subcategory_buttons(parent: Groups):
    if parent is None:
        groups = Groups.objects.filter(parent=None)
    else:
        groups = parent.children.all()

    buttons = []
    for group in groups:
        category_button = utils.make_inline_button(
            text=group.name,
            CallType=CallTypes.Groups,
            group_id=group.id,
        )
        buttons.append(category_button)

    return buttons

def start_command_handler(bot: TeleBot, message):
    chat_id = message.chat.id
    user = BotUser.objects.get(chat_id=chat_id)
    group = Groups.objects.filter()
    keyboard = types.InlineKeyboardMarkup()
    if user.type == BotUser.Type.ADMIN:
        keyboard.add(
            utils.make_inline_button(
                text=Keys.START_TEST.body_uz,
                CallType=CallTypes.StartTest
            )
        )
        text = Messages.ADMIN_MESSAGE
        bot.send_message(chat_id, text, reply_markup=keyboard)
        return

    if user.group:
        user.bot_state = 1
        user.save()
        text = Messages.ENTER_STUDENT_ID
        bot.send_message(chat_id, text)
        return
    keyboard.add(*make_subcategory_buttons(None))
    text = Messages.START_COMMANDS
    bot.send_message(chat_id, text, reply_markup=keyboard)




def groups_call_handler(bot: TeleBot, call):
    call_type = CallTypes.parse_data(call.data)
    group_id = call_type.group_id
    chat_id = call.message.chat.id
    group = Groups.objects.get(id=group_id)
    user = BotUser.objects.get(chat_id=chat_id)
    if group.children.exists():
        buttons = make_subcategory_buttons(group)
        keyboard = types.InlineKeyboardMarkup(row_width=2)
        keyboard.add(*buttons)
        text = Messages.START_COMMANDS
        bot.edit_message_text(
            text=text, chat_id=chat_id, message_id=call.message.id, reply_markup=keyboard
        )
    else:
        user.group = group
        user.bot_state = 1
        user.save()
        text = Messages.ENTER_STUDENT_ID
        bot.edit_message_text(
            text=text, chat_id=chat_id, message_id=call.message.id)


def enter_the_student_id(bot: TeleBot, message):
    chat_id = message.chat.id
    user = BotUser.objects.filter(chat_id=chat_id)
    student_id = message.text
    if student_id.isdigit():
        if student_id == user.first().student_id:
                user.update(bot_state=0)
                student_button = types.InlineKeyboardMarkup(row_width=3)
                student_button.add(utils.make_inline_button(
                    text="Testni boshlash",
                    CallType=CallTypes.StudentTest
                ))
                test_session = UserTestSession.objects.filter(user=user.first(), is_completed=False).delete()
                UserTestSession.objects.create(user=user.first())
                text = Messages.CHECK_USER
                bot.send_message(chat_id=chat_id,text=text, reply_markup=student_button)
                return
    text = Messages.WRONG_ID
    bot.send_message(chat_id, text)
