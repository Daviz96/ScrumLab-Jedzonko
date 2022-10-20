from django.db import models
import datetime


class Receipe(models.Model):
    id = models.BigAutoField(primary_key=True)
    name = models.CharField(max_length=255)
    ingredients = models.TextField()
    description = models.TextField()
    created = models.DateField(default=datetime.datetime.now())
    updated = models.DateField(default=datetime.datetime.now())
    preparation_time = models.IntegerField()
    votes = models.IntegerField(default=0)

