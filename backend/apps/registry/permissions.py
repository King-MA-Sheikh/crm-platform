from rest_framework.permissions import BasePermission


class HasProductAccess(BasePermission):
    """Blocks access to an entity's endpoints unless the employee's
    IdP-issued authorizations include that entity's product.

    This is enforced server-side on every request (not just hidden in
    the UI), so an employee cannot reach CloudMetric data by guessing
    a URL if they were only authorized for EduPulse.
    """

    message = "You are not authorized to access this product."

    def has_permission(self, request, view):
        entity = getattr(view, "entity_schema", None)
        profile = getattr(request.user, "employee_profile", None)
        if entity is None or profile is None:
            return False
        return profile.can_access(entity.product_slug)
