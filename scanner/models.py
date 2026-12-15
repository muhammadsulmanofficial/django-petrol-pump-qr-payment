from django.db import models

class QRCode(models.Model):
    data = models.CharField(max_length=255) # Column 1: QR ka TEXT content
    mobile_number = models.CharField(max_length=10) # Column 2: Mobile number


    def __str__(self):
        return f"{self.data} - {self.mobile_number}"
    