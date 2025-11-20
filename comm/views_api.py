from rest_framework import generics
from restaurant.models import Restaurant, TypeRepas, Repas
from .serializers import RestaurantSerializer, TypeRepasSerializer, RepasSerializer

# Liste des restaurants
class RestaurantList(generics.ListAPIView):
    queryset = Restaurant.objects.all()
    serializer_class = RestaurantSerializer

# Détail d’un restaurant
class RestaurantDetail(generics.RetrieveAPIView):
    queryset = Restaurant.objects.all()
    serializer_class = RestaurantSerializer

# Types de repas d’un restaurant
class TypesParResto(generics.ListAPIView):
    serializer_class = TypeRepasSerializer

    def get_queryset(self):
        resto_id = self.kwargs['resto_id']
        return TypeRepas.objects.filter(restaurant_id=resto_id)

# Repas d’un type
class RepasParType(generics.ListAPIView):
    serializer_class = RepasSerializer

    def get_queryset(self):
        type_id = self.kwargs['type_id']
        return Repas.objects.filter(type_repas_id=type_id)
