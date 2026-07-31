from django.db import models
from pacientes.models import Paciente
from django.contrib.auth.models import User

class Turno(models.Model):
    """Sistema de turnos/agenda"""
    
    ESTADO_CHOICES = [
        ('PENDIENTE', 'Pendiente'),
        ('CONFIRMADO', 'Confirmado'),
        ('EN_CURSO', 'En Curso'),
        ('COMPLETADO', 'Completado'),
        ('CANCELADO', 'Cancelado'),
        ('AUSENTE', 'Ausente'),
    ]
    
    paciente = models.ForeignKey(Paciente, on_delete=models.CASCADE, related_name='turnos')
    fecha_hora = models.DateTimeField(verbose_name='Fecha y Hora')
    duracion_minutos = models.IntegerField(default=45, verbose_name='Duración (minutos)')
    estado = models.CharField(max_length=15, choices=ESTADO_CHOICES, default='PENDIENTE')
    
    motivo_consulta = models.TextField(verbose_name='Motivo de Consulta', blank=True)
    notas = models.TextField(blank=True, verbose_name='Notas')
    
    kinesiologo = models.ForeignKey(User, on_delete=models.SET_NULL, null=True)
    fecha_creacion = models.DateTimeField(auto_now_add=True)
    fecha_modificacion = models.DateTimeField(auto_now=True)
    
    class Meta:
        verbose_name = 'Turno'
        verbose_name_plural = 'Turnos'
        ordering = ['-fecha_hora']
    
    def __str__(self):
        return f"{self.paciente} - {self.fecha_hora.strftime('%d/%m/%Y %H:%M')}"
    
    def esta_atrasado(self):
        """Verifica si el turno está atrasado"""
        from django.utils import timezone
        return self.fecha_hora < timezone.now() and self.estado == 'PENDIENTE'