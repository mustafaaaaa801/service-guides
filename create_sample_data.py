#!/usr/bin/env python3
import os
import sys
import django

# إعداد Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'qara_services_guide.settings')
django.setup()

from django.contrib.auth.models import User
from services.models import Category, Service

def create_sample_data():
    # إنشاء التصنيفات
    categories_data = [
        'مطاعم وكافيهات',
        'خدمات طبية',
        'خدمات تقنية',
        'خدمات منزلية',
        'تعليم وتدريب',
        'خدمات السيارات',
        'تسوق ومتاجر',
        'خدمات مالية'
    ]
    
    categories = []
    for cat_name in categories_data:
        category, created = Category.objects.get_or_create(name=cat_name)
        categories.append(category)
        if created:
            print(f"تم إنشاء التصنيف: {cat_name}")
    
    # إنشاء مستخدم تجريبي
    test_user, created = User.objects.get_or_create(
        username='testuser',
        defaults={
            'email': 'test@example.com',
            'first_name': 'مستخدم',
            'last_name': 'تجريبي'
        }
    )
    if created:
        test_user.set_password('test123')
        test_user.save()
        print("تم إنشاء المستخدم التجريبي")
    
    # إنشاء خدمات تجريبية
    services_data = [
        {
            'name': 'مطعم الأصالة',
            'description': 'مطعم شعبي يقدم أشهى الأكلات التراثية والمأكولات المحلية بأسعار مناسبة',
            'category': categories[0],  # مطاعم وكافيهات
            'phone_number': '0501234567',
            'address': 'حي الوسط، شارع الملك عبدالعزيز، مدينة قارة',
            'map_link': 'https://maps.google.com/example1',
            'is_verified': True
        },
        {
            'name': 'عيادة د. أحمد للأسنان',
            'description': 'عيادة متخصصة في طب وجراحة الأسنان مع أحدث التقنيات والأجهزة الطبية',
            'category': categories[1],  # خدمات طبية
            'phone_number': '0507654321',
            'address': 'حي النور، مجمع العيادات الطبية، الطابق الثاني',
            'map_link': 'https://maps.google.com/example2',
            'is_verified': True
        },
        {
            'name': 'معهد التقنية المتقدمة',
            'description': 'معهد تدريبي متخصص في تعليم البرمجة وتطوير المواقع والتطبيقات',
            'category': categories[4],  # تعليم وتدريب
            'phone_number': '0509876543',
            'address': 'حي التقنية، مبنى الابتكار، الدور الأول',
            'map_link': '',
            'is_verified': False
        },
        {
            'name': 'ورشة النجم لصيانة السيارات',
            'description': 'ورشة متخصصة في صيانة وإصلاح جميع أنواع السيارات مع ضمان على الخدمة',
            'category': categories[5],  # خدمات السيارات
            'phone_number': '0502468135',
            'address': 'الطريق الصناعي، مجمع ورش السيارات',
            'map_link': 'https://maps.google.com/example3',
            'is_verified': True
        },
        {
            'name': 'كافيه الأصدقاء',
            'description': 'كافيه عصري يقدم أفضل أنواع القهوة والمشروبات الساخنة والباردة',
            'category': categories[0],  # مطاعم وكافيهات
            'phone_number': '0503691472',
            'address': 'حي الشباب، شارع الأمير محمد بن سلمان',
            'map_link': '',
            'is_verified': False
        }
    ]
    
    for service_data in services_data:
        service, created = Service.objects.get_or_create(
            name=service_data['name'],
            defaults={
                **service_data,
                'owner': test_user
            }
        )
        if created:
            print(f"تم إنشاء الخدمة: {service_data['name']}")
    
    print("\nتم إنشاء البيانات التجريبية بنجاح!")
    print(f"إجمالي التصنيفات: {Category.objects.count()}")
    print(f"إجمالي الخدمات: {Service.objects.count()}")
    print("\nبيانات المستخدمين:")
    print("المشرف - اسم المستخدم: admin، كلمة المرور: admin123")
    print("المستخدم التجريبي - اسم المستخدم: testuser، كلمة المرور: test123")

if __name__ == '__main__':
    create_sample_data()

