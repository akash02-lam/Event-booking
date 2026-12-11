import uuid
from django.db import models

# Create your models here.
class Event(models.Model):
    
    CATEGORY_CHOICES = [
        ('CONCERT', 'Concert'),
        ('CONFERENCE', 'Conference'),
        ('SPORTS', 'Sports'),
        ('THEATRE', 'Theatre'),
        ('OTHER', 'Other'),
    ]
    name = models.CharField(max_length=250)
    description = models.TextField()
    date = models.DateTimeField()
    venue = models.CharField(max_length=250)
    category = models.CharField(
        max_length=20,
        choices=CATEGORY_CHOICES,
        default='OTHER'
        )
    total_tickets = models.PositiveIntegerField()
    available_tickets = models.PositiveIntegerField()
    ticket_price = models.DecimalField(
        max_digits= 10,
        decimal_places= 2
    )
    event_code = models.CharField(max_length=20, unique=True)


    def __str__(self):
        return self.name


    def save(self, *args, **kwargs):
        if not self.event_code:
            self.event_code = f"EVT-{uuid.uuid4().hex[:16]}"
        super().save(*args, **kwargs)