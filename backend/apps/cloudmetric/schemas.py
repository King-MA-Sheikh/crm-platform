from apps.registry.schema import EntitySchema, FieldSchema, ProductSchema, register_entity, register_product

from .models import ClientSite

register_product(
    ProductSchema(
        slug="cloudmetric",
        label="CloudMetric",
        description="Client site provisioning and API quotas for the CloudMetric product.",
    )
)

register_entity(
    EntitySchema(
        slug="client-sites",
        label="Client Site",
        plural_label="Client Sites",
        product_slug="cloudmetric",
        model=ClientSite,
        search_fields=["domain_name"],
        fields=[
            FieldSchema(name="domain_name", label="Domain Name", field_type="text"),
            FieldSchema(
                name="api_key",
                label="API Key",
                field_type="text",
                required=False,
                read_only=True,
                help_text="Generated automatically when the site is created.",
            ),
            FieldSchema(name="status", label="Status", field_type="select", choices=ClientSite.STATUS_CHOICES),
            FieldSchema(name="daily_request_quota", label="Daily Request Quota", field_type="number"),
        ],
    )
)
