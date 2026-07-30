from django.contrib import admin

from .models import EmployeeProfile


@admin.register(EmployeeProfile)
class EmployeeProfileAdmin(admin.ModelAdmin):
    list_display = ["user", "role", "authorized_products", "last_login_at"]
    search_fields = ["user__username", "user__email"]
