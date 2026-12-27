from django import forms

from .models import Todo


class TodoForm(forms.ModelForm):
    """Validate and render the editable fields of a task."""

    class Meta:
        model = Todo
        # Only user-editable fields are exposed; creation time is managed by
        # the model and must not be changed through a submitted form.
        fields = ["title", "description", "completed"]
        labels = {
            "title": "Title",
            "description": "Description",
            "completed": "Completed",
        }
        widgets = {
            "title": forms.TextInput(attrs={"maxlength": 150, "autofocus": True}),
            "description": forms.Textarea(attrs={"rows": 5}),
        }

    def clean_title(self):
        """Trim the title and reject values that are blank or too long."""
        title = (self.cleaned_data.get("title") or "").strip()
        if not title:
            raise forms.ValidationError("Title cannot be empty or contain only spaces.")
        # Validate on the server too; browser-side maxlength is not a security
        # or data-integrity boundary.
        if len(title) > 150:
            raise forms.ValidationError("Title must be 150 characters or fewer.")
        return title
