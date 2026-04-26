from django.test import TestCase
from django.urls import reverse
from rest_framework.test import APIClient

from airport.factories import TicketFactory
from user.factory import UserFactory


class TicketNoAuthTest(TestCase):
    def setUp(self):
        self.client = APIClient()
        self.ticket = TicketFactory()
        self.list_url = reverse("airport:ticket-list")
        self.detail_url = reverse("airport:ticket-detail", args=[self.ticket.id])

    def test_get_ticket_list_returns_401(self):
        response = self.client.get(self.list_url)
        assert response.status_code == 401

    def test_get_ticket_retrieve_returns_401(self):
        response = self.client.get(self.detail_url)
        assert response.status_code == 401


class TicketAuthUserTest(TestCase):


    def setUp(self):
        self.client = APIClient()
        self.client.force_authenticate(user=UserFactory())
        self.ticket = TicketFactory()
        self.list_url = reverse("airport:ticket-list")
        self.detail_url = reverse("airport:ticket-detail", args=[self.ticket.id])

    def test_get_ticket_list_returns_200(self):
        response = self.client.get(self.list_url)
        assert response.status_code == 200

    def test_get_ticket_retrieve_returns_200(self):
        response = self.client.get(self.detail_url)
        assert response.status_code == 200

    def test_post_ticket_returns_405(self):

        response = self.client.post(self.list_url, {})
        assert response.status_code == 405

    def test_put_ticket_returns_405(self):
        response = self.client.put(self.detail_url, {})
        assert response.status_code == 405

    def test_patch_ticket_returns_405(self):
        response = self.client.patch(self.detail_url, {})
        assert response.status_code == 405

    def test_delete_ticket_returns_405(self):
        response = self.client.delete(self.detail_url)
        assert response.status_code == 405

    def test_ticket_list_contains_correct_fields(self):
        response = self.client.get(self.list_url)
        assert response.status_code == 200
        ticket_data = response.data["results"][0] if "results" in response.data else response.data[0]
        assert "row" in ticket_data
        assert "seat" in ticket_data
