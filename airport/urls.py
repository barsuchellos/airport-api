from django.urls import path, include
from rest_framework.routers import DefaultRouter

from airport.views import (
    AirplaneTypeViewSet,
    AirplaneViewSet,
    FlightViewSet,
    TicketViewSet,
    RouteViewSet,
    AirportViewSet,
    CrewViewSet,
    OrderViewSet,
)



app_name = "airport"

router = DefaultRouter()

router.register(r"airplane-type", AirplaneTypeViewSet, basename="airplane-types")
router.register(r"airplane", AirplaneViewSet, basename="airplane")
router.register(r"flight", FlightViewSet, basename="flight")
router.register(r"ticket", TicketViewSet, basename="ticket")
router.register(r"route", RouteViewSet, basename="route")
router.register(r"airport", AirportViewSet, basename="airport")
router.register(r"crew", CrewViewSet, basename="crew")
router.register(r"order", OrderViewSet, basename="order")

urlpatterns = [path("", include(router.urls))]
