
from django.contrib import admin
from django.urls import path, include
from contacts import views
urlpatterns = [
    path('create_contact/', view=views.creat_contact, name='create_contact')
]
