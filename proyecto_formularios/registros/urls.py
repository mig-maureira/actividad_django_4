from django.urls import path
from .views import registro_basico, inicio, contacto


urlpatterns = [
    path('', inicio, name='inicio'),
    path("registro/", registro_basico, name="registro_basico"),
    path("contacto/", contacto, name="contacto"),
]