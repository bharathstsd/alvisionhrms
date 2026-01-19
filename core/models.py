from django.db import models

class OfficeIP(models.Model):
    name = models.CharField(max_length=100)
    ip_range = models.CharField(
        max_length=50,
        help_text="Example: 192.168.1.0/24 or 203.0.113.10"
    )
    active = models.BooleanField(default=True)

    def __str__(self):
        return f"{self.name} - {self.ip_range}"
