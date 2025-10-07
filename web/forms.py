from django import forms
from .models import Computador

class ComputadorForm(forms.ModelForm):
    class Meta:
        model = Computador
        fields = '__all__' # Incluimos todos los campos del modelo en el formulario
        widgets = {
            'fecha_ingreso': forms.DateInput(attrs={'type': 'date'}),
        }