from django.contrib import admin
from .models import Genre, Movie

# Register your models here.

class MovieAdmin(admin.ModelAdmin):
    list_display = ['title', 'description', 'release_year']
    prepopulated_fields = {"slug": ('title',)}


class GenreAdmin(admin.ModelAdmin):
    prepopulated_fields = {"slug": ('name',)}


admin.site.register(Genre, GenreAdmin)
admin.site.register(Movie, MovieAdmin)