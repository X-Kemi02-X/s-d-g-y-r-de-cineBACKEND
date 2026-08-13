from rest_framework import serializers

class ShowMongoSerializer(serializers.Serializer):
    movie_title = serializers.CharField(max_length=120)
    room = serializers.CharField(max_length=20)
    price = serializers.DecimalField(
        max_digits=10,
        decimal_places=2,
        required=False,
        default=0
    )
    available_seats = serializers.IntegerField(min_value=0, required=False, default=0)

class ReservationMongoSerializer(serializers.Serializer):
    status = serializers.ChoiceField(
        choices=["reserved", "confirmed", "cancelled"],
        default="reserved"
    )
    customer_name = serializers.CharField(max_length=120)
    seats = serializers.IntegerField(min_value=1)