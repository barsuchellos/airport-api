from django.db import transaction
from rest_framework import serializers

from airport.models import Order, Ticket
from airport.serializers.ticket_serializer import (
    TicketForOrderSerializer,
    TicketListSerializer,
)


class OrderSerializer(serializers.ModelSerializer):
    tickets = TicketForOrderSerializer(many=True, read_only=False, allow_empty=False)

    class Meta:
        model = Order
        fields = ["id", "created_at", "tickets"]

    def create(self, validated_data):
        with transaction.atomic():
            tickets_data = validated_data.pop("tickets")
            order = Order.objects.create(**validated_data)
            for ticket in tickets_data:
                Ticket.objects.create(order=order, **ticket)
        return order


class OrderDetailSerializer(OrderSerializer):
    tickets = TicketListSerializer(many=True)

    class Meta(OrderSerializer.Meta):
        fields = ["id", "created_at", "tickets"]


class OrderListSerializer(serializers.ModelSerializer):
    class Meta:
        model = Order
        fields = ["id", "created_at"]
