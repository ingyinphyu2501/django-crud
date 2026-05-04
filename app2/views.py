from django.shortcuts import render, redirect
from .forms import MedicineForm
from .models import Medicine

# Create your views here.
def medicine_list(request):
    medicines = Medicine.objects.all()
    return render(request, 'pharmacy/list.html', {'medicines': medicines})

def medicine_new(request):
    if request.method == 'POST':
        form = MedicineForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('medicine_list')
    else:
        form = MedicineForm()

    return render(request, 'pharmacy/add.html', {'form': form})

def medicine_update(request, id):
    medicine = Medicine.objects.get(id=id)
    if request.method == 'POST':
        form = MedicineForm(request.POST, instance=medicine)
        if form.is_valid():
            form.save()
            return redirect('medicine_list')
    else:
        form = MedicineForm(instance=medicine)

    return render(request, 'pharmacy/update.html', {'form': form})

def medicine_delete_confirm(request, id):
    medicine = Medicine.objects.get(id=id)
    return render(request, 'pharmacy/delete_confirm.html', {'medicine': medicine})

def medicine_delete(request, id):
    Medicine.objects.get(id=id).delete()
    return redirect('medicine_list')
