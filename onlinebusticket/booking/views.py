# booking/views.py
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, authenticate, logout
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import BusDetails, BusCapacity, TicketBooking, TicketCancel, Customer, Stations, Fare, Payment, Route
from django.shortcuts import render, redirect
from .forms import StationsForm, TicketBookingForm, TicketCancelForm, BusForm, CustomerForm, RouteForm, FareForm, RegisterForm
from django.http import HttpResponseRedirect
from django.urls import reverse


@login_required
def home(request):
    return render(request, 'booking/home.html')

def search_buses(request):
    stations = Stations.objects.all()
    buses = None

    source_id = request.GET.get('source')
    destination_id = request.GET.get('destination')

    if source_id and destination_id:
        try:
            source_station = Stations.objects.get(id=source_id)
            destination_station = Stations.objects.get(id=destination_id)

            # Filter buses where source and destination match the station names
            buses = BusDetails.objects.filter(
                source__iexact=source_station.station_name,
                destination__iexact=destination_station.station_name
            )
        except Stations.DoesNotExist:
            buses = []

    return render(request, 'booking/search.html', {
        'stations': stations,
        'buses': buses
    })

def book_ticket(request):
    if request.method == 'POST':
        form = TicketBookingForm(request.POST)
        if form.is_valid():
            # Extract cleaned data
            customer = form.cleaned_data['customer']
            bus = form.cleaned_data['bus']
            source_name = form.cleaned_data['source_station']
            destination_name = form.cleaned_data['destination_station']
            fare = form.cleaned_data['fare']
            seat_booked = form.cleaned_data['seat_booked']

            # Get or create stations by name
            source_station, _ = Stations.objects.get_or_create(
                station_name=source_name.station_name,
                defaults={'location': source_name.location}
            )
            destination_station, _ = Stations.objects.get_or_create(
                station_name=destination_name.station_name,
                defaults={'location': destination_name.location}
            )

            # Save booking
            TicketBooking.objects.create(
                customer=customer,
                bus=bus,
                source_station=source_station,
                destination_station=destination_station,
                fare=fare,
                seat_booked=seat_booked
            )

            messages.success(request, 'Ticket booked successfully!')
            return redirect('booking:home')
    else:
        form = TicketBookingForm()

    return render(request, 'booking/book_ticket.html', {'form': form})

def cancel_ticket(request):
    if request.method == 'POST':
        form = TicketCancelForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Ticket canceled successfully!')
            return redirect('booking:home')
    else:
        form = TicketCancelForm()
    return render(request, 'booking/cancel_ticket.html', {'form': form})

@login_required
def dashboard(request):
    bookings = TicketBooking.objects.filter(customer__email_id=request.user.email)
    return render(request, 'booking/dashboard.html', {'bookings': bookings})


# View to register a new user
def register(request):
    # If the form was submitted
    if request.method == 'POST':
        form = RegisterForm(request.POST)  # Bind data to form
        if form.is_valid():
            form.save()  # Save the new user
            return redirect('booking:login')  # Redirect to login after registration
    else:
        form = RegisterForm()  # Display empty form for GET request
    return render(request, 'booking/signup.html', {'form': form})  # Render registration form


# View to log in a user
def user_login(request):
    if request.method == 'POST':
        username = request.POST['username']  # Get username from form
        password = request.POST['password']  # Get password from form
        user = authenticate(username=username, password=password)  # Authenticate user
        if user:
            login(request, user)  # Log in the user
            return redirect('booking:dashboard')  # Redirect to dashboard on success
    return render(request, 'booking/login.html')  # Render login form


# View to log out a user
def user_logout(request):
    logout(request)  # Log out current user
    return redirect('booking:login')  # Redirect to login page

# booking/views.py
def add_station(request):
    if request.method == 'POST':
        form = StationsForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('booking:station_list')  # or any success URL
    else:
        form = StationsForm()
    return render(request, 'booking/stations_form.html', {'form': form})

def station_list(request):
    stations = Stations.objects.all()
    return render(request, 'booking/station_list.html', {'stations': stations})

def station_detail(request, pk):
    station = get_object_or_404(Stations, pk=pk)
    return render(request, 'booking/station_detail.html', {'station': station})


# Fare List View
def add_fare(request):
    if request.method == 'POST':
        form = FareForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('fare_list')  # or wherever you want
    else:
        form = FareForm()
    return render(request, 'booking/add_fare.html', {'form': form})
def fare_list(request):
    fares = Fare.objects.all()  # Get all fares
    return render(request, 'booking/fare_list.html', {'fares': fares})
# Fare Detail View
def fare_detail(request, pk):
    fare = get_object_or_404(Fare, pk=pk)  # Get fare by primary key
    return render(request, 'booking/fare_detail.html', {'fare': fare})

# Bus Views
def create_bus(request):
    if request.method == 'POST':
        form = BusForm(request.POST)
        if form.is_valid():
            form.save()  # Save the new bus to the database
            return redirect('booking:bus_list')  # Redirect to the bus list page
    else:
        form = BusForm()

    return render(request, 'booking/create_bus.html', {'form': form})

def edit_bus(request, id):
    bus = get_object_or_404(BusDetails, id=id)

    if request.method == 'POST':
        form = BusForm(request.POST, instance=bus)
        if form.is_valid():
            form.save()
            return redirect('booking:bus_list')  # Redirect to bus list after saving
    else:
        form = BusForm(instance=bus)

    return render(request, 'booking/edit_bus.html', {'form': form, 'bus': bus})

def bus_list(request):
    buses = BusDetails.objects.all()  # Get all buses from the database
    return render(request, 'booking/bus_list.html', {'buses': buses})



def bus_detail(request, pk):
    bus = get_object_or_404(BusDetails, pk=pk)
    return render(request, 'booking/bus_detail.html', {'bus': bus})

# Customer Views
def add_customer(request):
    if request.method == 'POST':
        form = CustomerForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('booking:customer_list')  # or wherever you want to go
    else:
        form = CustomerForm()
    return render(request, 'booking/add_customer.html', {'form': form})
def customer_list(request):
    customers = Customer.objects.all()
    return render(request, 'booking/customer_list.html', {'customers': customers})

def customer_detail(request, pk):
    customer = get_object_or_404(Customer, pk=pk)
    return render(request, 'booking/customer_detail.html', {'customer': customer})

# Route Views
def add_route(request):
    if request.method == 'POST':
        form = RouteForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('route_list')  # or wherever you want
    else:
        form = RouteForm()
    return render(request, 'booking/add_route.html', {'form': form})

def route_list(request):
    routes = Route.objects.all()
    return render(request, 'booking/route_list.html', {'routes': routes})

def route_detail(request, pk):
    route = get_object_or_404(Route, pk=pk)
    return render(request, 'booking/route_detail.html', {'route': route})

# Capacity Views
def capacity_list(request):
    capacities = BusCapacity.objects.all()
    return render(request, 'booking/capacity_list.html', {'capacities': capacities})

def capacity_detail(request, pk):
    capacity = get_object_or_404(BusCapacity, pk=pk)
    return render(request, 'booking/capacity_detail.html', {'capacity': capacity})

# Ticket Booking Views
def booking_list(request):
    bookings = TicketBooking.objects.all()
    return render(request, 'booking/booking_list.html', {'bookings': bookings})

def booking_detail(request, pk):
    booking = get_object_or_404(TicketBooking, pk=pk)
    return render(request, 'booking/booking_detail.html', {'booking': booking})

# Ticket Cancellation Views
def cancel_list(request):
    cancellations = TicketCancel.objects.all()
    return render(request, 'booking/cancel_list.html', {'cancellations': cancellations})

def cancel_detail(request, pk):
    cancellation = get_object_or_404(TicketCancel, pk=pk)
    return render(request, 'booking/cancel_detail.html', {'cancellation': cancellation})

# Payment Views
def payment_list(request):
    payments = Payment.objects.all()
    return render(request, 'booking/payment_list.html', {'payments': payments})

def payment_detail(request, pk):
    payment = get_object_or_404(Payment, pk=pk)
    return render(request, 'booking/payment_detail.html', {'payment': payment})


def delete_bus():
    return None

def redirect_to_bus_list(request):
    # Redirecting to the bus list page using reverse lookup
    return HttpResponseRedirect(reverse('bus_list'))