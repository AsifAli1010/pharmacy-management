from django.shortcuts import render, redirect, get_object_or_404

from .forms import medicineForm
from .models import medicine


# Create your views here.
def medicine_list(request):
    meds = medicine.objects.all()
    return render(request, 'medicine_list.html', {'meds': meds})

def add_medicine(request):
    if request.method == 'POST':
        form = medicineForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('medicine_list')
    else:
        form=medicineForm()
    return render(request, 'add_medicine.html', {'form': form})

def update_medicine(request,pk):
    meds = get_object_or_404(medicine, pk=pk)
    if request.method == 'POST':
        form = medicineForm(request.POST, instance=meds)
        if form.is_valid():
            form.save()
            return redirect('medicine_list')
    else:
        form = medicineForm(instance=meds)
    return render(request, 'update_medicine.html', {'form': form})

def delete_medicine(request,pk):
    meds = get_object_or_404(medicine, pk=pk)
    meds.delete()
    return redirect('medicine_list')