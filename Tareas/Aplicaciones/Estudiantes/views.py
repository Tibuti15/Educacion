from django.shortcuts import render
from .models import Estudiante

def index(request):
    estudiantes = Estudiante.objects.all()
    return render(request, 'index.html', {
        'estudiantes': estudiantes
    })

