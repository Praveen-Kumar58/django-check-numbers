"""
URL configuration for checknumbers project.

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
from django.urls import path
from app.views import *
urlpatterns = [
    path('admin/', admin.site.urls),
    path('prime_check/',prime_check,name='prime_check'),
    path('numbers/',numbers,name='numbers'),
    path('even_odd/',even_odd,name='even_odd'),
    path('palindrome/',palindrome,name='palindrome'),
    path('strong_number/',strong_number,name='strong_number'),
    path('perfect_number/',perfect_number,name='perfect_number'),
    path('harshad_number/',harshad_number,name='harshad_number'),
    path('armstrong/',armstrong,name='armstrong'),
    path('disarium/',disarium,name='disarium'),
    path('automorphic/',automorphic,name='automorphic'),
    path('emirp/',emirp,name='emirp'),
    path('abundant/',abundant,name='abundant'),
    path('deficient/',deficient,name='deficient'),
    
    
]
