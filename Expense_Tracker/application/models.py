from django.db import models

# Create your models here.

class Expense(models.Model):
    title =models.TextField(max_length=500)
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    category=models.TextField(max_length=255,blank=False)
    description = models.TextField(max_length=400,blank=True)
    payment_method=models.CharField(max_length=100,choices=[
        ('Card','Card'),
        ('Cash','Cash'),
        ('UPI','UPI'),
        ('Other','Other'),
    ],
    default='Cash')
    date=models.DateTimeField(blank=True)
    created_at=models.DateTimeField(auto_now_add=True)
    updated_at=models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.title
