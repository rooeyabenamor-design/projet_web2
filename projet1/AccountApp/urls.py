from django.urls import path
from AccountApp.views import *
from django.contrib.auth.views import LoginView, LogoutView 

urlpatterns = [
    path('home/<str:name>/', home, name='home'),
    #path('specialities/', listSpecialities, name='list_specialities'),
    path('specialities/', SpecialityListView.as_view(), name='list_specialities'),
    path('specialities/<int:id>/', detailSpeciality, name='detail_speciality'),
    path('specialities/create/', addSpecialityView.as_view(), name='create_speciality'),
    path('patients/', ListePatientView.as_view(), name='list_patients'),
    path('patients/<str:user_id>/listerendezvous/', MesRdv.as_view(), name='mes_rdv'),
    path('patients/<str:user_id>/listerendezvous/<int:pk>/update/', updateRdvView.as_view(), name='update_rdv'),
    path('patients/<str:user_id>/listerendezvous/<int:pk>/delete/', deleteAppoitment.as_view(), name='delete_rdv'),
    path('login/', LoginView.as_view(
        template_name='accounts/login_form.html',
    ), name='login'),
    path('logout/', LogoutView.as_view(), name='logout'),
]
