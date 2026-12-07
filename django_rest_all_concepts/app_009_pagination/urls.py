from django.urls import include, path
from app_009_pagination.views import *
from rest_framework import routers
router = routers.DefaultRouter()
router.register(r'pagination', MyPagination, basename='pagination')
router.register(r'custompagination', MyCustomPaginationViewSet, basename='custompagination')

urlpatterns = [
    path('', include(router.urls)),
]