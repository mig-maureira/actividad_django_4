from django.db import models

class RegistroBasico(models.Model):
    nombre = models.CharField(max_length=80)
    email = models.EmailField()
    edad = models.PositiveIntegerField()
    acepta_terminos = models.BooleanField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.nombre

class Contacto(models.Model):
    nombre = models.CharField(max_length=80)
    correo = models.EmailField()
    mensaje = models.TextField()

    def __str__(self):
        return self.nombre        