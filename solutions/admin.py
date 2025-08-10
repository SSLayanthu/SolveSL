from django.contrib import admin
from .models import Solution


@admin.register(Solution)
class SolutionAdmin(admin.ModelAdmin):
    list_display = ("challenge", "author", "votes", "status", "created_at")
    list_filter = ("status",)
    search_fields = ("challenge__title", "author__username")

# Register your models here.
