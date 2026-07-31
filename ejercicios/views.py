from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Ejercicio, PlanEjercicios, EjercicioPlan
from .forms import EjercicioForm, PlanEjerciciosForm, EjercicioPlanForm
from pacientes.models import Paciente

@login_required
def lista_ejercicios(request):
    """Biblioteca de ejercicios con filtros"""
    ejercicios = Ejercicio.objects.filter(activo=True)
    
    # Filtros
    zona = request.GET.get('zona', '')
    dificultad = request.GET.get('dificultad', '')
    search = request.GET.get('search', '')
    
    if zona:
        ejercicios = ejercicios.filter(zona_objetivo=zona)
    if dificultad:
        ejercicios = ejercicios.filter(dificultad=dificultad)
    if search:
        ejercicios = ejercicios.filter(nombre__icontains=search)
    
    # Obtener zonas únicas para los filtros
    zonas = Ejercicio.objects.filter(activo=True).values_list('zona_objetivo', flat=True).distinct()
    
    return render(request, 'ejercicios/lista.html', {
        'ejercicios': ejercicios,
        'zonas': zonas,
        'zona_seleccionada': zona,
        'dificultad_seleccionada': dificultad,
        'search': search,
    })

@login_required
def detalle_ejercicio(request, pk):
    """Ver detalle de un ejercicio"""
    ejercicio = get_object_or_404(Ejercicio, pk=pk)
    return render(request, 'ejercicios/detalle.html', {
        'ejercicio': ejercicio
    })

@login_required
def crear_ejercicio(request):
    """Agregar ejercicio a la biblioteca"""
    if request.method == 'POST':
        form = EjercicioForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            messages.success(request, '¡Ejercicio agregado a la biblioteca!')
            return redirect('ejercicios:lista')
    else:
        form = EjercicioForm()
    
    return render(request, 'ejercicios/form.html', {
        'form': form,
        'titulo': 'Nuevo Ejercicio'
    })

@login_required
def editar_ejercicio(request, pk):
    """Editar ejercicio"""
    ejercicio = get_object_or_404(Ejercicio, pk=pk)
    if request.method == 'POST':
        form = EjercicioForm(request.POST, request.FILES, instance=ejercicio)
        if form.is_valid():
            form.save()
            messages.success(request, '¡Ejercicio actualizado!')
            return redirect('ejercicios:detalle', pk=ejercicio.pk)
    else:
        form = EjercicioForm(instance=ejercicio)
    
    return render(request, 'ejercicios/form.html', {
        'form': form,
        'titulo': 'Editar Ejercicio'
    })

@login_required
def plan_paciente(request, paciente_id):
    """Ver/crear plan de ejercicios del paciente"""
    paciente = get_object_or_404(Paciente, pk=paciente_id)
    planes = PlanEjercicios.objects.filter(paciente=paciente, activo=True).order_by('-fecha_asignacion')
    
    return render(request, 'ejercicios/plan_paciente.html', {
        'paciente': paciente,
        'planes': planes
    })

@login_required
def crear_plan(request, paciente_id):
    """Crear plan y agregar ejercicios en un solo paso"""
    paciente = get_object_or_404(Paciente, pk=paciente_id)
    
    # Si ya hay un plan activo reciente, usarlo
    plan = PlanEjercicios.objects.filter(paciente=paciente, activo=True).order_by('-fecha_asignacion').first()
    
    if not plan:
        plan = PlanEjercicios.objects.create(paciente=paciente, activo=True)
    
    ejercicios_plan = EjercicioPlan.objects.filter(plan=plan)
    ejercicios_disponibles = Ejercicio.objects.filter(activo=True)
    
    if request.method == 'POST':
        # Si es para agregar ejercicio
        if 'agregar_ejercicio' in request.POST:
            form = EjercicioPlanForm(request.POST)
            if form.is_valid():
                ep = form.save(commit=False)
                ep.plan = plan
                ep.save()
                messages.success(request, '¡Ejercicio agregado!')
        # Si es para actualizar observaciones
        elif 'guardar_observaciones' in request.POST:
            plan.observaciones = request.POST.get('observaciones', '')
            plan.save()
            messages.success(request, '¡Plan actualizado!')
        
        return redirect('ejercicios:crear_plan', paciente_id=paciente.pk)
    else:
        form = EjercicioPlanForm()
    
    return render(request, 'ejercicios/crear_plan.html', {
        'plan': plan,
        'paciente': paciente,
        'ejercicios_plan': ejercicios_plan,
        'ejercicios_disponibles': ejercicios_disponibles,
        'form': form
    })

@login_required
def agregar_ejercicios_plan(request, plan_id):
    """Agregar ejercicios a un plan"""
    plan = get_object_or_404(PlanEjercicios, pk=plan_id)
    ejercicios_plan = EjercicioPlan.objects.filter(plan=plan)
    ejercicios_disponibles = Ejercicio.objects.filter(activo=True)
    
    if request.method == 'POST':
        form = EjercicioPlanForm(request.POST)
        if form.is_valid():
            ejercicio_plan = form.save(commit=False)
            ejercicio_plan.plan = plan
            ejercicio_plan.save()
            messages.success(request, '¡Ejercicio agregado al plan!')
            return redirect('ejercicios:agregar_ejercicios_plan', plan_id=plan.pk)
    else:
        form = EjercicioPlanForm()
    
    return render(request, 'ejercicios/agregar_ejercicios.html', {
        'plan': plan,
        'ejercicios_plan': ejercicios_plan,
        'ejercicios_disponibles': ejercicios_disponibles,
        'form': form
    })


@login_required
def eliminar_ejercicio_plan(request, pk):
    """Eliminar un ejercicio de un plan"""
    ep = get_object_or_404(EjercicioPlan, pk=pk)
    paciente_id = ep.plan.paciente.pk
    ep.delete()
    messages.success(request, 'Ejercicio eliminado del plan.')
    return redirect('ejercicios:crear_plan', paciente_id=paciente_id)

@login_required
def imprimir_plan(request, plan_id):
    """Vista para imprimir el plan de ejercicios"""
    plan = get_object_or_404(PlanEjercicios, pk=plan_id)
    ejercicios = EjercicioPlan.objects.filter(plan=plan).order_by('orden')
    
    return render(request, 'ejercicios/imprimir_plan.html', {
        'plan': plan,
        'ejercicios': ejercicios
    })