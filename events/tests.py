from django.test import TestCase
from django.db import IntegrityError, transaction
from django.utils import timezone
from .models import Event
from datetime import timedelta
from rest_framework.test import APIClient
from django.contrib.auth.models import User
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



class EventListAPITest(TestCase):

     def setUp(self):
          self.client = APIClient()


          Event.objects.create(
               event_code="EVT100",
               name="Upcoming Python Meetup",
               description="python event",
               date=timezone.now() + timedelta(days=7),
               venue="Surat",
               category="CONFERENCE",
               total_tickets=100,
               available_tickets=100,
               ticket_price=299
          )


          Event.objects.create(
                event_code="EVT101",
                name="Past Python Meetup",
                description="Past Python event",
                venue="Pune",
                category ="CONFERENCE",
                date=timezone.now() - timedelta(days=7),
                total_tickets=100,
                available_tickets=100,
                ticket_price=299
          )

     
     
     def test_only_upcoming_events_are_returned(self):
          response = self.client.get("/api/events/")


          self.assertEqual(response.status_code, 200)
          self.assertEqual(len(response.data), 1)
          self.assertEqual(
               response.data[0]["event_code"],
               "EVT100"
          )


class EventSearchAPITest(TestCase):

     def setUp(self):
          self.client = APIClient()


          Event.objects.create(
                 event_code="EVT201",
                 name="Python Meetup",
                 description="python event",
                 date=timezone.now() + timedelta(days=10),
                 venue="Surat",
                 category="CONFERENCE",
                 total_tickets=100,
                 available_tickets=100,
                 ticket_price=299
            )
          
          
          Event.objects.create(
                 event_code="EVT202",
                 name="Music Night",
                 description="Music concert",
                 venue="Pune",
                 category ="CONCERT",
                 date=timezone.now() + timedelta(days=15),
                 total_tickets=100,
                 available_tickets=100,
                 ticket_price=199
            )
     
     
     def test_search_events_by_name(self):
          response = self.client.get(
               "/api/events/search/?name=Python"
          )

          self.assertEqual(response.status_code, 200)
          self.assertEqual(len(response.data), 1)
          self.assertEqual(
               response.data[0]["event_code"],
               "EVT201" 
          )

     def test_search_events_by_venue(self):
          response = self.client.get(
               "/api/events/search/?venue=Surat"
          )
     
          self.assertEqual(response.status_code, 200)
          self.assertEqual(len(response.data), 1)
          self.assertEqual(
               response.data[0]["event_code"],
               "EVT201" 
          )

     def test_search_events_by_category(self):
          response = self.client.get(
               "/api/events/search/?category=CONFERENCE"
          )
          
          self.assertEqual(response.status_code, 200)
          self.assertEqual(len(response.data), 1)
          self.assertEqual(
               response.data[0]["event_code"],
               "EVT201" 
          )

     def test_search_events_by_date_range(self):
          start_date = (timezone.now() + timedelta(days=5)).date()
          end_date = (timezone.now() + timedelta(days=12)).date()

          response = self.client.get(
               f"/api/events/search/?start_date={start_date}&end_date={end_date}"
          )

          self.assertEqual(response.status_code, 200)
          self.assertEqual(len(response.data), 1)
          self.assertEqual(
               response.data[0]["event_code"],
               "EVT201"
          )

     def test_search_events_by_price_range(self):
               response = self.client.get(
                    "/api/events/search/?min_price=250&max_price=350"
               )
               
               self.assertEqual(response.status_code, 200)
               self.assertEqual(len(response.data), 1)
               self.assertEqual(
                    response.data[0]["event_code"],
                    "EVT201" 
               )
     
class EventCreateAPITest(TestCase):


     def setUp(self):
         self.client = APIClient()

         self.admin = User.objects.create_superuser(
              username="admin",
              email="admin@test.com",
              password="admin123"
         )

         self.normal_user = User.objects.create_user(
              username="user",
              password="user123"
         )

         self.event = Event.objects.create(
              event_code="EVT304",
              name="Old Python Meetup",
              description="Old event",
              date=timezone.now() + timedelta(days=20),
              venue="Surat",
              category="CONFERENCE",
              total_tickets=100,
              available_tickets=100,
              ticket_price=299
         )

         self.event_data = {
              "name":"Python Meetup",
               "description":"python event",
               "date": timezone.now() + timedelta(days=10),
               "venue":"Surat",
               "category":"CONFERENCE",
               "total_tickets":100,
               "available_tickets":100,
               "ticket_price": 299,
               "event_code": "EVT303"
         }

     def test_admin_can_create_event(self):
          self.client.force_authenticate(user=self.admin)


          response = self.client.post(
               "/api/events/",
               self.event_data,
               format="json"
          )

          
          self.assertEqual(response.status_code, 201)
          self.assertEqual(Event.objects.count(), 2)


     def test_normal_user_cannot_create_event(self):
         self.client.force_authenticate(user=self.normal_user)


         response = self.client.post(
              "/api/events/",
              self.event_data,
              format="json"
         )

         self.assertEqual(response.status_code, 403)
         self.assertEqual(Event.objects.count(), 1)


     def test_admin_can_update_event(self):
          self.client.force_authenticate(user=self.admin)


          updated_data = {
               "event_code":"EVT304",
               "name":"Updated Python Meetup",
               "description":"Updated event",
               "date":timezone.now() + timedelta(days=30),
               "venue":"Ahmedabad",
               "category":"CONFERENCE",
               "total_tickets":100,
               "available_tickets":100,
               "ticket_price":399
          }
         
          response = self.client.put(
               f"/api/events/{self.event.id}/",
               updated_data,
               format="json"
          )

          self.assertEqual(response.status_code, 200)


          self.event.refresh_from_db()
          self.assertEqual(self.event.name, "Updated Python Meetup")

     def test_normal_user_cannot_update_event(self):
          self.client.force_authenticate(user=self.normal_user)


          response = self.client.put(
                f"/api/events/{self.event.id}/",
                self.event_data,
                format="json"
          )

          self.assertEqual(response.status_code, 403)


     def test_admin_can_delete_event(self):
          self.client.force_authenticate(user=self.admin)


          response = self.client.delete(
               f"/api/events/{self.event.id}/"
          )


          self.assertEqual(response.status_code, 204)
          self.assertEqual(Event.objects.count(), 0)


     def test_normal_user_cannot_delete_event(self):
          self.client.force_authenticate(user=self.normal_user)

          response = self.client.delete(
               f"/api/events/{self.event.id}/"
          )

          self.assertEqual(response.status_code, 403)
          self.assertEqual(Event.objects.count(), 1)


     def test_admin_can_add_seats(self):
          self.client.force_authenticate(user=self.admin)


          response = self.client.post(
               f"/api/events/{self.event.id}/add-seats/",
               {"seats": 20},
               format="json"
          )

          self.assertEqual(response.status_code, 200)


          self.event.refresh_from_db()
          self.assertEqual(self.event.total_tickets, 120)
          self.assertEqual(self.event.available_tickets, 120)



     def test_normal_user_cannot_add_seats(self):
          self.client.force_authenticate(user=self.normal_user)


          response = self.client.post(
                         f"/api/events/{self.event.id}/add-seats/",
                         {"seats": 20},
                         format="json"
                    )
          
          self.assertEqual(response.status_code, 403)
          
          
          self.event.refresh_from_db()
          self.assertEqual(self.event.total_tickets, 100)
          self.assertEqual(self.event.available_tickets, 100)