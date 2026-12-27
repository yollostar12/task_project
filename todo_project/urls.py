from django.contrib import admin
from django.urls import include, path
from django.views.generic import RedirectView

# Keep administrative pages separate, delegate task routes to the tasks app,
# and send the site root to the task list.
urlpatterns = [
    path("admin/", admin.site.urls),
    path("tasks/", include("tasks.urls")),
    path("", RedirectView.as_view(pattern_name="tasks:list", permanent=False)),
]
