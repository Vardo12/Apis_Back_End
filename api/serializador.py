from rest_framework import serializers
from miApp.models import Persona

class PersonaSerializer(serializers.ModelSerializer):
    class Meta:
        model = Persona
        fields = ['nombre', 'apellido'] # Campos requeridos por el frontend