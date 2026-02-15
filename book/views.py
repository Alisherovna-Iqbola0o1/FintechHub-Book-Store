from rest_framework import generics
from .models import Book, Author
from .serializers import BookSerializer, AuthorSerializer

# Create your views here.

class AuthorListCreateAPIView(generics.ListCreateAPIView):
    queryset = Author.objects.all()
    serializer_class = AuthorSerializer

class BookListCreateAPIView(generics.ListCreateAPIView):
    queryset = Book.objects.all()
    serializer_class = BookSerializer
