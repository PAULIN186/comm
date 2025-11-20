from rest_framework import generics
from comm.models import Restaurant, TypePlat, Plat
from .serializers import RestaurantSerializer, TypePlatSerializer, PlatSerializer



class RestaurantList(generics.ListAPIView):
    queryset = Restaurant.objects.all()
    serializer_class = RestaurantSerializer


class RestaurantDetail(generics.RetrieveAPIView):
    queryset = Restaurant.objects.all()
    serializer_class = RestaurantSerializer



class TypesParResto(generics.ListAPIView):
    serializer_class = TypePlatSerializer

    def get_queryset(self):
        resto_id = self.kwargs['resto_id']
        return TypePlat.objects.filter(restaurant__id=resto_id)



class PlatsParType(generics.ListAPIView):
    serializer_class = PlatSerializer

    def get_queryset(self):
        type_id = self.kwargs['type_id']
        return Plat.objects.filter(type_plat__id=type_id)
