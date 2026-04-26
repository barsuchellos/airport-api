from django.test import TestCase
from django.urls import reverse
from rest_framework.test import APIClient

from airport.factories import CrewFactory
from user.factory import UserFactory


class CrewNoAuthTest(TestCase):
    def setUp(self):
        self.client = APIClient()
        self.crew = CrewFactory()
        self.list_url = reverse("airport:crew-list")
        self.detail_url = reverse("airport:crew-detail", args=[self.crew.id])

    def test_get_crew_list_returns_401(self):
        response = self.client.get(self.list_url)
        assert response.status_code == 401

    def test_get_crew_retrieve_returns_401(self):
        response = self.client.get(self.detail_url)
        assert response.status_code == 401

    def test_post_crew_returns_401(self):
        response = self.client.post(self.list_url)
        assert response.status_code == 401

    def test_put_crew_returns_401(self):
        response = self.client.put(self.detail_url)
        assert response.status_code == 401

    def test_patch_crew_returns_401(self):
        response = self.client.patch(self.detail_url)
        assert response.status_code == 401

    def test_delete_crew_returns_401(self):
        response = self.client.delete(self.detail_url)
        assert response.status_code == 401


class CrewAuthUserTest(TestCase):
    def setUp(self):
        self.client = APIClient()
        self.client.force_authenticate(user=UserFactory())
        self.crew = CrewFactory()
        self.list_url = reverse("airport:crew-list")
        self.detail_url = reverse("airport:crew-detail", args=[self.crew.id])

    def test_get_crew_list_returns_200(self):
        response = self.client.get(self.list_url)
        assert response.status_code == 200

    def test_get_crew_retrieve_returns_200(self):
        response = self.client.get(self.detail_url)
        assert response.status_code == 200

    def test_post_crew_returns_403(self):
        response = self.client.post(self.list_url)
        assert response.status_code == 403

    def test_put_crew_returns_403(self):
        response = self.client.put(self.detail_url)
        assert response.status_code == 403

    def test_patch_crew_returns_403(self):
        response = self.client.patch(self.detail_url)
        assert response.status_code == 403

    def test_delete_crew_returns_403(self):
        response = self.client.delete(self.detail_url)
        assert response.status_code == 403


class CrewAdminUserTest(TestCase):
    def setUp(self):
        self.client = APIClient()
        self.admin = UserFactory(is_staff=True)
        self.client.force_authenticate(user=self.admin)
        self.crew = CrewFactory()
        self.list_url = reverse("airport:crew-list")
        self.detail_url = reverse("airport:crew-detail", args=[self.crew.id])

    def test_get_crew_list_returns_200(self):
        response = self.client.get(self.list_url)
        assert response.status_code == 200

    def test_post_crew_returns_201(self):
        payload = {"first_name": "John", "last_name": "Doe"}
        response = self.client.post(self.list_url, payload)
        assert response.status_code == 201

    def test_put_crew_returns_200(self):
        payload = {"first_name": "Jane", "last_name": "Smith"}
        response = self.client.put(self.detail_url, payload)
        assert response.status_code == 200

    def test_patch_crew_returns_200(self):
        response = self.client.patch(self.detail_url, {"first_name": "Updated"})
        assert response.status_code == 200

    def test_delete_crew_returns_204(self):
        response = self.client.delete(self.detail_url)
        assert response.status_code == 204
