from django.shortcuts import render, redirect

from .forms import ProductForm
from .models import Product


# Create your views here.
def list(request):
    products = Product.objects.all()
    return render(request, 'stationary/list.html', {'products' : products})

def new(request):
    if request.method == 'POST':
        form = ProductForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('list')
    else:
        form = ProductForm()

    return render(request, 'stationary/add.html', {'form' : form})


def update(request, id):
    product =Product.objects.get(id=id)
    if request.method == 'POST':
        form = ProductForm(request.POSt, instance=product)
        if form.is_valid:
            form.save()
            return redirect('list')
    else:
        form = ProductForm(instance=product)

    return render(request, 'stationary/update.html', {'form' : form})

def delete_confirm(request, id):
    product = Product.objects.get(id=id)
    return render(request, 'stationary/delete_confirm.html', {'product' : product})

def delete(request, id):
    Product.objects.get(id=id).delete()
    return redirect('list')