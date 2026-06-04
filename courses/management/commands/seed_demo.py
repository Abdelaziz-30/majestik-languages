from django.core.management.base import BaseCommand
from courses.models import Language, Level, Lesson
from quizzes.models import Question

class Command(BaseCommand):
    help = 'Create demo languages, lessons and quiz questions.'

    def handle(self, *args, **kwargs):
        german, _ = Language.objects.get_or_create(
            code='de',
            defaults={'name': 'الألمانية', 'description': 'تعلم الألمانية من الصفر إلى مستوى A1 ثم A2.'}
        )
        english, _ = Language.objects.get_or_create(
            code='en',
            defaults={'name': 'الإنجليزية', 'description': 'دروس عملية في المحادثة، المفردات والقواعد.'}
        )
        level, _ = Level.objects.get_or_create(language=german, title='A1', defaults={'order': 1, 'description': 'المستوى الأول للمبتدئين.'})
        lesson, _ = Lesson.objects.get_or_create(
            level=level,
            title='التحية والتعارف',
            defaults={
                'summary': 'تعلم كيف تقول مرحبًا وتقدم نفسك بالألمانية.',
                'order': 1,
                'content': '<h2>Begrüßung</h2><p><strong>Hallo</strong> = مرحبًا</p><p><strong>Ich heiße Aziz</strong> = اسمي عزيز</p><p><strong>Wie geht es dir?</strong> = كيف حالك؟</p><p><strong>Mir geht es gut.</strong> = أنا بخير.</p>'
            }
        )
        Question.objects.get_or_create(
            lesson=lesson,
            text='ما معنى Hallo؟',
            defaults={'choice_a': 'وداعًا', 'choice_b': 'مرحبًا', 'choice_c': 'شكرًا', 'correct_choice': 'B', 'explanation': 'Hallo تعني مرحبًا.'}
        )
        Question.objects.get_or_create(
            lesson=lesson,
            text='كيف تقول: اسمي عزيز؟',
            defaults={'choice_a': 'Ich heiße Aziz', 'choice_b': 'Danke Aziz', 'choice_c': 'Guten Morgen', 'correct_choice': 'A'}
        )
        Level.objects.get_or_create(language=english, title='A1', defaults={'order': 1, 'description': 'English beginner level.'})
        self.stdout.write(self.style.SUCCESS('Demo content created.'))
