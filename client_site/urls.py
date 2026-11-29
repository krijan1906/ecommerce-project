from django.urls import path
from . import views

app_name = 'client_site'

urlpatterns = [
    path('dashboard/',views.client_dashboard,name="dashboard"),
    path('logout/',views.logout_view,name="logout"),
]