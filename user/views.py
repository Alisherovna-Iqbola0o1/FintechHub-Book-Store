from rest_framework import generics
from .models import User, Favorite
from .serializers import UserSerializer, FavoriteSerializer

# Create your views here.

class UserListCreateAPIView(generics.ListCreateAPIView):
    queryset = User.objects.all()
    serializer_class = UserSerializer

class FavoriteListCreateAPIView(generics.ListCreateAPIView):
    queryset = Favorite.objects.all()
    serializer_class = FavoriteSerializer
