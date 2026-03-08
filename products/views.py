from django.shortcuts import render, get_object_or_404, redirect
from .models import Producto
from django.contrib import messages
from django.shortcuts import render

def home(request):
    return render(request, 'home.html')

def product_list(request):
    productos = Producto.objects.all()
    return render(request, 'products/list.html', {'productos': productos})


def product_create(request):
    if request.method == 'POST':
        nombre = request.POST['nombre']
        precio = request.POST['precio']

        if float(precio) <= 0:
            messages.error(request, "El precio debe ser mayor a 0")
            return redirect('product_create')

        Producto.objects.create(
            nombre=nombre,
            precio=precio
        )

        messages.success(request, "Producto creado correctamente")
        return redirect('product_list')

    return render(request, 'products/create.html')


def product_edit(request, id):
    producto = get_object_or_404(Producto, id=id)

    if request.method == 'POST':
        producto.nombre = request.POST['nombre']
        producto.precio = request.POST['precio']
        producto.save()

        messages.success(request, "Producto actualizado")
        return redirect('product_list')

    return render(request, 'products/edit.html', {'producto': producto})


def product_delete(request, id):
    producto = get_object_or_404(Producto, id=id)
    producto.delete()

    messages.success(request, "Producto eliminado")
    return redirect('product_list')