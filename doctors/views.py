from django.shortcuts import render, redirect, get_object_or_404
from .models import Doctor
from .forms import DoctorForm
from django.contrib.auth.decorators import login_required

@login_required
def doctor_list(request):
    doctors = Doctor.objects.all()

    context = {
        'doctors': doctors
    }

    return render(request, 'doctors/doctor_list.html', context)


def add_doctor(request):

    if request.method == "POST":
        form = DoctorForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('doctor_list')

    else:
        form = DoctorForm()

    return render(request, 'doctors/add_doctor.html', {'form': form})


def edit_doctor(request, pk):

    doctor = get_object_or_404(Doctor, pk=pk)

    if request.method == "POST":
        form = DoctorForm(request.POST, instance=doctor)

        if form.is_valid():
            form.save()
            return redirect('doctor_list')

    else:
        form = DoctorForm(instance=doctor)

    return render(request, 'doctors/add_doctor.html', {'form': form})


def delete_doctor(request, pk):

    doctor = get_object_or_404(Doctor, pk=pk)

    doctor.delete()

    return redirect('doctor_list')