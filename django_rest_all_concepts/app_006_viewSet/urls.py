from django.urls import include, path
from rest_framework import routers
from app_006_viewSet import views

# Create a router and register our viewsets with it.
router = routers.DefaultRouter()
# Register the viewset with the router
router.register(r'myviewset', views.MyViewSet, basename='myviewset')
router.register(r'mydynamicviewset', views.MyDynamicViewSet, basename='mydynamicviewset')
urlpatterns = [
    path('', include(router.urls)),
    path('mylistapiview/', views.MyListAPIView.as_view(), name='mylistapiview'),
    path('mylistapiviewwithsearchfilter/', views.myListAPIViewWithSearchFilter.as_view(), name='mylistapiviewwithsearchfilter'),
    path('mycreateapiview/', views.myCreateAPIView.as_view(), name='mycreateapiview'),
    path('myretrieveapiview/<int:pk>/', views.myRetrieveAPIView.as_view(), name='myretrieveapiview'),
    path('myupdateapiview/<int:id>/', views.myUpdateAPIView.as_view(), name='myupdateapiview'),
    path('mydestroyapiview/<int:id>/', views.myDestroyAPIView.as_view(), name='mydestroyapiview'),
    path('mylistcreateapiview/', views.myListCreateAPIView.as_view(), name='mylistcreateapiview'),
    path('myretrieveupdateapiview/<int:id>/', views.myRetrieveUpdateAPIView.as_view(), name='myretrieveupdateapiview'),
    path('myretrievedestroyapiview/<int:id>/', views.myRetrieveDestroyAPIView.as_view(), name='myretrievedestroyapiview'),
    path('myretrieveupdatedestroyapiview/<int:id>/', views.myRetrieveUpdateDestroyAPIView.as_view(), name='myretrieveupdatedestroyapiview'),
    path('myGenericListCreateAPIView/', views.myGenericListCreateAPIView.as_view(), name='myGenericListCreateAPIView'),
    path('myGenericRetrieveUpdateDestroyAPIView/<int:id>/', views.myGenericRetrieveUpdateDestroyAPIView.as_view(), name='myGenericRetrieveUpdateDestroyAPIView'),
]