import secrets

from django.db import models


def generate_api_key() -> str:
    return secrets.token_hex(20)


class ClientSite(models.Model):
    STATUS_CHOICES = [
        ("active", "Active"),
        ("suspended", "Suspended"),
        ("pending", "Pending"),
    ]

    domain_name = models.CharField(max_length=255, unique=True)
    api_key = models.CharField(max_length=64, default=generate_api_key, editable=False)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default="pending")
    daily_request_quota = models.PositiveIntegerField(default=10000)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self) -> str:
        return self.domain_name
