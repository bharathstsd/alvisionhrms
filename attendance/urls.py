from django.urls import path
from .views import mark_work_status

urlpatterns = [
    path("attendance/work-status/", mark_work_status, name="work_status"),
]
