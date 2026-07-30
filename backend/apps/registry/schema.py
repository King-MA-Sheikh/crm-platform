"""
Schema registry.

This module is the answer to the assignment's central engineering
question: "as the application grows, introducing a new business
entity should require as little repetitive work as reasonably
possible."

Instead of hand-writing a serializer, a viewset, a URL, a React page
and a React form for every business entity (SubscriptionPlan,
MessageTemplate, ClientSite, and whatever comes next), each Django app
declares its entities once, here, as data:

    register(EntitySchema(
        slug="subscription-plans",
        label="Subscription Plan",
        plural_label="Subscription Plans",
        product_slug="edupulse",
        model=SubscriptionPlan,
        fields=[...],
    ))

From one `EntitySchema` we generate:
  * a DRF ModelSerializer (registry.viewsets.build_serializer)
  * a DRF ModelViewSet, with product-authorization enforced
    (registry.viewsets.build_viewset)
  * a router URL (registry.urls)
  * a `/api/schema/` payload the React app uses to render the product
    switcher, the entity list table and the create/edit form —
    without the frontend needing any per-entity code either.

Adding a new business entity is therefore: define the model, define
one EntitySchema, register it. Everything else (API + UI) follows
automatically. See apps/cloudmetric/schemas.py for the smallest
possible example.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any, Callable


@dataclass(frozen=True)
class FieldSchema:
    """Describes one field of a business entity, for both the DRF
    serializer and the auto-generated React form/table."""

    name: str
    label: str
    field_type: str = "text"  # text | textarea | number | boolean | select | email | url | json | datetime
    required: bool = True
    choices: list[tuple[str, str]] | None = None
    help_text: str = ""
    # Only used for field_type == "json": a hint the frontend renders
    # as a placeholder/example rather than a strict schema, since the
    # brief calls for configuration that varies by channel/type.
    json_hint: str | None = None
    read_only: bool = False

    def to_dict(self) -> dict[str, Any]:
        return {
            "name": self.name,
            "label": self.label,
            "type": self.field_type,
            "required": self.required,
            "choices": [{"value": v, "label": l} for v, l in self.choices] if self.choices else None,
            "helpText": self.help_text,
            "jsonHint": self.json_hint,
            "readOnly": self.read_only,
        }


@dataclass(frozen=True)
class EntitySchema:
    slug: str  # URL-safe identifier, unique within a product, e.g. "subscription-plans"
    label: str
    plural_label: str
    product_slug: str
    model: type
    fields: list[FieldSchema]
    search_fields: list[str] = field(default_factory=list)
    ordering: list[str] = field(default_factory=lambda: ["-created_at"])
    # Optional hook to run extra validation before save (e.g. the
    # "message configuration shape depends on channel" rule).
    validate_payload: Callable[[dict], dict] | None = None

    @property
    def key(self) -> str:
        return f"{self.product_slug}:{self.slug}"

    @property
    def model_fields(self) -> list[str]:
        return [f.name for f in self.fields]

    def to_dict(self) -> dict[str, Any]:
        return {
            "slug": self.slug,
            "label": self.label,
            "pluralLabel": self.plural_label,
            "productSlug": self.product_slug,
            "fields": [f.to_dict() for f in self.fields],
        }


@dataclass(frozen=True)
class ProductSchema:
    slug: str
    label: str
    description: str = ""

    def to_dict(self) -> dict[str, Any]:
        return {"slug": self.slug, "label": self.label, "description": self.description}


ENTITY_REGISTRY: dict[str, EntitySchema] = {}
PRODUCT_REGISTRY: dict[str, ProductSchema] = {}


def register_product(product: ProductSchema) -> ProductSchema:
    PRODUCT_REGISTRY[product.slug] = product
    return product


def register_entity(entity: EntitySchema) -> EntitySchema:
    if entity.product_slug not in PRODUCT_REGISTRY:
        raise ValueError(
            f"Product '{entity.product_slug}' must be registered with register_product() "
            f"before registering entity '{entity.slug}'"
        )
    ENTITY_REGISTRY[entity.key] = entity
    return entity


def entities_for_product(product_slug: str) -> list[EntitySchema]:
    return [e for e in ENTITY_REGISTRY.values() if e.product_slug == product_slug]


def get_entity(product_slug: str, entity_slug: str) -> EntitySchema | None:
    return ENTITY_REGISTRY.get(f"{product_slug}:{entity_slug}")
