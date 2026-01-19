from django.contrib import admin
from .models import Attendance, WorkStatus


@admin.register(WorkStatus)
class WorkStatusAdmin(admin.ModelAdmin):
    list_display = (
        "employee",
        "status",
        "date",
        "start_time",
        "end_time",
        "duration_hours_display",
    )
    list_filter = ("status", "date")
    search_fields = ("employee__first_name", "employee__employee_id")
    ordering = ("-start_time",)

    def duration_hours_display(self, obj):
        return obj.duration_hours()

    duration_hours_display.short_description = "Hours"

    def has_view_permission(self, request, obj=None):
        return request.user.is_staff or request.user.is_superuser


@admin.register(Attendance)
class AttendanceAdmin(admin.ModelAdmin):
    list_display = ("employee", "login_time", "logout_time", "total_hours")
    list_filter = ("login_time",)
    search_fields = ("employee__first_name", "employee__employee_id")
