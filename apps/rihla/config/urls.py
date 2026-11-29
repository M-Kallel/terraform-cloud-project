from django.contrib import admin
from django.contrib.auth import views as auth
from django.urls import path
from django.views.generic import TemplateView
from voyages import views

urlpatterns = [
    path("",views.home,name="home"), path("sejours/<int:pk>/",views.detail,name="detail"),
    path("reservations/",views.bookings,name="bookings"),
    path("reservations/<uuid:ref>/annuler/",views.cancel,name="cancel"),
    path("inscription/",views.signup,name="signup"),
    path("connexion/",auth.LoginView.as_view(template_name="auth.html"),name="login"),
    path("deconnexion/",auth.LogoutView.as_view(),name="logout"),
    path("credits/",TemplateView.as_view(template_name="credits.html"),name="credits"),
    path("health",views.health),path("admin/",admin.site.urls),
]
