from django.urls import path
from app_005_views.views import *

urlpatterns = [
    path('testapi/', testAPIView.as_view(), name = 'testapi'),
    path('infoapi/', informationView.as_view(), name='infoapi'),
]
