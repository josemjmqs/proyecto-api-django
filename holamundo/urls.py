from django.urls import path
from . import views

urlpatterns = [
    path('', views.index),
    path('articulo/<int:id_articulo>/', views.ver_articulo),
    path('usuario/<slug:nombre>/', views.ver_usuario),
    path('empleado/<str:nombre>/', views.ver_empleado),
    path('producto', views.productos),
    path('producto/<int:pk>/', views.ver_producto),
    path('ruta/<path:parametro>/', views.mi_vista),
]