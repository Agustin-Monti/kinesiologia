from django import forms
from .models import Turno

class TurnoForm(forms.ModelForm):
    class Meta:
        model = Turno
        fields = ['paciente', 'fecha_hora', 'duracion_minutos', 'estado', 'motivo_consulta', 'notas']
        widgets = {
            'fecha_hora': forms.DateTimeInput(attrs={'type': 'datetime-local', 'class': 'form-control'}),
            'motivo_consulta': forms.Textarea(attrs={'rows': 2, 'class': 'form-control'}),
        }
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # Si ya hay un paciente seleccionado, deshabilitar el campo
        if self.initial.get('paciente'):
            self.fields['paciente'].widget.attrs['readonly'] = True
            self.fields['paciente'].widget.attrs['class'] = 'form-control'