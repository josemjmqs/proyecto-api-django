from django.db import models
# from django.contrib.auth.models import User

# Create your models here.

# users = User.objects.all()

PROVINCIAS = (
    ('GR', 'Granada'),
    ('MD', 'Madrid'),
)

class Persona(models.Model):
    nombre = models.CharField(max_length=50)
    edad = models.IntegerField()
    provincia = models.CharField(max_length=2, choices=PROVINCIAS)
    
# class Pelicula(models.Model):
#     titulo = models.CharField(max_length=50)

class Producto(models.Model):
    cantidad = models.IntegerField()
    
# class Publicacion(models.Model):
#     fecha = models.DateField()