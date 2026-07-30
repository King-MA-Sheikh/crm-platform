from django.contrib.auth.models import User
from django.db import models


class EmployeeProfile(models.Model):
    """Extra, IdP-sourced information about an authenticated employee.

    Employees are never created through a registration/login form —
    a profile is auto-provisioned the first time we see a valid
    signed token for that person (see authentication.backends).
    """

    ROLE_CHOICES = [
        ("admin", "Admin"),
        ("agent", "Agent"),
    ]

    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name="employee_profile")
    role = models.CharField(max_length=20, choices=ROLE_CHOICES, default="agent")
    # Slugs of the products (see apps.registry.schema) this employee is
    # authorized to work with, e.g. ["edupulse", "cloudmetric"].
    authorized_products = models.JSONField(default=list)
    idp_subject = models.CharField(max_length=255, unique=True, help_text="The 'sub' claim from the IdP token")
    last_login_at = models.DateTimeField(null=True, blank=True)

    class Meta:
        verbose_name = "Employee Profile"

    def __str__(self) -> str:
        return f"{self.user.get_username()} ({self.role})"

    def can_access(self, product_slug: str) -> bool:
        return self.role == "admin" or product_slug in self.authorized_products
