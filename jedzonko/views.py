from datetime import datetime
from random import shuffle

from django.shortcuts import render
from django.views import View
from jedzonko.models import Receipe


class IndexView(View):
    def get(self, request):
        recipes = list(Receipe.objects.all())
        shuffle(recipes)
        ctx = {"actual_date": datetime.now(),
               "recipes": recipes[0:3]}

        return render(request, "index.html", ctx)


class RecipesView(View):
    def get(self, request):
        return render(request, "app-recipes.html")


class DashboardView(View):
    def get(self, request):
        return render(request, "dashboard.html")
