from django.contrib import admin
from django.urls import path, include
from rest_framework_simplejwt.views import TokenObtainPairView
from django.views.generic import RedirectView

urlpatterns = [
    path('admin/', admin.site.urls),
    # Ruta para obtener el token JWT
    path('api/token/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    # Inclusión de las vistas de la API
    path('api/', include('api.urls')),
    # Redirección automática al index
    path('', RedirectView.as_view(url='/static/index.html')),
]