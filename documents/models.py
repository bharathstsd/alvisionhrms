from django.db import models
from employees.models import Employee

class Document(models.Model):
    DOC_TYPE_CHOICES = [
        ("AADHAAR", "Aadhaar"),
        ("PAN", "PAN Card"),
        ("RESUME", "Resume"),
        ("PHOTO", "Photo"),
        ("EDU_10", "10th Certificate"),
        ("EDU_INTER", "Inter Certificate"),
        ("EDU_GRAD", "Graduation"),
        ("EDU_PG", "Post Graduation"),
        ("EDU_PHD", "Doctorate"),
        ("EDU_OTHER", "Other Education"),
        ("BANK", "Bank Proof"),
        ("UPI", "UPI"),
    ]

    employee = models.ForeignKey(Employee, on_delete=models.CASCADE)
    doc_type = models.CharField(max_length=20, choices=DOC_TYPE_CHOICES)
    file = models.FileField(upload_to="documents/")
    status = models.CharField(
        max_length=20,
        choices=[
            ("PENDING", "Pending"),
            ("APPROVED", "Approved"),
            ("REJECTED", "Rejected"),
        ],
        default="PENDING"
    )
    uploaded_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ("employee", "doc_type")
