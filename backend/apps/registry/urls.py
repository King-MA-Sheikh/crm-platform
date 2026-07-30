"""
Builds API routes from the schema registry instead of listing them by
hand. Every entity registered via `register_entity()` automatically
gets:

    /api/<product_slug>/<entity_slug>/            (list, create)
    /api/<product_slug>/<entity_slug>/<id>/       (retrieve, update, delete)

This file must run after every product app's `schemas.py` has
registered its entities, which is guaranteed by importing the app
modules below — Django has already populated INSTALLED_APPS models by
the time URLconf is evaluated.
"""

from django.urls import include, path
from rest_framework.routers import DefaultRouter

# Import product apps so their schemas.py registration side-effects
# (register_product / register_entity calls) have run.
import apps.edupulse.schemas  # noqa: F401
import apps.cloudmetric.schemas  # noqa: F401

from .schema import ENTITY_REGISTRY
from .views import EntitySchemaView, SchemaView
from .viewsets import build_viewset

router = DefaultRouter()
for entity in ENTITY_REGISTRY.values():
    router.register(
        f"{entity.product_slug}/{entity.slug}",
        build_viewset(entity),
        basename=f"{entity.product_slug}-{entity.slug}",
    )

urlpatterns = [
    path("schema/", SchemaView.as_view(), name="schema"),
    path("schema/<str:product_slug>/<str:entity_slug>/", EntitySchemaView.as_view(), name="entity-schema"),
    path("", include(router.urls)),
]
