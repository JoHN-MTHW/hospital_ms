from django.urls import path
from . import views

urlpatterns = [
    path('',views.home,name='home'),
    path('appointments',views.appointments,name='appointments'),
    path('staff',views.staff,name='staff'),
    path('patients',views.patients,name='patients'),
    path('facility',views.facilities,name='facility'),
    path('facility_form',views.facility_form,name='facility_form'),
    path('patient_form',views.patient_form,name='patient_form'),
    path('staff_form',views.staff_form,name='staff_form'),
    path('appointment_form',views.appointment_form,name='appointment_form'),
    path('edit_patient/<int:pk>', views.edit_patient, name='edit_patient'),
    path('delete_patient/<int:pk>', views.delete_patient, name='delete_patient'),
    path('edit_staff/<int:pk>', views.edit_staff, name='edit_staff'),
    path('delete_staff/<int:pk>', views.delete_staff, name='delete_staff'),
    path('edit_facility/<int:pk>', views.edit_facility, name='edit_facility'),
    path('delete_facility/<int:pk>', views.delete_facility, name='delete_facility'),
    path('edit_appointment/<int:pk>', views.edit_appointment, name='edit_appointment'),
    path('delete_appointment/<int:pk>', views.delete_appointment, name='delete_appointment'),
]
