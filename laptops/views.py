from rest_framework import viewsets, filters 
from django_filters.rest_framework import DjangoFilterBackend
from.models import Laptop
from.serializers import LaptopSerializer


class LaptopViewSet(viewsets.ModelViewSet):
    queryset = Laptop.objects.all()
    serializer_class = LaptopSerializer

    filter_backends = [DjangoFilterBackend,  filters.SearchFilter, filters.OrderingFilter]

    filterset_fields = ["brand",  "price"]
    search_fields = ["brand",  "model"]
    ordering_fields = ["price"]


    