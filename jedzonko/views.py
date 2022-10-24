from datetime import datetime
from random import shuffle

from django.shortcuts import render
from .models import Receipe
from django.shortcuts import render, redirect
from django.views import View
from jedzonko.models import Receipe, Plan
from django.http import HttpResponse


class EmptyHtml(View):
    def get(self, request, **kwargs):
        return HttpResponse("EMPTY HTML")


class IndexView(View):
    def get(self, request):
        recipes = list(Receipe.objects.all())
        shuffle(recipes)
        ctx = {"actual_date": datetime.now(),
               "recipes": recipes[0:3]}

        return render(request, "index.html", ctx)


class RecipesView(View):
    def get(self, request):
        recipes = list(Receipe.objects.all())
        recipesSortedByVotesAndDate = sorted(recipes, key=lambda recipe: (-recipe.votes, recipe.created))
        return render(request, "app-recipes.html", context={"recipesSortedByVotesAndDate": recipesSortedByVotesAndDate})


class DashboardView(View):
    def get(self, request):
        amount_of_recipe = Receipe.objects.all().count()
        amount_of_plan = Plan.objects.all().count()
        return render(request, "dashboard.html", context={"amount_of_recipe": amount_of_recipe, "amount_of_plan": amount_of_plan})


class RecipeAdd(View):
    def get(self, request):
        return render(request, "app-add-recipe.html")

    def post(self, request):
        name = request.POST.get("name")
        ingredients = request.POST.get("ingredients")
        description = request.POST.get("description")
        preparation_time = request.POST.get("preparation_time")
        name_description = request.POST.get("name_description")


        if not name:
            message = f"Wypełnij poprawnie wszystkie pola"
            return render(request, "app-add-recipe.html", {"message": message})
        if not ingredients:
            message = f"Wypełnij poprawnie wszystkie pola"
            return render(request, "app-add-recipe.html", {"message": message})
        if not description:
            message = f"Wypełnij poprawnie wszystkie pola"
            return render(request, "app-add-recipe.html", {"message": message})
        if not preparation_time:
            message = f"Wypełnij poprawnie wszystkie pola"
            return render(request, "app-add-recipe.html", {"message": message})
        if not name_description:
            message = f"Wypełnij poprawnie wszystkie pola"
            return render(request, "app-add-recipe.html", {"message": message})

        time_to_preparation = int(preparation_time)
        new_recipe = Receipe.objects.create(name=name, ingredients=ingredients, description=description, preparation_time=time_to_preparation, name_description=name_description)
        return redirect("app-views-recipe-list")

class RecipeShow(View):
    def get(self, request, id):
        recipe = Receipe.objects.get(pk=id)
        return render(request, template_name='app-recipe-details.html', context={'recipe': [recipe]})