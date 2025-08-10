from django.contrib import admin
from .models import Challenge


@admin.register(Challenge)
class ChallengeAdmin(admin.ModelAdmin):
    list_display = ("title", "status", "is_anonymous", "created_by", "created_at")
    list_filter = ("status", "is_anonymous", "category")
    search_fields = ("title", "description", "tags")

# Register your models here.
