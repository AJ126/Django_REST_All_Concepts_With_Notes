from django.shortcuts import render
from rest_framework import generics
from rest_framework import viewsets
from rest_framework.response import Response
from app_006_viewSet.models import *
from app_006_viewSet.serializers import *

# Create your views here.
class MyViewSet(viewsets.ViewSet):
    # Define the list, retrieve, create, update, partial_update, and destroy methods for the viewset
    def list(self, request):
        info = [{"name": "shiv", "age": 30}, {"name": "parvati", "age": 25}]
        return Response(info)
    # Retrieve a specific instance
    def retrieve(self, request, pk=None):
        info = {"name": "shiv", "age": 30}
        return Response(info)
    # Create a new instance
    def create(self, request):
            name = request.data.get('name')
            age = request.data.get('age')
            return Response({"message": f"Received data - Name: {name}, Age: {age}"})
    # Update an existing instance
    def update(self, request, pk=None):
        name = request.data.get('name')
        age = request.data.get('age')
        return Response({"message": f"Updated data - Name: {name}, Age: {age}"})
    # Partially update an existing instance
    def partial_update(self, request, pk=None):
        name = request.data.get('name')
        return Response({"message": f"Partially updated data - Name: {name}"})
    # Delete an existing instance
    def destroy(self, request, pk=None):
        return Response({"message": "Deleted data"})

# list of all records using ListAPIView
class MyListAPIView(generics.ListAPIView):
    queryset = myViewSetModel.objects.all()
    serializer_class = myViewSetModelSerializer

# list of all records using ListAPIView using search filter
class myListAPIViewWithSearchFilter(generics.ListAPIView):
    serializer_class = myViewSetModelSerializer
    def get_queryset(self):
        queryset = myViewSetModel.objects.all()
        name = self.request.GET.get('name')  # self.request.query_params.get('name', None)
        if name:
            queryset = queryset.filter(name=name)
        return queryset

# create a new record using CreateAPIView
class myCreateAPIView(generics.CreateAPIView):
    queryset = myViewSetModel.objects.all()
    serializer_class = myViewSetModelSerializer

# Retrieve record using RetrieveAPIView
class myRetrieveAPIView(generics.RetrieveAPIView):
    queryset = myViewSetModel.objects.all()
    serializer_class = myViewSetModelSerializer

# Update record using UpdateAPIView
class myUpdateAPIView(generics.UpdateAPIView):
    queryset = myViewSetModel.objects.all()
    serializer_class = myViewSetModelSerializer
    lookup_field = 'id'  # Use 'id' as the lookup field

# Delete record using DestroyAPIView
class myDestroyAPIView(generics.DestroyAPIView):
    queryset = myViewSetModel.objects.all()
    serializer_class = myViewSetModelSerializer
    lookup_field = 'id'  # Use 'id' as the lookup field

# list and create records using ListCreateAPIView
class myListCreateAPIView(generics.ListCreateAPIView):
    queryset = myViewSetModel.objects.all()
    serializer_class = myViewSetModelSerializer

# retrive and update records using RetrieveUpdateAPIView
class myRetrieveUpdateAPIView(generics.RetrieveUpdateAPIView):
    queryset = myViewSetModel.objects.all()
    serializer_class = myViewSetModelSerializer
    lookup_field = 'id'  # Use 'id' as the lookup field

# retrive and destroy records using RetrieveDestroyAPIView
class myRetrieveDestroyAPIView(generics.RetrieveDestroyAPIView):
    queryset = myViewSetModel.objects.all()
    serializer_class = myViewSetModelSerializer
    lookup_field = 'id'  # Use 'id' as the lookup field

# retrive, update and destroy records using RetrieveUpdateDestroyAPIView
class myRetrieveUpdateDestroyAPIView(generics.RetrieveUpdateDestroyAPIView):
    queryset = myViewSetModel.objects.all()
    serializer_class = myViewSetModelSerializer
    lookup_field = 'id'  # Use 'id' as the lookup field

# all CRUD operations using generic
class myGenericListCreateAPIView(generics.ListCreateAPIView):
    queryset = myViewSetModel.objects.all()
    serializer_class = myViewSetModelSerializer

class myGenericRetrieveUpdateDestroyAPIView(generics.RetrieveUpdateDestroyAPIView):
    queryset = myViewSetModel.objects.all()
    serializer_class = myViewSetModelSerializer
    lookup_field = 'id'  # Use 'id' as the lookup field

# Dynamic viewset using ModelViewSet
class MyDynamicViewSet(viewsets.ModelViewSet):
    queryset = myViewSetModel.objects.all()
    serializer_class = myViewSetModelSerializer
