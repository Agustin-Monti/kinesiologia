from django.db import models
from pacientes.models import Paciente

class Ejercicio(models.Model):
    """Biblioteca de ejercicios"""
    
    DIFICULTAD_CHOICES = [
        ('BAJA', 'Baja'),
        ('MEDIA', 'Media'),
        ('ALTA', 'Alta'),
    ]
    
    ZONA_CHOICES = [
        ('CERVICAL', 'Cervical'),
        ('HOMBRO', 'Hombro'),
        ('CODO', 'Codo'),
        ('MUÑECA', 'Muñeca'),
        ('DORSAL', 'Dorsal'),
        ('LUMBAR', 'Lumbar'),
        ('CADERA', 'Cadera'),
        ('RODILLA', 'Rodilla'),
        ('TOBILLO', 'Tobillo'),
        ('GENERAL', 'General'),
    ]
    
    nombre = models.CharField(max_length=200, verbose_name='Nombre del Ejercicio')
    descripcion = models.TextField(verbose_name='Descripción')
    zona_objetivo = models.CharField(max_length=20, choices=ZONA_CHOICES, verbose_name='Zona Objetivo')
    dificultad = models.CharField(max_length=10, choices=DIFICULTAD_CHOICES, default='MEDIA')
    
    # Parámetros del ejercicio
    series_recomendadas = models.IntegerField(default=3, verbose_name='Series Recomendadas')
    repeticiones_recomendadas = models.IntegerField(default=10, verbose_name='Repeticiones Recomendadas')
    descanso_segundos = models.IntegerField(default=60, verbose_name='Descanso (segundos)')
    
    # Multimedia
    video_url = models.URLField(blank=True, verbose_name='URL del Video')
    imagen = models.ImageField(upload_to='ejercicios/', blank=True, null=True, verbose_name='Imagen Demostrativa')
    gif_demostrativo = models.ImageField(upload_to='ejercicios/gifs/', blank=True, null=True, verbose_name='GIF Demostrativo')
    
    # Indicaciones
    contraindicaciones = models.TextField(blank=True, verbose_name='Contraindicaciones')
    precauciones = models.TextField(blank=True, verbose_name='Precauciones')
    
    activo = models.BooleanField(default=True, verbose_name='Ejercicio Activo')
    fecha_creacion = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        verbose_name = 'Ejercicio'
        verbose_name_plural = 'Ejercicios'
        ordering = ['zona_objetivo', 'nombre']
    
    def __str__(self):
        return f"{self.nombre} - {self.get_zona_objetivo_display()}"


class PlanEjercicios(models.Model):
    """Plan de ejercicios asignado a un paciente"""
    
    paciente = models.ForeignKey(Paciente, on_delete=models.CASCADE, related_name='planes_ejercicios')
    fecha_asignacion = models.DateField(auto_now_add=True)
    activo = models.BooleanField(default=True)
    observaciones = models.TextField(blank=True, verbose_name='Observaciones del Plan')
    
    class Meta:
        verbose_name = 'Plan de Ejercicios'
        verbose_name_plural = 'Planes de Ejercicios'
    
    def __str__(self):
        return f"Plan {self.paciente} - {self.fecha_asignacion}"


class EjercicioPlan(models.Model):
    """Ejercicio específico dentro de un plan"""
    
    plan = models.ForeignKey(PlanEjercicios, on_delete=models.CASCADE, related_name='ejercicios_plan')
    ejercicio = models.ForeignKey(Ejercicio, on_delete=models.CASCADE)
    series = models.IntegerField(verbose_name='Series')
    repeticiones = models.IntegerField(verbose_name='Repeticiones')
    descanso_segundos = models.IntegerField(verbose_name='Descanso (segundos)')
    notas = models.TextField(blank=True, verbose_name='Notas Específicas')
    orden = models.IntegerField(default=1, verbose_name='Orden')
    
    class Meta:
        verbose_name = 'Ejercicio del Plan'
        verbose_name_plural = 'Ejercicios del Plan'
        ordering = ['orden']
    
    def __str__(self):
        return f"{self.ejercicio.nombre} - {self.series}x{self.repeticiones}"