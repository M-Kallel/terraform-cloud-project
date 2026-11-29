import uuid
from django.conf import settings
from django.db import models

class Trip(models.Model):
    name = models.CharField(max_length=80, unique=True)
    kind = models.CharField(max_length=30)
    photo = models.SlugField()
    days = models.PositiveSmallIntegerField()
    price = models.PositiveIntegerField()
    route = models.JSONField()

    def __str__(self):
        return self.name

class Booking(models.Model):
    reference = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    trip = models.ForeignKey(Trip, on_delete=models.PROTECT)
    departure = models.DateField()
    guests = models.PositiveSmallIntegerField()
    total = models.PositiveIntegerField()
    cancelled = models.BooleanField(default=False)
    created = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created"]
