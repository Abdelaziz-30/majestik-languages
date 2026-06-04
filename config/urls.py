from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import include, path
from courses import views as course_views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', course_views.home, name='home'),
    path('dashboard/', course_views.dashboard, name='dashboard'),
    path('courses/', include('courses.urls')),
    path('quiz/', include('quizzes.urls')),
    path('accounts/', include('accounts.urls')),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
