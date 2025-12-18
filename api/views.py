import random # Librería requerida
from rest_framework.response import Response
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated, AllowAny
from miApp.models import Persona
from .serializador import PersonaSerializer

# 1. Función para entregar una persona aleatoria (SIN TOKEN)
@api_view(['GET'])
@permission_classes([AllowAny]) # No es necesario el uso de token
def persona_aleatoria(request):
    personas = Persona.objects.all()
    if not personas.exists():
        return Response({"error": "No hay datos"}, status=404)
    
    # Uso de randint como se pide en las instrucciones
    indice_aleatorio = random.randint(0, personas.count() - 1)
    persona = personas[indice_aleatorio]
    
    serializer = PersonaSerializer(persona)
    return Response(serializer.data)

# 2. Función para entregar TODAS las personas (CON TOKEN)
@api_view(['GET'])
@permission_classes([IsAuthenticated]) # Restringido si no está autenticado
def todas_las_personas(request):
    personas = Persona.objects.all()
    serializer = PersonaSerializer(personas, many=True)
    return Response(serializer.data)