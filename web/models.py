from django.db import models

class Computador(models.Model):
    nombre_usuario = models.CharField(max_length=100)
    numero_computador = models.IntegerField()
    modelo = models.CharField(max_length=100)
    marca = models.CharField(max_length=100)
    tipo_computador = models.CharField(max_length=50)
    fecha_ingreso = models.DateField()

    def __str__(self):
        return f"{self.marca} {self.modelo} - {self.nombre_usuario}"
