from django.contrib import admin
from .models import Credential

# Register your models here.
@admin.register(Credential)
class CredentialAdmin(admin.ModelAdmin):
    list_display = ('service_name', 'username', 'password')
    search_fields = ('service_name', 'username')
    list_filter = ('service_name',)