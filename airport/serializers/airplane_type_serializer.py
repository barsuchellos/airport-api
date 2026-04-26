from rest_framework import serializers

from airport.models import AirplaneType


class AirplaneTypeSerializers(serializers.ModelSerializer):
    class Meta:
        model = AirplaneType
        fields = ["id", "name"]
