from django.urls import path
from .views import employee_login, employee_logout

urlpatterns = [
    path("login/", employee_login, name="login"),
    path("logout/", employee_logout, name="logout"),
]
