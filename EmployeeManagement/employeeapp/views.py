from django.shortcuts import render, redirect
from .models import Employee

# Create + Read
def home(request):
    if request.method == "POST":
        Employee.objects.create(
            name=request.POST['name'],
            department=request.POST['department'],
            salary=request.POST['salary']
        )
        return redirect('/')
    employees = Employee.objects.all()
    return render(request, 'index.html', {'employees': employees})

# Update
def update(request, id):
    emp = Employee.objects.get(id=id)
    if request.method == "POST":
        emp.name = request.POST['name']
        emp.department = request.POST['department']
        emp.salary = request.POST['salary']
        emp.save()
        return redirect('/')
    return render(request, 'update.html', {'emp': emp})

# Delete
def delete(request, id):
    Employee.objects.get(id=id).delete()
    return redirect('/')
