from django.shortcuts import render, redirect, get_object_or_404
from .models import Medicine
from .forms import MedicineForm
from datetime import date
from django.contrib.auth.decorators import login_required

@login_required


def medicine_list(request):
    medicines = Medicine.objects.all()

    return render(request, 'pharmacy/medicine_list.html', {
        'medicines': medicines,
        'today': date.today(),
    })


def add_medicine(request):

    if request.method == "POST":
        form = MedicineForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('medicine_list')

    else:
        form = MedicineForm()

    return render(request, 'pharmacy/add_medicine.html', {
        'form': form
    })


def edit_medicine(request, pk):

    medicine = get_object_or_404(Medicine, pk=pk)

    if request.method == "POST":
        form = MedicineForm(request.POST, instance=medicine)

        if form.is_valid():
            form.save()
            return redirect('medicine_list')

    else:
        form = MedicineForm(instance=medicine)

    return render(request, 'pharmacy/add_medicine.html', {
        'form': form
    })


def delete_medicine(request, pk):

    medicine = get_object_or_404(Medicine, pk=pk)

    medicine.delete()

    return redirect('medicine_list')