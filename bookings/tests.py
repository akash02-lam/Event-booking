from django.contrib.auth.models import User
from django.utils import timezone
from datetime import timedelta
from .models import Booking


from rest_framework.test import APITestCase
from rest_framework import status


from events.models import Event



class BookingAuthenticationTest(APITestCase):

    def setUp(self):
        self.event = Event.objects.create(
            name="Test Concert",
            description="Test event",
            date=timezone.now() + timedelta(days=10),
            venue="Patna",
            category="CONCERT",
            total_tickets=100,
            available_tickets=100,
            ticket_price=500,
            event_code="TEST-EVENT-001"
        )

    def test_unauthenticated_user_cannot_create_booking(self):
        data = {
            "event": self.event.id,
            "number_of_tickets": 2
        }


        response = self.client.post(
            "/api/bookings/",
            data,
            format="json"
        )

        self.assertEqual(
            response.status_code,
            status.HTTP_401_UNAUTHORIZED
        )


class BookingCreateAPITest(APITestCase):

    def setUp(self):
        self.user = User.objects.create_user(
            username="bookinguser",
            password="StrongPass123!"
        )

        self.event = Event.objects.create(
            name="Test Concert",
            description="Test event",
            date=timezone.now() + timedelta(days=10),
            venue="Patna",
            category="CONCERT",
            total_tickets=100,
            available_tickets=100,
            ticket_price=500,
            event_code="BOOKING-001"
        )

        self.client.force_authenticate(user=self.user)

    def test_user_can_create_booking(self):
        data = {
            "event": self.event.id,
            "number_of_tickets": 2
        }

        response = self.client.post(
            "/api/bookings/",
            data,
            format="json"
        )

        self.assertEqual(response.status_code, status.HTTP_201_CREATED)

    def test_available_tickets_decrease_after_booking(self):
        data = {
            "event": self.event.id,
            "number_of_tickets": 2
        }

        self.client.post(
            "/api/bookings/",
            data,
            format="json"
        )

        self.event.refresh_from_db()
        self.assertEqual(self.event.available_tickets, 98)

    def test_booking_stores_correct_total_price(self):
        data = {
            "event": self.event.id,
            "number_of_tickets": 2
        }

        self.client.post(
            "/api/bookings/",
            data,
            format="json"
        )

        booking = Booking.objects.get(user=self.user, event=self.event)
        self.assertEqual(booking.total_price, 1000)



class MyBookingsAPITest(APITestCase):

    def setUp(self):
        self.user = User.objects.create_user(
            username="mybookinguser",
            password="Strongpass123!"
        )

        self.other_user = User.objects.create_user(
            username="otheruser",
            password="Strongpass123!"
        )

        self.event = Event.objects.create(
            name="My Test Concert",
            description="Test event",
            date=timezone.now() + timedelta(days=10),
            venue="Patna",
            category="CONCERT",
            total_tickets=100,
            available_tickets=98,
            ticket_price=500,
            event_code="MY-BOOKING-001"
        )

        self.booking = Booking.objects.create(
            user=self.user,
            event=self.event,
            number_of_tickets=2,
            total_price=1000
        )

    def test_user_can_view_own_bookings(self):
        self.client.force_authenticate(user=self.user)

        response = self.client.get("/api/bookings/my-bookings/")

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data), 1)

    def test_user_cannot_view_other_users_bookings(self):
        self.client.force_authenticate(user=self.other_user)

        response = self.client.get("/api/bookings/my-bookings/")

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data), 0)

    def test_unauthenticated_user_cannot_view_bookings(self):
        response = self.client.get("/api/bookings/my-bookings/")

        self.assertEqual(
            response.status_code,
            status.HTTP_401_UNAUTHORIZED
        )


class BookingCancellationAPITest(APITestCase):

    def setUp(self):
        self.user = User.objects.create_user(
            username="canceluser",
            password="Strongpass123!"
        )

        self.other_user = User.objects.create_user(
            username="othercanceluser",
            password="Strongpass123!"
        )

        self.event = Event.objects.create(
            name="Cancellation Test Concert",
            description="Test event",
            date=timezone.now() + timedelta(days=10),
            venue="Patna",
            category="CONCERT",
            total_tickets=100,
            available_tickets=98,
            ticket_price=500,
            event_code="CANCEL-001"
        )

        self.booking = Booking.objects.create(
            user=self.user,
            event=self.event,
            number_of_tickets=2,
            total_price=1000
        )

    def test_owner_can_cancel_booking(self):
        self.client.force_authenticate(user=self.user)

        response = self.client.post(
            f"/api/bookings/{self.booking.id}/cancel/"
        )

        self.assertEqual(response.status_code, status.HTTP_200_OK)

        self.booking.refresh_from_db()
        self.assertEqual(self.booking.status, "CANCELLED")

    def test_cancellation_restores_available_tickets(self):
        self.client.force_authenticate(user=self.user)

        self.client.post(
            f"/api/bookings/{self.booking.id}/cancel/"
        )

        self.event.refresh_from_db()
        self.assertEqual(self.event.available_tickets, 100)

    def test_other_user_cannot_cancel_booking(self):
        self.client.force_authenticate(user=self.other_user)

        response = self.client.post(
            f"/api/bookings/{self.booking.id}/cancel/"
        )

        self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)

    def test_booking_cannot_be_cancelled_twice(self):
        self.client.force_authenticate(user=self.user)

        self.client.post(
            f"/api/bookings/{self.booking.id}/cancel/"
        )

        response = self.client.post(
            f"/api/bookings/{self.booking.id}/cancel/"
        )

        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)

    def test_booking_cannot_be_cancelled_after_event_starts(self):
        self.event.date = timezone.now() - timedelta(hours=1)
        self.event.save()

        self.client.force_authenticate(user=self.user)

        response = self.client.post(
            f"/api/bookings/{self.booking.id}/cancel/"
        )

        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)