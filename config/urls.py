from django.contrib import admin
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from api.views import ProductoViewSet, home

router = DefaultRouter()
router.register(r'productos', ProductoViewSet)

urlpatterns = [
    path('', home),  #Página de inicio
    path('admin/', admin.site.urls),
    path('api/', include(router.urls)),
]
