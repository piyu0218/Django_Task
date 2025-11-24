from django.shortcuts import render, redirect
from .models import Vehicle

# Create + Read
def home(request):
    if request.method == "POST":
        Vehicle.objects.create(
            vehicle_number=request.POST['vehicle_number'],
            model=request.POST['model'],
            brand=request.POST['brand'],
            price=request.POST['price']
        )
        return redirect('/')
    vehicles = Vehicle.objects.all()
    return render(request, 'index.html', {'vehicles': vehicles})

# Update
def update(request, id):
    veh = Vehicle.objects.get(id=id)
    if request.method == "POST":
        veh.vehicle_number = request.POST['vehicle_number']
        veh.model = request.POST['model']
        veh.brand = request.POST['brand']
        veh.price = request.POST['price']
        veh.save()
        return redirect('/')
    return render(request, 'update.html', {'veh': veh})

# Delete
def delete(request, id):
    Vehicle.objects.get(id=id).delete()
    return redirect('/')