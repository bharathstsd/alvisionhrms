from django.db.models.signals import post_save
from django.dispatch import receiver
from django.contrib.auth.models import User
from .models import Employee
from datetime import date

@receiver(post_save, sender=User)
def create_employee_profile(sender, instance, created, **kwargs):
    if created:
        Employee.objects.create(
            user=instance,
            phone="",
            designation="",
            joining_date=date.today(),
            hourly_rate=0
        )
