from django.test import TestCase
from django.urls import reverse
from rest_framework.test import APIClient

from airport.factories import RouteFactory
from user.factory import UserFactory


class RouteNoAuthTest(TestCase):
    def setUp(self):
        self.client = APIClient()
        self.route = RouteFactory()
        self.list_source = reverse("airport:route-list")
        self.detail_source = reverse("airport:route-detail", args=[self.route.id])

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
        self.route = RouteFactory()
        self.list_source = reverse("airport:route-list")
        self.detail_source = reverse("airport:route-detail", args=[self.route.id])


    def test_get_route_list_except_200(self):
        response = self.client.get(self.list_source)
        assert response.status_code == 200

    def test_get_route_retrieve_except_200(self):
        response = self.client.get(self.detail_source)
        assert response.status_code == 200

    def test_post_route_list_except_403(self):
        response = self.client.post(self.list_source)
        assert response.status_code == 403

    def test_put_route_object_except_403(self):
        response = self.client.put(self.detail_source)
        assert response.status_code == 403

    def test_patch_route_object_except_403(self):
        response = self.client.patch(self.detail_source)
        assert response.status_code == 403
