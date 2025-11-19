import re
from django import forms
from .models import Reserva


DURACION_CHOICES = [
    (1, '1 minuto'),
    (10, '10 minutos'),
    (20, '20 minutos'),
    (30, '30 minutos'),
    (60, '1 hora'),
    (90, '1 hora y media'),
    (120, '2 horas'),
]


class ReservaForm(forms.ModelForm):
    duracion_minutos = forms.ChoiceField(
        choices=DURACION_CHOICES,
        required=False,            
        label='Duración de la reserva'
    )

    class Meta:
        model = Reserva
        fields = ['rut', 'duracion_minutos']

    def clean_rut(self):
        rut = self.cleaned_data['rut']
        patron = r'^\d{7,8}-[\dkK]$'
        if not re.match(patron, rut):
            raise forms.ValidationError("Formato de RUT inválido. Debe ser: 12345678-9")
        return rut

    def clean_duracion_minutos(self):
        valor = self.cleaned_data.get('duracion_minutos')
        if not valor:
            return 120
        return int(valor)
