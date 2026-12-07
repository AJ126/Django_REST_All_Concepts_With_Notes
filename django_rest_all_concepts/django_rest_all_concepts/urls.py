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

urlpatterns = [
    path('admin/', admin.site.urls),
    path('apiauth/', include('rest_framework.urls')),
    path('firstapi/', include('app_001_fisrt.urls')),
    path('mixinsapi/', include('app_002_mixins.urls')),
    path('serializationapi/', include('app_003_serialization.urls')),
    path('modelserializationapi/', include('app_004_modelSerialization.urls')),
    path('viewsapi/', include('app_005_views.urls')),
    path('viewsetapi/', include('app_006_viewSet.urls')),
    path('mixinsapi/', include('app_007_mixins.urls')),
]
