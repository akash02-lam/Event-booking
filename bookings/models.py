from django.db import models
from django.contrib.auth.models import User
from events.models import Event


class Booking(models.Model):
    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE
    )

    event = models.ForeignKey(
            Event,
            on_delete=models.CASCADE
        )

    number_of_tickets = models.PositiveIntegerField()

    total_price = models.DecimalField(max_digits=10, decimal_places=2)

    booking_date = models.DateTimeField(auto_now_add=True)

    STATUS_CHOICES = [
        ('CONFIRMED', 'Confirmed'),
        ('CANCELLED', 'Cancelled'),
    ]

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='CONFIRMED'
    )

    def __str__(self):
        return f"{self.user.username} - {self.event.name}"