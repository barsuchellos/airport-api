from django.test import TestCase

from django.db import IntegrityError

from airport.factories import TicketFactory


class ModelsTests(TestCase):
    def test_duplicate_tickets_raiser_error(self):
        ticket = TicketFactory(row=1, seat=1)

        with self.assertRaises(IntegrityError):
            TicketFactory(row=1, seat=1, flight=ticket.flight)
