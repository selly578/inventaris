from import_export.resources import ModelResource
from .models import Employee

class EmployeeResource(ModelResource):
    class Meta:
        model = Employee
        import_id_fields = ("email",)
        skip_unchanged = True