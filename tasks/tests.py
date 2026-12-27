from django.test import TestCase
from django.urls import reverse

from .models import Todo


class TodoCrudTests(TestCase):
    """Exercise task creation, display, editing, completion, and deletion."""

    def setUp(self):
        """Create a reusable task so each test starts from known data."""
        self.task = Todo.objects.create(title="Original", description="Body")

    def test_list_empty_message(self):
        """The list should offer guidance when the database has no tasks."""
        Todo.objects.all().delete()
        resp = self.client.get(reverse("tasks:list"))
        self.assertContains(resp, "No tasks yet")

    def test_suggested_route_paths(self):
        """Named CRUD routes should generate the worksheet's exact paths."""
        self.assertEqual(reverse("tasks:list"), "/tasks/")
        self.assertEqual(reverse("tasks:create"), "/tasks/new/")
        self.assertEqual(reverse("tasks:detail", args=[42]), "/tasks/42/")
        self.assertEqual(reverse("tasks:update", args=[42]), "/tasks/42/edit/")
        self.assertEqual(reverse("tasks:delete", args=[42]), "/tasks/42/delete/")

    def test_create_valid_without_description(self):
        """A missing optional description should not prevent task creation."""
        resp = self.client.post(reverse("tasks:create"), {"title": "No desc"})
        self.assertRedirects(resp, reverse("tasks:list"))
        self.assertTrue(Todo.objects.filter(title="No desc", description="").exists())

    def test_create_rejects_whitespace_title(self):
        """Whitespace-only titles must fail validation without saving a row."""
        resp = self.client.post(reverse("tasks:create"), {"title": "   "})
        self.assertEqual(resp.status_code, 200)
        self.assertEqual(Todo.objects.count(), 1)

    def test_create_rejects_long_title(self):
        """Titles beyond the model's limit must be rejected."""
        resp = self.client.post(reverse("tasks:create"), {"title": "x" * 151})
        self.assertEqual(resp.status_code, 200)
        self.assertEqual(Todo.objects.count(), 1)

    def test_update_keeps_pk_and_toggles_completed(self):
        """Editing changes the existing row and honors checkbox omission."""
        url = reverse("tasks:update", args=[self.task.pk])
        self.client.post(url, {"title": "Edited", "description": "New", "completed": "on"})
        self.task.refresh_from_db()
        self.assertEqual((self.task.title, self.task.completed), ("Edited", True))
        self.client.post(url, {"title": "Edited", "description": "New"})
        self.task.refresh_from_db()
        self.assertFalse(self.task.completed)
        self.assertEqual(Todo.objects.count(), 1)

    def test_list_checkbox_toggles_completed(self):
        """The list checkbox can mark a task complete and incomplete again."""
        list_url = reverse("tasks:list")
        toggle_url = reverse("tasks:toggle_completed", args=[self.task.pk])
        self.assertContains(self.client.get(list_url), 'name="completed"')

        self.client.post(toggle_url, {"completed": "on"})
        self.task.refresh_from_db()
        self.assertTrue(self.task.completed)

        self.client.post(toggle_url, {})
        self.task.refresh_from_db()
        self.assertFalse(self.task.completed)

    def test_worksheet_crud_workflow(self):
        """Exercise the worksheet's create, read, update, and delete activities."""
        self.task.delete()

        # Create the worksheet's sample set, including one optional blank description.
        create_url = reverse("tasks:create")
        self.assertContains(self.client.get(create_url), 'name="csrfmiddlewaretoken"')
        for title, description in (
            ("Worksheet task one", ""),
            ("Worksheet task two", "Second task description"),
            ("Worksheet task three", "Third task description"),
        ):
            response = self.client.post(
                create_url, {"title": title, "description": description}
            )
            self.assertRedirects(response, reverse("tasks:list"))

        self.assertEqual(Todo.objects.count(), 3)
        first = Todo.objects.get(title="Worksheet task one")
        second = Todo.objects.get(title="Worksheet task two")
        self.assertEqual(first.description, "")
        self.assertFalse(first.completed)

        # Confirm the shared list and individual detail page expose stored values.
        list_response = self.client.get(reverse("tasks:list"))
        for title in ("Worksheet task one", "Worksheet task two", "Worksheet task three"):
            self.assertContains(list_response, title)
        detail_url = reverse("tasks:detail", args=[first.pk])
        self.assertContains(self.client.get(detail_url), first.title)

        # Edit the same database row, then mark it incomplete again without
        # submitting a checkbox value (the normal unchecked-browser behavior).
        original_pk = first.pk
        update_url = reverse("tasks:update", args=[first.pk])
        self.assertContains(self.client.get(update_url), 'name="csrfmiddlewaretoken"')
        response = self.client.post(
            update_url,
            {"title": "Edited worksheet task", "description": "Updated description", "completed": "on"},
        )
        self.assertRedirects(response, reverse("tasks:detail", args=[original_pk]))
        first.refresh_from_db()
        self.assertEqual(first.pk, original_pk)
        self.assertEqual(first.title, "Edited worksheet task")
        self.assertEqual(first.description, "Updated description")
        self.assertTrue(first.completed)
        self.client.post(
            update_url,
            {"title": "Edited worksheet task", "description": "Updated description"},
        )
        first.refresh_from_db()
        self.assertFalse(first.completed)
        self.assertEqual(Todo.objects.count(), 3)

        # Opening or cancelling deletion must preserve the task; confirmation
        # removes only the selected row and makes its detail URL return 404.
        delete_url = reverse("tasks:delete", args=[second.pk])
        confirmation = self.client.get(delete_url)
        self.assertContains(confirmation, second.title)
        self.assertContains(confirmation, 'name="csrfmiddlewaretoken"')
        self.assertContains(confirmation, reverse("tasks:detail", args=[second.pk]))
        self.assertEqual(Todo.objects.count(), 3)
        self.assertRedirects(self.client.post(delete_url), reverse("tasks:list"))
        self.assertEqual(Todo.objects.count(), 2)
        self.assertFalse(Todo.objects.filter(pk=second.pk).exists())
        self.assertEqual(
            self.client.get(reverse("tasks:detail", args=[second.pk])).status_code, 404
        )

    def test_delete_get_does_not_delete_post_does(self):
        """Opening the confirmation is safe; only submitting it deletes."""
        url = reverse("tasks:delete", args=[self.task.pk])
        self.assertEqual(self.client.get(url).status_code, 200)
        self.assertEqual(Todo.objects.count(), 1)
        self.assertRedirects(self.client.post(url), reverse("tasks:list"))
        self.assertEqual(Todo.objects.count(), 0)
        self.assertEqual(
            self.client.get(reverse("tasks:detail", args=[self.task.pk])).status_code, 404
        )

    def test_404s(self):
        """Unknown task IDs should not be mistaken for valid task pages."""
        for name in ("detail", "update", "delete"):
            self.assertEqual(self.client.get(reverse(f"tasks:{name}", args=[9999])).status_code, 404)
