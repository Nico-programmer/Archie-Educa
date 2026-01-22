from django.db import models
from django.contrib.auth.models import AbstractUser

class CustomUser(AbstractUser):
    ROL_CHOICES = (
        ('admin', 'admin'),
        ('user', 'user'),
        ('mister', 'mister'),
    )

    role = models.CharField(max_length=20, choices=ROL_CHOICES, verbose_name="rol", default='user')

    def __str__(self):
        return f"{self.id} - {self.username}"
    
    class Meta:
        verbose_name = "Usuario personalizado"
        verbose_name_plural = "Usuarios personalizados"