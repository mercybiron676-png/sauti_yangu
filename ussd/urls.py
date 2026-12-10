from django.urls import path
from .views import ussd_callback, resource_list, donate, mpesa_callback

urlpatterns = [
    path('callback/', ussd_callback, name='ussd_callback'),
    path('resources/', resource_list, name='resource_list'),
    path('donate/', donate, name='donate'),
    path('mpesa/callback/', mpesa_callback, name='mpesa_callback'),
]