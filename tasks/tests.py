from django.test import TestCase
from django.urls import reverse
from projects.models import Project
from tasks.models import Task
from users.models import CustomUser


class TaskPermissionTests(TestCase):

    def setUp(self):
        self.alice = CustomUser.objects.create_user(
            username="alice", password="testpass123"
        )
        self.bob = CustomUser.objects.create_user(
            username="bob", password="testpass123"
        )
        self.alice_project = Project.objects.create(
            name="Alice's Project", owner=self.alice
        )
        self.alice_task = Task.objects.create(
            title="Alice Task", project=self.alice_project
        )

    def test_owner_can_mark_task_done(self):
        self.client.login(username="alice", password="testpass123")
        url = reverse("mark_task_done", args=[self.alice_task.pk])
        response = self.client.get(url)
        self.assertEqual(response.status_code, 302)  # redirect
        self.alice_task.refresh_from_db()
        self.assertEqual(self.alice_task.status, "DONE")

    def test_other_user_cannot_mark_task_done(self):
        self.client.login(username="bob", password="testpass123")
        url = reverse("mark_task_done", args=[self.alice_task.pk])
        response = self.client.get(url)
        self.assertEqual(response.status_code, 404)  # get_object_or_404 blocks Bob

    def test_task_status_default_is_todo(self):
        self.assertEqual(self.alice_task.status, "TODO")
