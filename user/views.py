from django.contrib.auth import get_user_model
from rest_framework.generics import CreateAPIView
from rest_framework.permissions import AllowAny

from user.serializers import UserSerializers


class UserPostView(CreateAPIView):
    serializer_class = UserSerializers
    queryset = get_user_model().objects.all()
    permission_classes = [AllowAny]
