from django.urls import path
from app_012_third_party_API.views import *

urlpatterns = [
    path('getData', getData, name='getData',)
]
