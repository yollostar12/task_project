from django.contrib import messages
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST

from .forms import TodoForm
from .models import Todo


def task_list(request):
    """Render all tasks using the stable ordering declared on the model."""
    tasks = Todo.objects.all()  # ordering comes from Meta.ordering
    return render(request, "tasks/task_list.html", {"tasks": tasks})


@require_POST
def task_toggle_completed(request, pk):
    """Set completion from the list checkbox and return to the task list.

    An unchecked HTML checkbox is omitted from POST data, so its absence
    represents the incomplete state.
    """
    task = get_object_or_404(Todo, pk=pk)
    task.completed = request.POST.get("completed") == "on"
    # Update only the status field; preserve other task data and avoid writing
    # unrelated fields for this small action.
    task.save(update_fields=["completed"])
    return redirect("tasks:list")


def task_detail(request, pk):
    """Show one task, returning a 404 response when its ID does not exist."""
    task = get_object_or_404(Todo, pk=pk)
    return render(request, "tasks/task_detail.html", {"task": task})


def task_create(request):
    """Validate and save a new task submitted from the task form."""
    if request.method == "POST":
        form = TodoForm(request.POST)
        if form.is_valid():
            task = form.save()
            messages.success(request, f"Task “{task.title}” was created.")
            return redirect("tasks:list")
    else:
        form = TodoForm()
    return render(request, "tasks/task_form.html", {"form": form, "heading": "New task"})


def task_update(request, pk):
    """Edit an existing task without creating a replacement database row."""
    task = get_object_or_404(Todo, pk=pk)
    if request.method == "POST":
        form = TodoForm(request.POST, instance=task)  # same instance => UPDATE, not INSERT
        if form.is_valid():
            form.save()
            messages.success(request, f"Task “{task.title}” was updated.")
            return redirect("tasks:detail", pk=task.pk)
    else:
        form = TodoForm(instance=task)
    return render(
        request,
        "tasks/task_form.html",
        {"form": form, "task": task, "heading": "Edit task"},
    )


def task_delete(request, pk):
    """Display a confirmation page and delete only after a POST submission."""
    task = get_object_or_404(Todo, pk=pk)
    if request.method == "POST":
        title = task.title
        task.delete()
        messages.success(request, f"Task “{title}” was deleted.")
        return redirect("tasks:list")
    # GET only shows the confirmation page; nothing is removed.
    return render(request, "tasks/task_confirm_delete.html", {"task": task})
