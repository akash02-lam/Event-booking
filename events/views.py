from django.shortcuts import render
from django.utils import timezone
from rest_framework.views import APIView
from rest_framework.response import Response
from .models import Event
from .serializers import EventSerializer
from rest_framework.permissions import IsAdminUser, AllowAny


# Create your views here.
class EventListAPIView(APIView):

    def get_permissions(self):
        if self.request.method == "POST":
            return[IsAdminUser()]
        return[AllowAny()]
    
    def get(self, request):
        events = Event.objects.filter(date__gte=timezone.now())
        serializer = EventSerializer(events, many=True)

        return Response(serializer.data)

    def post(self, request):
        serializer = EventSerializer(data=request.data)


        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=201)


        return Response(serializer.errors, status=400)


class EventSearchAPIView(APIView):
    def get(self, request):
        name = request.query_params.get('name')
        venue = request.query_params.get('venue')
        category = request.query_params.get('category')
        start_date = request.query_params.get('start_date')
        end_date = request.query_params.get('end_date')
        min_price = request.query_params.get('min_price')
        max_price = request.query_params.get('max_price')

        events = Event.objects.filter(date__gte=timezone.now())

        if name:
            events = events.filter(name__icontains=name)

        if venue:
            events = events.filter(venue__icontains=venue)

        if category:
            events = events.filter(category=category)

        if start_date:
            events = events.filter(date__date__gte=start_date)

        if end_date:
            events = events.filter(date__date__lte=end_date)

        if min_price:
            events = events.filter(ticket_price__gte=min_price)

        if max_price:
            events = events.filter(ticket_price__lte=max_price)

        serializer = EventSerializer(events, many=True)
        return Response(serializer.data)


class EventDetailAPIView(APIView):

    def get_permissions(self):
        if self.request.method in ["PUT", "PATCH", "DELETE", "POST"]:
            return[IsAdminUser()]

        return[AllowAny()]

    def get_object(self, pk):
        try:
            return Event.objects.get(pk=pk)
        except Event.DoesNotExist:
            return None


    def put(self, request, pk):
        event = self.get_object(pk)

        if event is None:
            return Response(
                {"detail": "Event not found"},
                status=404
            )

        serializer = EventSerializer(
            event,
            data=request.data
        )

        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=200)

        return Response(serializer.errors, status=400)

    def delete(self, request, pk):
        event = self.get_object(pk)


        if event is None:
            return Response(
                {"detail": "Event not found"},
                status=404
            )


        event.delete()

        
        return Response(status=204)



    def post(self, request, pk):
        event = self.get_object(pk)


        if event is None:
            return Response({"detail": "Event not found"}, status=404)


        seats = request.data.get("seats")

        if not isinstance(seats, int) or isinstance(seats, bool) or seats <=0:
            return Response(
                {"detail":"Enter a valid positive number of seats"},
                status=400
            )


        event.total_tickets += seats
        event.available_tickets += seats
        event.save()

        serializer = EventSerializer(event)
        return Response(serializer.data, status=200)