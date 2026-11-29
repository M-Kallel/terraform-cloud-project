from django.contrib import admin
from .models import Booking, Trip
admin.site.register(Trip)

@admin.register(Booking)
class BookingAdmin(admin.ModelAdmin):
    list_display = ("trip","user","departure","guests","total","cancelled")
    list_filter = ("cancelled","trip")
    readonly_fields = ("reference","created","total")
    def has_add_permission(self, request):
        return False
    def get_readonly_fields(self, request, obj=None):
        return ("reference","created","total","trip","guests","user","departure")
