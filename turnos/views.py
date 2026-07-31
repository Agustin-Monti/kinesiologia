from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.utils import timezone
from .models import Turno
from .forms import TurnoForm
import json
from datetime import timedelta, datetime

@login_required
def agenda(request):
    """Vista de agenda/calendario"""
    turnos = Turno.objects.select_related('paciente').all()
    
    eventos = []
    for t in turnos:
        fecha_local = timezone.localtime(t.fecha_hora)
        fin_local = fecha_local + timedelta(minutes=t.duracion_minutos)
        
        # COLOR SEGÚN ESTADO
        color = {
            'PENDIENTE': '#ffc107',
            'CONFIRMADO': '#28a745',
            'EN_CURSO': '#17a2b8',
            'COMPLETADO': '#6c757d',
            'CANCELADO': '#dc3545',
            'AUSENTE': '#fd7e14',
        }.get(t.estado, '#007bff')
        
        eventos.append({
            'title': str(t.paciente),
            'start': fecha_local.strftime('%Y-%m-%dT%H:%M:%S'),
            'end': fin_local.strftime('%Y-%m-%dT%H:%M:%S'),
            'color': color,
            'extendedProps': {
                'estado': t.get_estado_display(),
                'paciente_id': t.paciente.id,
                'duracion': t.duracion_minutos
            }
        })
    
    eventos_json = json.dumps(eventos)
    
    return render(request, 'turnos/agenda.html', {
        'eventos': eventos_json
    })

@login_required
def lista_turnos(request):
    """Lista de turnos con filtro por fecha"""
    fecha_str = request.GET.get('fecha', '')
    if fecha_str:
        fecha = datetime.strptime(fecha_str, '%Y-%m-%d').date()
    else:
        fecha = timezone.now().date()
    
    turnos = Turno.objects.filter(
        fecha_hora__date=fecha
    ).select_related('paciente').order_by('fecha_hora')
    
    dia_anterior = fecha - timedelta(days=1)
    dia_siguiente = fecha + timedelta(days=1)
    
    return render(request, 'turnos/lista.html', {
        'turnos': turnos,
        'fecha': fecha,
        'dia_anterior': dia_anterior,
        'dia_siguiente': dia_siguiente,
        'hoy': timezone.now().date(),
    })

@login_required
def crear_turno(request):
    """Crear nuevo turno"""
    paciente_id = request.GET.get('paciente', '')
    
    if request.method == 'POST':
        form = TurnoForm(request.POST)
        if form.is_valid():
            turno = form.save(commit=False)
            turno.kinesiologo = request.user
            turno.save()
            messages.success(request, '¡Turno agendado exitosamente!')
            return redirect('turnos:agenda')
    else:
        initial = {}
        if paciente_id:
            from pacientes.models import Paciente
            try:
                paciente = Paciente.objects.get(pk=paciente_id)
                initial['paciente'] = paciente
            except Paciente.DoesNotExist:
                pass
        
        form = TurnoForm(initial=initial)
    
    return render(request, 'turnos/form.html', {
        'form': form,
        'titulo': 'Nuevo Turno'
    })

@login_required
def cambiar_estado_turno(request, pk):
    """Cambiar estado de un turno"""
    turno = get_object_or_404(Turno, pk=pk)
    if request.method == 'POST':
        nuevo_estado = request.POST.get('estado')
        if nuevo_estado in dict(Turno.ESTADO_CHOICES):
            turno.estado = nuevo_estado
            turno.save()
            messages.success(request, f'Turno actualizado a {turno.get_estado_display()}')
    
    return redirect('turnos:lista')