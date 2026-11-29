from django import forms
from django.utils import timezone

class BookingForm(forms.Form):
    departure = forms.DateField(label="Date de départ", widget=forms.DateInput(attrs={"type":"date"}))
    guests = forms.TypedChoiceField(label="Voyageurs", coerce=int, choices=[(i,str(i)) for i in range(1,9)])

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields["departure"].widget.attrs["min"] = timezone.localdate().isoformat()

    def clean_departure(self):
        date = self.cleaned_data["departure"]
        if date < timezone.localdate():
            raise forms.ValidationError("Choisissez une date à partir d’aujourd’hui.")
        return date
