from rest_framework import viewsets
from rest_framework.permissions import AllowAny
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.filters import SearchFilter, OrderingFilter
from .models import Shows, Reservations
from .serializers import ShowSerializer, ReservationSerializer
from .permissions import IsAdminOrReadOnly

class ShowViewSet(viewsets.ModelViewSet):
    queryset = Shows.objects.all().order_by("id")
    serializer_class = ShowSerializer
    permission_classes = [IsAdminOrReadOnly]
    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    search_fields = ["movie_title"]
    ordering_fields = ["id", "movie_title"]

class ReservationViewSet(viewsets.ModelViewSet):
    queryset = Reservations.objects.all().order_by("-id")
    serializer_class = ReservationSerializer
    permission_classes = [IsAdminOrReadOnly]
    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    filterset_fields = ["status"]
    search_fields = ["customer_name", "seats", "customer__name"]
    ordering_fields = ["id", "status", "price", "created_at"]


    def get_permissions(self):
        if self.action == "list":
            return [AllowAny()]
        return super().get_permissions()