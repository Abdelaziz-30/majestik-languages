from django.urls import path
from . import views

urlpatterns = [
    path('<str:code>/', views.language_detail, name='language_detail'),
    path('lesson/<int:pk>/', views.lesson_detail, name='lesson_detail'),
]
