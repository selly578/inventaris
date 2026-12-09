from django.contrib import admin
from import_export.admin import ImportExportModelAdmin
from .models import Employee
from .resource import EmployeeResource

# Register your models here.

@admin.register(Employee)
class EmployeeAdmin(ImportExportModelAdmin):
    list_display = ('name', 'email', 'position', 'department', 'date_joined')
    search_fields = ('name', 'email', 'position', 'department')
    list_filter = ('department', 'date_joined')
    resource_classes = (EmployeeResource,)
