from django.db import models
from django.contrib.auth.models import User

class Student(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)  # 🔥 CRITICAL

    name = models.CharField(max_length=100)
    age = models.IntegerField()
    phone_number = models.CharField(max_length=15)
    email = models.EmailField()
    branch = models.CharField(max_length=50)

    def __str__(self):
        return f"{self.name} ({self.user.username})"