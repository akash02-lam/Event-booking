from django.urls import path
from .views import EventListAPIView, EventSearchAPIView, EventDetailAPIView

urlpatterns = [
    path('search/', EventSearchAPIView.as_view(), name='event-search',),
    path('<int:pk>/add-seats/', EventDetailAPIView.as_view(), name='add-seats'),
    path('<int:pk>/', EventDetailAPIView.as_view(), name='event-detail'),
    path('', EventListAPIView.as_view(), name='event-list',),
]