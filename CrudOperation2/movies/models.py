from django.db import models

GENRES = [
    ('ACTION', 'Action'),
    ('COMEDY', 'Comedy'),
    ('DRAMA', 'Drama'),
    ('HORROR', 'Horror'),
    ('ROMANCE', 'Romance'),
]

class Movie(models.Model):
    title = models.CharField(max_length=200)
    genre = models.CharField(max_length=20, choices=GENRES)
    release_year = models.IntegerField()
    description = models.TextField(blank=True)

    def __str__(self):
        return self.title