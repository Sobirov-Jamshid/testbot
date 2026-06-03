from django.contrib import admin

from .models import BotUser, Template, Questions, Groups, UserTestSession, UserTest, Test


@admin.register(BotUser)
class BotUserAdmin(admin.ModelAdmin):
    list_display = ['id', 'chat_id', 'get_full_name', 'student_id']
    search_fields = ['first_name', 'last_name', 'username']


@admin.register(Template)
class TemplateAdmin(admin.ModelAdmin):
    list_display = ['id', 'type', 'title']


@admin.register(Questions)
class QuestionsAdmin(admin.ModelAdmin):
    list_display = ['id', 'question']
    search_fields = ['question']

@admin.register(Groups)
class GroupsAdmin(admin.ModelAdmin):
    list_display = ['name', 'parent']


@admin.register(UserTestSession)
class UserTestSessionAdmin(admin.ModelAdmin):
    list_display = ['user', 'total_questions', 'is_completed']

class TestInline(admin.TabularInline):
    model = Test


@admin.register(UserTest)
class UserTestAdmin(admin.ModelAdmin):
    list_display = ['user']
    inlines = [TestInline]