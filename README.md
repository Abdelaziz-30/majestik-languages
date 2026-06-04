# Majestik Languages

موقع حقيقي لتعلم اللغات الأجنبية مبني بـ Django.

## المميزات الموجودة

- صفحة رئيسية احترافية RTL بالعربية.
- إنشاء حساب وتسجيل دخول.
- لوحة طالب.
- لغات ومستويات ودروس من لوحة Admin.
- اختبار لكل درس ونتيجة مباشرة.
- حماية أساسية: CSRF, password hashing Argon2, secure cookies in production, XSS headers, clickjacking protection, rate limiting على التسجيل.
- دعم SQLite للتجربة و PostgreSQL للنشر.

## التشغيل محليًا

```bash
python -m venv .venv
source .venv/bin/activate  # على Windows: .venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env
python manage.py migrate
python manage.py createsuperuser
python manage.py seed_demo
python manage.py runserver
```

افتح:

```text
http://127.0.0.1:8000
```

لوحة الإدارة:

```text
http://127.0.0.1:8000/admin
```

## قبل النشر الحقيقي

في ملف `.env` غيّر:

```text
DEBUG=False
SECRET_KEY=قيمة قوية جدًا
ALLOWED_HOSTS=majestikbrand.dz,www.majestikbrand.dz
CSRF_TRUSTED_ORIGINS=https://majestikbrand.dz,https://www.majestikbrand.dz
DATABASE_URL=postgresql://USER:PASSWORD@HOST:5432/DBNAME
```

## خطة التطوير القادمة

1. صفحة اشتراكات Premium.
2. توليد شهادة PDF بعد الاختبار النهائي.
3. إضافة الصوتيات لكل درس.
4. نظام دفع محلي أو تحويل عبر BaridiMob/CCP في البداية.
5. حماية إضافية: 2FA للـ Admin، Cloudflare، Backups يومية.
