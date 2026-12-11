from django.test import TestCase
from django.db import IntegrityError, transaction
from django.utils import timezone
from .models import Event
# Create your tests here.


class EventModelTest(TestCase):

    def test_event_code_must_be_unique(self):
        Event.objects.create(
            event_code="EVT001",
            name="Python Meetup",
            description="Python event",
            venue="Surat",
            category ="CONFERENCE",
            date=timezone.now(),
            total_tickets=100,
            available_tickets=100,
            ticket_price=299
        )


        with self.assertRaises(IntegrityError):
            with transaction.atomic():
                Event.objects.create(
                     event_code="EVT001",
                     name="Django Meetup",
                     description="Django event",
                     venue="Pune",
                     category ="CONFERENCE",
                     date=timezone.now(),
                     total_tickets=100,
                     available_tickets=100,
                     ticket_price=299
                )

    def test_event_code_must_be_created(self):
            event = Event.objects.create(
                event_code="EVT002",
                name="Gforce Fest",
                description="tech event",
                venue="Ahmedabad",
                category ="CONFERENCE",
                date=timezone.now(),
                total_tickets=100,
                available_tickets=100,
                ticket_price=299
            )
    
            self.assertEqual(event.name, "Gforce Fest")
            self.assertEqual(event.event_code, "EVT002")