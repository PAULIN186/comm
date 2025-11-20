from django.urls import path
from .views import (
    RestaurantList, RestaurantDetail,
    TypesParResto, RepasParType
)

urlpatterns = [
    path('restaurants/', RestaurantList.as_view(), name='restaurants'),
    path('restaurants/<int:pk>/', RestaurantDetail.as_view(), name='restaurant-detail'),

    path('restaurants/<int:resto_id>/types/', TypesParResto.as_view(), name='types-par-resto'),
    path('types/<int:type_id>/repas/', RepasParType.as_view(), name='repas-par-type'),
]
