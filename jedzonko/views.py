from datetime import datetime
from random import shuffle

from django.shortcuts import render, redirect
from django.views import View
from jedzonko.models import Recipe, Plan, DayName, RecipePlan
from django.http import HttpResponse
from django.core.exceptions import ObjectDoesNotExist

from django.core.paginator import Paginator

import collections


class EmptyHtml(View):
    def get(self, request, **kwargs):
        return HttpResponse("EMPTY HTML")


class IndexView(View):
    def get(self, request):
        recipes = list(Recipe.objects.all())
        shuffle(recipes)
        ctx = {"actual_date": datetime.now(),
               "recipes": recipes[0:3]}

        return render(request, "index.html", ctx)


class RecipesView(View):
    def get(self, request):
        recipes_list = list(Recipe.objects.all().order_by("created").order_by("-votes").values())

        paginator = Paginator(recipes_list, 50)  # Show 50 recipes per page
        page = request.GET.get('page')
        recipes = paginator.get_page(page)
        return render(request, "app-recipes.html", context={"recipes": recipes})


class DashboardView(View):
    def get(self, request):
        amount_of_recipe = Recipe.objects.all().count()
        amount_of_plan = Plan.objects.all().count()
        if not amount_of_plan > 0:
            msg = "no plans"
            return render(request, "dashboard.html", context={"msg": msg})
        else:
            last_plan = Plan.objects.all().order_by("-id")[0]
            last_plan_days = []
            recipe_plan = list(RecipePlan.objects.filter(plan_id=last_plan))

            for elem in recipe_plan:
                if elem.day_name_id not in last_plan_days:
                    last_plan_days.append(elem.day_name_id)

            recipes_group_by_day = [[recipe for recipe in list(RecipePlan.objects.filter(plan_id=last_plan.id, day_name_id=day.id))] for day in last_plan_days]

            day_recipes = {last_plan_days[i]: recipes_group_by_day[i] for i in range(len(last_plan_days))}

            od = collections.OrderedDict(sorted(day_recipes.items(), key=lambda x: (x[0].day_name, x[-1])))

            cnx = {
                "amount_of_recipe": amount_of_recipe,
                "amount_of_plan": amount_of_plan,
                "last_plan": last_plan,
                "od": od
            }
            return render(request, "dashboard.html", cnx)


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
        new_recipe = Recipe.objects.create(name=name, ingredients=ingredients, description=description,
                                           preparation_time=time_to_preparation, name_description=name_description)
        return redirect("app-views-recipe-list")


class RecipeShow(View):
    def get(self, request, id):
        recipe = Recipe.objects.get(pk=id)
        return render(request, template_name='app-recipe-details.html', context={'recipe': [recipe]})

    def post(self, request, id):
        get_id_recipe = request.POST.get("id_recipe")
        result_voice = request.POST.get("voice")
        recipe = Recipe.objects.get(pk=get_id_recipe)
        if result_voice == "Polub przepis":
            recipe.votes += 1
            recipe.save()
        else:
            recipe.votes -= 1
            recipe.save()

        return redirect(f"/recipe/{recipe.id}")



class PlansView(View):
    def get(self, request):
        datasplan_list = list(Plan.objects.order_by('name'))
        # return render(request, "app-schedules.html", context={"datasplan":datasplan})
        p = Paginator(datasplan_list, 50)
        page = request.GET.get('page')
        plans = p.get_page(page)
        return render(request, "app-schedules.html", context={"plans": plans})


class PlanAdd(View):
    def get(self, request):
        return render(request, "app-add-schedules.html")

    def post(self, request):
        name = request.POST.get("name")
        description = request.POST.get("description")
        if not name:
            message = f"Wypełnij poprawnie wszystkie pola"
            return render(request, "app-add-schedules.html", {"message": message})
        if not description:
            message = f"Wypełnij poprawnie wszystkie pola"
            return render(request, "app-add-schedules.html", {"message": message})
        try:
            Plan.objects.get(name=name)
        except ObjectDoesNotExist:
            new_plan = Plan.objects.create(name=name, description=description)
            get_id_new_plan = Plan.objects.get(name=name)
            return redirect(f"/plan/{get_id_new_plan.id}")
        else:
            message = f"Plan juz istnieje"
            return render(request, "app-add-schedules.html", {"message": message})


class PlanAddRecipeView(View):
    def get(self, request):
        plans = list(Plan.objects.all())
        recipes = list(Recipe.objects.all())
        days = list(DayName.objects.all())
        return render(request, "app-schedules-meal-recipe.html",
                      context={"plans": plans, "recipes": recipes, "days": days})

    def post(self, request):

        plan_name = request.POST.get("plan_name")
        meal_name = request.POST.get("meal_name")
        order = request.POST.get("order")
        recipe_name = request.POST.get("recipe_name")
        day_name = request.POST.get("day_name")

        new_recipe_plan = RecipePlan.objects.create(meal_name=meal_name, order=order,
                                                    plan_id=Plan.objects.get(name=plan_name),
                                                    recipe_id=Recipe.objects.get(name=recipe_name),
                                                    day_name_id=DayName.objects.get(day_name=day_name))

        return redirect(f"/plan/{Plan.objects.get(name=plan_name).id}")


class PlanShow(View):
    def get(self, request, id):
        plan = Plan.objects.get(pk=id)
        recipe_plan = list(RecipePlan.objects.filter(plan_id=plan.id))
        days = []
        for elem in recipe_plan:
            if elem.day_name_id not in days:
                days.append(elem.day_name_id)

        recipes_group_by_day = [[recipe for recipe in list(RecipePlan.objects.filter(plan_id=plan.id, day_name_id=day.id))]for day in days]

        day_recipes = {days[i]: recipes_group_by_day[i] for i in range(len(days))}

        od = collections.OrderedDict(sorted(day_recipes.items(), key=lambda x: (x[0].day_name, x[-1])))

        return render(request, "app-details-schedules.html", context={"plan": plan, "od": od})

