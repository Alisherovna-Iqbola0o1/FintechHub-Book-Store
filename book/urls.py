from django.urls import path
from .views import BookListCreateAPIView, AuthorListCreateAPIView

urlpatterns = [
    path('authors/', AuthorListCreateAPIView.as_view()),
    path('books/', BookListCreateAPIView.as_view()),

    path('authors/<int:pk>/', AuthorListCreateAPIView.as_view()),
    path('books/<int:pk>/', BookListCreateAPIView.as_view()),
]
