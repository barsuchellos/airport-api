from rest_framework import serializers

from airport.models import Ticket
from airport.serializers.flight_serializer import FlightForTicketSerializer


class TicketSerializer(serializers.ModelSerializer):
    class Meta:
        model = Ticket
        fields = ["id", "row", "seat", "flight", "order"]


class TicketListSerializer(TicketSerializer):
    flight = FlightForTicketSerializer()

    class Meta(TicketSerializer.Meta):
        fields = ["id", "row", "seat", "flight"]


class TicketForOrderSerializer(TicketSerializer):
    class Meta(TicketSerializer.Meta):
        fields = ["row", "seat", "flight"]
