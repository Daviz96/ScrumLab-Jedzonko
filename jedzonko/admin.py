from django.contrib import admin
from .models import Recipe, Plan, DayName, RecipePlan

admin.site.register(Recipe)
admin.site.register(Plan)
admin.site.register(DayName)
admin.site.register(RecipePlan)
