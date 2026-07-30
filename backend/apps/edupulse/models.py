from django.core.exceptions import ValidationError
from django.db import models


class SubscriptionPlan(models.Model):
    BILLING_CYCLE_CHOICES = [
        ("monthly", "Monthly"),
        ("annual", "Annual"),
    ]

    name = models.CharField(max_length=150)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    billing_cycle = models.CharField(max_length=20, choices=BILLING_CYCLE_CHOICES, default="monthly")
    # Structured configuration, e.g. {"seats": 50, "storage_gb": 200,
    # "sso": true}. Left as JSON per the brief ("structured
    # configuration") rather than a fixed set of columns, since the
    # feature set differs per plan and will keep growing.
    features = models.JSONField(default=dict, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self) -> str:
        return self.name


class MessageTemplate(models.Model):
    CHANNEL_CHOICES = [
        ("email", "Email"),
        ("sms", "SMS"),
    ]

    name = models.CharField(max_length=150)
    channel = models.CharField(max_length=20, choices=CHANNEL_CHOICES)
    # Shape depends on channel: email -> {"subject": ..., "body_html": ...},
    # sms -> {"body_text": ...}. Validated in schemas.py rather than
    # with separate columns per channel, so adding a third channel
    # later doesn't require a migration.
    configuration = models.JSONField(default=dict, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["-created_at"]

    def clean(self):
        if self.channel == "email":
            missing = [k for k in ("subject", "body_html") if k not in (self.configuration or {})]
        elif self.channel == "sms":
            missing = [k for k in ("body_text",) if k not in (self.configuration or {})]
        else:
            missing = []
        if missing:
            raise ValidationError(
                f"Message configuration for channel '{self.channel}' is missing: {', '.join(missing)}"
            )

    def __str__(self) -> str:
        return f"{self.name} ({self.channel})"
