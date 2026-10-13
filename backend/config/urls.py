# urls.py
from django.urls import path
from drf_spectacular.openapi import AutoSchema
from drf_spectacular.views import (
    SpectacularAPIView,
    SpectacularRedocView,
    SpectacularSwaggerView,
)

# 1. Cria uma subclasse definindo o AutoSchema do drf-spectacular
class CustomSpectacularAPIView(SpectacularAPIView):
    schema_class = AutoSchema

urlpatterns = [
    # 2. Usa a nova view no path
    path('api/schema/', CustomSpectacularAPIView.as_view(), name='schema'),
    
    path('api/docs/swagger/', SpectacularSwaggerView.as_view(url_name='schema'), name='swagger-ui'),
    path('api/docs/redoc/', SpectacularRedocView.as_view(url_name='schema'), name='redoc'),
]