from django.db import models

# Create your models here.

class Empleado(models.Model):
    rut = models.CharField(primary_key=True, max_length=12)
    nombre = models.CharField(max_length=15)
    apellido = models.CharField(max_length=15)
    cargo = models.CharField(max_length=20)
    edad = models.PositiveSmallIntegerField()

    def __str__(self):
        return f"{self.rut} - {self.nombre} {self.apellido}, {self.cargo}, {self.edad} años"