from django.urls import path, include
from rest_framework import routers
from app_011_nested_serializers import views

router = routers.DefaultRouter()

urlpatterns = [
    path('authors/', views.authorList.as_view(), name='author-list'),
    path('authors/<int:pk>/', views.authorDetail.as_view(), name='author-detail'),
    path('books/', views.bookList.as_view(), name='book-list'),
    path('books/<int:pk>/', views.bookDetail.as_view(), name='book-detail')
]
