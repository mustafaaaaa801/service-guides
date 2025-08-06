from django.urls import path
from . import views

app_name = 'services'

urlpatterns = [
    # الصفحة الرئيسية
    path('', views.home, name='home'),
    
    # المصادقة
    path('register/', views.register, name='register'),
    path('login/', views.user_login, name='login'),
    path('logout/', views.user_logout, name='logout'),
    
    # لوحة المستخدم
    path('dashboard/', views.dashboard, name='dashboard'),
    
    # إدارة الخدمات
    path('add-service/', views.add_service, name='add_service'),
    path('edit-service/<int:service_id>/', views.edit_service, name='edit_service'),
    path('delete-service/<int:service_id>/', views.delete_service, name='delete_service'),
]

