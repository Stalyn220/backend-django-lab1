from rest_framework import viewsets
from .models import Producto
from .serializers import ProductoSerializer
from django.shortcuts import render


class ProductoViewSet(viewsets.ModelViewSet):
    queryset = Producto.objects.all()
    serializer_class = ProductoSerializer


def home(request):
    return render(request, 'home.html')
