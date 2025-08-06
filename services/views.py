from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, authenticate, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db.models import Q
from .models import Category, Service
from .forms import CustomUserCreationForm, ServiceForm


def home(request):
    """الصفحة الرئيسية"""
    search_query = request.GET.get('search', '')
    categories = Category.objects.all()
    
    if search_query:
        services = Service.objects.filter(
            Q(name__icontains=search_query) | 
            Q(description__icontains=search_query)
        ).select_related('category', 'owner')
    else:
        services = Service.objects.all().select_related('category', 'owner')
    
    context = {
        'categories': categories,
        'services': services,
        'search_query': search_query,
    }
    return render(request, 'services/home.html', context)


def register(request):
    """تسجيل مستخدم جديد"""
    if request.method == 'POST':
        form = CustomUserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            username = form.cleaned_data.get('username')
            messages.success(request, f'تم إنشاء حساب جديد باسم {username}!')
            login(request, user)
            return redirect('services:home')
    else:
        form = CustomUserCreationForm()
    
    return render(request, 'services/register.html', {'form': form})


def user_login(request):
    """تسجيل الدخول"""
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']
        user = authenticate(request, username=username, password=password)
        
        if user is not None:
            login(request, user)
            messages.success(request, f'مرحباً بك {user.username}!')
            return redirect('services:home')
        else:
            messages.error(request, 'اسم المستخدم أو كلمة المرور غير صحيحة.')
    
    return render(request, 'services/login.html')


def user_logout(request):
    """تسجيل الخروج"""
    logout(request)
    messages.info(request, 'تم تسجيل الخروج بنجاح.')
    return redirect('services:home')


@login_required
def dashboard(request):
    """لوحة المستخدم"""
    user_services = Service.objects.filter(owner=request.user).select_related('category')
    context = {
        'user_services': user_services,
    }
    return render(request, 'services/dashboard.html', context)


@login_required
def add_service(request):
    """إضافة خدمة جديدة"""
    if request.method == 'POST':
        form = ServiceForm(request.POST)
        if form.is_valid():
            service = form.save(commit=False)
            service.owner = request.user
            service.save()
            messages.success(request, 'تم إضافة الخدمة بنجاح!')
            return redirect('services:dashboard')
    else:
        form = ServiceForm()
    
    return render(request, 'services/add_service.html', {'form': form})


@login_required
def edit_service(request, service_id):
    """تعديل خدمة"""
    service = get_object_or_404(Service, id=service_id, owner=request.user)
    
    if request.method == 'POST':
        form = ServiceForm(request.POST, instance=service)
        if form.is_valid():
            form.save()
            messages.success(request, 'تم تحديث الخدمة بنجاح!')
            return redirect('services:dashboard')
    else:
        form = ServiceForm(instance=service)
    
    context = {
        'form': form,
        'service': service,
    }
    return render(request, 'services/edit_service.html', context)


@login_required
def delete_service(request, service_id):
    """حذف خدمة"""
    service = get_object_or_404(Service, id=service_id, owner=request.user)
    
    if request.method == 'POST':
        service.delete()
        messages.success(request, 'تم حذف الخدمة بنجاح!')
        return redirect('services:dashboard')
    
    return render(request, 'services/delete_service.html', {'service': service})
