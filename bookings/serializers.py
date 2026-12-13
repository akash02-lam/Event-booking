from rest_framework import serializers
from .models import Booking


class BookingSerializer(serializers.ModelSerializer):

    class Meta:
        model = Booking
        fields = [
            'id',
            'event',
            'number_of_tickets',
            'total_price',
            'booking_date',
            'status'
        ]

        read_only_fields = [
            'id',
            'total_price',
            'booking_date',
            'status'
        ]