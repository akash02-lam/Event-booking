from django.db import models

# Create your models here.
class Event(models.Model):
    name = models.CharField(max_length=250)
    description = models.TextField()
    data = models.DateTimeField()
    location = models.CharField(max_length=250)
    total_tickets = models.PositiveIntegerField()
    available_tickets = models.PositiveIntegerField()
    ticket_price = models.DecimalField(
        max_digits= 10,
        decimal_places= 2
    )

    def __str__(self):
        return self.name