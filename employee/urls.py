from django.urls import path
from .views import employee

urlpatterns = [
    path("employee/<int:id>",employee,name="employee_data")
]
