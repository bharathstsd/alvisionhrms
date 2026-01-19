from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from django.utils.timezone import localtime
from attendance.models import Attendance
from employees.models import Employee


@login_required
def dashboard(request):
    employee = Employee.objects.get(user=request.user)

    attendance = Attendance.objects.filter(
        employee=employee
    ).order_by("-login_time").first()

    if attendance:
        attendance.login_time = localtime(attendance.login_time)
        if attendance.logout_time:
            attendance.logout_time = localtime(attendance.logout_time)

    return render(
        request,
        "employee/dashboard.html",
        {
            "attendance": attendance
        }
    )



from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from .forms import EmployeeProfileForm
from employees.models import Employee

@login_required
def profile(request):
    employee = Employee.objects.get(user=request.user)

    if request.method == "POST":
        form = EmployeeProfileForm(request.POST, instance=employee)
        if form.is_valid():
            form.save()
            return redirect("employee_profile")
    else:
        form = EmployeeProfileForm(instance=employee)

    return render(
        request,
        "employee/profile.html",
        {"form": form}
    )



from django.contrib.auth.decorators import user_passes_test
from django.utils.timezone import localdate
from django.db.models import Sum
from django.shortcuts import render
from attendance.models import Attendance


def is_management(user):
    return user.is_staff or user.is_superuser


# @user_passes_test(is_management)
# def management_dashboard(request):
#     today = localdate()

#     attendance_summary = Attendance.objects.filter(
#         login_time__date=today
#     ).values(
#         "employee__id",
#         "employee__first_name",
#         "employee__last_name"
#     ).annotate(
#         total_hours=Sum("total_hours")
#     ).order_by("-total_hours")

#     total_logged_in = attendance_summary.count()
#     total_hours_today = sum(
#         item["total_hours"] or 0 for item in attendance_summary
#     )

#     context = {
#         "attendance_summary": attendance_summary,
#         "total_logged_in": total_logged_in,
#         "total_hours_today": round(total_hours_today, 2),
#         "today": today,
#     }

#     return render(request, "management/dashboard.html", context)


from datetime import date
from django.contrib.auth.decorators import user_passes_test
from django.db.models import Sum
from django.shortcuts import render
from attendance.models import Attendance
from employees.models import Employee
from attendance.utils import get_month_dates, count_working_days
from django.db.models import Sum
from attendance.models import Attendance, WorkStatus


# def is_management(user):
#     return user.is_staff or user.is_superuser

from datetime import timedelta

def calculate_workstatus_hours(qs):
    total_seconds = 0

    for ws in qs:
        if ws.start_time and ws.end_time:
            total_seconds += (ws.end_time - ws.start_time).total_seconds()

    return round(total_seconds / 3600, 2)

from django.utils.timezone import localdate
from attendance.utils import get_employee_pt_hours
from employees.models import Employee

@user_passes_test(is_management)
def management_dashboard(request):
    today = localdate()

    summary = []
    total_pt_today = 0
    total_logged_in = 0

    employees = Employee.objects.exclude(user__is_superuser=True)

    for employee in employees:
        pt_hours = get_employee_pt_hours(employee, today)

        if pt_hours > 0:
            total_logged_in += 1

        total_pt_today += pt_hours

        summary.append({
            "employee": employee,
            "pt_hours": round(pt_hours, 2)
        })

    context = {
        "attendance_summary": summary,
        "total_logged_in": total_logged_in,
        "total_hours_today": round(total_pt_today, 2),
        "today": today,
    }

    return render(request, "management/dashboard.html", context)


from attendance.utils import get_employee_pt_hours
from django.utils.timezone import localdate

@user_passes_test(is_management)
def monthly_pt_view(request):
    today = localdate()

    year = int(request.GET.get("year", today.year))
    month = int(request.GET.get("month", today.month))

    days = get_month_dates(year, month)
    working_days = count_working_days(year, month)
    expected_hours = working_days * 8

    employees = Employee.objects.exclude(user__is_superuser=True)

    employee_data = []

    for employee in employees:
        daily_data = {}
        monthly_total = 0

        for day in days:
            pt = get_employee_pt_hours(employee, day)
            monthly_total += pt

            daily_data[day] = {
                "total": pt
            }

        employee_data.append({
            "employee": employee,
            "daily_data": daily_data,
            "monthly_total": round(monthly_total, 2),
            "expected_hours": expected_hours,
            "shortfall": round(expected_hours - monthly_total, 2),
        })

    return render(request, "management/monthly_pt.html", {
        "year": year,
        "month": month,
        "days": days,
        "employee_data": employee_data,
        "expected_hours": expected_hours,
    })

# @user_passes_test(is_management)
# def monthly_pt_view(request):
#     today = date.today()

#     year = int(request.GET.get("year", today.year))
#     month = int(request.GET.get("month", today.month))

#     days_in_month = get_month_dates(year, month)
#     working_days = count_working_days(year, month)
#     expected_hours = working_days * 8

#     employees = Employee.objects.all()

#     employee_data = []

#     for employee in employees:
#         daily_hours = {}

#         for day in days_in_month:
#             hours = Attendance.objects.filter(
#                 employee=employee,
#                 login_time__date=day
#             ).aggregate(
#                 total=Sum("total_hours")
#             )["total"] or 0

#             daily_hours[day] = round(hours, 2)

#         monthly_total = sum(daily_hours.values())
#         shortfall = round(expected_hours - monthly_total, 2)

#         employee_data.append({
#             "employee": employee,
#             "daily_hours": daily_hours,
#             "monthly_total": round(monthly_total, 2),
#             "expected_hours": expected_hours,
#             "shortfall": shortfall,
#         })

#     context = {
#         "year": year,
#         "month": month,
#         "days": days_in_month,
#         "employee_data": employee_data,
#         "expected_hours": expected_hours,
#     }

#     return render(request, "management/monthly_pt.html", context)
