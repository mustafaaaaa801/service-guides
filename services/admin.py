from django.contrib import admin
from .models import Category, Service


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ['name', 'services_count']
    search_fields = ['name']
    ordering = ['name']
    
    def services_count(self, obj):
        return obj.services.count()
    services_count.short_description = 'عدد الخدمات'


@admin.register(Service)
class ServiceAdmin(admin.ModelAdmin):
    list_display = ['name', 'category', 'owner', 'is_verified', 'created_at']
    list_filter = ['category', 'is_verified', 'created_at']
    search_fields = ['name', 'description', 'owner__username']
    list_editable = ['is_verified']
    readonly_fields = ['created_at']
    ordering = ['-created_at']
    
    fieldsets = (
        ('معلومات أساسية', {
            'fields': ('name', 'category', 'description')
        }),
        ('معلومات الاتصال', {
            'fields': ('phone_number', 'address', 'map_link')
        }),
        ('إعدادات', {
            'fields': ('owner', 'is_verified', 'created_at')
        }),
    )
    
    def get_queryset(self, request):
        return super().get_queryset(request).select_related('category', 'owner')


# تخصيص عنوان لوحة المشرف
admin.site.site_header = "إدارة دليل خدمات مدينة قارة"
admin.site.site_title = "دليل خدمات قارة"
admin.site.index_title = "لوحة التحكم الرئيسية"

