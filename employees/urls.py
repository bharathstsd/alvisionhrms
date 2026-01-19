from django.urls import path
from .views import dashboard, monthly_pt_view, profile, management_dashboard

urlpatterns = [
    path("employee/dashboard/", dashboard, name="employee_dashboard"),
    path("employee/profile/", profile, name="employee_profile"),
    path("management/dashboard/", management_dashboard, name="management_dashboard"),
    path("management/monthly-pt/", monthly_pt_view, name="monthly_pt_view"),
]
