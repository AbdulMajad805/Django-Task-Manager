from django.contrib import admin
from .models import Task


# Register your models here.
@admin.register(Task)
class TaskAdmin(admin.ModelAdmin):
    list_display = ("title", "project", "status", "due_date")
    list_filter = ("status", "due_date", "project")
    search_fields = ("title", "description")
    ordering = ("due_date",)
    list_editable = ("status",)  # edit status directly from the list page!
