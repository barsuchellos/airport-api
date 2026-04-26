from django.test import TestCase

from django.urls import reverse
from rest_framework.test import APIClient

from airport.factories import FlightFactory
from user.factory import UserFactory



class FlightTestsWithOutAuth(TestCase):
    def setUp(self):
        self.client = APIClient()
        self.flight_list_source = reverse("airport:flight-list")
        self.flight_create_source = reverse("airport:flight-detail", args=[1])

    def test_flight_list_anonymous_returns_401(self):
        response = self.client.get(self.flight_list_source)
        assert response.status_code == 401

    def test_flight_create_anonymous_returns_401(self):
        response = self.client.post(self.flight_list_source)
        assert response.status_code == 401

    def test_flight_put_anonymous_returns_401(self):
        response = self.client.put(self.flight_create_source)
        assert response.status_code == 401

    def test_flight_patch_anonymous_returns_401(self):
        response = self.client.patch(self.flight_create_source)
        assert response.status_code == 401


class FlightAuthenticatedTests(TestCase):
    def setUp(self):
        self.client = APIClient()
        self.client.force_authenticate(user=UserFactory())
        flight = FlightFactory()
        self.flight_list_source = reverse("airport:flight-list")
        self.flight_create_source = reverse("airport:flight-detail", args=[flight.id])


    def test_flight_list_by_auth_user_expected_200(self):
        response = self.client.get(self.flight_list_source)
        assert response.status_code == 200

    def test_flight_retrieve_by_auth_user_expected_200(self):
        response = self.client.get(self.flight_create_source)
        print(response.status_code)
        assert response.status_code == 200

    def test_flight_put_by_auth_user_returns_403(self):
        response = self.client.put(self.flight_create_source)
        assert response.status_code == 403

    def test_flight_patch_by_auth_user_returns_403(self):
        response = self.client.patch(self.flight_create_source)
        assert response.status_code == 403

    def test_flight_delete_by_auth_user_returns_403(self):
        response = self.client.delete(self.flight_create_source)
        assert response.status_code == 403
