from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from properties.models import Favorite, Inquiry
from django.contrib.auth.decorators import login_required


def register(request):

    if request.method == 'POST':

        username = request.POST.get('username')
        email = request.POST.get('email')
        password = request.POST.get('password')
        confirm_password = request.POST.get('confirm_password')

        if password != confirm_password:
            return render(
                request,
                'accounts/register.html',
                {'error': 'Passwords do not match'}
            )

        if User.objects.filter(username=username).exists():
            return render(
                request,
                'accounts/register.html',
                {'error': 'Username already exists'}
            )

        user = User.objects.create_user(
            username=username,
            email=email,
            password=password
        )

        login(request, user)

        return redirect('home')

    return render(request, 'accounts/register.html')


def user_login(request):

    if request.method == 'POST':

        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(
            request,
            username=username,
            password=password
        )

        if user is not None:
            login(request, user)
            return redirect('home')

        return render(
            request,
            'accounts/login.html',
            {'error': 'Invalid username or password'}
        )

    return render(request, 'accounts/login.html')


def user_logout(request):

    logout(request)

    return redirect('home')


def profile(request):

    if not request.user.is_authenticated:
        return redirect('login')

    return render(
        request,
        'accounts/profile.html'
    )

@login_required(login_url='/accounts/login/')
def dashboard(request):

    favorite_objects = Favorite.objects.filter(
        user=request.user
    ).select_related(
        'property'
    ).order_by('-created_at')

    inquiries = Inquiry.objects.filter(
        user=request.user
    ).select_related(
        'property'
    ).order_by('-created_at')

    return render(
        request,
        'accounts/dashboard.html',
        {
            'favorite_objects': favorite_objects,
            'inquiries': inquiries,
            'favorite_count': favorite_objects.count(),
            'inquiry_count': inquiries.count(),
        }
    )