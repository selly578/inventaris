from django.db import models
from django.utils import timezone
from employee.models import Employee
from filer.fields.file import FilerFileField
from io import BytesIO
import qrcode

# Create your models here.

class Device(models.Model): 
    TYPE_CHOICES = [
        ('Laptop', 'Laptop'),
        ('Desktop', 'Desktop'),
        ('Tablet', 'Tablet'),
        ('Smartphone', 'Smartphone'),
        ('Printer', 'Printer'),
        ('Scanner', 'Scanner'),
        ('Router', 'Router'),
        ('Switch', 'Switch'),
        ('Server', 'Server'),
        ('Other', 'Other'),
    ]
    name = models.CharField(max_length=100) 
    device_type = models.CharField(max_length=100,choices=TYPE_CHOICES)
    brand = models.CharField(max_length=100)
    purchase_date = models.DateField(null=True,blank=True) 
    serial_number = models.CharField(max_length=100,blank=True,null=True)
    register_id = models.CharField(max_length=100, unique=True,blank=True,null=True)
    user_password = models.CharField(max_length=100, null=True, blank=True)
    admin_password = models.CharField(max_length=100, null=True, blank=True)
    qr_code = models.ImageField(upload_to='qr_codes/', null=True, blank=True,editable=False)
    installed_app = models.ManyToManyField('Software',blank=True,null=True)
    specififation = models.TextField(blank=True,null=True)

    @property
    def owner(self):
        print(Ownership.objects.filter(device=self.id).first().owner)
        ownership = self.ownership.first()
        return ownership.owner  if ownership else None
    
    def save(self,*args,**kwargs):
        super().save(*args,**kwargs)
        if self.purchase_date:
            self.register_id = f"{self.id}/AMANI-BANK-{self.purchase_date.strftime('%m')}/{self.purchase_date.strftime('%Y')}"
        qr = qrcode.QRCode(
            version=None,  # Automatically detects the best size block grid
            error_correction=qrcode.constants.ERROR_CORRECT_H,
            box_size=10,
            border=4
        )

        # 4. Add data and save the image
        buffer = BytesIO()
        qr.add_data(f"https://palm-student-tribunal.ngrok-free.dev/device/{self.id}")
        qr.make(fit=True)

        img = qr.make_image(fill_color="black", back_color="white")
        img.save(buffer, format='PNG')
        buffer.seek(0)

        self.qr_code.save(f"{self.device_type}-{self.register_id}.png", buffer, save=False)
        super().save(update_fields=["qr_code","register_id"])
    def __str__(self):
        return f"{self.name} ({self.device_type}) SN: {self.serial_number}"

class Ownership(models.Model):
    device = models.ForeignKey(Device, on_delete=models.CASCADE,related_name="ownership")
    owner = models.ForeignKey(Employee, on_delete=models.CASCADE,limit_choices_to={"active": True})
    assigned_date = models.DateField(auto_now_add=True)
    end_date = models.DateField(null=True, blank=True)
    notes = models.TextField(null=True, blank=True)
    def save(self,*args,**kwargs):
        if not self.pk:
            previous_owner = Ownership.objects.filter(
                device=self.device, 
                end_date__isnull=True
            ).order_by('-assigned_date').first()
            if previous_owner:
                previous_owner.end_date = timezone.now()
                previous_owner.save()
                print(previous_owner.end_date)
        super().save(*args, **kwargs)
    def __str__(self):
        return f"{self.device.name} owned by {self.owner.name} "

class Software(models.Model):
    name = models.CharField(max_length=100)
    version = models.CharField(max_length=50)
    files = FilerFileField(on_delete=models.CASCADE)
    # installer = models.FileField(upload_to='installers/')
    

    def __str__(self):
        return f"{self.name} {self.version}"

class Credential(models.Model):
    username = models.CharField(max_length=100)
    password = models.CharField(max_length=100)
    service_name = models.CharField(max_length=100)

    def __str__(self):
        return f"{self.service_name} - {self.username}"

class CCTVCamera(models.Model):
    location = models.CharField(max_length=100)

class CCTVReport(models.Model): 
    CONDITIONS_CHOICES = [
        ('Normal', 'Normal'), 
        ('Error', 'Error'),
        ('Offline', 'Offline'),
    ]
    camera = models.ForeignKey(CCTVCamera, on_delete=models.CASCADE)
    timestamp = models.DateTimeField(auto_now_add=True)
    conditions = models.CharField(max_length=10, choices=CONDITIONS_CHOICES)
