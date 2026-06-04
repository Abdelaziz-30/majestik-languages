from django.contrib import admin
from .models import Question, QuizAttempt

@admin.register(Question)
class QuestionAdmin(admin.ModelAdmin):
    list_display = ('text', 'lesson', 'correct_choice')
    list_filter = ('lesson__level__language', 'lesson')
    search_fields = ('text',)

@admin.register(QuizAttempt)
class QuizAttemptAdmin(admin.ModelAdmin):
    list_display = ('user', 'lesson', 'score', 'total', 'created_at')
    list_filter = ('lesson__level__language', 'created_at')
