from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect, render
from .models import Language, Lesson, LessonProgress


def home(request):
    languages = Language.objects.filter(is_active=True)
    return render(request, 'home.html', {'languages': languages})

@login_required
def dashboard(request):
    lessons_count = Lesson.objects.filter(is_published=True).count()
    completed = LessonProgress.objects.filter(user=request.user, completed=True).count()
    languages = Language.objects.filter(is_active=True)
    return render(request, 'dashboard.html', {
        'lessons_count': lessons_count,
        'completed': completed,
        'languages': languages,
    })

@login_required
def language_detail(request, code):
    language = get_object_or_404(Language, code=code, is_active=True)
    return render(request, 'courses/language_detail.html', {'language': language})

@login_required
def lesson_detail(request, pk):
    lesson = get_object_or_404(Lesson, pk=pk, is_published=True)
    if request.method == 'POST':
        LessonProgress.objects.update_or_create(
            user=request.user,
            lesson=lesson,
            defaults={'completed': True},
        )
        return redirect('dashboard')
    return render(request, 'courses/lesson_detail.html', {'lesson': lesson})
