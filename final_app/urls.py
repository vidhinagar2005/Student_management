from django.contrib import admin
from django.urls import path, include
from .import views
urlpatterns = [
    
    path('total_student/',views.index),
    path('add/',views.add_student),
    path('edit/<int:id>/',views.edit),
    path('delete/<int:id>/',views.delete_student),
    path('register/',views.register),
    path('login/',views.user_login),
    path('logout/',views.user_logout),
    path('',views.front),
    path('about_us/',views.about_us),
    path('nav/',views.nav),
    path('fees/',views.add_fees),
    path('show_fees/',views.show_fees)
]


