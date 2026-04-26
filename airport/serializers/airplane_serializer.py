from rest_framework import serializers

from airport.models import Airplane


class AirplaneSerializers(serializers.ModelSerializer):
    class Meta:
        model = Airplane
        fields = ["name", "rows", "seats_in_row", "airplane_type"]


class AirplaneListSerializers(AirplaneSerializers):
    airplane_type = serializers.SlugRelatedField(
        read_only=True,
        slug_field="name",
    )
