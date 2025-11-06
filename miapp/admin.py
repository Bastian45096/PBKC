from django.contrib import admin
from . import models
# Register your models here.

class TareaAdmin(admin.ModelAdmin):
    
    list_display = ['Titulo_Tarea', 'Descripcion_Tarea','Fecha_creacion', 'estado']


admin.site.register(models.Tarea, TareaAdmin)