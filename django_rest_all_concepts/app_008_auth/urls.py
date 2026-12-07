from django.urls import include, path
from app_008_auth import views
from rest_framework import routers

router = routers.DefaultRouter()
router.register(r'myauthviewset', views.MyAuthViewSet, basename='myauthviewset')
router.register(r'myreadonlyviewset', views.MyReadOnlyViewSet, basename='myreadonlyviewset')
router.register(r'myjwtauthviewset', views.MyJWTAuthViewSet, basename='myjwtauthviewset')
router.register(r'mycustomauthviewset', views.MyCustomAuthViewSet, basename='mycustomauthviewset')
router.register(r'mybasicauthviewset', views.MyBasicAuthViewSet, basename='mybasicauthviewset')
router.register(r'mysessionauthviewset', views.MySessionAuthViewSet, basename='mysessionauthviewset')
urlpatterns = [
    path('', include(router.urls)),
]