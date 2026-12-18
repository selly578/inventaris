from django.utils.html import format_html
from import_export.resources import ModelResource
from import_export.fields import Field
from .models import Device,Ownership

class DeviceResource(ModelResource):
    owner = Field(
        column_name='owner'
    )
    def dehydrate_owner(self, obj):
        if obj:
            owner: Ownership = Ownership.objects.filter(device=obj.id,owner__end_date_is_null=True).first()
            if owner:
                return owner.owner.name
    class Meta:
        model = Device
        import_id_fields = ('id',)
        fields = ('id','register_id','name','device_type','brand','serial_number','purchase_date','owner')
        skip_unchanged = True

class OwnershipResource(ModelResource):
    qr = Field(
        column_name='qr'
    )

    def dehydrate_qr(self, obj):
        if obj and obj.device.qr_code:
            return obj.device.qr_code.url
        return "-"
    class Meta:
        model = Ownership
        fields = ('id','device','asigned_date','qr')