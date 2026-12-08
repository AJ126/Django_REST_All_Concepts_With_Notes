from django.shortcuts import render
from rest_framework import generics
from app_011_nested_serializers.models import *
from app_011_nested_serializers.serializers import *
# Create your views here.

class authorList(generics.ListCreateAPIView):
    queryset = author.objects.all()
    serializer_class = authorSerializer

class authorDetail(generics.RetrieveUpdateDestroyAPIView):
    queryset = author.objects.all()
    serializer_class = authorSerializer

class bookList(generics.ListCreateAPIView):
    queryset = book.objects.all()
    serializer_class = bookSerializer

class bookDetail(generics.RetrieveUpdateDestroyAPIView):
    queryset = book.objects.all()
    serializer_class = bookSerializer
