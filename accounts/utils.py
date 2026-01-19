import ipaddress
from core.models import OfficeIP

def get_client_ip(request):
    x_forwarded_for = request.META.get("HTTP_X_FORWARDED_FOR")
    if x_forwarded_for:
        ip = x_forwarded_for.split(",")[0].strip()
    else:
        ip = request.META.get("REMOTE_ADDR")
    return ip


def is_office_ip(ip):
    office_ips = OfficeIP.objects.filter(active=True)

    for office_ip in office_ips:
        allowed = office_ip.ip_range
        try:
            if "/" in allowed:
                if ipaddress.ip_address(ip) in ipaddress.ip_network(allowed):
                    return True
            else:
                if ip == allowed:
                    return True
        except ValueError:
            continue

    return False
