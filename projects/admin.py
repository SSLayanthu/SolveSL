from django.contrib import admin
from django.contrib import messages
from django.utils.translation import gettext_lazy as _
from .models import Project, Milestone
from challenges.models import Challenge


class MilestoneInline(admin.TabularInline):
    model = Milestone
    extra = 0


@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display = ("source_challenge", "status", "assigned_to", "created_at")
    list_filter = ("status",)
    inlines = [MilestoneInline]


@admin.action(description=_("Convert approved challenges to projects"))
def convert_to_projects(modeladmin, request, queryset):
    created = 0
    for challenge in queryset:
        if challenge.status == Challenge.ChallengeStatus.APPROVED and not hasattr(challenge, 'project'):
            Project.objects.create(source_challenge=challenge)
            created += 1
    if created:
        messages.success(request, _("Created %(count)d project(s).") % {"count": created})
    else:
        messages.info(request, _("No projects created. Ensure challenges are approved and not already converted."))


# Remove the duplicate Challenge admin registration
# The Challenge model is already registered in challenges/admin.py


@admin.register(Milestone)
class MilestoneAdmin(admin.ModelAdmin):
    list_display = ("project", "title", "status", "due_date")
    list_filter = ("status",)

# Register your models here.
