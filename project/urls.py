"""
URL configuration for project project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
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
from django.urls import path,include
from firstapp.views import *

urlpatterns = [
    path('admin/', admin.site.urls),
    path('',home,name='home'),
    path('about/',about,name='about'),
    path('login/',login,name='login'),
    path('images/',images,name='images'),
    path("save_data", saveDataView, name="save_data"),
    path('indexView/',indexView,name='indexView'),
    path('delete_note',deleteView,name='deleteView'),
    path("delete_note/<int:id>",deleteView,name="deleteView"),
    path('edit_note',editView,name='editView'),
    path('edit_note/<int:id>',editView,name='editView')
]
