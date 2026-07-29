from datetime import date

from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required

from patients.models import Patient
from doctors.models import Doctor
from appointments.models import Appointment
from pharmacy.models import Medicine


@login_required(login_url='login')
def dashboard(request):

    patient_count = Patient.objects.count()
    doctor_count = Doctor.objects.count()
    appointment_count = Appointment.objects.count()
    medicine_count = Medicine.objects.count()

    today_appointments = Appointment.objects.filter(
        appointment_date=date.today()
    )

    recent_patients = Patient.objects.order_by('-id')[:5]

    low_stock_medicines = Medicine.objects.filter(
        quantity__lt=10
    )

    context = {
        'patient_count': patient_count,
        'doctor_count': doctor_count,
        'appointment_count': appointment_count,
        'medicine_count': medicine_count,
        'today_appointments': today_appointments,
        'recent_patients': recent_patients,
        'low_stock_medicines': low_stock_medicines,
    }

    return render(request, 'dashboard.html', context)


def login_view(request):

    if request.user.is_authenticated:
        return redirect('dashboard')

    if request.method == "POST":

        username = request.POST.get("username")
        password = request.POST.get("password")

        user = authenticate(
            request,
            username=username,
            password=password
        )

        if user is not None:
            login(request, user)
            return redirect('dashboard')

        return render(
            request,
            'registration/login.html',
            {'error': 'Invalid username or password'}
        )

    return render(request, 'registration/login.html')


def logout_view(request):
    logout(request)
    return redirect('login')