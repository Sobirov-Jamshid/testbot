from django.db import models

from bs4 import BeautifulSoup
from bs4.element import NavigableString, Tag


class BotUser(models.Model):    
    class Type(models.TextChoices):
        ADMIN = 'Admin'
        USER = 'User'

    class State(models.IntegerChoices):
        NOTHING = 0

    chat_id = models.CharField(unique=True, max_length=255)
    first_name = models.CharField(max_length=255, verbose_name='Ism ')
    last_name = models.CharField(max_length=255, null=True, blank=True)
    username = models.CharField(max_length=255, null=True, blank=True)
    student_id = models.CharField(max_length=255, verbose_name="Student ID ", null=True, blank=True)
    group = models.ForeignKey(to='Groups', on_delete=models.DO_NOTHING, null=True, blank=True, default='1')
    type = models.CharField(max_length=255, choices=Type.choices, default=Type.USER)
    bot_state = models.IntegerField(default=State.NOTHING)

    def get_full_name(self):
        return ' '.join([self.first_name, self.last_name or ''])

    def __str__(self):
        return self.get_full_name()

    class Meta:
        verbose_name = 'Foydalanuvchi '
        verbose_name_plural = 'Foydalanuvchilar'

class Questions(models.Model):
    class CorrectAnswer(models.TextChoices):
        A = "A"
        B = "B"
        C = "C"
        D = "D"

    question = models.TextField(verbose_name="Savol ")
    a_answer = models.CharField(max_length=20, verbose_name="A Javob ")
    b_answer = models.CharField(max_length=20, verbose_name="B Javob ")
    c_answer = models.CharField(max_length=20, verbose_name="C Javob ")
    d_answer = models.CharField(max_length=20, verbose_name="D Javob ")
    t_answer = models.CharField(max_length=10, choices=CorrectAnswer.choices)

    def __str__(self):
        return f"{self.pk}: {self.question[:30]}..."

    class Meta:
        verbose_name = 'Savol '
        verbose_name_plural = 'Savollar '
    

class Groups(models.Model):
    name = models.CharField(max_length=255)
    parent = models.ForeignKey('self', on_delete=models.CASCADE, null=True, blank=True, related_name='children')
    created = models.DateTimeField(auto_now_add=True)
    updated = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{'' if self.parent is None else self.parent} | {self.name}"

    class Meta:
        verbose_name = 'Guruh '
        verbose_name_plural = 'Guruhlar'

class UserTestSession(models.Model):
    user = models.ForeignKey(BotUser, on_delete=models.CASCADE)
    questions = models.ManyToManyField(Questions)  # Foydalanuvchiga berilgan savollar
    group = models.ForeignKey(to=Groups, on_delete=models.CASCADE, null=True, blank=True)
    total_questions = models.IntegerField(default=10)  # Jami savollar soni
    time_limit = models.IntegerField(default=30)  # Test vaqti (soniyalarda)
    start_time = models.DateTimeField(auto_now_add=True)  # Test qachon boshlangan
    is_completed = models.BooleanField(default=False)  # Test tugatilgan yoki yo‘q

    def __str__(self):
        return f"{self.user.get_full_name()} - {self.total_questions} ta savol"

class UserTest(models.Model):
    user = models.ForeignKey(BotUser, on_delete=models.CASCADE)
    test_session = models.ForeignKey(to=UserTestSession, on_delete=models.CASCADE)
    created_at = models.DateTimeField(auto_now_add=True)
    completed_at = models.DateTimeField(null=True, blank=True)  # Test tugash vaqti
    is_completed = models.BooleanField(default=False)  # Test tugatilgan yoki yo‘q

    def get_duration(self):
        """Testni qancha sekund ichida tugatganligini qaytaradi"""
        if self.created_at and self.completed_at:
            return (self.completed_at - self.created_at).total_seconds()
        return None
    
    def __str__(self):
        return f"{self.user.get_full_name()}"

class Test(models.Model):
    user_test = models.ForeignKey(to=UserTest, on_delete=models.CASCADE)
    question = models.ForeignKey(Questions, on_delete=models.CASCADE)
    selected_answer = models.CharField(max_length=1, choices=Questions.CorrectAnswer.choices, null=True, blank=True)
    message_id = models.IntegerField(default=0)
    variants = models.TextField(null=True, blank=True)  
    is_correct = models.BooleanField(default=False)

def filter_tag(tag: Tag, ol_number=None):
    if isinstance(tag, NavigableString):
        text = tag
        text = text.replace('<', '&#60;')
        text = text.replace('>', '&#62;')
        return text

    html = str()
    li_number = 0
    for child_tag in tag:
        if tag.name == 'ol':
            if child_tag.name == 'li':
                li_number += 1
        else:
            li_number = None

        html += filter_tag(child_tag, li_number)

    format_tags = ['strong', 'em', 'pre', 'b', 'u', 'i', 'code']
    if tag.name in format_tags:
        return f'<{tag.name}>{html}</{tag.name}>'

    if tag.name == 'a':
        return f"""<a href="{tag.get("href")}">{tag.text}</a>"""

    if tag.name == 'li':
        if ol_number:
            return f'{ol_number}. {html}'
        return f'•  {html}'

    if tag.name == 'br':
        html += '\n'

    if tag.name == 'span':
        styles = tag.get_attribute_list('style')
        if 'text-decoration: underline;' in styles:
            return f'<u>{html}</u>'

    if tag.name == 'ol' or tag.name == 'ul':
        return '\n'.join(map(lambda row: f'   {row}', html.split('\n')))

    return html


def filter_html(html: str):
    soup = BeautifulSoup(html, 'lxml')
    return filter_tag(soup)


class MessageManager(models.Manager):
    def get_queryset(self):
        return super().get_queryset().filter(type=Template.Type.MESSAGE)


class KeyManager(models.Manager):
    def get_queryset(self):
        return super().get_queryset().filter(type=Template.Type.KEY)


class SmileManager(models.Manager):
    def get_queryset(self):
        return super().get_queryset().filter(type=Template.Type.SMILE)


class Template(models.Model):
    class Type(models.IntegerChoices):
        MESSAGE = 1
        KEY = 2
        SMILE = 3

    templates = models.Manager()
    messages = MessageManager()
    keys = KeyManager()
    smiles = SmileManager()

    type = models.IntegerField(choices=Type.choices)
    title = models.CharField(max_length=255)
    body_uz = models.TextField()


    def text(self):
        return getattr(self, f'body_uz')

    def __str__(self):
        return self.body_uz
