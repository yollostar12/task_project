from django.apps import AppConfig


class TasksConfig(AppConfig):
    """Default Django configuration for the task-management app."""

    # Keep generated model primary keys consistent with the project settings.
    default_auto_field = "django.db.models.BigAutoField"
    name = "tasks"
