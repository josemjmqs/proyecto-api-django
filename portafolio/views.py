from django.shortcuts import render
from .forms import NombreForm
from django.http import HttpResponse
from django.views.decorators.csrf import csrf_exempt

def bienvenida(request):
    # return render(request, 'index.html', {'nombre': 'colega'})
    # return render(request, 'imagen.html')
    try:
        print('Ejecutar código')
        raise ValueError('¡Algo salió mal!')
        
    except ValueError as e:
        return HttpResponse('Ocurrió un error', status=404)
    
    except Exception as e:
        return HttpResponse('Ocurrió un error inesperado', status=402)
    
    return HttpResponse('¡La vista se ejecutó correctamente!')

@csrf_exempt
def obtener_nombre(request):
    if request.method == 'POST':

        form = NombreForm(request.POST)
        if form.is_valid():
            nombre = form.cleaned_data['nombre']
            email = form.cleaned_data['email']
            mensaje = form.cleaned_data['mensaje']
            # Hacer algo con la información recopilada
            print(nombre, email, mensaje)
            return HttpResponse('Recibido!')
    else:
        form = NombreForm()

    return render(request, 'nombre.html', {'form': form})

def get_usuario(request):

    usuario = {
        'nombre': 'Gustavo',
        'apellido': 'Ulloa',
        'email': 'guga@example.com',
        'perfil': {
            'edad': 30,
            'ciudad': 'Sangolquí'
        },
        'autenticado': True,
        'super': True,
        'admin': True
    }

    return render(request, 'importante.html', {'usuario': usuario})

def get_texto(request):
    return render(request, 'texto.html', { 'mi_texto': 'python', 'lista': ['html', 'css', 'javascript']})