from django.db import models

# Create your models here.

class Autor(models.Model):
    nombre = models.CharField(max_length=150)
    email = models.EmailField()
    
    def __str__(self):
        return f'{self.id} {self.nombre} {self.email}'

class Etiqueta(models.Model):
    nombre = models.CharField(max_length=30)

class Blog(models.Model):
    titulo = models.CharField(max_length=200)
    contenido = models.TextField()
    fecha_publicacion = models.DateTimeField(auto_now_add=True)
    autor = models.ForeignKey(Autor, on_delete=models.CASCADE)
    etiquetas = models.ManyToManyField(Etiqueta)