from django.db import models
from django.contrib.auth.models import User
from django.utils import timezone


class Category(models.Model):
    """نموذج التصنيفات"""
    name = models.CharField(max_length=100, verbose_name="اسم التصنيف")
    
    class Meta:
        verbose_name = "تصنيف"
        verbose_name_plural = "التصنيفات"
        ordering = ['name']
    
    def __str__(self):
        return self.name


class Service(models.Model):
    """نموذج الخدمات"""
    name = models.CharField(max_length=200, verbose_name="اسم الخدمة")
    description = models.TextField(verbose_name="وصف مختصر")
    category = models.ForeignKey(
        Category, 
        on_delete=models.CASCADE, 
        related_name='services',
        verbose_name="التصنيف"
    )
    phone_number = models.CharField(max_length=20, verbose_name="رقم الهاتف")
    address = models.TextField(verbose_name="العنوان")
    map_link = models.URLField(blank=True, null=True, verbose_name="رابط Google Maps")
    is_verified = models.BooleanField(default=False, verbose_name="تم التحقق")
    owner = models.ForeignKey(
        User, 
        on_delete=models.CASCADE, 
        related_name='services',
        verbose_name="المالك"
    )
    created_at = models.DateTimeField(default=timezone.now, verbose_name="تاريخ الإضافة")
    latitude = models.FloatField(null=True, blank=True)
    longitude = models.FloatField(null=True, blank=True)
    class Meta:
        verbose_name = "خدمة"
        verbose_name_plural = "الخدمات"
        ordering = ['-created_at']
    
    def __str__(self):
        return f"{self.name} - {self.category.name}"
