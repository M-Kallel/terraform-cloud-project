from datetime import timedelta
from django.contrib.auth.models import User
from django.test import TestCase
from django.utils import timezone
from .models import Trip, Booking

class VisitorJourney(TestCase):
    def test_reservation(self):
        self.assertEqual(Trip.objects.count(),7)
        self.assertContains(self.client.get("/"),"Monastir")
        self.assertNotContains(self.client.get("/?categorie=Nature"),"Tozeur")
        trip = Trip.objects.get(name="Djerba")
        url = f"/sejours/{trip.pk}/"
        self.assertContains(self.client.get(url),"Djerba")
        self.assertContains(self.client.get("/connexion/"),"Bienvenue")
        user = User.objects.create_user("mootez")
        self.client.force_login(user)
        data = {"guests":2,"departure":timezone.localdate(),"total":1}
        self.client.post(url,dict(data,departure=timezone.localdate()-timedelta(days=1)))
        self.assertFalse(Booking.objects.exists())
        self.client.post(url,data)
        item = Booking.objects.get()
        self.assertEqual(item.total,700)
        self.assertContains(self.client.get("/reservations/"),"Djerba")
        other = User.objects.create_user("autre")
        self.client.force_login(other)
        cancel = f"/reservations/{item.pk}/annuler/"
        self.assertEqual(self.client.post(cancel).status_code,404)
        self.assertNotContains(self.client.get("/reservations/"),"Djerba")
        self.client.force_login(user)
        self.client.post(cancel)
        self.assertContains(self.client.get("/reservations/"),"Annulée")
        self.assertEqual(self.client.get("/health").content,b"ok\n")
