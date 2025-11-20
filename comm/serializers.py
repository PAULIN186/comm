from rest_framework import serializers
from restaurant.models import Restaurant, TypeRepas, Repas

class RestaurantSerializer(serializers.ModelSerializer):
    class Meta:
        model = Restaurant
        fields = '__all__'

class TypeRepasSerializer(serializers.ModelSerializer):
    class Meta:
        model = TypeRepas
        fields = '__all__'

class RepasSerializer(serializers.ModelSerializer):
    class Meta:
        model = Repas
        fields = '__all__'
