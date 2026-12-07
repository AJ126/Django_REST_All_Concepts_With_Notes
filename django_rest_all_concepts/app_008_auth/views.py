from django.shortcuts import render
from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated
from rest_framework.authentication import TokenAuthentication, SessionAuthentication, BasicAuthentication
from rest_framework_simplejwt.authentication import JWTAuthentication
from app_007_mixins.models import *
from app_007_mixins.serializers import *
from app_008_auth.permissions import IsReadOnly
from app_008_auth.authentications import *

# Create your views here.
class MyAuthViewSet(viewsets.ModelViewSet):
    """
    A simple ViewSet for viewing and editing MyModel instances with authentication.
    """
    # Define your queryset and serializer_class here
    queryset = MyModel.objects.all()
    serializer_class = MyModelSerializer

    # Set the authentication and permission classes
    authentication_classes = [TokenAuthentication]
    permission_classes = [IsAuthenticated]

class MyReadOnlyViewSet(viewsets.ReadOnlyModelViewSet):
    """
    A simple ReadOnly ViewSet for viewing MyModel instances with read-only access.
    """
    queryset = MyModel.objects.all()
    serializer_class = MyModelSerializer

    # Set the authentication and permission classes
    authentication_classes = [TokenAuthentication]
    permission_classes = [IsReadOnly]

# JWT Authentication token views
class MyJWTAuthViewSet(viewsets.ModelViewSet):
    """
    A simple ViewSet for viewing and editing MyModel instances with JWT authentication.
    """
    queryset = MyModel.objects.all()
    serializer_class = MyModelSerializer

    # Set the authentication and permission classes
    authentication_classes = [JWTAuthentication]
    permission_classes = [IsAuthenticated]

class MyCustomAuthViewSet(viewsets.ModelViewSet):
    """
    A simple ViewSet for viewing and editing MyModel instances with custom authentication.
    """
    queryset = MyModel.objects.all()
    serializer_class = MyModelSerializer

    # Set the authentication and permission classes
    authentication_classes = [CustomAuthentication]
    permission_classes = [IsAuthenticated]


class MyBasicAuthViewSet(viewsets.ModelViewSet):
    """
    A simple ViewSet for viewing and editing MyModel instances with Basic authentication.
    """
    queryset = MyModel.objects.all()
    serializer_class = MyModelSerializer

    # Set the authentication and permission classes
    authentication_classes = [BasicAuthentication]
    permission_classes = [IsAuthenticated]

class MySessionAuthViewSet(viewsets.ModelViewSet):
    """
    A simple ViewSet for viewing and editing MyModel instances with Session authentication.
    """
    queryset = MyModel.objects.all()
    serializer_class = MyModelSerializer

    # Set the authentication and permission classes
    authentication_classes = [SessionAuthentication]
    permission_classes = [IsAuthenticated]