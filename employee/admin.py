from django.contrib import admin
from import_export.admin import ImportExportModelAdmin
from django.urls import path, reverse
from django.shortcuts import redirect
from django.conf import settings
from django.db import transaction
from datetime import datetime
import msal
import requests
from .models import Employee
from .resource import EmployeeResource

# Register your models here.

@admin.register(Employee)
class EmployeeAdmin(ImportExportModelAdmin):
    def get_urls(self):
        urls = super().get_urls()
        new_urls = [
            path(
                "sync-employee/",
                self.admin_site.admin_view(self.sync_employee_view),
                name="employee_employee_sync_employee",
            ),
        ]

        return new_urls + urls

    def sync_employee_view(self,request):
        app = msal.ConfidentialClientApplication(
            settings.CLIENT_ID,
            authority=f"https://login.microsoftonline.com/{settings.TENANT_ID}",
            client_credential=settings.CLIENT_SECRET
        )

        result = app.acquire_token_for_client(
            scopes=["https://graph.microsoft.com/.default"]
        )

        if "access_token" not in result:
            print("AUTHENTICATION FAILED!")
            print(result.get("error"))
            print(result.get("error_description"))
            raise SystemExit(1)

        print("Authentication successful!")

        # 2. Request Microsoft Graph
        url = "https://graph.microsoft.com/v1.0/users"

        params = {
            "$select": (
                "displayName,mail,userPrincipalName,"
                "accountEnabled,jobTitle,department,createdDateTime,accountEnabled"
            ),    
            "$filter": "accountEnabled eq true and endsWith(userPrincipalName, '@amanibank.id') and userType eq 'Member'",
            
        }

        headers = {
            "Authorization": f"Bearer {result['access_token']}"
        }

        response = requests.get(
            url,
            headers=headers,
            params=params,
            timeout=30
        )

        print("HTTP Status:", response.status_code)

        if response.status_code == 200:
            data = response.json()

            print("\nEMPLOYEE LIST:")
            employees = data["value"]
            print(data)
            with transaction.atomic():
                instances = [
                    Employee(
                        name=employee["displayName"],
                        email=employee["mail"] if employee["mail"] else "-",
                        position=employee["jobTitle"] if employee["jobTitle"] else "-" ,
                        department=employee["department"] if employee["department"] else "-",
                        date_joined= datetime.fromisoformat(employee["createdDateTime"].replace("Z", "+00:00")),

                        active=True
                    )

                    for employee in employees
                ]

                Employee.objects.bulk_create(
                    instances,
                    update_conflicts=True,
                    unique_fields=["email"],
                    update_fields=["position","department","date_joined","date_joined","active"],
                    batch_size=10
                )

        else:
            print(response.text)
        changelist_url = reverse(
            f'admin:{self.model._meta.app_label}_{self.model._meta.model_name}_changelist'
        )
        return redirect(changelist_url)

    

    change_list_template = 'admin/employee/employee/change_list.html'
    list_display = ('name', 'email', 'position', 'department', 'date_joined')
    search_fields = ('name', 'email', 'position', 'department')
    list_filter = ('department', 'date_joined')
    resource_classes = (EmployeeResource,)
