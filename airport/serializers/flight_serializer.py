from rest_framework import serializers

from airport.models import Flight
from airport.serializers import AirplaneSerializers
from airport.serializers.route_serializer import RouteForFlightSerializer


class FlightPostSerializer(serializers.ModelSerializer):
    class Meta:
        model = Flight
        fields = ["id", "route", "airplane", "departure_time", "arrival_time"]


class FlightListSerializer(FlightPostSerializer):
    airplane = serializers.SlugRelatedField(
        read_only=True,
        slug_field="name",
    )
    route = RouteForFlightSerializer()
    available_tickets = serializers.IntegerField(read_only=True)

    class Meta(FlightPostSerializer.Meta):
        fields = [
            "id",
            "route",
            "airplane",
            "departure_time",
            "arrival_time",
            "available_tickets",
        ]


class FlightDetailSerializer(FlightPostSerializer):
    airplane = AirplaneSerializers()


class FlightForTicketSerializer(serializers.ModelSerializer):
    route = serializers.StringRelatedField(read_only=True)

    class Meta:
        model = Flight
        fields = ["route"]
