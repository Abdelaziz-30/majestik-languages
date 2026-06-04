from django.contrib import admin
from .models import Language, Lesson, LessonProgress, Level

@admin.register(Language)
class LanguageAdmin(admin.ModelAdmin):
    list_display = ('name', 'code', 'is_active')
    search_fields = ('name', 'code')

class LessonInline(admin.TabularInline):
    model = Lesson
    extra = 1

@admin.register(Level)
class LevelAdmin(admin.ModelAdmin):
    list_display = ('language', 'title', 'order')
    list_filter = ('language',)
    inlines = [LessonInline]

@admin.register(Lesson)
class LessonAdmin(admin.ModelAdmin):
    list_display = ('title', 'level', 'order', 'is_premium', 'is_published')
    list_filter = ('level__language', 'level', 'is_premium', 'is_published')
    prepopulated_fields = {'slug': ('title',)}
    search_fields = ('title', 'summary', 'content')

@admin.register(LessonProgress)
class LessonProgressAdmin(admin.ModelAdmin):
    list_display = ('user', 'lesson', 'completed', 'updated_at')
    list_filter = ('completed',)
