from django import forms
from AppointmentApp.models import Appointment

class AppointmentForm(forms.ModelForm):
    class Meta:
        model = Appointment
        fields = ['appointment_date', 'reason',]
        labels = {
            'reason': 'Raison du rendez-vous',
            'appointment_date': 'Date et heure du rendez-vous',
        }
        widgets = {
            'appointment_date': forms.DateTimeInput(attrs={'type': 'datetime-local', 'format': '%Y-%m-%dT%H:%M'}),
            'reason': forms.Textarea(attrs={'rows': 4}),
            
        }