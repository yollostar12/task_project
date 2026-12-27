from django.contrib import admin

from .models import Todo


@admin.register(Todo)
class TodoAdmin(admin.ModelAdmin):
    """Expose useful task fields and filters in Django's admin interface."""

    # Show status and creation time at a glance, filter by completion, and
    # allow staff to search both the title and description.
    list_display = ("title", "completed", "created_at")
    list_filter = ("completed",)
    search_fields = ("title", "description")
