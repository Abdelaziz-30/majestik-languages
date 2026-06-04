from django.urls import path
from .views import take_quiz

urlpatterns = [
    path('<int:lesson_id>/', take_quiz, name='take_quiz'),
]
