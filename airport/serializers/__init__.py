from .airplane_serializer import AirplaneSerializers, AirplaneListSerializers
from .airplane_type_serializer import AirplaneTypeSerializers
from .airport_serializer import AirportSerializer, AirportListSerializer
from .crew_serializer import CrewSerializer
from .flight_serializer import (
    FlightListSerializer,
    FlightPostSerializer,
    FlightDetailSerializer,
)
from .order_serializer import (
    OrderSerializer,
    OrderDetailSerializer,
    OrderListSerializer,
)
from .route_serializer import (
    RouteSerializer,
    RouteListSerializer,
    RouteForFlightSerializer,
)
from .ticket_serializer import (
    TicketListSerializer,
    TicketSerializer,
    TicketForOrderSerializer,
)
