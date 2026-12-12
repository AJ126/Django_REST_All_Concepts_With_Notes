"""
URL configuration for django_rest_all_concepts project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.1/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import include, path
from rest_framework.authtoken import views as auth_views
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView, TokenVerifyView
from drf_yasg.views import get_schema_view
from drf_yasg import openapi
from rest_framework import permissions

schema_view = get_schema_view(
   openapi.Info( title="APIs", default_version='v1', description="Test API", ), public=True, permission_classes=(permissions.AllowAny,), )


urlpatterns = [
    path('admin/', admin.site.urls),
    path('apiauth/', include('rest_framework.urls')),
    path('api-token-auth/', auth_views.obtain_auth_token, name='api_token_auth'),
    path('api/token/', TokenObtainPairView.as_view()),
	path('api/token/refresh/', TokenRefreshView.as_view()),
	path('api/token/verify/', TokenVerifyView.as_view()),
    path('swagger/', schema_view.with_ui('swagger', cache_timeout=0), name='swagger'),
	path('readDoc/', schema_view.with_ui('redoc', cache_timeout=0), name='readDoc'),
    path('firstapi/', include('app_001_fisrt.urls')),
    path('mixinsapi/', include('app_002_mixins.urls')),
    path('serializationapi/', include('app_003_serialization.urls')),
    path('modelserializationapi/', include('app_004_modelSerialization.urls')),
    path('viewsapi/', include('app_005_views.urls')),
    path('viewsetapi/', include('app_006_viewSet.urls')),
    path('mixinsapi/', include('app_007_mixins.urls')),
    path('authapi/', include('app_008_auth.urls')),
    path('paginationapi/', include('app_009_pagination.urls')),
    path('filteringapi/', include('app_010_filtering.urls')),
    path('nestedserializersapi/', include('app_011_nested_serializers.urls')),
    path('thirdpartyapi/', include('app_012_third_party_API.urls')),
    path('jobapi/', include('app_013_jobsProject.urls')),
    path('methodapi/', include('app_014_method_API_view.urls'))
]
