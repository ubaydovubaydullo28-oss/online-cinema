from django.shortcuts import render, get_object_or_404
from .models import Movie, Genre


def movie_list(request):
    movies = Movie.objects.all()

    return render(request, 'movie_list.html', {
        'movies': movies
    })


def movie_detail(request, slug):
    movie = get_object_or_404(Movie, slug=slug)

    return render(request, 'movie_detail.html', {
        'movie': movie
    })


def movies_by_genre(request, slug):
    genre = get_object_or_404(Genre, slug=slug)

    movies = Movie.objects.filter(genre=genre)

    return render(request, 'movies_by_genre.html', {
        'genre': genre,
        'movies': movies
    })