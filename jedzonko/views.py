from datetime import datetime

from django.shortcuts import render
from django.views import View
from django.http import HttpResponse


class EmptyHtml(View):
    def get(self, request, **kwargs):
        return HttpResponse("EMPTY HTML")


class IndexView(View):
    def get(self, request):
        ctx = {"actual_date": datetime.now()}
        return render(request, "index.html", ctx)


class RecipesView(View):
    def get(self, request):
        return render(request, "app-recipes.html")


class DashboardView(View):
    def get(self, request):
        return render(request, "dashboard.html")

