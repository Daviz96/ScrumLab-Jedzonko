from django.db import models
from django.utils import timezone


class Recipe(models.Model):
    id = models.BigAutoField(primary_key=True)
    name = models.CharField(max_length=255, unique=True)
    ingredients = models.TextField()
    description = models.TextField()
    created = models.DateField(default=timezone.now)
    updated = models.DateField(default=timezone.now)
    preparation_time = models.IntegerField()
    votes = models.IntegerField(default=0)
    name_description = models.TextField()


class Plan(models.Model):
    id = models.BigAutoField(primary_key=True)
    name = models.CharField(max_length=255, unique=True)
    description = models.TextField()
    created = models.DateField(default=timezone.now)
    recipes = models.ManyToManyField(Recipe, through="RecipePlan")  # added many to many field


class DayName(models.Model):

    DAYS = (
        (1, 'Poniedziałek'),
        (2, 'Wtorek'),
        (3, 'Środa'),
        (4, 'Czwartek'),
        (5, 'Piątek'),
        (6, 'Sobota'),
        (7, 'Niedziela')
    )

    id = models.BigAutoField(primary_key=True)
    day_name = models.SmallIntegerField(choices=DAYS)
    order = models.IntegerField(unique=True)

    def __str__(self):
        return self.get_day_name_display()


class RecipePlan (models.Model):
    id = models.BigAutoField(primary_key=True)
    meal_name = models.CharField(max_length=255)
    order = models.IntegerField()
    day_name_id = models.ForeignKey(DayName, on_delete=models.CASCADE)
    plan_id = models.ForeignKey(Plan, on_delete=models.CASCADE)
    recipe_id = models.ForeignKey(Recipe, on_delete=models.CASCADE)
