from django import forms
from .models import Employee


INPUT_CLASS = (
    "w-full px-4 py-2 border rounded-lg "
    "focus:outline-none focus:ring-2 focus:ring-slate-800"
)

TEXTAREA_CLASS = (
    "w-full px-4 py-2 border rounded-lg "
    "focus:outline-none focus:ring-2 focus:ring-slate-800 resize-none"
)


class EmployeeProfileForm(forms.ModelForm):
    class Meta:
        model = Employee
        fields = [
            "first_name",
            "middle_name",
            "last_name",
            "date_of_birth",
            "aadhaar_number",
            "pan_number",
            "mobile",
            "personal_email",
            "emergency_contact_name",
            "emergency_contact_number",
            "current_address",
        ]

        widgets = {
            "first_name": forms.TextInput(attrs={"class": INPUT_CLASS}),
            "middle_name": forms.TextInput(attrs={"class": INPUT_CLASS}),
            "last_name": forms.TextInput(attrs={"class": INPUT_CLASS}),
            "date_of_birth": forms.DateInput(
                attrs={
                    "class": INPUT_CLASS,
                    "type": "date",
                }
            ),
            "aadhaar_number": forms.TextInput(attrs={"class": INPUT_CLASS}),
            "pan_number": forms.TextInput(attrs={"class": INPUT_CLASS}),
            "mobile": forms.TextInput(attrs={"class": INPUT_CLASS}),
            "personal_email": forms.EmailInput(attrs={"class": INPUT_CLASS}),
            "emergency_contact_name": forms.TextInput(attrs={"class": INPUT_CLASS}),
            "emergency_contact_number": forms.TextInput(attrs={"class": INPUT_CLASS}),
            "current_address": forms.Textarea(
                attrs={
                    "class": TEXTAREA_CLASS,
                    "rows": 3,
                }
            ),
        }
