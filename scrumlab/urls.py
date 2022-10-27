"""scrumlab URL Configuration

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/2.1/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path

from jedzonko.views import IndexView, RecipesView, DashboardView, EmptyHtml, RecipeAdd, RecipeShow, PlansView, PlanAdd, PlanAddRecipeView, PlanDetailsView



urlpatterns = [
    path('admin/', admin.site.urls),
    path('', IndexView.as_view()),
    path('main/', DashboardView.as_view(), name='dashboard'),
    path('recipe/<int:id>/', RecipeShow.as_view(), name='details_recipe'),
    path('recipe/list/', RecipesView.as_view(), name='app-views-recipe-list'),
    path('recipe/add/', RecipeAdd.as_view(), name='add_recipe'),
    path('recipe/modify/<int:id>/', EmptyHtml.as_view()),
    path('plan/<int:id>/', PlanDetailsView.as_view(), name='details_plan'),
    path('plan/add/', PlanAdd.as_view(), name='add_plan'),
    path('plan/add-recipe/', PlanAddRecipeView.as_view(), name='plan-add-recipe-view'),
    path('plan/list/', PlansView.as_view()),
]
