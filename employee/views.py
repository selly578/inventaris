from django.shortcuts import render,get_object_or_404
from django.http import HttpRequest 
from .models import Employee

# Create your views here.

def employee(request: HttpRequest,id: int):
    employee: Employee = get_object_or_404(Employee,id=id)

    return render(request,"employee.html",{"employee": employee})