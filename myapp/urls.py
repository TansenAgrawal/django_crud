from django.contrib import admin
from django.urls import path
from . import views

urlpatterns = [
    path('',views.home,name="home"),
    path('about',views.about,name="about"),
    path('contact',views.contact,name="contact"),
    path('delete/<int:id>', views.delete, name='delete'),
    path('update/<int:id>', views.update_member, name='update'),
]