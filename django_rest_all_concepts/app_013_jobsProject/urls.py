from django.urls import path
from app_013_jobsProject.views import *

urlpatterns = [
     path('jobindex/', index, name='home'),
    path('hydjobs/', hydjobs1, name='hydjobs'),
    path('blorejobs/', blorejobs, name='blorejobs'),
    path('punejobs/', punejobs, name='punejobs'),
    path('chennaijobs/', chennaijobs, name='chennaijobs'),
]
