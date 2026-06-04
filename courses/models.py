from django.conf import settings
from django.db import models
from django.utils.text import slugify

class Language(models.Model):
    name = models.CharField(max_length=80)
    code = models.CharField(max_length=10, unique=True)
    description = models.TextField(blank=True)
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return self.name

class Level(models.Model):
    language = models.ForeignKey(Language, on_delete=models.CASCADE, related_name='levels')
    title = models.CharField(max_length=40)  # A1, A2, B1...
    description = models.TextField(blank=True)
    order = models.PositiveIntegerField(default=1)

    class Meta:
        ordering = ['language__name', 'order']
        unique_together = ('language', 'title')

    def __str__(self):
        return f'{self.language.name} - {self.title}'

class Lesson(models.Model):
    level = models.ForeignKey(Level, on_delete=models.CASCADE, related_name='lessons')
    title = models.CharField(max_length=160)
    slug = models.SlugField(max_length=180, blank=True)
    summary = models.CharField(max_length=250, blank=True)
    content = models.TextField(help_text='اكتب محتوى الدرس هنا. يمكن استعمال HTML بسيط.')
    order = models.PositiveIntegerField(default=1)
    is_premium = models.BooleanField(default=False)
    is_published = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['level__order', 'order']
        unique_together = ('level', 'slug')

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.title, allow_unicode=True)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.title

class LessonProgress(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    lesson = models.ForeignKey(Lesson, on_delete=models.CASCADE)
    completed = models.BooleanField(default=False)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        unique_together = ('user', 'lesson')
