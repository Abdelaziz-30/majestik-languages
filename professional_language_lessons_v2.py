import os
import django
from django.utils.text import slugify

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
django.setup()

from courses.models import Language, Level, Lesson
from quizzes.models import Question


def html_lesson(title, subtitle, objectives, hook, vocab, grammar_title, grammar_points, dialogue, mistakes, drills, challenge, homework):
    def li(items):
        return ''.join(f'<li>{x}</li>' for x in items)
    def table(rows):
        body = ''.join(f'<tr><td><strong>{a}</strong></td><td>{b}</td><td>{c}</td></tr>' for a,b,c in rows)
        return f'<table><thead><tr><th>العبارة</th><th>المعنى</th><th>مثال</th></tr></thead><tbody>{body}</tbody></table>'
    return f"""
<section class='pro-lesson'>
  <div class='lesson-hero'>
    <p class='tag'>منهج Majestik Pro</p>
    <h2>{title}</h2>
    <p>{subtitle}</p>
  </div>

  <div class='lesson-card'>
    <h3>🎯 أهداف الدرس</h3>
    <ul>{li(objectives)}</ul>
  </div>

  <div class='lesson-card'>
    <h3>🧠 الفكرة الذكية قبل البدء</h3>
    <p>{hook}</p>
  </div>

  <div class='lesson-card'>
    <h3>📌 مفردات وعبارات أساسية</h3>
    {table(vocab)}
  </div>

  <div class='lesson-card'>
    <h3>📚 القاعدة: {grammar_title}</h3>
    <ul>{li(grammar_points)}</ul>
  </div>

  <div class='lesson-card dialogue'>
    <h3>💬 حوار تطبيقي</h3>
    {dialogue}
  </div>

  <div class='lesson-card warning'>
    <h3>⚠️ أخطاء شائعة</h3>
    <ul>{li(mistakes)}</ul>
  </div>

  <div class='lesson-card'>
    <h3>✍️ تمارين تدريبية</h3>
    <ol>{li(drills)}</ol>
  </div>

  <div class='lesson-card premium'>
    <h3>🚀 تحدي Majestik</h3>
    <p>{challenge}</p>
  </div>

  <div class='lesson-card'>
    <h3>🏠 واجب قصير</h3>
    <p>{homework}</p>
  </div>
</section>
"""


def q(text, a, b, c, d, correct, exp):
    return dict(text=text, choice_a=a, choice_b=b, choice_c=c, choice_d=d, correct_choice=correct, explanation=exp)


LESSONS = [
    {
        'lang': ('الألمانية', 'de', 'تعلم الألمانية من الصفر بمنهج عملي منظم.'),
        'level': ('A1', 'المستوى الأول: أساسيات التواصل اليومي.'),
        'order': 1,
        'title': 'الألمانية A1 Pro 01 - التحية والتعارف بثقة',
        'summary': 'تعلم كيف تبدأ محادثة ألمانية قصيرة بطريقة طبيعية.',
        'content': html_lesson(
            'التحية والتعارف بثقة',
            'في هذا الدرس لا نحفظ كلمات فقط، بل نتعلم سيناريو واقعي: كيف تدخل مكانًا جديدًا وتعرّف بنفسك.',
            ['إلقاء التحية حسب الوقت والموقف.', 'تقديم الاسم والبلد والمدينة.', 'طرح سؤال بسيط والرد عليه.', 'بناء أول حوار ألماني قصير.'],
            'الألمانية تعتمد كثيرًا على ترتيب الجملة. في البداية ركّز على جمل قصيرة صحيحة، لا على جمل طويلة معقدة.',
            [('Hallo', 'مرحبا', 'Hallo, ich bin Karim.'), ('Guten Morgen', 'صباح الخير', 'Guten Morgen, Frau Müller.'), ('Ich heiße...', 'اسمي...', 'Ich heiße Adam.'), ('Ich komme aus...', 'أنا من...', 'Ich komme aus Algerien.'), ('Woher kommst du?', 'من أين أنت؟', 'Woher kommst du?')],
            'الفعل في المرتبة الثانية',
            ['في الجملة العادية يأتي الفعل غالبًا في المركز الثاني: Ich heiße Omar.', 'مع السؤال: يبدأ السؤال غالبًا بالفعل: Heißt du Omar?', 'استخدم du مع الأصدقاء، وSie مع الأشخاص الرسميين.', 'لا تترجم حرفيًا من العربية؛ ركّب الجملة الألمانية كما هي.'],
            '<p><strong>A:</strong> Hallo! Ich heiße Lina. Wie heißt du?</p><p><strong>B:</strong> Ich heiße Amir. Ich komme aus Algerien.</p><p><strong>A:</strong> Freut mich!</p><p><strong>B:</strong> Freut mich auch!</p>',
            ['لا تقل: Ich bin heiße. الصحيح: Ich heiße.', 'لا تنسَ الحرف الكبير في أسماء الدول: Algerien, Deutschland.', 'لا تستعمل Sie وdu في نفس الحوار بدون سبب.'],
            ['اكتب 5 جمل تبدأ بـ Ich.', 'حوّل: Ich heiße Sara إلى سؤال.', 'اكتب حوارًا من 4 أسطر بين طالبين.', 'اقرأ الحوار بصوت مسموع 3 مرات.'],
            'سجل نفسك لمدة 20 ثانية وأنت تقول: الاسم، البلد، المدينة، وسبب تعلمك للألمانية.',
            'اكتب تعارفًا قصيرًا من 5 جمل واحفظه غيبًا.'
        ),
        'questions': [
            q('ما معنى Ich heiße Omar؟', 'أنا أعيش عمر', 'اسمي عمر', 'أنا من عمر', 'عمر صديقي', 'B', 'Ich heiße تعني اسمي.'),
            q('أي جملة صحيحة؟', 'Ich bin heiße Ali', 'Ich heiße Ali', 'Ich Ali heiße', 'Heiße ich Ali من غير سؤال', 'B', 'الفعل heiße يأتي بعد الضمير.'),
            q('كيف تقول: أنا من الجزائر؟', 'Ich komme aus Algerien', 'Ich heiße Algerien', 'Ich bin aus komme Algerien', 'Ich Algerien komme', 'A', 'Ich komme aus + البلد.'),
            q('ما السؤال المناسب لـ: Ich heiße Sara؟', 'Woher kommst du?', 'Wie heißt du?', 'Was machst du?', 'Wie alt bist du?', 'B', 'Wie heißt du? يعني ما اسمك؟'),
            q('Freut mich تعني:', 'وداعًا', 'تشرفت بمعرفتك', 'أنا متعب', 'لا أفهم', 'B', 'تقال عند التعارف.'),
            q('مع شخص رسمي نستعمل:', 'du', 'Sie', 'ich', 'wir', 'B', 'Sie للاستعمال الرسمي.'),
            q('الفعل في الجملة الألمانية العادية غالبًا يأتي في:', 'آخر الجملة دائمًا', 'المركز الثاني', 'بداية الجملة دائمًا', 'قبل الاسم فقط', 'B', 'قاعدة مهمة في الألمانية.'),
            q('Guten Morgen تقال:', 'ليلاً', 'صباحًا', 'عند النوم فقط', 'في نهاية الرسالة فقط', 'B', 'Morgen يعني صباح.'),
        ]
    },
    {
        'lang': ('الألمانية', 'de', 'تعلم الألمانية من الصفر بمنهج عملي منظم.'),
        'level': ('A1', 'المستوى الأول: أساسيات التواصل اليومي.'),
        'order': 2,
        'title': 'الألمانية A1 Pro 02 - الأرقام والأسعار في الحياة اليومية',
        'summary': 'الأرقام، الأسعار، وطلب شيء في مقهى أو متجر.',
        'content': html_lesson(
            'الأرقام والأسعار في الحياة اليومية',
            'ستتعلم كيف تفهم السعر وتسأل عن الثمن وتطلب شيئًا بأدب.',
            ['عدّ الأرقام من 1 إلى 100 بطريقة صحيحة.', 'السؤال عن السعر.', 'طلب قهوة أو ماء أو تذكرة.', 'فهم صيغة اليورو والسنت.'],
            'الأرقام في الألمانية بعد 20 تُقرأ بطريقة مختلفة: واحد وعشرون = einundzwanzig. ركّز على النمط لا على الحفظ فقط.',
            [('eins', 'واحد', 'eins, zwei, drei'), ('zehn', 'عشرة', 'zehn Euro'), ('zwanzig', 'عشرون', 'zwanzig Minuten'), ('Wie viel kostet...?', 'كم سعر...؟', 'Wie viel kostet der Kaffee?'), ('Ich nehme...', 'سآخذ...', 'Ich nehme einen Tee.')],
            'السؤال عن السعر والطلب بأدب',
            ['Wie viel kostet + الشيء؟', 'Ich nehme... تعني سآخذ/أريد بطريقة مهذبة.', 'Bitte تعني من فضلك، وتستعمل كذلك عند تقديم شيء.', 'Danke وVielen Dank مهمتان في كل موقف.'],
            '<p><strong>Kunde:</strong> Guten Tag. Wie viel kostet der Kaffee?</p><p><strong>Verkäufer:</strong> Zwei Euro fünfzig.</p><p><strong>Kunde:</strong> Ich nehme einen Kaffee, bitte.</p><p><strong>Verkäufer:</strong> Gern. Das macht 2,50 €.</p>',
            ['لا تقل: Wie viel ist kostet. الصحيح: Wie viel kostet...', 'لا تنس bitte عند الطلب.', 'انتبه: 2,50 بالألمانية تقرأ zwei Euro fünfzig.'],
            ['اكتب 10 أسعار بالألمانية.', 'اكتب حوارًا في مقهى.', 'اسأل عن سعر 3 أشياء.', 'حوّل الأرقام 21، 34، 47 إلى كلمات ألمانية.'],
            'افتح موقعًا ألمانيًا وشاهد الأسعار، ثم اقرأ 5 أسعار بصوت عالٍ.',
            'احفظ 20 كلمة/رقم واكتب بها حوار شراء قصير.'
        ),
        'questions': [
            q('Wie viel kostet der Kaffee? معناها:', 'أين القهوة؟', 'كم سعر القهوة؟', 'هل القهوة ساخنة؟', 'أريد قهوة', 'B', 'Wie viel kostet للسعر.'),
            q('Ich nehme einen Tee تعني:', 'أنا أشرب شايًا دائمًا', 'سآخذ شايًا', 'الشاي غالي', 'لا أريد شايًا', 'B', 'Ich nehme = آخذ/أطلب.'),
            q('Bitte تعني:', 'غالي', 'من فضلك', 'كبير', 'صغير', 'B', 'كلمة أدب مهمة.'),
            q('zwei Euro fünfzig تعني:', '2.15', '2.50', '5.20', '20.50', 'B', 'fünfzig = خمسون سنتًا.'),
            q('ما الصحيح للسؤال عن السعر؟', 'Wie kostet viel?', 'Wie viel kostet das?', 'Was viel kostet?', 'Kostet wie das?', 'B', 'الترتيب الصحيح: Wie viel kostet das?'),
            q('Danke تعني:', 'شكرًا', 'أين', 'كم', 'اليوم', 'A', 'Danke = شكرًا.'),
            q('zwanzig هو:', '12', '20', '30', '40', 'B', 'zwanzig = عشرون.'),
            q('Guten Tag تستعمل غالبًا:', 'للتحية النهارية', 'للنوم', 'للاعتذار فقط', 'للسعر فقط', 'A', 'تحية رسمية/نهارية.'),
        ]
    },
    {
        'lang': ('الألمانية', 'de', 'تعلم الألمانية من الصفر بمنهج عملي منظم.'),
        'level': ('A1', 'المستوى الأول: أساسيات التواصل اليومي.'),
        'order': 3,
        'title': 'الألمانية A1 Pro 03 - العائلة والأشخاص والوصف البسيط',
        'summary': 'كيف تتحدث عن العائلة وتصف الأشخاص بجمل سهلة.',
        'content': html_lesson(
            'العائلة والأشخاص والوصف البسيط',
            'درس عملي للتعريف بالعائلة ووصف الأشخاص بطريقة بسيطة ومفيدة.',
            ['تعلم كلمات العائلة الأساسية.', 'استخدام mein/meine.', 'وصف شخص بجمل قصيرة.', 'طرح سؤال عن العائلة.'],
            'في الألمانية، الملكية تتغير حسب جنس الكلمة: mein Vater لكن meine Mutter. لا تقلق، ابدأ بالكلمات الأكثر استعمالًا.',
            [('der Vater', 'الأب', 'Mein Vater heißt Ali.'), ('die Mutter', 'الأم', 'Meine Mutter ist Lehrerin.'), ('der Bruder', 'الأخ', 'Ich habe einen Bruder.'), ('die Schwester', 'الأخت', 'Ich habe eine Schwester.'), ('nett', 'لطيف', 'Meine Schwester ist nett.')],
            'mein / meine',
            ['mein مع كلمات مثل Vater, Bruder.', 'meine مع كلمات مثل Mutter, Schwester.', 'Ich habe... تعني لديّ.', 'الصفة البسيطة تأتي بعد ist: Er ist freundlich.'],
            '<p><strong>A:</strong> Hast du Geschwister?</p><p><strong>B:</strong> Ja, ich habe einen Bruder und eine Schwester.</p><p><strong>A:</strong> Wie ist dein Bruder?</p><p><strong>B:</strong> Er ist nett und ruhig.</p>',
            ['لا تقل: Meine Vater. الصحيح: Mein Vater.', 'لا تقل: Ich habe Bruder بدون أداة في البداية.', 'لا تخلط بين er هو وsie هي.'],
            ['اكتب 5 أفراد من عائلتك بالألمانية.', 'صف شخصين بجمل قصيرة.', 'اكتب سؤالين عن العائلة.', 'استعمل mein وmeine في 6 جمل.'],
            'اكتب بطاقة تعريف لعائلتك في 7 جمل بسيطة.',
            'احفظ 12 كلمة عن العائلة ثم استعملها في حوار.'
        ),
        'questions': [
            q('Mein Vater تعني:', 'أمي', 'أبي', 'أختي', 'أخي', 'B', 'Vater = الأب.'),
            q('Meine Mutter تعني:', 'أمي', 'أبي', 'ابني', 'صديقي', 'A', 'Mutter = الأم.'),
            q('Ich habe einen Bruder تعني:', 'لدي أخ', 'أنا أخ', 'أبي أخ', 'ليس لدي أخ', 'A', 'Ich habe = لدي.'),
            q('nett تعني:', 'لطيف', 'غالي', 'بعيد', 'صعب', 'A', 'nett = لطيف.'),
            q('أيها صحيح؟', 'Meine Vater', 'Mein Mutter', 'Mein Vater', 'Meine Bruder', 'C', 'Vater مع mein.'),
            q('Hast du Geschwister? معناها:', 'هل لديك إخوة؟', 'هل أنت طالب؟', 'أين تسكن؟', 'كم عمرك؟', 'A', 'Geschwister = إخوة/أخوات.'),
            q('Er ist ruhig تعني:', 'هو هادئ', 'هي هادئة', 'أنا هادئ', 'نحن هادئون', 'A', 'Er = هو.'),
            q('die Schwester هي:', 'الأب', 'الأم', 'الأخت', 'الأخ', 'C', 'Schwester = أخت.'),
        ]
    },
    {
        'lang': ('الألمانية', 'de', 'تعلم الألمانية من الصفر بمنهج عملي منظم.'),
        'level': ('A1', 'المستوى الأول: أساسيات التواصل اليومي.'),
        'order': 4,
        'title': 'الألمانية A1 Pro 04 - الروتين اليومي والوقت',
        'summary': 'تحدث عن يومك: أستيقظ، أدرس، أعمل، أنام.',
        'content': html_lesson(
            'الروتين اليومي والوقت',
            'هذا الدرس يجعلك تتحدث عن يومك بجمل واقعية.',
            ['ذكر أفعال يومية مهمة.', 'استعمال الساعة بشكل بسيط.', 'ترتيب الأحداث: صباحًا، ظهرًا، مساءً.', 'كتابة فقرة عن الروتين.'],
            'التكرار أهم من الكثرة. إذا عرفت 10 أفعال يومية واستعملتها كل يوم، ستبدأ تتكلم بسرعة.',
            [('aufstehen', 'يستيقظ', 'Ich stehe um 7 Uhr auf.'), ('lernen', 'يتعلم/يدرس', 'Ich lerne Deutsch.'), ('arbeiten', 'يعمل', 'Ich arbeite am Nachmittag.'), ('essen', 'يأكل', 'Ich esse zu Mittag.'), ('schlafen', 'ينام', 'Ich schlafe um 23 Uhr.')],
            'الأفعال المنفصلة مثل aufstehen',
            ['في aufstehen ينفصل auf ويذهب إلى آخر الجملة: Ich stehe um 7 Uhr auf.', 'um تستعمل مع الساعة: um 8 Uhr.', 'am Morgen صباحًا، am Abend مساءً.', 'اكتب جمل قصيرة ثم اربطها بـ dann = ثم.'],
            '<p><strong>A:</strong> Wann stehst du auf?</p><p><strong>B:</strong> Ich stehe um sieben Uhr auf. Dann frühstücke ich.</p><p><strong>A:</strong> Lernst du am Abend?</p><p><strong>B:</strong> Ja, ich lerne Deutsch am Abend.</p>',
            ['لا تقل: Ich aufstehe. الصحيح: Ich stehe ... auf.', 'لا تنس um قبل الساعة.', 'لا تجعل الجملة طويلة جدًا في البداية.'],
            ['اكتب جدول يومك من الصباح إلى الليل.', 'استعمل dann في 5 جمل.', 'اكتب 5 جمل فيها um.', 'اقرأ روتينك بصوت مسموع.'],
            'صوّر يومك في 6 جمل ألمانية قصيرة.',
            'احفظ 10 أفعال يومية واستعملها في فقرة واحدة.'
        ),
        'questions': [
            q('Ich stehe um 7 Uhr auf تعني:', 'أنام في السابعة', 'أستيقظ في السابعة', 'أدرس في السابعة', 'آكل في السابعة', 'B', 'aufstehen = يستيقظ.'),
            q('um تستعمل مع:', 'الألوان', 'الساعة', 'الأسماء فقط', 'الدول', 'B', 'um 8 Uhr.'),
            q('lernen تعني:', 'ينام', 'يتعلم/يدرس', 'يشتري', 'يفتح', 'B', 'lernen = يتعلم.'),
            q('Dann تعني:', 'ثم', 'لكن', 'لأن', 'أبدًا', 'A', 'تربط الأحداث.'),
            q('الجملة الصحيحة:', 'Ich aufstehe um 7 Uhr', 'Ich stehe um 7 Uhr auf', 'Ich stehen um 7 Uhr auf', 'Ich um 7 Uhr auf stehe', 'B', 'الفعل المنفصل: auf في النهاية.'),
            q('am Abend تعني:', 'صباحًا', 'مساءً', 'ظهرًا', 'أسبوعيًا', 'B', 'Abend = مساء.'),
            q('schlafen تعني:', 'ينام', 'يأكل', 'يكتب', 'يسافر', 'A', 'schlafen = ينام.'),
            q('arbeiten تعني:', 'يتعلم', 'يعمل', 'يسمع', 'يشرب', 'B', 'arbeiten = يعمل.'),
        ]
    },
    {
        'lang': ('الإنجليزية', 'en', 'تعلم الإنجليزية بمنهج عملي للمبتدئين.'),
        'level': ('A1', 'أساسيات التواصل اليومي.'),
        'order': 1,
        'title': 'English A1 Pro 01 - Introduce Yourself Professionally',
        'summary': 'Build a confident self-introduction in English.',
        'content': html_lesson(
            'Introduce Yourself Professionally',
            'You will learn a short, clear, and elegant self-introduction for study, work, or online meetings.',
            ['Say your name, country, and city.', 'Use I am / I live / I study correctly.', 'Ask someone about their name and origin.', 'Build a 20-second introduction.'],
            'Professional English is not about difficult words. It is about clear, correct, and confident sentences.',
            [('My name is...', 'اسمي...', 'My name is Adam.'), ('I am from...', 'أنا من...', 'I am from Algeria.'), ('I live in...', 'أعيش في...', 'I live in Oran.'), ('I study...', 'أدرس...', 'I study languages.'), ('Nice to meet you', 'تشرفت بمعرفتك', 'Nice to meet you, Sara.')],
            'I am / I live / I study',
            ['Use I am for identity: I am a student.', 'Use I live in for city: I live in Oran.', 'Use I study for subjects: I study English.', 'Do not say: I am live. Say: I live.'],
            '<p><strong>A:</strong> Hi, my name is Sarah. What is your name?</p><p><strong>B:</strong> My name is Yacine. I am from Algeria.</p><p><strong>A:</strong> Nice to meet you.</p><p><strong>B:</strong> Nice to meet you too.</p>',
            ['Wrong: I am live in Oran. Correct: I live in Oran.', 'Wrong: I from Algeria. Correct: I am from Algeria.', 'Do not forget capital I.'],
            ['Write 5 sentences about yourself.', 'Ask 3 questions to another student.', 'Record a 20-second introduction.', 'Replace Algeria with Germany, France, Canada.'],
            'Create a professional introduction for a language-learning profile.',
            'Memorize your 5-sentence introduction and say it without reading.'
        ),
        'questions': [
            q('My name is Adam means:', 'أنا أعيش في آدم', 'اسمي آدم', 'أنا من آدم', 'آدم صديقي', 'B', 'My name is = اسمي.'),
            q('Choose the correct sentence:', 'I am live in Oran', 'I live in Oran', 'I living in Oran', 'I lives in Oran', 'B', 'Use I live, not I am live.'),
            q('I am from Algeria means:', 'أنا من الجزائر', 'أنا أدرس الجزائر', 'أعيش في الجزائر دائمًا', 'اسمي الجزائر', 'A', 'I am from = أنا من.'),
            q('Nice to meet you means:', 'وداعًا', 'تشرفت بمعرفتك', 'أنا متأخر', 'أين أنت؟', 'B', 'Used when meeting someone.'),
            q('What is your name? asks about:', 'country', 'age', 'name', 'job', 'C', 'It asks for the name.'),
            q('Capital I is used for:', 'أنا', 'هو', 'نحن', 'هم', 'A', 'In English, I is always capital.'),
            q('I study English means:', 'أعمل إنجليزية', 'أدرس الإنجليزية', 'أنام بالإنجليزية', 'أكره الإنجليزية', 'B', 'study = يدرس.'),
            q('I live in Oran means:', 'أعيش في وهران', 'أنا من وهران فقط', 'أسافر إلى وهران', 'أدرس وهران', 'A', 'live in = يعيش في.'),
        ]
    },
    {
        'lang': ('الإنجليزية', 'en', 'تعلم الإنجليزية بمنهج عملي للمبتدئين.'),
        'level': ('A1', 'أساسيات التواصل اليومي.'),
        'order': 2,
        'title': 'English A1 Pro 02 - Daily Conversation Basics',
        'summary': 'Use everyday questions and answers naturally.',
        'content': html_lesson(
            'Daily Conversation Basics',
            'A practical lesson for daily small talk: greetings, feelings, and simple questions.',
            ['Use common greetings.', 'Ask How are you? and answer naturally.', 'Use short polite replies.', 'Build a 6-line conversation.'],
            'Small talk is the door to real communication. Master short answers before long speeches.',
            [('How are you?', 'كيف حالك؟', 'How are you today?'), ('I am fine', 'أنا بخير', 'I am fine, thank you.'), ('What about you?', 'وماذا عنك؟', 'I am good. What about you?'), ('See you soon', 'أراك قريبًا', 'See you soon, my friend.'), ('Have a nice day', 'أتمنى لك يومًا جميلًا', 'Have a nice day!')],
            'Short answers and politeness',
            ['Use I am fine, not I fine.', 'Thank you makes answers more polite.', 'Use too at the end: Nice to meet you too.', 'In spoken English, contractions are common: I am = I\'m.'],
            '<p><strong>A:</strong> Good morning! How are you?</p><p><strong>B:</strong> I am fine, thank you. What about you?</p><p><strong>A:</strong> I am good. Have a nice day!</p><p><strong>B:</strong> Thanks. See you soon!</p>',
            ['Wrong: I fine. Correct: I am fine.', 'Do not answer only yes to How are you?', 'Do not overuse very very; say really good.'],
            ['Write 5 answers to How are you?', 'Make a morning dialogue.', 'Make an evening dialogue.', 'Practice with a friend or record yourself.'],
            'Create 3 different versions: formal, friendly, and very short.',
            'Repeat the dialogue until it feels natural.'
        ),
        'questions': [
            q('How are you? means:', 'ما اسمك؟', 'كيف حالك؟', 'أين تعيش؟', 'كم عمرك؟', 'B', 'A common greeting question.'),
            q('Correct answer:', 'I fine', 'I am fine', 'Me fine', 'Fine I', 'B', 'Need am after I.'),
            q('What about you? means:', 'وماذا عنك؟', 'ما اسمك؟', 'متى تأتي؟', 'هل أنت طالب؟', 'A', 'Used to return the question.'),
            q('Have a nice day means:', 'تصبح على خير', 'أتمنى لك يومًا جميلًا', 'أنا جائع', 'أنا آسف', 'B', 'Polite goodbye phrase.'),
            q('See you soon means:', 'أراك قريبًا', 'أنا أراك الآن فقط', 'تعال هنا', 'لا أراك', 'A', 'Goodbye phrase.'),
            q('Thank you means:', 'رجاءً', 'شكرًا', 'آسف', 'صباح الخير', 'B', 'Basic politeness.'),
            q('Good morning is used:', 'in the morning', 'at night only', 'for price', 'for age', 'A', 'Morning greeting.'),
            q('I am good can be shortened to:', 'I good', "I'm good", 'Me good', 'I be good', 'B', "I'm = I am."),
        ]
    },
    {
        'lang': ('الإنجليزية', 'en', 'تعلم الإنجليزية بمنهج عملي للمبتدئين.'),
        'level': ('A1', 'أساسيات التواصل اليومي.'),
        'order': 3,
        'title': 'English A1 Pro 03 - Travel and Airport Essentials',
        'summary': 'Key phrases for airport and travel situations.',
        'content': html_lesson(
            'Travel and Airport Essentials',
            'This lesson prepares you for basic travel situations: airport, ticket, passport, and help.',
            ['Ask where something is.', 'Understand basic airport words.', 'Ask for help politely.', 'Use I need and I have.'],
            'Travel English must be direct and clear. Use short sentences; they are safer and easier.',
            [('Where is...?', 'أين يوجد...؟', 'Where is the gate?'), ('I need...', 'أحتاج...', 'I need help.'), ('passport', 'جواز السفر', 'Here is my passport.'), ('ticket', 'تذكرة', 'I have a ticket.'), ('boarding gate', 'بوابة الصعود', 'Gate number 5.')],
            'Where is / I need / I have',
            ['Where is + place? asks about location.', 'I need + noun: I need help.', 'I have + noun: I have a ticket.', 'Use please to sound polite.'],
            '<p><strong>Traveler:</strong> Excuse me, where is gate number five?</p><p><strong>Staff:</strong> It is on the left.</p><p><strong>Traveler:</strong> Thank you. I need help with my ticket.</p><p><strong>Staff:</strong> Sure, show me your passport, please.</p>',
            ['Wrong: Where the gate is? Correct: Where is the gate?', 'Do not say I need for help. Say: I need help.', 'Ticket and passport are very common words; memorize them.'],
            ['Write 6 airport questions.', 'Practice asking for the gate.', 'Make a dialogue with staff.', 'List 10 travel words.'],
            'Imagine you are at an airport and write a full 8-line dialogue.',
            'Memorize: Where is the gate? I need help. I have a ticket.'
        ),
        'questions': [
            q('Where is the gate? means:', 'أين البوابة؟', 'متى الرحلة؟', 'كم السعر؟', 'هل هذه حقيبتي؟', 'A', 'Where asks about place.'),
            q('I need help means:', 'لدي مساعدة', 'أحتاج مساعدة', 'أنا أساعد', 'لا أحتاج', 'B', 'need = يحتاج.'),
            q('passport means:', 'تذكرة', 'جواز سفر', 'حقيبة', 'مطار', 'B', 'passport = جواز سفر.'),
            q('ticket means:', 'تذكرة', 'جواز', 'مقعد', 'نافذة', 'A', 'ticket = تذكرة.'),
            q('Correct question:', 'Where the gate is?', 'Where is the gate?', 'The gate where is?', 'Where gate?', 'B', 'Question order: Where is...'),
            q('Excuse me is used to:', 'ask politely', 'sleep', 'buy only', 'say your age', 'A', 'Polite attention phrase.'),
            q('I have a ticket means:', 'أحتاج تذكرة', 'لدي تذكرة', 'التذكرة غالية', 'أين التذكرة؟', 'B', 'have = لديه.'),
            q('on the left means:', 'على اليمين', 'على اليسار', 'فوق', 'تحت', 'B', 'left = يسار.'),
        ]
    },
    {
        'lang': ('الفرنسية', 'fr', 'تعلم الفرنسية بأسلوب منظم وسهل.'),
        'level': ('A1', 'أساسيات التواصل.'),
        'order': 1,
        'title': 'Français A1 Pro 01 - Saluer et se présenter',
        'summary': 'تحية وتعارف بالفرنسية بطريقة أنيقة.',
        'content': html_lesson(
            'Saluer et se présenter',
            'درس عملي للتعارف بالفرنسية في الدراسة أو العمل أو السفر.',
            ['استعمال Bonjour وBonsoir بشكل صحيح.', 'تقديم الاسم والبلد.', 'طرح سؤال عن الاسم.', 'بناء حوار تعارف قصير.'],
            'الفرنسية لغة أناقة في التواصل. الكلمات البسيطة مع النطق الصحيح تعطي نتيجة قوية.',
            [('Bonjour', 'صباح/نهار الخير', 'Bonjour, monsieur.'), ('Bonsoir', 'مساء الخير', 'Bonsoir, madame.'), ('Je m’appelle...', 'اسمي...', 'Je m’appelle Lina.'), ('Je viens de...', 'أنا من...', 'Je viens d’Algérie.'), ('Enchanté', 'تشرفت', 'Enchanté de vous rencontrer.')],
            'Je m’appelle / Je viens de',
            ['Je m’appelle تعني اسمي، ولا نقول Je suis appelle.', 'Je viens de تستعمل للبلد أو المدينة.', 'vous رسمي، tu غير رسمي.', 'de + Algérie تصبح d’Algérie بسبب الحرف المتحرك.'],
            '<p><strong>A:</strong> Bonjour, je m’appelle Karim. Et vous?</p><p><strong>B:</strong> Je m’appelle Sarah. Je viens d’Algérie.</p><p><strong>A:</strong> Enchanté!</p><p><strong>B:</strong> Enchantée!</p>',
            ['لا تقل: Je suis appelle. الصحيح: Je m’appelle.', 'انتبه للفرق بين tu وvous.', 'Enchanté للمذكر وEnchantée للمؤنث في الكتابة.'],
            ['اكتب 5 جمل تبدأ بـ Je.', 'اكتب حوار تعارف من 6 أسطر.', 'استعمل vous في موقف رسمي.', 'اقرأ الحوار مع التركيز على النطق.'],
            'قدم نفسك بالفرنسية في 20 ثانية وكأنك في مقابلة قصيرة.',
            'احفظ 8 عبارات واستعملها في حوار.'
        ),
        'questions': [
            q('Je m’appelle Lina تعني:', 'أنا من لينا', 'اسمي لينا', 'أعيش في لينا', 'لينا صديقتي', 'B', 'Je m’appelle = اسمي.'),
            q('Bonjour تستعمل:', 'للتحية', 'للسعر', 'للنفي', 'للسؤال عن العمر فقط', 'A', 'تحية أساسية.'),
            q('Je viens d’Algérie تعني:', 'أنا من الجزائر', 'أذهب إلى الجزائر', 'أحب الجزائر', 'أدرس الجزائر', 'A', 'venir de = يأتي من/من بلد.'),
            q('Enchanté تعني:', 'غالي', 'تشرفت', 'آسف', 'أين', 'B', 'تقال عند التعارف.'),
            q('الخطأ هو:', 'Je m’appelle Ali', 'Je viens d’Algérie', 'Je suis appelle Ali', 'Bonjour madame', 'C', 'الصحيح: Je m’appelle.'),
            q('vous تستعمل غالبًا:', 'مع الأصدقاء فقط', 'للمخاطبة الرسمية', 'مع الحيوانات', 'للأرقام فقط', 'B', 'vous رسمي أو جمع.'),
            q('Bonsoir تعني:', 'صباح الخير', 'مساء الخير', 'وداعًا فقط', 'شكرًا', 'B', 'soir = مساء.'),
            q('Et vous? تعني:', 'وأنت/حضرتك؟', 'أين؟', 'لماذا؟', 'كم؟', 'A', 'لإرجاع السؤال.'),
        ]
    },
    {
        'lang': ('الفرنسية', 'fr', 'تعلم الفرنسية بأسلوب منظم وسهل.'),
        'level': ('A1', 'أساسيات التواصل.'),
        'order': 2,
        'title': 'Français A1 Pro 02 - Au café',
        'summary': 'طلب مشروب أو طعام بسيط في مقهى.',
        'content': html_lesson(
            'Au café',
            'ستتعلم كيف تطلب في مقهى فرنسي بأدب وبجمل قصيرة.',
            ['طلب قهوة أو شاي أو ماء.', 'استعمال je voudrais.', 'السؤال عن السعر.', 'شكر النادل بطريقة مهذبة.'],
            'Je voudrais من أكثر العبارات أناقة في الفرنسية؛ تعني أودّ، وهي أفضل من أريد في المواقف الرسمية.',
            [('Je voudrais...', 'أود...', 'Je voudrais un café.'), ('un café', 'قهوة', 'Un café, s’il vous plaît.'), ('de l’eau', 'ماء', 'Je voudrais de l’eau.'), ('Combien ça coûte?', 'كم السعر؟', 'Combien ça coûte?'), ('merci beaucoup', 'شكرًا جزيلًا', 'Merci beaucoup, monsieur.')],
            'Je voudrais + اسم',
            ['Je voudrais تعطي طلبًا مهذبًا.', 's’il vous plaît تعني من فضلك.', 'un للمذكر وune للمؤنث.', 'Combien ça coûte? للسؤال عن السعر.'],
            '<p><strong>Client:</strong> Bonjour, je voudrais un café, s’il vous plaît.</p><p><strong>Serveur:</strong> Bien sûr. Autre chose?</p><p><strong>Client:</strong> Oui, de l’eau, s’il vous plaît.</p><p><strong>Serveur:</strong> Voilà. Merci.</p>',
            ['لا تقل: Je veux فقط في كل موقف؛ Je voudrais أرقى.', 'لا تنس s’il vous plaît.', 'un café وليس une café.'],
            ['اكتب 5 طلبات باستعمال Je voudrais.', 'اكتب حوارًا مع النادل.', 'اسأل عن سعر 3 أشياء.', 'اقرأ الحوار بسرعة طبيعية.'],
            'تخيل أنك في مقهى بباريس واكتب حوارًا من 8 أسطر.',
            'احفظ 10 كلمات للمقهى واستعملها في جمل.'
        ),
        'questions': [
            q('Je voudrais un café تعني:', 'أكره القهوة', 'أود قهوة', 'القهوة غالية', 'أين القهوة؟', 'B', 'Je voudrais = أود.'),
            q('s’il vous plaît تعني:', 'شكرًا', 'من فضلك', 'وداعًا', 'مساء الخير', 'B', 'صيغة أدب.'),
            q('Combien ça coûte? تعني:', 'ما اسمك؟', 'كم السعر؟', 'أين أنت؟', 'هل أنت بخير؟', 'B', 'Combien للسعر/الكمية.'),
            q('un café هو:', 'قهوة', 'ماء', 'خبز', 'سكر', 'A', 'café = قهوة.'),
            q('merci beaucoup تعني:', 'شكرًا جزيلًا', 'من فضلك', 'أنا آسف', 'لا مشكلة', 'A', 'merci = شكرًا.'),
            q('الأكثر تهذيبًا للطلب:', 'Je voudrais', 'Donne-moi فقط', 'Ça coûte', 'Où est', 'A', 'Je voudrais طلب مهذب.'),
            q('de l’eau تعني:', 'ماء', 'قهوة', 'شاي', 'حليب', 'A', 'eau = ماء.'),
            q('Serveur يعني:', 'زبون', 'نادل', 'مدرس', 'طالب', 'B', 'في المقهى: النادل.'),
        ]
    },
]


def main():
    for item in LESSONS:
        lang_name, lang_code, lang_desc = item['lang']
        language, _ = Language.objects.update_or_create(
            code=lang_code,
            defaults={'name': lang_name, 'description': lang_desc, 'is_active': True}
        )
        level_title, level_desc = item['level']
        level, _ = Level.objects.update_or_create(
            language=language,
            title=level_title,
            defaults={'description': level_desc, 'order': 1}
        )
        slug = slugify(item['title'], allow_unicode=True)
        lesson, _ = Lesson.objects.update_or_create(
            level=level,
            slug=slug,
            defaults={
                'title': item['title'],
                'summary': item['summary'],
                'content': item['content'],
                'order': item['order'],
                'is_premium': False,
                'is_published': True,
            }
        )
        Question.objects.filter(lesson=lesson).delete()
        for qu in item['questions']:
            Question.objects.create(lesson=lesson, **qu)
    print('✅ Professional lesson pack V2 installed: rich content + 10+ sections per lesson + 64 quiz questions.')
    print('✅ Added/updated: German A1 Pro, English A1 Pro, French A1 Pro.')

if __name__ == '__main__':
    main()
