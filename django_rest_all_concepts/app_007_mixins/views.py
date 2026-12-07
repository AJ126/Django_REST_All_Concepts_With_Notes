from django.shortcuts import render
from rest_framework import mixins, generics
from rest_framework import viewsets
from app_007_mixins.models import *
from app_007_mixins.serializers import *


# Create your views here.
class MyListCreateAPIView(mixins.CreateModelMixin, generics.ListAPIView):
    """
    This view provides a list of all objects and allows creating new objects.
    """
    # Define your queryset and serializer_class here
    queryset = MyModel.objects.all()
    serializer_class = MyModelSerializer

    def post(self, request, *args, **kwargs):
        return self.create(request, *args, **kwargs)

class MyRetrieveUpdateDestroyAPIView(mixins.UpdateModelMixin, mixins.DestroyModelMixin, generics.RetrieveAPIView):
    """
    This view provides retrieve, update, and delete functionality for a single object.
    """
    # Define your queryset and serializer_class here
    queryset = MyModel.objects.all()
    serializer_class = MyModelSerializer

    def get(self, request, *args, **kwargs):
        return self.retrieve(request, *args, **kwargs)

    def put(self, request, *args, **kwargs):
        return self.update(request, *args, **kwargs)

    def patch(self, request, *args, **kwargs):
        return self.partial_update(request, *args, **kwargs)

    def delete(self, request, *args, **kwargs):
        return self.destroy(request, *args, **kwargs)

# Demo view for ModelViewSet
class MyModelViewSet(viewsets.ModelViewSet):
    """
    A simple ViewSet for viewing and editing MyModel instances.
    """
    queryset = MyModel.objects.all()
    serializer_class = MyModelSerializer
    