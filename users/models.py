from django.db import models
from django.contrib.auth.models import AbstractUser

class User(AbstractUser):
    tipo = models.CharField(max_length=20, choices=[('administrador', 'Administrador'), ('doctor', 'Doctor')],
                            default='administrador')



