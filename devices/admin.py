from django.contrib import admin
from django.utils.html import format_html
from import_export.admin import ImportExportModelAdmin
from .models import Device
from .models import Software
from .models import Credential
from .models import CCTVCamera
from .models import CCTVReport
from .models import Ownership
from .resource import DeviceResource,OwnershipResource
# Register your models here.

@admin.register(Device)
class DeviceAdmin(ImportExportModelAdmin):
    list_display = ('register_id','name', 'device_type', 'brand', 'purchase_date', 'serial_number','qrcode','current_owner')
    search_fields = ('name', 'device_type', 'brand', 'serial_number','register_id')
    list_filter = ('device_type', 'brand', 'purchase_date')
    readonly_fields = ('register_id',)
    filter_horizontal = ('installed_app',)
    resource_classes = (DeviceResource,)
    
    
    def current_owner(self,obj):
        if obj:
            owner: Ownership = Ownership.objects.filter(device=obj.id).first()
            if owner:
                return owner.owner.name
    def qrcode(self,obj):
        if obj and obj.qr_code:
            return format_html(
                '<img src="{}" width="80" height="80" />',
                obj.qr_code.url
            )
        return "-"

  
@admin.register(Ownership)
class OwnershipAdmin(ImportExportModelAdmin):
    list_display = ('device', 'owner', 'assigned_date', 'end_date','ownership')
    search_fields = ('device__name', 'owner__name')
    list_filter = ('assigned_date', 'end_date','device')
    autocomplete_fields = ('owner','device')
    resource_classes = (OwnershipResource,)

    def ownership(self,obj: Ownership):
        if obj and obj.device.qr_code:
            return format_html(
                '<img src="{}" width="80" height="80" />',
                obj.device.qr_code.url
            )
        return "-"

    def get_exclude(self,request,obj=None):
        exclude = list(super().get_exclude(request, obj) or [])
        if obj is None:
            exclude.append('end_date')
        return exclude


@admin.register(Software)
class SoftwareAdmin(admin.ModelAdmin):
    list_display = ('name', 'version','files')
    search_fields = ('name', 'version')
    list_filter = ('version',)

@admin.register(Credential)
class CredentialAdmin(admin.ModelAdmin):
    list_display = ('service_name', 'username', 'password')
    search_fields = ('service_name', 'username')
    list_filter = ('service_name',)

@admin.register(CCTVCamera)
class CCTVCameraAdmin(admin.ModelAdmin):
    list_display = ('id','location',)

@admin.register(CCTVReport)
class CCTVReportAdmin(admin.ModelAdmin):
    list_display = ('camera', 'timestamp', 'conditions')
    search_fields = ('camera__location',)
    list_filter = ('conditions',)