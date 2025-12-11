from django.contrib import admin
from .models import Patient, Staff, Facility, Appointment, Department

admin.site.register(Patient)
admin.site.register(Staff)
admin.site.register(Facility)
admin.site.register(Appointment)
admin.site.register(Department)
