from django.urls import path
from . import views

urlpatterns = [
    path('', views.gempa_terkini, name='gempa_terkini'),
]
