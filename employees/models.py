from django.db import models
from django.contrib.auth.models import User

class Employee(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)

    # Personal (Employee editable – mandatory)
    first_name = models.CharField(max_length=50)
    middle_name = models.CharField(max_length=50, blank=True)
    last_name = models.CharField(max_length=50)
    date_of_birth = models.DateField()

    # aadhaar_number = models.CharField(max_length=12, unique=True)
    # pan_number = models.CharField(max_length=10, unique=True)
    aadhaar_number = models.CharField(max_length=12)
    pan_number = models.CharField(max_length=10)


    mobile = models.CharField(max_length=15)
    personal_email = models.EmailField()

    emergency_contact_name = models.CharField(max_length=100)
    emergency_contact_number = models.CharField(max_length=15)

    current_address = models.TextField()

    # Employment (Admin only)
    employee_id = models.CharField(max_length=20, unique=True, null=True, blank=True)
    designation = models.CharField(max_length=100, null=True, blank=True)
    department = models.CharField(max_length=100, null=True, blank=True)

    reporting_manager = models.ForeignKey(
        "self",
        null=True,
        blank=True,
        on_delete=models.SET_NULL,
        related_name="reportees"
    )

    date_of_joining = models.DateField(null=True, blank=True)

    employment_type = models.CharField(
        max_length=20,
        choices=[
            ("FULL_TIME", "Full Time"),
            ("CONTRACT", "Contract"),
            ("INTERN", "Intern"),
        ],
        null=True,
        blank=True
    )

    work_location = models.CharField(max_length=100, null=True, blank=True)

    # Banking (Admin only – sensitive)
    bank_name = models.CharField(max_length=100, null=True, blank=True)
    account_number = models.CharField(max_length=30, null=True, blank=True)
    ifsc_code = models.CharField(max_length=15, null=True, blank=True)

    uan_number = models.CharField(max_length=20, null=True, blank=True)
    esic_number = models.CharField(max_length=20, null=True, blank=True)

    def __str__(self):
        return f"{self.first_name} {self.last_name}"
