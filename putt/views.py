from django.shortcuts import render, redirect, get_object_or_404
from .models import Student
from .forms import StudentForm  

from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout

from django.contrib import messages
from django.views.decorators.http import require_POST


# 🔹 AUTH

def register_user(request):
    if request.method == "POST":
        username = request.POST.get('username')
        password = request.POST.get('password')

        if User.objects.filter(username=username).exists():
            return render(request, 'putt/register.html', {
                'error': 'Username already exists'
            })

        User.objects.create_user(username=username, password=password)
        messages.success(request, "Account created successfully")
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
            return render(request, 'putt/login.html', {
                'error': 'Invalid credentials'
            })

    return render(request, 'putt/login.html')


@require_POST
def logout_user(request):
    logout(request)
    return redirect('login')


# 🔹 APP VIEWS

@login_required
def home(request):
    students = Student.objects.filter(user=request.user).order_by('-id')
    return render(request, 'putt/meeet.html', {'students': students})  # ✅ your original


@login_required
def add_student(request):
    if request.method == "POST":
        form = StudentForm(request.POST)
        if form.is_valid():
            obj = form.save(commit=False)
            obj.user = request.user
            obj.save()

            messages.success(request, "Student added successfully")
            return redirect('home')
    else:
        form = StudentForm()

    return render(request, 'putt/add.html', {'form': form})


@login_required
def delete_student(request, id):
    student = get_object_or_404(Student, id=id, user=request.user)
    student.delete()

    messages.success(request, "Student deleted successfully")
    return redirect('home')


@login_required
def edit_student(request, id):
    student = get_object_or_404(Student, id=id, user=request.user)

    if request.method == "POST":
        form = StudentForm(request.POST, instance=student)

        if form.is_valid():
            form.save()
            messages.success(request, "Student updated successfully")
            return redirect('home')
    else:
        form = StudentForm(instance=student)

    return render(request, 'putt/edit.html', {'form': form})