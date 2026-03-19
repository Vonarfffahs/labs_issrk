"""
URL configuration for lab6 project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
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
from telemetry import views

urlpatterns = [
    path('polls/', include('polls.urls')),
    path('admin/', admin.site.urls),
    path('', views.dashboard, name='dashboard'),
    path('api/gps/', views.test_gps, name='api_gps'),
    path('api/azimuth/', views.test_azimuth, name='api_azimuth'),
    path('api/connect/', views.connect, name='api_connect'),
    path('api/disconnect/', views.disconnect, name='api_disconnect'),
]
