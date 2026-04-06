from django.shortcuts import render, redirect
from .models import Student

def home(request):
    students = Student.objects.all()
    return render(request, 'putt/meeet.html', {'students': students})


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


def delete_student(request, id):
    student = Student.objects.get(id=id)
    student.delete()
    return redirect('home')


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
