from django.shortcuts import render, redirect, get_object_or_404
from .models import Patient
from .forms import PatientForm
from django.db.models import Q
from django.core.paginator import Paginator
from django.contrib.auth.decorators import login_required

@login_required

def patient_list(request):

    query = request.GET.get('q')

    patients = Patient.objects.all()

    if query:
        patients = patients.filter(
            Q(name__icontains=query) |
            Q(phone__icontains=query) |
            Q(disease__icontains=query)
        )
    paginator = Paginator(patients, 5)   # 5 patients per page

    page_number = request.GET.get('page')

    page_obj = paginator.get_page(page_number)

    context = {
        'page_obj': page_obj,
        'query': query,
    }

    return render(request, 'patients/patient_list.html', context)


def add_patient(request):
    if request.method == "POST":
        form = PatientForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('patient_list')

    else:
        form = PatientForm()

    return render(request, 'patients/add_patient.html', {'form': form})

def edit_patient(request, pk):

    patient = get_object_or_404(Patient, pk=pk)

    if request.method == "POST":
        form = PatientForm(request.POST, instance=patient)

        if form.is_valid():
            form.save()
            return redirect('patient_list')

    else:
        form = PatientForm(instance=patient)

    return render(request, 'patients/add_patient.html', {'form': form})

def delete_patient(request, pk):

    patient = get_object_or_404(Patient, pk=pk)

    patient.delete()

    return redirect('patient_list')