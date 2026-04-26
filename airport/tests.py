from django.test import TestCase
from django.db import IntegrityError
# Create your tests here.


class ModelsTests(TestCase):
    def setUp(self):
        self.order = Order.objects.create(**param)
        self.ticket_1 = Ticket.objects.create(order=self.order)


    def test_check_unique_tickets(self):

        with self.assertRaises(IntegrityError):
            ticket_2 = Ticket.objects.create(**param, order=self.order)

