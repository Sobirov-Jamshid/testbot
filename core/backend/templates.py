from backend.models import Template


class Messages():
    ADMIN_MESSAGE = Template.messages.get(id=1)
    ENTER_STUDENT_ID = Template.messages.get(id=2)
    START_COMMANDS = Template.messages.get(id=3)
    EXISTS_TEST_SESSION = Template.messages.get(id=4)
    CHECK_USER = Template.messages.get(id=5)
    WRONG_ID = Template.messages.get(id=6)
    QUESTION_TEXT = Template.messages.get(id=8)
    SELECT_SECUND = Template.messages.get(id=9)
    USER_START_TEST = Template.messages.get(id=10)
    SEND_TEST_QUESTION = Template.messages.get(id=11)
    FINISH_TEST = Template.messages.get(id=14)
    DELETE_DATA = Template.messages.get(id=15)


class Keys():
    START_TEST = Template.keys.get(id=7)


class Smiles():
    a = Template.smiles.get(id=13)
