from django.contrib import admin
from .models import OfficeIP

@admin.register(OfficeIP)
class OfficeIPAdmin(admin.ModelAdmin):
    list_display = ("name", "ip_range", "active")
    list_filter = ("active",)
