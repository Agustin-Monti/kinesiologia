from django.db import models
from django.contrib.auth.models import User
from django.utils import timezone

class Paciente(models.Model):
    """Modelo principal de pacientes con historia clínica kinésica"""
    
    GENERO_CHOICES = [
        ('M', 'Masculino'),
        ('F', 'Femenino'),
        ('O', 'Otro'),
    ]
    
    OBRA_SOCIAL_CHOICES = [
        ('OSDE', 'OSDE'),
        ('SWISS', 'Swiss Medical'),
        ('GALENO', 'Galeno'),
        ('MEDICUS', 'Medicus'),
        ('OMINT', 'Omint'),
        ('PARTICULAR', 'Particular'),
        ('OTRO', 'Otra'),
    ]
    
    # Datos personales
    nombre = models.CharField(max_length=100, verbose_name='Nombre')
    apellido = models.CharField(max_length=100, verbose_name='Apellido')
    dni = models.CharField(max_length=20, unique=True, verbose_name='DNI')
    fecha_nacimiento = models.DateField(verbose_name='Fecha de Nacimiento')
    genero = models.CharField(max_length=1, choices=GENERO_CHOICES, default='O')
    email = models.EmailField(blank=True, null=True, verbose_name='Email')
    telefono = models.CharField(max_length=20, verbose_name='Teléfono')
    direccion = models.TextField(blank=True, verbose_name='Dirección')
    
    # Datos de cobertura médica
    obra_social = models.CharField(max_length=20, choices=OBRA_SOCIAL_CHOICES, verbose_name='Obra Social')
    numero_afiliado = models.CharField(max_length=50, blank=True, verbose_name='N° Afiliado')
    
    # Historia clínica kinésica
    diagnostico_medico = models.TextField(verbose_name='Diagnóstico Médico')
    medico_derivante = models.CharField(max_length=200, blank=True, verbose_name='Médico Derivante')
    medicacion_actual = models.TextField(blank=True, verbose_name='Medicación Actual')
    antecedentes = models.TextField(blank=True, verbose_name='Antecedentes Médicos')
    cirugias_previas = models.TextField(blank=True, verbose_name='Cirugías Previas')
    alergias = models.TextField(blank=True, verbose_name='Alergias')
    
    # Evaluación kinésica inicial
    fecha_ingreso = models.DateField(auto_now_add=True, verbose_name='Fecha de Ingreso')
    motivo_consulta = models.TextField(verbose_name='Motivo de Consulta')
    zona_afectada = models.CharField(max_length=100, verbose_name='Zona Afectada')
    
    # Estado
    activo = models.BooleanField(default=True, verbose_name='Paciente Activo')
    foto = models.ImageField(upload_to='pacientes/', blank=True, null=True, verbose_name='Foto')
    notas_privadas = models.TextField(blank=True, verbose_name='Notas Privadas')
    
    # Metadatos
    creado_por = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, related_name='pacientes_creados')
    fecha_creacion = models.DateTimeField(auto_now_add=True)
    fecha_modificacion = models.DateTimeField(auto_now=True)
    
    class Meta:
        verbose_name = 'Paciente'
        verbose_name_plural = 'Pacientes'
        ordering = ['apellido', 'nombre']
    
    def __str__(self):
        return f"{self.apellido}, {self.nombre}"
    
    def edad(self):
        """Calcula la edad del paciente"""
        today = timezone.now().date()
        return today.year - self.fecha_nacimiento.year - ((today.month, today.day) < (self.fecha_nacimiento.month, self.fecha_nacimiento.day))
    
    def nombre_completo(self):
        return f"{self.nombre} {self.apellido}"
    
    def ultima_sesion(self):
        """Retorna la fecha de la última sesión"""
        ultima = self.sesiones.order_by('-fecha').first()
        return ultima.fecha if ultima else None
    
    def cantidad_sesiones(self):
        """Retorna el total de sesiones realizadas"""
        return self.sesiones.count()