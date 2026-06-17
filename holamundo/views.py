from django.http import HttpResponse
from .models import Producto
from django.shortcuts import get_object_or_404, redirect, get_list_or_404
import json
from django.views.decorators.csrf import csrf_exempt


# Create your views here.

def index(request):
    return HttpResponse('<h1>Hola universo!<h1>')

def ver_articulo(request, id_articulo):
    return HttpResponse(f'Estás viendo el artículo {id_articulo}')

@csrf_exempt
def ver_usuario(request, nombre):
    datos = json.loads(request.body)
    edad = datos.get('edad')
    return HttpResponse(f'Estás viendo el usuario {nombre} con edad {edad} años.')

def ver_empleado(request, nombre):
    return HttpResponse(f'Estás viendo el empleado {nombre}')

def productos(request):
    productos = get_list_or_404(Producto)
    return HttpResponse(productos)

def ver_producto(request, pk):
    if pk == 0:
        return redirect('/admin/')
    producto = get_object_or_404(Producto.objects.filter(pk=pk))
    return HttpResponse(producto.cantidad)

def mi_vista(request, parametro):
    return HttpResponse(f'Estás viendo la ruta con el parámetro: {parametro}')