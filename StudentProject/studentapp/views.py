from django.shortcuts import render, redirect
from .models import Student

# Create & Read
def home(request):
    if request.method == "POST":
        name = request.POST['name']
        email = request.POST['email']
        age = request.POST['age']
        Student.objects.create(name=name, email=email, age=age)
        return redirect('/')
    students = Student.objects.all()
    return render(request, 'index.html', {'students': students})

# Update
def update(request, id):
    student = Student.objects.get(id=id)
    if request.method == "POST":
        student.name = request.POST['name']
        student.email = request.POST['email']
        student.age = request.POST['age']
        student.save()
        return redirect('/')
    return render(request, 'update.html', {'student': student})

# Delete
def delete(request, id):
    student = Student.objects.get(id=id)
    student.delete()
    return redirect('/')