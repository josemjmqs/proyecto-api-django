from django.urls import path
from . import views
from django.views.generic import RedirectView


urlpatterns = [
    path('bienvenida/', views.bienvenida),
    path('nombre/', views.obtener_nombre),
    path('ruta_antigua/', RedirectView.as_view(url='https://www.djangoproject.com/')),
    path('usuario/', views.get_usuario),
    path('texto/', views.get_texto)
]