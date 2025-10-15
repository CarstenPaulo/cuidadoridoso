from django.contrib.auth.models import AbstractUser
from django.db import models

class User(AbstractUser):
    USER_TYPE_CHOICES = [
        ('cuidador', 'Cuidador'),
        ('idoso', 'Idoso'),
    ]
    user_type = models.CharField(max_length=10, choices=USER_TYPE_CHOICES)
    profile_completed = models.BooleanField(default=False)
    verificado = models.BooleanField(default=False) 

    def __str__(self):
        return f"{self.username} ({self.user_type})"
