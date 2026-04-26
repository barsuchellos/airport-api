from django_filters import rest_framework as filters

from airport.models import Flight


class FlightFilter(filters.FilterSet):
    source = filters.CharFilter(
        field_name="route__source__name", lookup_expr="icontains"
    )
    destination = filters.CharFilter(
        field_name="route__destination__name", lookup_expr="icontains"
    )
    departure_time = filters.DateFromToRangeFilter()

    class Meta:
        model = Flight
        fields = ["source", "destination", "departure_time"]
