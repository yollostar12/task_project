from django.db import models
from django.urls import reverse


class Todo(models.Model):
    """A single task displayed and managed by the Todo application."""

    # The title is required and constrained to match the form's user-facing
    # maximum length.
    title = models.CharField(max_length=150)
    # Descriptions are optional; blank text is stored when none is provided.
    description = models.TextField(blank=True)
    # New tasks start incomplete and can be marked complete from the list.
    completed = models.BooleanField(default=False)
    # Django sets this once when the row is first inserted.
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        # Newest first; pk breaks ties so the order is always deterministic.
        ordering = ["-created_at", "-pk"]

    def __str__(self):
        """Use the human-readable task title in admin and debugging output."""
        return self.title

    def get_absolute_url(self):
        """Return the detail page URL used by Django model conventions."""
        return reverse("tasks:detail", kwargs={"pk": self.pk})
