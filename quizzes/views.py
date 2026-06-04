from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect, render
from courses.models import Lesson
from .models import QuizAttempt

@login_required
def take_quiz(request, lesson_id):
    lesson = get_object_or_404(Lesson, id=lesson_id, is_published=True)
    questions = list(lesson.questions.all())
    if request.method == 'POST':
        score = 0
        for q in questions:
            answer = request.POST.get(f'q_{q.id}')
            if answer == q.correct_choice:
                score += 1
        attempt = QuizAttempt.objects.create(user=request.user, lesson=lesson, score=score, total=len(questions))
        return render(request, 'quizzes/result.html', {'attempt': attempt})
    return render(request, 'quizzes/take_quiz.html', {'lesson': lesson, 'questions': questions})
