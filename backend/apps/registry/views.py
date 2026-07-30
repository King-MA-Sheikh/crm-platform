from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView

from .schema import ENTITY_REGISTRY, PRODUCT_REGISTRY, entities_for_product


class SchemaView(APIView):
    """Describes every product + business entity the caller is
    authorized to see, including field metadata.

    The React app calls this once after login and uses the result to
    build the product switcher, the entity navigation, and the
    generic list/create/edit views — with no per-entity frontend code.
    """

    permission_classes = [IsAuthenticated]

    def get(self, request):
        profile = request.user.employee_profile
        products = []
        for product in PRODUCT_REGISTRY.values():
            if not profile.can_access(product.slug):
                continue
            products.append(
                {
                    **product.to_dict(),
                    "entities": [e.to_dict() for e in entities_for_product(product.slug)],
                }
            )
        return Response({"products": products})


class EntitySchemaView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request, product_slug, entity_slug):
        key = f"{product_slug}:{entity_slug}"
        entity = ENTITY_REGISTRY.get(key)
        if entity is None:
            return Response({"error": {"message": "Unknown entity"}}, status=404)

        profile = request.user.employee_profile
        if not profile.can_access(entity.product_slug):
            return Response({"error": {"message": "Not authorized for this product"}}, status=403)

        return Response(entity.to_dict())
