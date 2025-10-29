from django.db import models
from users.models import User

# Create your models here.
class Origen(models.Model):
    entidad = models.CharField(max_length=100)

    def __str__(self):
        return self.entidad

class Pacientes(models.Model):
    origen = models.ForeignKey(Origen, on_delete=models.CASCADE)
    nombre = models.CharField(max_length=60)
    apellidos = models.CharField(max_length=60)
    sexo = models.CharField(max_length=1)
    estatus = models.CharField(max_length=1, blank=True, null=True)
    edad_diag = models.IntegerField(blank=True, null=True)
    fecha_nac = models.DateField(blank=True , null=True)
    peso = models.DecimalField(max_digits=6, decimal_places=2, blank=True, null=True)
    talla = models.DecimalField(max_digits=6, decimal_places=2, blank=True, null=True)
    edad_meses = models.FloatField(max_length=4, blank=True, null=True)
    edad_anos = models.FloatField(max_length=4, blank=True, null=True)
    sdg = models.IntegerField(blank=True, null=True)
    edad_anos_sint = models.FloatField(max_length=4, blank=True, null=True)
    h_ref = models.IntegerField(blank=True, null=True)
    usuario = models.ForeignKey(User, on_delete=models.CASCADE)

    def __str__(self):
        return self.nombre



