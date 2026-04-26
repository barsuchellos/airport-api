from django.test import TestCase
from django.urls import reverse
from rest_framework.test import APIClient

from airport.factories import OrderFactory, FlightFactory
from user.factory import UserFactory


class OrderNoAuthTest(TestCase):
    def setUp(self):
        self.client = APIClient()
        self.list_url = reverse("airport:order-list")

    def test_get_order_list_returns_401(self):
        response = self.client.get(self.list_url)
        assert response.status_code == 401

    def test_post_order_returns_401(self):
        response = self.client.post(self.list_url, {})
        assert response.status_code == 401


class OrderAuthUserTest(TestCase):
    def setUp(self):
        self.client = APIClient()
        self.user = UserFactory()
        self.client.force_authenticate(user=self.user)
        self.order = OrderFactory(user=self.user)
        self.list_url = reverse("airport:order-list")
        self.detail_url = reverse("airport:order-detail", args=[self.order.id])

    def test_get_order_list_returns_200(self):
        response = self.client.get(self.list_url)
        assert response.status_code == 200

    def test_get_order_retrieve_returns_200(self):
        response = self.client.get(self.detail_url)
        assert response.status_code == 200

    def test_user_sees_only_own_orders(self):
        other_order = OrderFactory(user=UserFactory())
        response = self.client.get(self.list_url)
        ids = [o["id"] for o in response.data]

        assert self.order.id in ids
        assert other_order.id not in ids

    def test_user_cannot_retrieve_other_users_order(self):
        other_order = OrderFactory(user=UserFactory())
        url = reverse("airport:order-detail", args=[other_order.id])
        response = self.client.get(url)
        assert response.status_code == 404

    def test_post_order_with_tickets_returns_201(self):
        flight = FlightFactory()
        payload = {
            "tickets": [
                {"row": 1, "seat": 1, "flight": flight.id}
            ]
        }
        response = self.client.post(self.list_url, payload, format="json")
        assert response.status_code == 201

    def test_post_order_created_for_authenticated_user(self):
        flight = FlightFactory()
        payload = {"tickets": [{"row": 2, "seat": 3, "flight": flight.id}]}
        response = self.client.post(self.list_url, payload, format="json")
        assert response.status_code == 201
        assert response.data["id"] is not None
