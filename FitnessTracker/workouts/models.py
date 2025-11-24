from django.db import models
from django.contrib.auth.models import User

class Workout(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    exercise_name = models.CharField(max_length=100)
    duration = models.PositiveIntegerField(help_text="Duration in minutes")
    calories_burned = models.FloatField()
    date = models.DateField(auto_now_add=True)

    def __str__(self):
        return f"{self.exercise_name} - {self.user.username}"