from django.utils.timezone import now
from .models import Attendance
from employees.models import Employee

def close_active_attendance(user):
    """
    Safely close the latest open attendance for a user
    """
    try:
        employee = Employee.objects.get(user=user)
    except Employee.DoesNotExist:
        return

    attendance = Attendance.objects.filter(
        employee=employee,
        logout_time__isnull=True
    ).last()

    if attendance:
        attendance.logout_time = now()
        duration = attendance.logout_time - attendance.login_time
        attendance.total_hours = round(duration.total_seconds() / 3600, 2)
        attendance.save()
