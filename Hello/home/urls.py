from django.contrib import admin
from django.urls import path
from home import views

urlpatterns = [
    path("", views.home, name ="home"),
    path("home", views.home, name ="home"),
    path('about', views.about, name ="about"),
    path('services', views.services, name ="services"),
    path('services/kulfi', views.kulfi, name ="kulfi"),
    path('services/softy', views.softy, name ="softy"),
    path('services/specials', views.specials, name ="specials"),
    path('contact', views.contact, name ="contact"),
    
]
