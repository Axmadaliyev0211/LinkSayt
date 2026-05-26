from django.db import models


class LinkBio(models.Model):
    title = models.CharField(max_length=255)
    url = models.URLField()
    order = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return self.title


class  Content(models.Model):
    title = models.CharField(max_length=255)
    description = models.TextField(blank=True, null=True)
    poster = models.ImageField(upload_to='main/images/', blank=True, null=True)
    year = models.PositiveIntegerField(blank=True, null=True)
    genres = models.CharField(max_length=255)
    trailer = models.FileField(upload_to='main/trailers/', blank=True, null=True)
    views = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return self.title