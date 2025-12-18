from django.urls import path
from . import views

urlpatterns = [
    # Coincide con personaUnicaURL del frontend
    path('persona/', views.persona_aleatoria),
    
    # Coincide con personasURL del frontend
    path('personas/', views.todas_las_personas),
]