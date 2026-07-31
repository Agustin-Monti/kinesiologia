from django.db import models
from pacientes.models import Paciente
from django.contrib.auth.models import User

class Sesion(models.Model):
    """Modelo para cada sesión de kinesiología"""
    
    TIPO_TRATAMIENTO_CHOICES = [
        ('REHAB', 'Rehabilitación'),
        ('DEPORTIVA', 'Kinesiología Deportiva'),
        ('POSTURAL', 'Reeducación Postural'),
        ('RESPIRATORIA', 'Kinesiología Respiratoria'),
        ('NEURO', 'Neurorehabilitación'),
        ('TRAUMATO', 'Traumatología'),
        ('OTRO', 'Otro'),
    ]
    
    paciente = models.ForeignKey(Paciente, on_delete=models.CASCADE, related_name='sesiones')
    fecha = models.DateTimeField(verbose_name='Fecha y Hora')
    tipo_tratamiento = models.CharField(max_length=20, choices=TIPO_TRATAMIENTO_CHOICES, verbose_name='Tipo de Tratamiento')
    
    # Evaluación del dolor (Escala EVA 0-10)
    dolor_pre_sesion = models.IntegerField(verbose_name='Dolor Pre-Sesión (EVA 0-10)', default=0)
    dolor_post_sesion = models.IntegerField(verbose_name='Dolor Post-Sesión (EVA 0-10)', default=0)
    
    # Mediciones específicas
    rango_movimiento = models.IntegerField(verbose_name='Rango de Movimiento (grados)', blank=True, null=True)
    fuerza_muscular = models.IntegerField(verbose_name='Fuerza Muscular (0-5)', blank=True, null=True)
    
    # Detalles de la sesión
    observaciones = models.TextField(verbose_name='Observaciones de la Sesión')
    ejercicios_realizados = models.TextField(verbose_name='Ejercicios Realizados', blank=True)
    tecnicas_aplicadas = models.TextField(verbose_name='Técnicas Aplicadas', blank=True)
    
    # Plan para próxima sesión
    proxima_sesion = models.TextField(verbose_name='Plan Próxima Sesión', blank=True)
    
    # Metadatos
    kinesiologo = models.ForeignKey(User, on_delete=models.SET_NULL, null=True)
    fecha_creacion = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        verbose_name = 'Sesión'
        verbose_name_plural = 'Sesiones'
        ordering = ['-fecha']
    
    def __str__(self):
        return f"Sesión {self.paciente} - {self.fecha.strftime('%d/%m/%Y %H:%M')}"
    
    def mejora_dolor(self):
        """Calcula la mejora del dolor"""
        return self.dolor_pre_sesion - self.dolor_post_sesion


class Evolucion(models.Model):
    """Seguimiento de la evolución del paciente"""
    
    paciente = models.ForeignKey(Paciente, on_delete=models.CASCADE, related_name='evoluciones')
    fecha = models.DateField(auto_now_add=True)
    
    # Mediciones
    peso = models.DecimalField(max_digits=5, decimal_places=2, blank=True, null=True, verbose_name='Peso (kg)')
    rango_movimiento = models.IntegerField(verbose_name='Rango de Movimiento (grados)')
    fuerza_muscular = models.IntegerField(verbose_name='Fuerza Muscular (0-5)')
    dolor_promedio = models.IntegerField(verbose_name='Dolor Promedio (EVA 0-10)')
    
    # Evaluación funcional
    capacidad_funcional = models.TextField(verbose_name='Capacidad Funcional', blank=True)
    limitaciones = models.TextField(verbose_name='Limitaciones', blank=True)
    logros = models.TextField(verbose_name='Logros Alcanzados', blank=True)
    
    # Objetivos
    objetivos_corto_plazo = models.TextField(verbose_name='Objetivos Corto Plazo', blank=True)
    objetivos_largo_plazo = models.TextField(verbose_name='Objetivos Largo Plazo', blank=True)
    
    observaciones = models.TextField(verbose_name='Observaciones', blank=True)
    
    class Meta:
        verbose_name = 'Evolución'
        verbose_name_plural = 'Evoluciones'
        ordering = ['-fecha']
    
    def __str__(self):
        return f"Evolución {self.paciente} - {self.fecha}"