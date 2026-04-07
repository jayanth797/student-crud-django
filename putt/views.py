# 🔹 IMPORTS (TOP ONLY)
from django.shortcuts import render, redirect
from .models import Student
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout


# 🔹 AUTH

def register_user(request):
    if request.method == "POST":
        username = request.POST.get('username')
        password = request.POST.get('password')

        # 🔥 check if user exists
        if User.objects.filter(username=username).exists():
            return render(request, 'putt/register.html', {
                'error': 'Username already exists'
            })

        User.objects.create_user(username=username, password=password)
        return redirect('login')

    return render(request, 'putt/register.html')

def login_user(request):
    if request.method == "POST":
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(request, username=username, password=password)

        if user:
            login(request, user)
            return redirect('home')
        else:
            return render(request, 'putt/login.html', {'error': 'Invalid credentials'})

    return render(request, 'putt/login.html')


def logout_user(request):
    logout(request)
    return redirect('login')


# 🔹 APP VIEWS

@login_required
def home(request):
    students = Student.objects.all()
    return render(request, 'putt/meeet.html', {'students': students})


@login_required
def add_student(request):
    if request.method == "POST":
        Student.objects.create(
            name=request.POST.get('name'),
            age=request.POST.get('age'),
            phone_number=request.POST.get('phone'),
            email=request.POST.get('email'),
            branch=request.POST.get('branch')
        )
        return redirect('home')

    return render(request, 'putt/add.html')


@login_required
def delete_student(request, id):
    student = Student.objects.get(id=id)
    student.delete()
    return redirect('home')


@login_required
def edit_student(request, id):
    student = Student.objects.get(id=id)

    if request.method == "POST":
        student.name = request.POST.get('name')
        student.age = request.POST.get('age')
        student.phone_number = request.POST.get('phone')
        student.email = request.POST.get('email')
        student.branch = request.POST.get('branch')
        student.save()
        return redirect('home')

    return render(request, 'putt/edit.html', {'student': student})