from django.contrib import admin
from .models import Stations, Fare, BusDetails, Customer, RouteTable, BusCapacity, TicketBooking, TicketCancel, Payment

admin.site.register([Stations, Fare, BusDetails, Customer, RouteTable, BusCapacity, TicketBooking, TicketCancel, Payment])
