import factory
from factory import SubFactory
from django.utils import timezone
from airport.models import Airplane, AirplaneType, Airport, Route, Crew, Flight, Ticket, Order
from user.factory import UserFactory


class AirplaneTypeFactory(factory.django.DjangoModelFactory):
    class Meta:
        model = AirplaneType

    name = factory.Faker("name")


class AirplaneFactory(factory.django.DjangoModelFactory):
    class Meta:
        model = Airplane

    name = factory.Faker("name")
    rows = factory.Faker("random_int")
    seats_in_row = factory.Faker("random_int")
    airplane_type = SubFactory(AirplaneTypeFactory)


class AirportFactory(factory.django.DjangoModelFactory):
    class Meta:
        model = Airport

    name = factory.Faker("name")
    closest_big_city = factory.Faker("city")


class RouteFactory(factory.django.DjangoModelFactory):
    class Meta:
        model = Route

    source = SubFactory(AirportFactory)
    destination = SubFactory(AirportFactory)
    distance = factory.Faker("random_int", min=1000, max=5000)

class CrewFactory(factory.django.DjangoModelFactory):
    class Meta:
        model = Crew

    first_name = factory.Faker("first_name")
    last_name = factory.Faker("last_name")


class FlightFactory(factory.django.DjangoModelFactory):
    class Meta:
        model = Flight

    route = SubFactory(RouteFactory)
    airplane = SubFactory(AirplaneFactory)
    departure_time = factory.Faker(
        "date_time_this_century",
        tzinfo=timezone.get_current_timezone()
    )
    arrival_time = factory.Faker(
        "future_datetime",
        tzinfo = timezone.get_current_timezone()
    )

    @factory.post_generation
    def crew(self, create, extracted, **kwargs):
        if not create:
            return

        if extracted:
            for crew in extracted:
                self.crew.add(crew)
        else:
            self.crew.add(CrewFactory())

class OrderFactory(factory.django.DjangoModelFactory):
    class Meta:
        model = Order

    user = SubFactory(UserFactory)


class TicketFactory(factory.django.DjangoModelFactory):
    class Meta:
        model = Ticket

    row = factory.Faker("random_int")
    seat = factory.Faker("random_int")
    flight = SubFactory(FlightFactory)
    order = SubFactory(OrderFactory)
