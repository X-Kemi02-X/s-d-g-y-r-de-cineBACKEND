from rest_framework import serializers
from .models import Shows, Reservations

class ShowSerializer(serializers.ModelSerializer):
    class Meta:
        model = Shows
        fields = ["id", "movie_title", "room", "price", "available_seats"]

class ReservationSerializer(serializers.ModelSerializer):
    customer_name = serializers.CharField(source="reservations.customer_name", read_only=True)

    class Meta:
        model = Reservations
        fields = ["id", "status", "customer_name", "seats", "created_at"]