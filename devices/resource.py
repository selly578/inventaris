from import_export.resources import ModelResource
from .models import Device

class DeviceResource(ModelResource):
    class Meta:
        model = Device
        import_id_fields = ("id",)
        fields = ("id","name","device_type","brand","serial_number","purchase_date")
        skip_unchanged = True