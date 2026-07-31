from django import forms
from .models import Sesion, Evolucion

class SesionForm(forms.ModelForm):
    class Meta:
        model = Sesion
        fields = [
            'fecha', 'tipo_tratamiento',
            'dolor_pre_sesion', 'dolor_post_sesion',
            'rango_movimiento', 'fuerza_muscular',
            'observaciones', 'ejercicios_realizados',
            'tecnicas_aplicadas', 'proxima_sesion'
        ]
        widgets = {
            'fecha': forms.DateTimeInput(attrs={'type': 'datetime-local', 'class': 'form-control'}),
            'observaciones': forms.Textarea(attrs={'rows': 4, 'class': 'form-control'}),
            'ejercicios_realizados': forms.Textarea(attrs={'rows': 3, 'class': 'form-control'}),
        }

class EvolucionForm(forms.ModelForm):
    class Meta:
        model = Evolucion
        fields = [
            'peso', 'rango_movimiento', 'fuerza_muscular',
            'dolor_promedio', 'capacidad_funcional',
            'limitaciones', 'logros',
            'objetivos_corto_plazo', 'objetivos_largo_plazo',
            'observaciones'
        ]