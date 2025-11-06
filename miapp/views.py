from django.shortcuts import render
from . import forms
from . import models

def inicio(request):
    tareas = models.Tarea.objects.all() 
    if request.method == "POST":
        form = forms.TareaForms(request.POST)
        if form.is_valid():  
            form.save()

    form = forms.TareaForms() 
    contexto = {'tareas': tareas, 'form': form}  
    return render(request, 'inicio.html', contexto)  
