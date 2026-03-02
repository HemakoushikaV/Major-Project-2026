from django.urls import path
from .views import cart_view, add_to_cart, increase_quantity, decrease_quantity, remove_from_cart

app_name = 'cart'


urlpatterns = [
    path('', cart_view, name='cart_view'),
    path('add/<int:product_id>/', add_to_cart, name='add_to_cart'),
    path('increase/<int:product_id>/',increase_quantity,name='increase'),
    path('decrease/<int:product_id>/',decrease_quantity,name='decrease'),
    path('remove/<int:product_id>/',remove_from_cart,name='remove'),
   
    
]