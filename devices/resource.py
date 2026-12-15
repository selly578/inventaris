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
        import_id_fields = ("id",)
        fields = ("id","register_id","name","device_type","brand","serial_number","purchase_date","owner")
        skip_unchanged = True