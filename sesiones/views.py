from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Sesion, Evolucion
from .forms import SesionForm, EvolucionForm
from pacientes.models import Paciente  # ← AGREGA ESTA LÍNEA

@login_required
def lista_sesiones(request, paciente_id):
    """Lista de sesiones de un paciente"""
    paciente = get_object_or_404(Paciente, pk=paciente_id)
    sesiones = Sesion.objects.filter(paciente=paciente).order_by('-fecha')
    
    return render(request, 'sesiones/lista.html', {
        'paciente': paciente,
        'sesiones': sesiones
    })

@login_required
def crear_sesion(request, paciente_id):
    """Registrar nueva sesión"""
    paciente = get_object_or_404(Paciente, pk=paciente_id)  # ← YA NO NECESITAS el import local
    
    if request.method == 'POST':
        form = SesionForm(request.POST)
        if form.is_valid():
            sesion = form.save(commit=False)
            sesion.paciente = paciente
            sesion.kinesiologo = request.user
            sesion.save()
            messages.success(request, '¡Sesión registrada exitosamente!')
            return redirect('pacientes:detalle', pk=paciente.pk)
    else:
        form = SesionForm()
    
    return render(request, 'sesiones/form.html', {
        'form': form,
        'paciente': paciente,
        'titulo': f'Nueva Sesión - {paciente}'
    })

@login_required
def detalle_sesion(request, pk):
    """Ver detalle de una sesión"""
    sesion = get_object_or_404(Sesion, pk=pk)
    return render(request, 'sesiones/detalle.html', {
        'sesion': sesion
    })

@login_required
def crear_evolucion(request, paciente_id):
    """Registrar evolución del paciente"""
    paciente = get_object_or_404(Paciente, pk=paciente_id)  # ← YA NO NECESITAS el import local
    
    if request.method == 'POST':
        form = EvolucionForm(request.POST)
        if form.is_valid():
            evolucion = form.save(commit=False)
            evolucion.paciente = paciente
            evolucion.save()
            messages.success(request, '¡Evolución registrada exitosamente!')
            return redirect('pacientes:detalle', pk=paciente.pk)
    else:
        form = EvolucionForm()
    
    return render(request, 'sesiones/evolucion_form.html', {
        'form': form,
        'paciente': paciente
    })


@login_required
def detalle_evolucion(request, pk):
    """Ver detalle de una evolución"""
    evolucion = get_object_or_404(Evolucion, pk=pk)
    return render(request, 'sesiones/detalle_evolucion.html', {
        'evolucion': evolucion
    })
