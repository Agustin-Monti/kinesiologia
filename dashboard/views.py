from django.shortcuts import render

# Create your views here.
from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from django.utils import timezone
from datetime import timedelta
from pacientes.models import Paciente
from turnos.models import Turno
from sesiones.models import Sesion

@login_required
def home(request):
    """Dashboard principal con estadísticas"""
    today = timezone.now().date()
    
    # Estadísticas generales
    total_pacientes = Paciente.objects.filter(activo=True).count()
    turnos_hoy = Turno.objects.filter(fecha_hora__date=today).count()
    sesiones_hoy = Sesion.objects.filter(fecha__date=today).count()
    
    # Turnos del día
    turnos_del_dia = Turno.objects.filter(
        fecha_hora__date=today
    ).select_related('paciente').order_by('fecha_hora')
    
    # Próximos turnos (próximos 7 días)
    proxima_semana = today + timedelta(days=7)
    proximos_turnos = Turno.objects.filter(
        fecha_hora__date__range=[today, proxima_semana],
        estado='PENDIENTE'
    ).select_related('paciente').order_by('fecha_hora')[:10]
    
    # Últimos pacientes ingresados
    ultimos_pacientes = Paciente.objects.filter(
        activo=True
    ).order_by('-fecha_ingreso')[:5]
    
    # Pacientes que necesitan seguimiento (sin sesiones en los últimos 15 días)
    hace_15_dias = today - timedelta(days=15)
    pacientes_inactivos = Paciente.objects.filter(
        activo=True
    ).exclude(
        sesiones__fecha__date__gte=hace_15_dias
    ).distinct()[:5]
    
    context = {
        'total_pacientes': total_pacientes,
        'turnos_hoy': turnos_hoy,
        'sesiones_hoy': sesiones_hoy,
        'turnos_del_dia': turnos_del_dia,
        'proximos_turnos': proximos_turnos,
        'ultimos_pacientes': ultimos_pacientes,
        'pacientes_inactivos': pacientes_inactivos,
    }
    
    return render(request, 'dashboard/home.html', context)