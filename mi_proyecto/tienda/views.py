from django.shortcuts import render
from .models import Producto

def inicio(request):
    return render(request, 'inicio.html')

def lista_productos(request):
    productos = Producto.objects.all()
    contexto = { 'productos': productos }
    return render(request, 'lista_productos.html', contexto)

