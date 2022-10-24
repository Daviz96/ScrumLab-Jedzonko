from django.db import models
from django.utils import timezone



class Receipe(models.Model):
    id = models.BigAutoField(primary_key=True)
    name = models.CharField(max_length=255)
    ingredients = models.TextField()
    description = models.TextField()
    created = models.DateField(default=timezone.now)
    updated = models.DateField(default=timezone.now)
    preparation_time = models.IntegerField()
    votes = models.IntegerField(default=0)
    name_description = models.TextField()


class Plan(models.Model):
    id = models.BigAutoField(primary_key=True)
    name = models.CharField(max_length=255)
    description = models.TextField()
    created = models.DateField(default=timezone.now)


class DayName(models.Model):
    id = models.BigAutoField(primary_key=True)
    day_name = models.CharField(max_length=16)
    order = models.IntegerField()


class RecipePlan(models.Model):
    id = models.BigAutoField(primary_key=True)
    meal_name = models.CharField(max_length=255)
    order = models.IntegerField()
    day_name_id = models.ForeignKey(DayName, on_delete=models.CASCADE)
    plan_id = models.ForeignKey(Plan, on_delete=models.CASCADE)
    recipe_id = models.ForeignKey(Receipe, on_delete=models.CASCADE)



