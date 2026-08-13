from django.db import models
import os
from pymongo import MongoClient

client = MongoClient(os.getenv("MONGO_URI", "mongodb://127.0.0.1:27017"))
db = client[os.getenv("MONGO_DB", "cines_db")]


class Shows(models.Model):
    movie_title = models.CharField(max_length=120, null=False)
    room = models.CharField(max_length=20, null=False)
    price = models.DecimalField(
        max_digits=10,  
        decimal_places=2,  
        default=0,
        null=False
    )
    available_seats = models.IntegerField(null=False)

    def __str__(self):
        return self.movie_title


class Reservations(models.Model):
    class Status(models.TextChoices):
        RESERVED = "reserved", "reserved"
        CONFIRMED = "confirmed", "confirmed"
        CANCELLED = "cancelled", "cancelled"

    status = models.CharField(
        max_length=20,
        choices=Status.choices,
        default=Status.RESERVED
    )

    customer_name = models.CharField(max_length=120, null=False)
    seats = models.IntegerField(null=False)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"self.${id} {self.customer_name} ({self.seats} {self.created_at})"