from django.shortcuts import render, redirect, get_object_or_404
from .models import Estudiante, Tarea, Entrega
from django.contrib import messages


def index(request):
    estudiantes = Estudiante.objects.all()
    return render(request, 'index.html', {
        'estudiantes': estudiantes
    })


def crear_estudiante(request):
    if request.method == 'POST':
        nombre = request.POST.get('nombre')
        apellido = request.POST.get('apellido')
        email = request.POST.get('email')
        tipo_matricula = request.POST.get('tipo_matricula')

        Estudiante.objects.create(
            nombre=nombre,
            apellido=apellido,
            email=email,
            tipo_matricula=tipo_matricula
        )

        return redirect('index')

    return render(request, 'crearEstudiante.html')



def editar_estudiante(request, id):
    estudiante = get_object_or_404(Estudiante, id=id)

    if request.method == 'POST':
        estudiante.nombre = request.POST.get('nombre')
        estudiante.apellido = request.POST.get('apellido')
        estudiante.email = request.POST.get('email')
        estudiante.tipo_matricula = request.POST.get('tipo_matricula')
        estudiante.save()

        return redirect('index')

    return render(request, 'editarEstudiante.html', {
        'estudiante': estudiante
    })


def eliminar_estudiante(request, id):
    estudiante = get_object_or_404(Estudiante, id=id)
    estudiante.delete()
    return redirect('index')


def lista_tareas(request):
    tareas = Tarea.objects.all().order_by('-fecha_publicacion')
    return render(request, 'tarea.html', {
        'tareas': tareas
    })

def crear_tarea(request):
    if request.method == 'POST':
        curso = request.POST.get('curso')
        titulo = request.POST.get('titulo')
        descripcion = request.POST.get('descripcion')
        fecha_limite = request.POST.get('fecha_limite')

        Tarea.objects.create(
            curso=curso,
            titulo=titulo,
            descripcion=descripcion,
            fecha_limite=fecha_limite
        )

        return redirect('lista_tareas')

    return render(request, 'crearTarea.html')

def editar_tarea(request, id):
    tarea = get_object_or_404(Tarea, id=id)

    if request.method == 'POST':
        tarea.curso = request.POST.get('curso')
        tarea.titulo = request.POST.get('titulo')
        tarea.descripcion = request.POST.get('descripcion')
        tarea.fecha_limite = request.POST.get('fecha_limite')
        tarea.save()

        return redirect('lista_tareas')

    return render(request, 'editarTarea.html', {
        'tarea': tarea
    })

def eliminar_tarea(request, id):
    tarea = get_object_or_404(Tarea, id=id)
    tarea.delete()
    return redirect('lista_tareas')

def lista_entregas(request):
    entregas = Entrega.objects.all().select_related('estudiante', 'tarea')
    return render(request, 'entrega.html', {
        'entregas': entregas
    })

from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from .models import Estudiante, Tarea, Entrega


def crear_entrega(request):
    estudiantes = Estudiante.objects.all()
    tareas = Tarea.objects.all()

    if request.method == 'POST':
        estudiante_id = request.POST.get('estudiante')
        tarea_id = request.POST.get('tarea')
        archivo = request.FILES.get('archivo')

        estudiante = get_object_or_404(Estudiante, id=estudiante_id)
        tarea = get_object_or_404(Tarea, id=tarea_id)

        if Entrega.objects.filter(estudiante=estudiante, tarea=tarea).exists():
            messages.error(
                request,
                'Este estudiante ya realizó una entrega para esta tarea'
            )
            return redirect('crear_entrega')

        if tarea.esta_vencida:
            messages.error(
                request,
                'No se puede entregar esta tarea porque está vencida'
            )
            return redirect('crear_entrega')

        Entrega.objects.create(
            estudiante=estudiante,
            tarea=tarea,
            archivo=archivo
        )

        messages.success(
            request,
            'Entrega registrada correctamente'
        )
        return redirect('lista_entregas')

    return render(request, 'crearEntrega.html', {
        'estudiantes': estudiantes,
        'tareas': tareas
    })


def editar_entrega(request, id):
    entrega = get_object_or_404(Entrega, id=id)
    estudiantes = Estudiante.objects.all()
    tareas = Tarea.objects.all()

    if request.method == 'POST':
        entrega.estudiante_id = request.POST.get('estudiante')
        entrega.tarea_id = request.POST.get('tarea')

        if request.FILES.get('archivo'):
            entrega.archivo = request.FILES.get('archivo')

        entrega.save()
        return redirect('lista_entregas')

    return render(request, 'editarEntrega.html', {
        'entrega': entrega,
        'estudiantes': estudiantes,
        'tareas': tareas
    })

def eliminar_entrega(request, id):
    entrega = get_object_or_404(Entrega, id=id)
    entrega.delete()
    return redirect('lista_entregas')
