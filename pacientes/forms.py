from django import forms
from .models import Paciente

class PacienteForm(forms.ModelForm):
    class Meta:
        model = Paciente
        fields = [
            'nombre', 'apellido', 'dni', 'fecha_nacimiento', 'genero',
            'email', 'telefono', 'direccion',
            'obra_social', 'numero_afiliado',
            'diagnostico_medico', 'medico_derivante', 'medicacion_actual',
            'antecedentes', 'cirugias_previas', 'alergias',
            'motivo_consulta', 'zona_afectada',
            'foto', 'notas_privadas'
        ]
        widgets = {
            'fecha_nacimiento': forms.DateInput(
                attrs={
                    'type': 'date', 
                    'class': 'form-control'
                },
                format='%Y-%m-%d'
            ),
            'diagnostico_medico': forms.Textarea(attrs={'rows': 3, 'class': 'form-control'}),
            'motivo_consulta': forms.Textarea(attrs={'rows': 3, 'class': 'form-control'}),
            'antecedentes': forms.Textarea(attrs={'rows': 3, 'class': 'form-control'}),
            'medicacion_actual': forms.Textarea(attrs={'rows': 2, 'class': 'form-control'}),
            'cirugias_previas': forms.Textarea(attrs={'rows': 2, 'class': 'form-control'}),
            'alergias': forms.Textarea(attrs={'rows': 2, 'class': 'form-control'}),
            'direccion': forms.Textarea(attrs={'rows': 2, 'class': 'form-control'}),
            'notas_privadas': forms.Textarea(attrs={'rows': 3, 'class': 'form-control'}),
        }
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # Si hay una instancia (edición), formatear la fecha correctamente
        if self.instance and self.instance.pk:
            if self.instance.fecha_nacimiento:
                self.initial['fecha_nacimiento'] = self.instance.fecha_nacimiento.strftime('%Y-%m-%d')
        
        # Agregar clases de Bootstrap a todos los campos
        for field_name, field in self.fields.items():
            if field_name != 'foto':  # El campo foto ya tiene su propio widget
                css_class = field.widget.attrs.get('class', '')
                if 'form-control' not in css_class:
                    field.widget.attrs['class'] = css_class + ' form-control'