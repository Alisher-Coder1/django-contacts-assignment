from django.urls import path
from .views import assistant_contacts, assistant_home

urlpatterns = [
    path("", assistant_home, name="assistant_home"),
    path("contacts/", assistant_contacts, name="assistant_contacts"),
]
