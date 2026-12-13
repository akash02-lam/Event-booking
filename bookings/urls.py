from django.urls import path
from .views import BookingCreateAPIView, MyBookingsAPIView, BookingCancelAPIView

urlpatterns = [
    path('', BookingCreateAPIView.as_view(), name='booking-create'),
    path('my-bookings/', MyBookingsAPIView.as_view(), name='my-bookings'),
    path('<int:pk>/cancel/', BookingCancelAPIView.as_view(), name='booking-cancel'),
]