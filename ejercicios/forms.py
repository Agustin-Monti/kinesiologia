from django import forms
from .models import Ejercicio, PlanEjercicios, EjercicioPlan

class EjercicioForm(forms.ModelForm):
    class Meta:
        model = Ejercicio
        fields = [
            'nombre', 'descripcion', 'zona_objetivo', 'dificultad',
            'series_recomendadas', 'repeticiones_recomendadas', 'descanso_segundos',
            'video_url', 'imagen', 'gif_demostrativo',
            'contraindicaciones', 'precauciones'
        ]
        widgets = {
            'descripcion': forms.Textarea(attrs={'rows': 3, 'class': 'form-control'}),
            'contraindicaciones': forms.Textarea(attrs={'rows': 2, 'class': 'form-control'}),
            'precauciones': forms.Textarea(attrs={'rows': 2, 'class': 'form-control'}),
        }

class PlanEjerciciosForm(forms.ModelForm):
    class Meta:
        model = PlanEjercicios
        fields = ['observaciones']
        widgets = {
            'observaciones': forms.Textarea(attrs={'rows': 2, 'class': 'form-control'}),
        }

class EjercicioPlanForm(forms.ModelForm):
    class Meta:
        model = EjercicioPlan
        fields = ['ejercicio', 'series', 'repeticiones', 'descanso_segundos', 'notas', 'orden']
        widgets = {
            'notas': forms.Textarea(attrs={'rows': 1, 'class': 'form-control'}),
        }