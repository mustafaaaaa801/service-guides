# دليل خدمات مدينة قارة

مشروع Django متكامل لإدارة دليل خدمات مدينة قارة مع دعم كامل للغة العربية وواجهة RTL.

## 🚀 المميزات

- **دعم كامل للغة العربية** مع واجهة RTL
- **نظام مستخدمين متكامل** (تسجيل، دخول، خروج)
- **إدارة الخدمات** (إضافة، تعديل، حذف)
- **تصنيف الخدمات** حسب النوع
- **وظيفة البحث** في الخدمات
- **لوحة تحكم للمستخدمين** لإدارة خدماتهم
- **لوحة مشرف Django** لإدارة النظام
- **تصميم متجاوب** باستخدام Bootstrap 5
- **نظام التوثيق** للخدمات من قبل المشرف

## 🛠️ التقنيات المستخدمة

- **Python 3.11**
- **Django 4.2**
- **MySQL 8**
- **Bootstrap 5**
- **HTML/CSS مع دعم RTL**

## 📋 المتطلبات

- Python 3.10+
- MySQL 8
- pip (مدير حزم Python)

## ⚙️ التثبيت والتشغيل

### 1. تثبيت المتطلبات

```bash
# تثبيت MySQL
sudo apt-get install mysql-server mysql-client

# تثبيت مكتبات التطوير
sudo apt-get install python3-dev default-libmysqlclient-dev build-essential

# تثبيت حزم Python
pip3 install Django==4.2.* mysqlclient
```

### 2. إعداد قاعدة البيانات

```bash
# تشغيل MySQL
sudo systemctl start mysql

# إنشاء قاعدة البيانات
sudo mysql -e "CREATE DATABASE qara_guide CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;"

# إعداد المستخدم (اختياري)
sudo mysql -e "ALTER USER 'root'@'localhost' IDENTIFIED WITH mysql_native_password BY '';"
```

### 3. تشغيل المشروع

```bash
# الانتقال لمجلد المشروع
cd qara_services_guide

# تطبيق الهجرات
python3 manage.py migrate

# إنشاء مستخدم مشرف
python3 manage.py createsuperuser

# إنشاء بيانات تجريبية (اختياري)
python3 create_sample_data.py

# تشغيل السيرفر
python3 manage.py runserver 0.0.0.0:8000
```

## 🌐 الوصول للتطبيق

- **الموقع الرئيسي**: http://localhost:8000
- **لوحة المشرف**: http://localhost:8000/admin

## 👥 بيانات المستخدمين التجريبية

### المشرف
- **اسم المستخدم**: admin
- **كلمة المرور**: admin123

### مستخدم تجريبي
- **اسم المستخدم**: testuser
- **كلمة المرور**: test123

## 📱 الصفحات المتاحة

### للزوار
- `/` - الصفحة الرئيسية وعرض الخدمات
- `/login/` - تسجيل الدخول
- `/register/` - تسجيل مستخدم جديد

### للمستخدمين المسجلين
- `/dashboard/` - لوحة تحكم المستخدم
- `/add-service/` - إضافة خدمة جديدة
- `/edit-service/<id>/` - تعديل خدمة
- `/delete-service/<id>/` - حذف خدمة

### للمشرفين
- `/admin/` - لوحة المشرف Django

## 🗂️ هيكل المشروع

```
qara_services_guide/
├── qara_services_guide/          # إعدادات المشروع الرئيسية
│   ├── settings.py              # إعدادات Django
│   ├── urls.py                  # URLs الرئيسية
│   └── wsgi.py                  # إعدادات WSGI
├── services/                    # تطبيق الخدمات الرئيسي
│   ├── models.py               # نماذج البيانات
│   ├── views.py                # المعالجات (Views)
│   ├── forms.py                # نماذج الإدخال
│   ├── urls.py                 # URLs التطبيق
│   ├── admin.py                # إعدادات لوحة المشرف
│   └── templates/services/     # قوالب HTML
├── create_sample_data.py       # سكريبت إنشاء بيانات تجريبية
├── manage.py                   # أداة إدارة Django
└── README.md                   # هذا الملف
```

## 🎨 التصميم والواجهة

- **Bootstrap 5** للتصميم المتجاوب
- **دعم RTL كامل** للغة العربية
- **ألوان متناسقة** مع هوية المشروع
- **أيقونات تعبيرية** لتحسين تجربة المستخدم
- **تصميم نظيف وبسيط** سهل الاستخدام

## 🔒 الأمان والحماية

- **حماية CSRF** في جميع النماذج
- **مصادقة المستخدمين** قبل الوصول للصفحات المحمية
- **تشفير كلمات المرور** باستخدام Django
- **التحقق من صحة البيانات** في النماذج
- **حماية من الوصول غير المصرح** للخدمات

## 📊 نماذج البيانات

### Category (التصنيفات)
- `name`: اسم التصنيف

### Service (الخدمات)
- `name`: اسم الخدمة
- `description`: وصف مختصر
- `category`: التصنيف (مفتاح أجنبي)
- `phone_number`: رقم الهاتف
- `address`: العنوان
- `map_link`: رابط Google Maps
- `is_verified`: حالة التوثيق
- `owner`: صاحب الخدمة (مفتاح أجنبي)
- `created_at`: تاريخ الإضافة

## 🔧 التخصيص والتطوير

### إضافة تصنيفات جديدة
يمكن إضافة تصنيفات جديدة من خلال لوحة المشرف أو تعديل ملف `create_sample_data.py`.

### تخصيص التصميم
- تعديل ملفات القوالب في `services/templates/services/`
- تخصيص ألوان Bootstrap في `base.html`
- إضافة CSS مخصص حسب الحاجة

### إضافة وظائف جديدة
- إنشاء views جديدة في `services/views.py`
- إضافة URLs في `services/urls.py`
- إنشاء قوالب HTML جديدة

## 🐛 استكشاف الأخطاء

### مشاكل قاعدة البيانات
```bash
# إعادة تطبيق الهجرات
python3 manage.py migrate --run-syncdb

# إعادة إنشاء قاعدة البيانات
sudo mysql -e "DROP DATABASE qara_guide; CREATE DATABASE qara_guide CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;"
python3 manage.py migrate
```

### مشاكل الترميز
تأكد من أن قاعدة البيانات تستخدم `utf8mb4` لدعم الأحرف العربية بشكل كامل.

## 📝 الترخيص

هذا المشروع مفتوح المصدر ومتاح للاستخدام والتطوير.

## 👨‍💻 المطور

تم تطوير هذا المشروع كدليل خدمات متكامل لمدينة قارة مع التركيز على دعم اللغة العربية وسهولة الاستخدام.

---

**ملاحظة**: هذا المشروع مصمم للعمل على الشبكة المحلية فقط. للنشر على الإنترنت، يجب إجراء تعديلات إضافية على إعدادات الأمان والإنتاج.

