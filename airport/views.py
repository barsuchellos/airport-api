from django.db.models import Prefetch, Count, F
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated

from airport.filters import FlightFilter
from airport.models import (
    AirplaneType,
    Airplane,
    Flight,
    Ticket,
    Route,
    Airport,
    Crew,
    Order,
)
from airport.permissions.permissions import IsAdminOrReadOnly
from airport.serializers import (
    AirplaneTypeSerializers,
    AirplaneListSerializers,
    AirplaneSerializers,
    FlightPostSerializer,
    FlightListSerializer,
    FlightDetailSerializer,
    TicketListSerializer,
    RouteSerializer,
    RouteListSerializer,
    AirportSerializer,
    AirportListSerializer,
    CrewSerializer,
    OrderSerializer,
    OrderDetailSerializer,
    OrderListSerializer,
)


class AirplaneTypeViewSet(viewsets.ModelViewSet):
    queryset = AirplaneType.objects.all()
    serializer_class = AirplaneTypeSerializers

    permission_classes = [IsAuthenticated, IsAdminOrReadOnly]


class AirplaneViewSet(viewsets.ModelViewSet):
    queryset = Airplane.objects.select_related("airplane_type").all()

    def get_serializer_class(self):
        if self.action in ["create", "update", "partial_update"]:
            return AirplaneSerializers
        return AirplaneListSerializers

    permission_classes = [IsAdminOrReadOnly]


class FlightViewSet(viewsets.ModelViewSet):
    permission_classes = [IsAuthenticated, IsAdminOrReadOnly]
    filter_backends = [DjangoFilterBackend]
    filterset_class = FlightFilter

    def get_serializer_class(self):
        if self.action in ["create", "update", "partial_update"]:
            return FlightPostSerializer
        if self.action == "retrieve":
            return FlightDetailSerializer
        return FlightListSerializer

    def get_queryset(self):
        if self.action in ["list", "retrieve"]:
            return Flight.objects.select_related(
                "airplane", "route__source", "route__destination"
            ).annotate(
                available_tickets=(F("airplane__rows") * F("airplane__seats_in_row"))
                - Count("tickets")
            )
        return Flight.objects.all()


class TicketViewSet(viewsets.ReadOnlyModelViewSet):
    serializer_class = TicketListSerializer
    queryset = Ticket.objects.select_related(
        "flight__route__source", "flight__route__destination"
    )


class RouteViewSet(viewsets.ModelViewSet):
    permission_classes = [IsAuthenticated, IsAdminOrReadOnly]

    def get_serializer_class(self):
        if self.action in ["create", "update", "partial_update"]:
            return RouteSerializer
        return RouteListSerializer

    def get_queryset(self):
        if self.action in ["list", "retrieve"]:
            return Route.objects.select_related("source", "destination")
        return Route.objects.all()


class AirportViewSet(viewsets.ModelViewSet):
    queryset = Airport.objects.all()
    permission_classes = [IsAuthenticated, IsAdminOrReadOnly]

    def get_serializer_class(self):
        if self.action in ["create", "update", "partial_update", "retrieve"]:
            return AirportSerializer
        return AirportListSerializer


class CrewViewSet(viewsets.ModelViewSet):
    queryset = Crew.objects.all()
    serializer_class = CrewSerializer
    permission_classes = [IsAuthenticated, IsAdminOrReadOnly]


class OrderViewSet(viewsets.ModelViewSet):
    def get_queryset(self):
        if self.action == "retrieve":
            return Order.objects.filter(user=self.request.user).prefetch_related(
                Prefetch(
                    "tickets",
                    queryset=Ticket.objects.select_related(
                        "flight__route__destination", "flight__route__source"
                    ),
                )
            )
        return Order.objects.filter(user=self.request.user)

    def get_serializer_class(self):
        if self.action == "create":
            return OrderSerializer
        if self.action == "retrieve":
            return OrderDetailSerializer
        return OrderListSerializer

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)
