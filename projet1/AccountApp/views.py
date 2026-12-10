from django.shortcuts import render
from django.views.generic.edit import UpdateView
from django.http import HttpResponse, request
from django.shortcuts import get_object_or_404
from AccountApp.models import Patient, Speciality
from django.views.generic import ListView
from django.urls import reverse_lazy,reverse 
from django.views.generic.edit import DeleteView
from AppointmentApp.forms import AppointmentForm
from AppointmentApp.models import Appointment
# Create your views here.


def home(req, name):
    return HttpResponse(f"Hello, {name}!")

#def listSpecialities(req):
  #  liste=Speciality.objects.all()
    #return render(req, 'accounts/liste.html', {'specialities': liste})

class SpecialityListView(ListView):
    model = Speciality
    template_name = 'accounts/liste.html'
    context_object_name = 'specialities'

def detailSpeciality(req, id):
        try :
            speciality = Speciality.objects.get(id=id)
            liste_doc=speciality.doctors.all()
        except Speciality.DoesNotExist:
            return HttpResponse("Speciality not found", status=404)
        return render(req, 'accounts/detail.html', {'speciality': speciality, 'doctors': liste_doc})

class addSpecialityView(ListView):
    model = Speciality
    template_name = 'accounts/form.html'
    fields='__all__'
    success_url = reverse_lazy('list_specialities')


class ListePatientView(ListView):
    model = Patient
    template_name = 'accounts/liste_patients.html'
    context_object_name = 'patients'

class MesRdv(ListView):
    model = Appointment
    context_object_name = 'listerendezvous'
    template_name = 'accounts/mes_rdv.html'
    def get_queryset(self):
         self.patient = get_object_or_404(Patient, pk=self.kwargs['user_id'])
         return Appointment.objects.filter(patient=self.patient).select_related('doctor')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['patient'] = self.patient
        return context

class updateRdvView(UpdateView):
    model = Appointment
    #fields = ['appointment_date', 'reason']
    form_class = AppointmentForm
    template_name = 'accounts/rdv_patient_form.html'

    def get_queryset(self):
        return Appointment.objects.filter(patient__pk=self.kwargs['user_id'])

    def get_success_url(self):
        return reverse('mes_rdv', kwargs={'user_id': self.object.patient_id})

class deleteAppoitment(DeleteView):
    model = Appointment
    template_name = 'accounts/confirm_rdv_delete.html'

    def get_queryset(self):
        return Appointment.objects.filter(patient__pk=self.kwargs['user_id'])

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['patient'] = self.object.patient
        return context

    def get_success_url(self):
        return reverse('mes_rdv', kwargs={'user_id': self.object.patient_id})