from django.test import TestCase
from django.urls import reverse
from projects.models import Project
from users.models import CustomUser


class ProjectTests(TestCase):

    def setUp(self):
        self.user = CustomUser.objects.create_user(
            username="tester", password="pass12345"
        )

    def test_dashboard_requires_login(self):
        response = self.client.get(reverse("dashboard"))
        self.assertEqual(response.status_code, 302)

    def test_logged_in_user_sees_dashboard(self):
        self.client.login(username="tester", password="pass12345")
        response = self.client.get(reverse("dashboard"))
        self.assertEqual(response.status_code, 200)

    def test_create_project_sets_owner(self):
        self.client.login(username="tester", password="pass12345")
        response = self.client.post(
            reverse("create_project"),
            {
                "name": "Test Project",
                "description": "desc",
            },
        )
        self.assertEqual(response.status_code, 302)
        project = Project.objects.first()
        self.assertEqual(project.owner, self.user)
