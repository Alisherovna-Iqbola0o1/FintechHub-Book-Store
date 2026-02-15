from django.urls import path
from .views import OrderListCreateAPIView

urlpatterns = [
    path('order/', OrderListCreateAPIView.as_view()),
    path('order/<int:pk>/', OrderListCreateAPIView.as_view()),
]
