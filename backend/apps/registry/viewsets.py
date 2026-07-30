"""
Turns an EntitySchema into a working DRF serializer + ModelViewSet.

This is what makes adding a new business entity cheap: nobody writes
a new serializer or viewset class by hand. `for_entity()` builds both
from the model + field list already declared in the schema.
"""

from __future__ import annotations

from rest_framework import serializers, viewsets

from .permissions import HasProductAccess
from .schema import EntitySchema


def build_serializer(entity: EntitySchema) -> type[serializers.ModelSerializer]:
    schema_read_only = [f.name for f in entity.fields if f.read_only]
    meta_attrs = {
        "model": entity.model,
        "fields": ["id", *entity.model_fields, "created_at", "updated_at"],
        "read_only_fields": ["id", "created_at", "updated_at", *schema_read_only],
    }
    meta = type("Meta", (), meta_attrs)

    def validate(self, attrs):
        if entity.validate_payload:
            attrs = entity.validate_payload(attrs)
        return attrs

    serializer_cls = type(
        f"{entity.model.__name__}Serializer",
        (serializers.ModelSerializer,),
        {"Meta": meta, "validate": validate},
    )
    return serializer_cls


def build_viewset(entity: EntitySchema) -> type[viewsets.ModelViewSet]:
    serializer_cls = build_serializer(entity)

    class EntityViewSet(viewsets.ModelViewSet):
        permission_classes = [HasProductAccess]
        serializer_class = serializer_cls
        search_fields = entity.search_fields
        ordering = entity.ordering
        entity_schema = entity  # read by HasProductAccess

        def get_queryset(self):
            return entity.model.objects.all()

        def perform_create(self, serializer):
            serializer.save()

    EntityViewSet.__name__ = f"{entity.model.__name__}ViewSet"
    return EntityViewSet
