from django.urls import path
from app_007_mixins import views
from rest_framework import routers

router = routers.DefaultRouter()
router.register(r'myModel', views.MyModelViewSet, basename='myModel')

urlpatterns = [
    path('myListCreateAPIView/', views.MyListCreateAPIView.as_view(), name='myListCreateAPIView'),
    path('myRetrieveUpdateDestroyAPIView/<int:pk>/', views.MyRetrieveUpdateDestroyAPIView.as_view(), name='myRetrieveUpdateDestroyAPIView'),
] + router.urls