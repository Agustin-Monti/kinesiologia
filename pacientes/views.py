from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.core.paginator import Paginator
from .models import Paciente
from .forms import PacienteForm
from sesiones.models import Sesion, Evolucion

@login_required
def lista_pacientes(request):
    """Lista todos los pacientes activos"""
    pacientes = Paciente.objects.filter(activo=True).order_by('apellido')
    
    # Búsqueda
    search = request.GET.get('search', '')
    if search:
        pacientes = pacientes.filter(
            apellido__icontains=search
        ) | pacientes.filter(
            nombre__icontains=search
        ) | pacientes.filter(
            dni__icontains=search
        )
    
    # Paginación
    paginator = Paginator(pacientes, 12)
    page = request.GET.get('page')
    pacientes_paginados = paginator.get_page(page)
    
    return render(request, 'pacientes/lista.html', {
        'pacientes': pacientes_paginados,
        'search': search
    })

@login_required
def detalle_paciente(request, pk):
    """Vista detallada del paciente con historial y gráficos"""
    paciente = get_object_or_404(Paciente, pk=pk)
    sesiones = Sesion.objects.filter(paciente=paciente).order_by('-fecha')[:10]
    evoluciones = Evolucion.objects.filter(paciente=paciente).order_by('-fecha')[:5]
    
    # Datos para gráficos
    sesiones_grafico = Sesion.objects.filter(paciente=paciente).order_by('fecha')
    evoluciones_grafico = Evolucion.objects.filter(paciente=paciente).order_by('fecha')
    
    # Preparar datos para Chart.js
    import json
    
    # Gráfico de dolor (sesiones)
    fechas_sesiones = [s.fecha.strftime('%d/%m') for s in sesiones_grafico]
    dolor_pre = [s.dolor_pre_sesion for s in sesiones_grafico]
    dolor_post = [s.dolor_post_sesion for s in sesiones_grafico]
    
    # Gráfico de evolución (ROM y Fuerza)
    fechas_evoluciones = [e.fecha.strftime('%d/%m') for e in evoluciones_grafico]
    rom_data = [e.rango_movimiento for e in evoluciones_grafico]
    fuerza_data = [e.fuerza_muscular for e in evoluciones_grafico]
    
    context = {
        'paciente': paciente,
        'sesiones': sesiones,
        'evoluciones': evoluciones,
        # Datos para gráficos
        'fechas_sesiones': json.dumps(fechas_sesiones),
        'dolor_pre': json.dumps(dolor_pre),
        'dolor_post': json.dumps(dolor_post),
        'fechas_evoluciones': json.dumps(fechas_evoluciones),
        'rom_data': json.dumps(rom_data),
        'fuerza_data': json.dumps(fuerza_data),
    }
    
    return render(request, 'pacientes/detalle.html', context)

@login_required
def crear_paciente(request):
    """Crear nuevo paciente"""
    if request.method == 'POST':
        form = PacienteForm(request.POST, request.FILES)
        if form.is_valid():
            paciente = form.save(commit=False)
            paciente.creado_por = request.user
            paciente.save()
            messages.success(request, '¡Paciente creado exitosamente!')
            return redirect('pacientes:detalle', pk=paciente.pk)
    else:
        form = PacienteForm()
    
    return render(request, 'pacientes/form.html', {
        'form': form,
        'titulo': 'Nuevo Paciente'
    })

@login_required
def editar_paciente(request, pk):
    """Editar paciente existente"""
    paciente = get_object_or_404(Paciente, pk=pk)
    if request.method == 'POST':
        form = PacienteForm(request.POST, request.FILES, instance=paciente)
        if form.is_valid():
            form.save()
            messages.success(request, '¡Paciente actualizado exitosamente!')
            return redirect('pacientes:detalle', pk=paciente.pk)
    else:
        form = PacienteForm(instance=paciente)
        # Asegurar que la fecha se muestre en el formato correcto
        if paciente.fecha_nacimiento:
            form.initial['fecha_nacimiento'] = paciente.fecha_nacimiento.strftime('%Y-%m-%d')
    
    return render(request, 'pacientes/form.html', {
        'form': form,
        'titulo': f'Editar: {paciente.nombre_completo()}'
    })