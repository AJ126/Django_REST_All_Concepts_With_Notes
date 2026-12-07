from django.urls import path, include
from rest_framework import routers
from app_010_filtering.views import *

router = routers.DefaultRouter()
# router.register(r'mymodelview', MyModelViewSet, basename='mymodelview')
urlpatterns = [
    path('mymodelview/', MyModelViewSet.as_view(), name='mymodelview'),
    path('mysearchfilter/', MySearchFilterViewSet.as_view(), name='mysearchfilter'),
]