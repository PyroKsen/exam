from django.urls import path
from .views import order_list, OrderCreateView

app_name = 'orders'
urlpatterns = [
    path('', order_list, name = 'order_list'),
    path('create/', OrderCreateView.as_view(), name='order_create'),
]

