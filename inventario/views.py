from django.shortcuts import render, get_object_or_404
from .models import Product
from django.shortcuts import render

def lista_productos(request):
    productos = Product.objects.select_related('category').all()
    return render(request, "inventario/lista.html", {"productos": productos})

def detalle_producto(request, pk):
    producto = get_object_or_404(Product, pk=pk)
    return render(request, "inventario/detalle.html", {"producto": producto})

def home(request):
    return render(request, "inventario/home.html")
