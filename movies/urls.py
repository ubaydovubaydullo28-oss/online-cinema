from django.urls import  path

from .views import *

urlpatterns = [
    path('', movie_list, name='movie_list'),
    path('movie/<slug:slug>/', movie_detail, name='movie_detail'),
    path('genre/<slug:slug>/', movies_by_genre, name='movies_by_genre'),
]