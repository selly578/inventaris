from django.shortcuts import render
from django.http import HttpRequest
from .models import Device

# Create your views here.
def device(request: HttpRequest,id: int):
    device = Device.objects.filter(id=id).first()
    print(device)
    return render(request,"device.html",{"device": device})