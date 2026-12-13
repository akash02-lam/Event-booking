from django.shortcuts import render
from django.utils import timezone
from django.db import transaction
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import IsAuthenticated

from events.models import Event
from .models import Booking
from .serializers import BookingSerializer


class BookingCreateAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        event_id = request.data.get('event')
        number_of_tickets = request.data.get('number_of_tickets')

        try:
            number_of_tickets = int(number_of_tickets)
        except (TypeError, ValueError):
            return Response(
                {"error": "Ticket count must be a valid integer."},
                status=status.HTTP_400_BAD_REQUEST
            )

        if number_of_tickets < 1:
            return Response(
                {"error": "You must book at least one ticket."},
                status=status.HTTP_400_BAD_REQUEST
            )

        try:
            with transaction.atomic():
                event = Event.objects.select_for_update().get(id=event_id)

                if event.date <= timezone.now():
                    return Response(
                        {"error": "Cannot book a past event."},
                        status=status.HTTP_400_BAD_REQUEST
                    )

                if number_of_tickets > event.available_tickets:
                    return Response(
                        {"error": "Not enough tickets available."},
                        status=status.HTTP_400_BAD_REQUEST
                    )

                total_price = event.ticket_price * number_of_tickets

                booking = Booking.objects.create(
                    user=request.user,
                    event=event,
                    number_of_tickets=number_of_tickets,
                    total_price=total_price
                )

                event.available_tickets -= number_of_tickets
                event.save()

            serializer = BookingSerializer(booking)

            return Response(
                serializer.data,
                status=status.HTTP_201_CREATED
            )

        except Event.DoesNotExist:
            return Response(
                {"error": "Event not found."},
                status=status.HTTP_404_NOT_FOUND
            )



class MyBookingsAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        bookings = Booking.objects.filter(user=request.user).order_by('-booking_date')

        serializer = BookingSerializer(bookings, many=True)

        return Response(
            serializer.data,
            status=status.HTTP_200_OK
        )



class BookingCancelAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request, pk):
        try:
            with transaction.atomic():
                booking = Booking.objects.select_for_update().get(id=pk)

                if booking.user != request.user:
                    return Response(
                        {"error": "You cannot cancel someone else's booking."},
                        status=status.HTTP_403_FORBIDDEN
                    )

                if booking.status == 'CANCELLED':
                    return Response(
                        {"error": "Booking is already cancelled."},
                        status=status.HTTP_400_BAD_REQUEST
                    )

                event = Event.objects.select_for_update().get(
                    id=booking.event_id
                )

                if event.date <= timezone.now():
                    return Response(
                        {"error": "Cannot cancel after the event has started."},
                        status=status.HTTP_400_BAD_REQUEST
                    )

                booking.status = 'CANCELLED'
                booking.save()

                event.available_tickets += booking.number_of_tickets
                event.save()

            return Response(
                {"message": "Booking cancelled successfully."},
                status=status.HTTP_200_OK
            )

        except Booking.DoesNotExist:
            return Response(
                {"error": "Booking not found."},
                status=status.HTTP_404_NOT_FOUND
            )