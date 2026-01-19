from django.db import models
from employees.models import Employee

class Attendance(models.Model):
    employee = models.ForeignKey(Employee, on_delete=models.CASCADE)
    login_time = models.DateTimeField()
    logout_time = models.DateTimeField(null=True, blank=True)
    total_hours = models.DecimalField(max_digits=5, decimal_places=2, null=True)

    def __str__(self):
        return f"{self.employee} - {self.login_time.date()}"

from django.db import models
from django.contrib.auth.models import User

# from django.db import models
from employees.models import Employee

from django.db import models
from django.contrib.auth.models import User
from employees.models import Employee

# attendance/models.py

class WorkStatus(models.Model):
    STATUS_CHOICES = [
        ("FIELD", "Out on Field Duty"),
        ("WFH", "Work From Home"),
        ("OFFICE", "In Office"),
    ]

    employee = models.ForeignKey(Employee, on_delete=models.CASCADE)
    status = models.CharField(max_length=10, choices=STATUS_CHOICES)

    start_time = models.DateTimeField()
    end_time = models.DateTimeField(null=True, blank=True)
        # 📍 Location fields
    start_lat = models.DecimalField(max_digits=9, decimal_places=6, null=True, blank=True)
    start_lng = models.DecimalField(max_digits=9, decimal_places=6, null=True, blank=True)
    end_lat = models.DecimalField(max_digits=9, decimal_places=6, null=True, blank=True)
    end_lng = models.DecimalField(max_digits=9, decimal_places=6, null=True, blank=True)



    date = models.DateField()

    def duration_hours(self):
        if self.end_time:
            delta = self.end_time - self.start_time
            return round(delta.total_seconds() / 3600, 2)
        return 0



