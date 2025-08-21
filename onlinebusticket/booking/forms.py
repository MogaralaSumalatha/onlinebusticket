from django import forms
from django.contrib.auth.models import User
from .models import (Stations, Fare, BusDetails, Customer, RouteTable, BusCapacity, TicketBooking,
                     TicketCancel, Payment, Route)
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.core.exceptions import ValidationError

class StationsForm(forms.ModelForm):
    class Meta:
        model = Stations
        fields = '__all__'


class FareForm(forms.ModelForm):
    class Meta:
        model = Fare
        fields = '__all__'

class RouteTableForm(forms.ModelForm):
    class Meta:
        model = RouteTable
        fields = '__all__'


class BusCapacityForm(forms.ModelForm):
    class Meta:
        model = BusCapacity
        fields = '__all__'


class TicketBookingForm(forms.ModelForm):
    class Meta:
        model = TicketBooking
        fields = '__all__'

class TicketCancelForm(forms.ModelForm):
    class Meta:
        model = TicketCancel
        fields = '__all__'

class PaymentForm(forms.ModelForm):
    class Meta:
        model = Payment
        fields = '__all__'


class RouteForm(forms.ModelForm):
    class Meta:
        model = Route
        fields = '__all__'

class BusForm(forms.ModelForm):
    class Meta:
        model = BusDetails
        fields = '__all__'

class CustomerForm(forms.ModelForm):
    class Meta:
        model = Customer
        fields = '__all__'

# Form for user registration
class RegisterForm(UserCreationForm):
    email = forms.EmailField(required=True)

    class Meta:
        model = User
        fields = ["username", "email", "password1", "password2"]

    # Additional validation to ensure email is unique
    def clean_email(self):
        email = self.cleaned_data.get('email')
        if User.objects.filter(email=email).exists():
            raise ValidationError("Email address is already registered.")
        return email

