from django.db import models

# Create your models here.


# class Genre(models.Model):
#     name = models.CharField(max_length=25)
#     slug = models.SlugField(unique=True, null=True, blank=True)
    
#     def __str__(self):
#         return self.name
    
# class Movies(models.Model):
#     title = models.CharField(max_length=25)
#     slug = models.SlugField(unique=True)
#     description = models.TextField()
#     poster = models.ImageField(upload_to='poster', null=True, blank=True)
#     release_year = models.DateField()
#     genre = models.ForeignKey(Genre, on_delete=models.CASCADE, null=True, blank=True)
#     rating = models.IntegerField()
#     created_at = models.DateTimeField(auto_now_add=True)
    
#     def __str__(self):
#         return self.title
    
    

class Genre(models.Model):
    name = models.CharField(max_length=100)
    slug = models.SlugField(unique=True)

    def __str__(self):
        return self.name


class Movie(models.Model):
    title = models.CharField(max_length=200)
    slug = models.SlugField(unique=True)
    description = models.TextField()
    poster = models.ImageField(upload_to='movies/')
    release_year = models.IntegerField()
    genre = models.ForeignKey(Genre, on_delete=models.CASCADE)
    rating = models.FloatField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title