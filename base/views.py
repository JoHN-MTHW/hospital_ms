from django.shortcuts import render, redirect
from django.core.paginator import Paginator
from .models import Patient, Staff, Facility, Appointment, Department

# Create your views here.
def home(request):
    return render(request,'home.html')

def appointments(request):
    appointments_list = Appointment.objects.select_related('patient', 'doctor').all()
    paginator = Paginator(appointments_list, 10)
    page_number = request.GET.get('page')
    appointments = paginator.get_page(page_number)
    return render(request, 'appointment.html', {'appointments': appointments})

def patients(request):
    patients_list = Patient.objects.all()
    paginator = Paginator(patients_list, 10)
    page_number = request.GET.get('page')
    patients = paginator.get_page(page_number)
    return render(request, 'patients.html', {'patients': patients})

def staff(request):
    staff_queryset = Staff.objects.select_related('department').all()
    paginator = Paginator(staff_queryset, 10)
    page_number = request.GET.get('page')
    staff_list = paginator.get_page(page_number)
    return render(request, 'staff.html', {'staff_list': staff_list})

def facilities(request):
    facilities = Facility.objects.all()
    return render(request, 'facility.html', {'facilities': facilities})

def facility_form(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        type_ = request.POST.get('type')
        location = request.POST.get('location')
        Facility.objects.create(name=name, type=type_, location=location)
        return redirect('facility')
    return render(request, 'facility_form.html')

def patient_form(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        age = request.POST.get('age')
        contact = request.POST.get('contact')
        Patient.objects.create(name=name, age=age, contact=contact)
        return redirect('patients')
    return render(request, 'patient_form.html')

def staff_form(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        role = request.POST.get('role')
        department_id = request.POST.get('department')
        department = Department.objects.get(pk=department_id)
        Staff.objects.create(name=name, role=role, department=department)
        return redirect('staff')
    departments = Department.objects.all()
    return render(request, 'staff_form.html', {'departments': departments})

def appointment_form(request):
    error = None
    if request.method == 'POST':
        patient_name = request.POST.get('patient_name')
        patient_age = request.POST.get('patient_age')
        patient_contact = request.POST.get('patient_contact')
        doctor_id = request.POST.get('doctor')
        date = request.POST.get('date')
        time_str = request.POST.get('time')
        from datetime import datetime
        try:
            time_obj = datetime.strptime(time_str, '%H:%M').time()
            if not (datetime.strptime('08:00', '%H:%M').time() <= time_obj <= datetime.strptime('20:00', '%H:%M').time()):
                error = "Appointment time must be between 8 AM and 8 PM."
            else:
                # Check if patient already has an appointment at this date and time
                existing_appointment = Appointment.objects.filter(
                    patient__name=patient_name,
                    patient__age=patient_age,
                    patient__contact=patient_contact,
                    date=date,
                    time=time_str
                ).exists()
                if existing_appointment:
                    error = "Patient already has an appointment at this date and time."
                else:
                    patient, created = Patient.objects.get_or_create(name=patient_name, age=patient_age, contact=patient_contact)
                    doctor = Staff.objects.get(pk=doctor_id)
                    Appointment.objects.create(patient=patient, doctor=doctor, date=date, time=time_str)
                    return redirect('appointments')
        except Staff.DoesNotExist:
            error = "Doctor not found."
        except ValueError:
            error = "Invalid time format."
    doctors = Staff.objects.filter(role__in=['doctor', 'Doctor'])
    return render(request, 'appointment_form.html', {'error': error, 'doctors': doctors})

def edit_patient(request, pk):
    patient = Patient.objects.get(pk=pk)
    if request.method == 'POST':
        patient.name = request.POST.get('name')
        patient.age = request.POST.get('age')
        patient.contact = request.POST.get('contact')
        patient.save()
        return redirect('patients')
    return render(request, 'patient_form.html', {'patient': patient})

def delete_patient(request, pk):
    patient = Patient.objects.get(pk=pk)
    patient.delete()
    return redirect('patients')

def edit_staff(request, pk):
    staff = Staff.objects.get(pk=pk)
    if request.method == 'POST':
        staff.name = request.POST.get('name')
        staff.role = request.POST.get('role')
        department_id = request.POST.get('department')
        department = Department.objects.get(pk=department_id)
        staff.department = department
        staff.save()
        return redirect('staff')
    departments = Department.objects.all()
    return render(request, 'staff_form.html', {'staff': staff, 'departments': departments})

def delete_staff(request, pk):
    staff = Staff.objects.get(pk=pk)
    staff.delete()
    return redirect('staff')

def edit_facility(request, pk):
    facility = Facility.objects.get(pk=pk)
    if request.method == 'POST':
        facility.name = request.POST.get('name')
        facility.type = request.POST.get('type')
        facility.location = request.POST.get('location')
        facility.save()
        return redirect('facility')
    return render(request, 'facility_form.html', {'facility': facility})

def delete_facility(request, pk):
    facility = Facility.objects.get(pk=pk)
    facility.delete()
    return redirect('facility')

def edit_appointment(request, pk):
    appointment = Appointment.objects.get(pk=pk)
    error = None
    if request.method == 'POST':
        patient_name = request.POST.get('patient_name')
        patient_age = request.POST.get('patient_age')
        patient_contact = request.POST.get('patient_contact')
        doctor_id = request.POST.get('doctor')
        date = request.POST.get('date')
        time_str = request.POST.get('time')
        from datetime import datetime
        try:
            time_obj = datetime.strptime(time_str, '%H:%M').time()
            if not (datetime.strptime('08:00', '%H:%M').time() <= time_obj <= datetime.strptime('20:00', '%H:%M').time()):
                error = "Appointment time must be between 8 AM and 8 PM."
            else:
                # Check if patient already has another appointment at this date and time
                existing_appointment = Appointment.objects.filter(
                    patient=appointment.patient,
                    date=date,
                    time=time_str
                ).exclude(pk=pk).exists()
                if existing_appointment:
                    error = "Patient already has an appointment at this date and time."
                else:
                    appointment.patient.name = patient_name
                    appointment.patient.age = patient_age
                    appointment.patient.contact = patient_contact
                    appointment.patient.save()
                    doctor = Staff.objects.get(pk=doctor_id)
                    appointment.doctor = doctor
                    appointment.date = date
                    appointment.time = time_str
                    appointment.save()
                    return redirect('appointments')
        except Staff.DoesNotExist:
            error = "Doctor not found."
        except ValueError:
            error = "Invalid time format."
    doctors = Staff.objects.filter(role__in=['doctor', 'Doctor'])
    return render(request, 'appointment_form.html', {'appointment': appointment, 'error': error, 'doctors': doctors})

def delete_appointment(request, pk):
    appointment = Appointment.objects.get(pk=pk)
    appointment.delete()
    return redirect('appointments')


