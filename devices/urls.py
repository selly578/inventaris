from django.urls import path
from .views import device

urlpatterns = [
    path("device/<int:id>",device,name="device")
]
