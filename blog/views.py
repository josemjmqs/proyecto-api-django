# Create your views here.
from django.http import JsonResponse, HttpResponse
from django.views.decorators.csrf import csrf_exempt
from .models import Autor
from django.core import serializers

# @csrf_exempt
# def mi_api(request):
#     if request.method == 'GET':
#         data = list(Autor.objects.values())
#         return JsonResponse(data, safe=False)

# json
# @csrf_exempt
# def mi_api(request):
#     if request.method == 'GET':
#         datos = [Autor.objects.get(nombre='Juan')]
#         json = serializers.serialize('json', datos)
#         return HttpResponse(json, content_type='application/json')

# xml
@csrf_exempt
def mi_api(request):
    if request.method == 'GET':
        datos = [Autor.objects.get(nombre='Juan')]
        xml = serializers.serialize('xml', datos, fields=['email'])
        return HttpResponse(xml, content_type='application/xml')