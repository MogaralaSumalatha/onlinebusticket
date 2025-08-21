from django.db import models
from django.core.exceptions import ValidationError

# models.py
from django.db import models

class Stations(models.Model):
    station_name = models.CharField(max_length=100)  # This is the field you should be using in your form
    location = models.CharField(max_length=100)

    def __str__(self):
        return self.station_name
class Fare(models.Model):
    distance = models.DecimalField(max_digits=6, decimal_places=2)
    price = models.DecimalField(max_digits=6, decimal_places=2)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.distance} km - ₹{self.price}"
class BusDetails(models.Model):
    bus_number = models.CharField(max_length=100)
    bus_name = models.CharField(max_length=100)
    source = models.CharField(max_length=100)
    destination = models.CharField(max_length=100)
    departure_time = models.DateTimeField()
    arrival_time = models.DateTimeField()
    total_seats = models.IntegerField()
    route_number = models.CharField(max_length=100, null=True, blank=True)  # Add this field
    capacity = models.IntegerField(null=True, blank=True)  # Add this field

    def save(self, *args, **kwargs):
        from .models import Stations

        # Create source station if it doesn't exist
        Stations.objects.get_or_create(
            station_name=self.source,
            defaults={'location': 'Unknown'}
        )

        # Create destination station if it doesn't exist
        Stations.objects.get_or_create(
            station_name=self.destination,
            defaults={'location': 'Unknown'}
        )

        super(BusDetails, self).save(*args, **kwargs)

    def __str__(self):
        return f"{self.bus_number} - {self.bus_name}"


class Customer(models.Model):
    customer_number = models.CharField(max_length=50)
    first_name = models.CharField(max_length=50)
    last_name = models.CharField(max_length=50)
    contact_number = models.CharField(max_length=20)
    email_id = models.EmailField(unique=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.first_name} {self.last_name}"

class RouteTable(models.Model):
    route_number = models.CharField(max_length=50)
    station = models.ForeignKey(Stations, on_delete=models.CASCADE)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.route_number} - {self.station.station_name}"
class BusCapacity(models.Model):
    bus = models.ForeignKey(BusDetails, on_delete=models.CASCADE, related_name='capacities')
    available_capacity = models.PositiveIntegerField()
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def clean(self):
        if self.available_capacity < 0:
            raise ValidationError("Capacity cannot be negative.")
        if self.available_capacity > self.bus.capacity:
            raise ValidationError("Capacity cannot exceed total bus capacity.")

    def save(self, *args, **kwargs):
        self.full_clean()
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.bus.bus_number} - {self.available_capacity} seats left"
class TicketBooking(models.Model):
    customer = models.ForeignKey('Customer', on_delete=models.CASCADE)
    bus = models.ForeignKey('BusDetails', on_delete=models.CASCADE)
    source_station = models.ForeignKey('Stations', related_name="source_station", on_delete=models.CASCADE)
    destination_station = models.ForeignKey('Stations', related_name="destination_station", on_delete=models.CASCADE)
    fare = models.DecimalField(max_digits=10, decimal_places=2)
    seat_booked = models.IntegerField()

    def __str__(self):
        return f"Ticket {self.id} - {self.customer.name}"

class TicketCancel(models.Model):
    ticket_booking = models.ForeignKey(TicketBooking, on_delete=models.CASCADE)
    seat_canceled = models.PositiveIntegerField()
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"Canceled {self.seat_canceled} seat(s) for {self.ticket_booking.id}"
class Payment(models.Model):
    customer = models.ForeignKey(Customer, on_delete=models.CASCADE)
    ticket_booking = models.ForeignKey(TicketBooking, on_delete=models.CASCADE)
    total_amount_paid = models.DecimalField(max_digits=7, decimal_places=2)
    payment_mode = models.CharField(max_length=50)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"₹{self.total_amount_paid} paid by {self.customer.first_name}"
class Route(models.Model):
    bus_number = models.CharField(max_length=20)
    source_station = models.ForeignKey(Stations, on_delete=models.CASCADE, related_name='route_source')
    destination_station = models.ForeignKey(Stations, on_delete=models.CASCADE, related_name='route_destination')
    departure_time = models.TimeField()
    arrival_time = models.TimeField()
    fare = models.DecimalField(max_digits=10, decimal_places=2)

    def __str__(self):
        return f"{self.source_station.name} to {self.destination_station.name} - {self.bus_number}"

