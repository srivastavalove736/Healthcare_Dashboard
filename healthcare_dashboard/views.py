from django.shortcuts import render
from patients.models import Patient

def dashboard(request):
    context = {
        "patient_count": Patient.objects.count(),
    }
    return render(request, "dashboard.html", context)