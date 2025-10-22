from django import forms
from .models import Empleado

class EmpleadoForm(forms.ModelForm):
    class Meta:
        model = Empleado
        fields = '__all__'
        widgets = {
            'fecha_contrat_emp': forms.DateInput(attrs={'type': 'date', 'class': 'form-control'}),
            'nom_emp': forms.TextInput(attrs={'class': 'form-control'}),
            'ap_emp': forms.TextInput(attrs={'class': 'form-control'}),
            'puesto_emp': forms.TextInput(attrs={'class': 'form-control'}),
            'tel_emp': forms.TextInput(attrs={'class': 'form-control'}),
        }
        labels = {
            'nom_emp': 'Nombre del Empleado',
            'ap_emp': 'Apellido del Empleado',
            'puesto_emp': 'Puesto',
            'tel_emp': 'Teléfono',
            'fecha_contrat_emp': 'Fecha de Contratación',
        }