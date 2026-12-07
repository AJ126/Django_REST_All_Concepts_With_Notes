from django.shortcuts import render
from rest_framework import generics
from app_009_pagination.models import *
from app_009_pagination.serializers import MyPaginationModelSerializer
# Create your views here.
class MyModelViewSet(generics.ListAPIView):
    # queryset = MyPaginationModel.objects.all()
    serializer_class = MyPaginationModelSerializer

    def get_queryset(self):
        queryset = MyPaginationModel.objects.all()
        name = self.request.GET.get('name') or self.request.query_params.get('name', None)
        if name is not None:
            queryset = queryset.filter(name=name)
        return queryset

# search filter
class MySearchFilterViewSet(generics.ListAPIView):
    queryset = MyPaginationModel.objects.all()
    serializer_class = MyPaginationModelSerializer
    search_fields = ['name', 'description']  # Specify the fields to search on
    ordering_fields = ['name', 'description']  # Specify the fields to order by