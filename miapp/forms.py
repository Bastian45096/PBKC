from django import forms 
from . import models

class TareaForms(forms.ModelForm):
    
    class Meta:
        
        model = models.Tarea
        fields = ['Titulo_Tarea', 'Descripcion_Tarea', 'estado']
