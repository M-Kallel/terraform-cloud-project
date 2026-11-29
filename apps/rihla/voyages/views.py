from django.contrib import messages
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
from django.http import HttpResponse
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST
from .forms import BookingForm
from .models import Booking, Trip

def home(request):
    category = request.GET.get("categorie","")
    trips = Trip.objects.all().order_by("id")
    categories = list(trips.order_by("kind").values_list("kind", flat=True).distinct())
    if category in categories:
        trips = trips.filter(kind=category)
    else:
        category = ""
    return render(request,"home.html",dict(trips=trips,categories=categories,category=category))

def detail(request, pk):
    trip = get_object_or_404(Trip,pk=pk)
    form = BookingForm(request.POST if request.method == "POST" else None)
    if request.method == "POST":
        if not request.user.is_authenticated:
            from django.contrib.auth.views import redirect_to_login
            return redirect_to_login(request.path)
        if form.is_valid():
            guests = form.cleaned_data["guests"]
            Booking.objects.create(user=request.user,trip=trip,guests=guests,
                departure=form.cleaned_data["departure"],total=trip.price*guests)
            messages.success(request,"Votre réservation a été enregistrée.")
            return redirect("bookings")
    return render(request,"detail.html",dict(trip=trip,form=form))

@login_required
def bookings(request):
    return render(request,"bookings.html",{"items":Booking.objects.filter(user=request.user).select_related("trip")})

@login_required
@require_POST
def cancel(request, ref):
    item = get_object_or_404(Booking,reference=ref,user=request.user)
    item.cancelled = True
    item.save(update_fields=["cancelled"])
    messages.success(request,"Votre réservation est annulée.")
    return redirect("bookings")

def signup(request):
    form = UserCreationForm(request.POST if request.method=="POST" else None)
    if request.method=="POST" and form.is_valid():
        login(request,form.save())
        return redirect("home")
    return render(request,"auth.html",dict(form=form,signup=True))

def health(request):
    return HttpResponse("ok\n",content_type="text/plain")
