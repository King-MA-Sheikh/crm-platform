from rest_framework.exceptions import ValidationError

from apps.registry.schema import EntitySchema, FieldSchema, ProductSchema, register_entity, register_product

from .models import MessageTemplate, SubscriptionPlan

register_product(
    ProductSchema(
        slug="edupulse",
        label="EduPulse",
        description="Subscription plans and messaging templates for the EduPulse product.",
    )
)


def _validate_message_configuration(attrs: dict) -> dict:
    channel = attrs.get("channel")
    configuration = attrs.get("configuration") or {}
    required_keys = {"email": ("subject", "body_html"), "sms": ("body_text",)}.get(channel, ())
    missing = [k for k in required_keys if k not in configuration]
    if missing:
        raise ValidationError(
            {"configuration": f"Missing required keys for channel '{channel}': {', '.join(missing)}"}
        )
    return attrs


register_entity(
    EntitySchema(
        slug="subscription-plans",
        label="Subscription Plan",
        plural_label="Subscription Plans",
        product_slug="edupulse",
        model=SubscriptionPlan,
        search_fields=["name"],
        fields=[
            FieldSchema(name="name", label="Plan Name", field_type="text"),
            FieldSchema(name="price", label="Price", field_type="number"),
            FieldSchema(
                name="billing_cycle",
                label="Billing Cycle",
                field_type="select",
                choices=SubscriptionPlan.BILLING_CYCLE_CHOICES,
            ),
            FieldSchema(
                name="features",
                label="Features",
                field_type="json",
                required=False,
                json_hint='{"seats": 50, "storage_gb": 200, "sso": true}',
                help_text="Structured plan configuration.",
            ),
        ],
    )
)

register_entity(
    EntitySchema(
        slug="message-templates",
        label="Message Template",
        plural_label="Message Templates",
        product_slug="edupulse",
        model=MessageTemplate,
        search_fields=["name"],
        validate_payload=_validate_message_configuration,
        fields=[
            FieldSchema(name="name", label="Template Name", field_type="text"),
            FieldSchema(
                name="channel",
                label="Delivery Channel",
                field_type="select",
                choices=MessageTemplate.CHANNEL_CHOICES,
            ),
            FieldSchema(
                name="configuration",
                label="Message Configuration",
                field_type="json",
                help_text="Shape depends on channel: email needs subject + body_html, sms needs body_text.",
                json_hint='{"subject": "...", "body_html": "..."}',
            ),
        ],
    )
)
