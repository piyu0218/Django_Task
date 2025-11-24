from django.db import models

class Vehicle(models.Model):
    vehicle_number = models.CharField(max_length=20)
    model = models.CharField(max_length=50)
    brand = models.CharField(max_length=50)
    price = models.IntegerField()

    def __str__(self):
        return self.vehicle_number