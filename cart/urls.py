from django.urls import path
from .views import CartListCreateAPIView, CartItemListCreateAPIView

urlpatterns = [
    path('cart', CartListCreateAPIView.as_view()),
    path('items/', CartItemListCreateAPIView.as_view()),

    path('cart/<int:pk>/', CartListCreateAPIView.as_view()),
    path('items/<int:pk>/', CartItemListCreateAPIView.as_view()),
]
