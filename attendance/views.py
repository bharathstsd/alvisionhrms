import logging
from django.shortcuts import render, redirect
from django.utils import timezone
from django.contrib import messages

from .models import WorkStatus
from employees.models import Employee

logger = logging.getLogger(__name__)


def mark_work_status(request):
    print("➡️ mark_work_status CALLED | method =", request.method)
    logger.info("mark_work_status called | method=%s", request.method)

    # STEP 1: Identify employee
    if "employee_id" not in request.session:
        print("🔑 No employee in session")

        if request.method == "POST":
            emp_id = request.POST.get("employee_id")
            print("📥 POST employee_id =", emp_id)

            try:
                employee = Employee.objects.get(employee_id=emp_id)
                request.session["employee_id"] = employee.id
                request.session.set_expiry(0)
                print("✅ Employee session set:", employee.id)
                logger.info("Employee identified: %s", employee.employee_id)
                return redirect("work_status")

            except Employee.DoesNotExist:
                print("❌ Invalid Employee ID")
                messages.error(request, "Invalid Employee ID")

        return render(request, "employee/identify_employee.html")

    # STEP 2: Status actions
    employee = Employee.objects.get(id=request.session["employee_id"])
    today = timezone.localdate()

    print("👤 Employee:", employee.employee_id)

    if request.method == "POST":
        print("📥 POST DATA:", dict(request.POST))
        logger.info("POST DATA: %s", dict(request.POST))

        status = request.POST.get("status")
        lat = request.POST.get("lat") or None
        lng = request.POST.get("lng") or None

        print("➡️ status =", status, "| lat =", lat, "| lng =", lng)

        # SAFETY CHECK
        if status not in ["FIELD", "WFH", "END"]:
            print("⚠️ Invalid status, redirecting")
            logger.warning("Invalid status received: %s", status)
            return redirect("work_status")

        open_entry = WorkStatus.objects.filter(
            employee=employee,
            end_time__isnull=True
        ).first()

        print("📂 Open entry exists:", bool(open_entry))

        # END
        if status == "END":
            print("🛑 END clicked")
            if open_entry:
                open_entry.end_time = timezone.now()
                open_entry.end_lat = lat
                open_entry.end_lng = lng
                open_entry.save()
                print("✅ END saved for ID:", open_entry.id)
                logger.info("WorkStatus ended: %s", open_entry.id)
            return redirect("work_status")

        # Close previous session
        if open_entry:
            print("🔒 Closing previous session:", open_entry.id)
            open_entry.end_time = timezone.now()
            open_entry.end_lat = lat
            open_entry.end_lng = lng
            open_entry.save()

        # CREATE NEW SESSION
        ws = WorkStatus.objects.create(
            employee=employee,
            status=status,
            start_time=timezone.now(),
            start_lat=lat,
            start_lng=lng,
            date=today
        )

        print("🎉 NEW WorkStatus CREATED → ID:", ws.id)
        logger.info("New WorkStatus created: %s | %s", ws.id, status)

        return redirect("work_status")

    last_status = WorkStatus.objects.filter(
        employee=employee
    ).order_by("-start_time").first()

    return render(request, "employee/work_status.html", {
        "employee": employee,
        "last_status": last_status
    })
