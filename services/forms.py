from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from .models import Service, Category


class CustomUserCreationForm(UserCreationForm):
    """نموذج تسجيل مستخدم جديد"""
    email = forms.EmailField(required=True, label="البريد الإلكتروني")
    
    class Meta:
        model = User
        fields = ("username", "email", "password1", "password2")
        labels = {
            'username': 'اسم المستخدم',
        }
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['password1'].label = "كلمة المرور"
        self.fields['password2'].label = "تأكيد كلمة المرور"
        
        # إضافة CSS classes
        for field in self.fields.values():
            field.widget.attrs.update({'class': 'form-control'})
    
    def save(self, commit=True):
        user = super().save(commit=False)
        user.email = self.cleaned_data["email"]
        if commit:
            user.save()
        return user


class ServiceForm(forms.ModelForm):
    """نموذج إضافة/تعديل الخدمات"""
    
    class Meta:
        model = Service
        fields = ['name', 'category', 'description', 'phone_number', 'address', 'map_link', 'latitude', 'longitude']
        labels = {
            'name': 'اسم الخدمة',
            'description': 'وصف مختصر',
            'category': 'التصنيف',
            'phone_number': 'رقم الهاتف',
            'address': 'العنوان',
            'map_link': 'رابط Google Maps (اختياري)',
        }
        widgets = {
            'description': forms.Textarea(attrs={'rows': 4}),
            'address': forms.Textarea(attrs={'rows': 3}),
             'latitude': forms.HiddenInput(),
            'longitude': forms.HiddenInput(),
        }
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # إضافة CSS classes
        for field in self.fields.values():
            if isinstance(field.widget, forms.Textarea):
                field.widget.attrs.update({'class': 'form-control', 'dir': 'rtl'})
            else:
                field.widget.attrs.update({'class': 'form-control', 'dir': 'rtl'})

