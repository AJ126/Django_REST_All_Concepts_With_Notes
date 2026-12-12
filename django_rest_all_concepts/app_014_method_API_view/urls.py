from django.urls import path
from app_014_method_API_view.views import *

urlpatterns = [
    path('getauthor', get_author, name = 'getauthor'),
    path('nameview', nameView, name='nameview')
]
