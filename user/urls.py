from django.urls import path
from .views import UserListCreateAPIView, FavoriteListCreateAPIView

urlpatterns = [
    path('user/', UserListCreateAPIView.as_view()),
    path('favorites/', FavoriteListCreateAPIView.as_view()),

    path('user/<int:pk>/', UserListCreateAPIView.as_view()),
    path('favorites/<int:pk>/', FavoriteListCreateAPIView.as_view()),
]
