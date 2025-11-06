from django.db import models

# Create your models here.
class Tarea(models.Model):
    
    Titulo_Tarea = models.CharField(max_length=20)
    Descripcion_Tarea = models.TextField()
    Fecha_creacion = models.DateField(auto_now=True)
    estado = models.BooleanField()