# booking/urls.py

from django.urls import path
from . import views

app_name = 'booking'

urlpatterns = [
    path('', views.home, name='home'),
    path('search/', views.search_buses, name='search'),
    path('book/', views.book_ticket, name='book_ticket'),
    path('cancel/', views.cancel_ticket, name='cancel_ticket'),
    path('dashboard/', views.dashboard, name='dashboard'),

    # Stations
    path('add-station/', views.add_station, name='stations_form'),
    path('stations/', views.station_list, name='station_list'),
    path('stations/<int:pk>/', views.station_detail, name='station_detail'),

    # Fare
    path('fare/add/', views.add_fare, name='add_fare'),
    path('fares/', views.fare_list, name='fare_list'),
    path('fares/<int:pk>/', views.fare_detail, name='fare_detail'),

    # Bus
    path('bus/', views.bus_list, name='bus_list'),
    path('bus/create/', views.create_bus, name='create_bus'),
    path('redirect/bus/', views.redirect_to_bus_list, name='redirect_to_bus_list'),
    path('bus/edit/<int:id>/', views.edit_bus, name='edit_bus'),
    path('bus/delete/<int:id>/', views.delete_bus, name='delete_bus'),

    # Customers
    path('customers/', views.customer_list, name='customer_list'),
    path('customer/add/', views.add_customer, name='add_customer'),
    path('customers/<int:pk>/', views.customer_detail, name='customer_detail'),

    # Routes
    path('route/add/', views.add_route, name='add_route'),
    path('routes/', views.route_list, name='route_list'),
    path('routes/<int:pk>/', views.route_detail, name='route_detail'),

    # Bus Capacity
    path('capacities/', views.capacity_list, name='capacity_list'),
    path('capacities/<int:pk>/', views.capacity_detail, name='capacity_detail'),

    # Bookings
    path('bookings/', views.booking_list, name='booking_list'),
    path('bookings/<int:pk>/', views.booking_detail, name='booking_detail'),

    # Cancellations
    path('cancellations/', views.cancel_list, name='cancel_list'),
    path('cancellations/<int:pk>/', views.cancel_detail, name='cancel_detail'),

    # Payments
    path('payments/', views.payment_list, name='payment_list'),
    path('payments/<int:pk>/', views.payment_detail, name='payment_detail'),

    path('register/', views.register, name='register'),
    path('login/', views.user_login, name='login'),
    path('logout/', views.user_logout, name='logout'),
]
