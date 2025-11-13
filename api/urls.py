from django.urls import path 
from  .views import *


urlpatterns = [
    path('posts/', post_list_create, name='post_list_create'),
    path('posts/<int:pk>/', post_detail, name='post_detail')
]
