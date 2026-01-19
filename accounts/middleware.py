from django.shortcuts import redirect
from django.utils.timezone import now
from django.contrib.auth import logout

from .utils import get_client_ip, is_office_ip
from attendance.services import close_active_attendance


GRACE_MINUTES = 10  # configurable


class OfficeIPMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        if request.user.is_authenticated:
            ip = get_client_ip(request)

            if not is_office_ip(ip):
                last_ok_ts = request.session.get("last_office_ip_ok")

                if last_ok_ts:
                    elapsed = (now().timestamp() - last_ok_ts) / 60
                    if elapsed > GRACE_MINUTES:
                       close_active_attendance(request.user)
                       logout(request)
                       return redirect("login")
                else:
                    request.session["last_office_ip_ok"] = now().timestamp()
            else:
                request.session["last_office_ip_ok"] = now().timestamp()

        return self.get_response(request)
