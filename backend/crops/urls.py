from django.urls import path
from .views import crop_list, disease_list

urlpatterns = [
    path('', crop_list, name='crop-list'),
    path('diseases/', disease_list, name='disease-list'),
]