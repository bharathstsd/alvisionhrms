from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
from django.utils.timezone import now
from datetime import date


from .utils import get_client_ip, is_office_ip
from employees.models import Employee
from attendance.models import Attendance

from datetime import date

def employee_login(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")

        ip = get_client_ip(request)

        if not is_office_ip(ip):
            messages.error(request, "Login allowed only from office location.")
            return redirect("login")

        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)

            # ✅ AUTO-CREATE employee if missing
            
            employee, created = Employee.objects.get_or_create(
                user=user,
                defaults={
                    "first_name": user.first_name or user.username,
                    "last_name": user.last_name or "",
                    "date_of_birth": "2000-01-01",
                    "aadhaar_number": f"TEMP{user.id:08d}",
                    "pan_number": f"TEMP{user.id:05d}",
                    "mobile": "0000000000",
                    "personal_email": user.email or "temp@example.com",
                    "emergency_contact_name": "NA",
                    "emergency_contact_number": "0000000000",
                    "current_address": "NOT PROVIDED",
                }
            )

            # ✅ Prevent multiple open attendance
            open_attendance = Attendance.objects.filter(
                employee=employee,
                logout_time__isnull=True
            ).exists()

            if not open_attendance:
                Attendance.objects.create(
                    employee=employee,
                    login_time=now()
                )

            return redirect("employee_dashboard")
        else:
            messages.error(request, "Invalid credentials")

    return render(request, "auth/login.html")



from django.db.models import Q
# from decimal import Decimal
# def employee_logout(request):
#     if request.user.is_authenticated:
#         employee = Employee.objects.get(user=request.user)

#         attendance = Attendance.objects.filter(
#             employee=employee,
#             logout_time__isnull=True
#         ).last()

#         if attendance:
#             attendance.logout_time = now()
#             duration = attendance.logout_time - attendance.login_time
#             attendance.total_hours = round(duration.total_seconds() / 3600, 2)
#             attendance.save()

#         logout(request)

#     return redirect("login")


from django.contrib.auth import logout
from attendance.services import close_active_attendance

def employee_logout(request):
    if request.user.is_authenticated:
        close_active_attendance(request.user)
        logout(request)

    return redirect("login")
