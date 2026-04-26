from django.test import TestCase
from django.urls import reverse
from rest_framework.test import APIClient

from airport.factories import AirportFactory
from user.factory import UserFactory


class AirportNoAuthTest(TestCase):
    def setUp(self):
        self.client = APIClient()
        self.airport = AirportFactory()
        self.list_source = reverse("airport:airport-list")
        self.detail_source = reverse("airport:airport-detail", args=[self.airport.id])

    def test_get_airport_list_except_401(self):
        response = self.client.get(self.list_source)
        assert response.status_code == 401

    def test_get_airport_retrieve_except_401(self):
        response = self.client.get(self.detail_source)
        assert response.status_code == 401

    def test_post_airport_list_except_401(self):
        response = self.client.post(self.list_source)
        assert response.status_code == 401

    def test_put_airport_object_except_401(self):
        response = self.client.put(self.detail_source)
        assert response.status_code == 401

    def test_patch_airport_object_except_401(self):
        response = self.client.patch(self.detail_source)
        assert response.status_code == 401


class AirportAuthTest(TestCase):
    def setUp(self):
        self.client = APIClient()
        self.client.force_authenticate(user=UserFactory())
        self.airport = AirportFactory()
        self.list_source = reverse("airport:airport-list")
        self.detail_source = reverse("airport:airport-detail", args=[self.airport.id])

    def test_get_airport_list_except_200(self):
        response = self.client.get(self.list_source)
        assert response.status_code == 200

    def test_get_airport_retrieve_except_200(self):
        response = self.client.get(self.detail_source)
        assert response.status_code == 200

    def test_post_airport_list_except_403(self):
        response = self.client.post(self.list_source)
        assert response.status_code == 403

    def test_put_airport_object_except_403(self):
        response = self.client.put(self.detail_source)
        assert response.status_code == 403

    def test_patch_airport_object_except_403(self):
        response = self.client.patch(self.detail_source)
        assert response.status_code == 403
