from django.urls import path

from . import views

app_name = "tasks"

# Put the more specific completion route before the generic task-detail route.
urlpatterns = [
    path("", views.task_list, name="list"),
    path("new/", views.task_create, name="create"),
    path("<int:pk>/toggle-completed/", views.task_toggle_completed, name="toggle_completed"),
    path("<int:pk>/", views.task_detail, name="detail"),
    path("<int:pk>/edit/", views.task_update, name="update"),
    path("<int:pk>/delete/", views.task_delete, name="delete"),
]
