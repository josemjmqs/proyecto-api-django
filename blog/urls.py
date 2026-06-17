from django.urls import path
from . import views

urlpatterns = [
    path('api', views.mi_api, name='mi_api'),
]