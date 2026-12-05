from datetime import date, datetime, timedelta

from django import forms

from reservas.models import Reserva


class ReservaForm(forms.ModelForm):
    class Meta:
        model = Reserva
        fields = ['miembro', 'espacio', 'fecha', 'hora_inicio', 'hora_fin']
        widgets = {
            'fecha': forms.DateInput(attrs={'type': 'date'}, format='%Y-%m-%d'),
            'hora_inicio': forms.TimeInput(attrs={'type': 'time'}, format='%H:%M'),
            'hora_fin': forms.TimeInput(attrs={'type': 'time'}, format='%H:%M'),
        }
    def clean(self):
        datos = super().clean()
        inicio = datos.get('hora_inicio')
        fin = datos.get('hora_fin')

        if inicio and fin:
            if fin <= inicio:
                self.add_error('hora_fin', 'La hora de fin debe ser posterior a la hora de inicio.')
            else:
                duracion = datetime.combine(date.today(), fin) - datetime.combine(date.today(), inicio)
                if duracion > timedelta(hours=4):
                    self.add_error('hora_fin', 'Una reserva no puede durar más de 4 horas.')
        return datos