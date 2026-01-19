from django.utils.timezone import now
from datetime import timedelta
from .models import Attendance

def auto_close_stale_attendance(max_hours=14):
    cutoff = now() - timedelta(hours=max_hours)

    stale = Attendance.objects.filter(
        logout_time__isnull=True,
        login_time__lt=cutoff
    )

    for att in stale:
        att.logout_time = att.login_time + timedelta(hours=8)
        att.total_hours = 8
        att.save()


import calendar
from datetime import date, timedelta

def get_month_dates(year, month):
    _, last_day = calendar.monthrange(year, month)
    return [
        date(year, month, day)
        for day in range(1, last_day + 1)
    ]


def count_working_days(year, month):
    days = get_month_dates(year, month)
    return sum(1 for d in days if d.weekday() < 5)  # Mon–Fri




from django.db.models import Sum
from django.utils import timezone
from attendance.models import Attendance, WorkStatus

from django.db.models import Sum
from django.utils.timezone import localdate
from attendance.models import Attendance, WorkStatus

def get_employee_pt_hours(employee, day):
    # Office
    office = Attendance.objects.filter(
        employee=employee,
        login_time__date=day
    ).aggregate(total=Sum("total_hours"))["total"] or 0

    # Field
    field_seconds = 0
    for ws in WorkStatus.objects.filter(
        employee=employee,
        status="FIELD",
        start_time__date=day,
        end_time__isnull=False
    ):
        field_seconds += (ws.end_time - ws.start_time).total_seconds()

    # WFH
    wfh_seconds = 0
    for ws in WorkStatus.objects.filter(
        employee=employee,
        status="WFH",
        start_time__date=day,
        end_time__isnull=False
    ):
        wfh_seconds += (ws.end_time - ws.start_time).total_seconds()

    field = field_seconds / 3600
    wfh = wfh_seconds / 3600

    return round(float(office) + field + wfh, 2)
