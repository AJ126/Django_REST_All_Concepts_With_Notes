from django.shortcuts import render
from rest_framework import viewsets
from rest_framework.pagination import PageNumberPagination
from app_009_pagination.models import *
from app_009_pagination.serializers import *
from app_009_pagination.pagination import mypagination

# Create your views here.
class MyPagination(viewsets.ModelViewSet):
    queryset = MyPaginationModel.objects.all()
    serializer_class = MyPaginationModelSerializer
    pagination_class = PageNumberPagination  # Use the default pagination class


class MyCustomPaginationViewSet(viewsets.ModelViewSet):
    queryset = MyPaginationModel.objects.all()
    serializer_class = MyPaginationModelSerializer
    pagination_class = mypagination  # Use the custom pagination class