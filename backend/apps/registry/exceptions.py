from rest_framework.views import exception_handler


def api_exception_handler(exc, context):
    """Wraps DRF's default handler so every error the frontend sees has
    the same shape: {"error": {"message": ..., "detail": ...}}.
    Keeps the generic EntityCRUD React component's error handling
    simple, since it never needs to special-case a particular entity's
    error format.
    """
    response = exception_handler(exc, context)
    if response is None:
        return None

    detail = response.data
    message = detail.get("detail") if isinstance(detail, dict) else "The request could not be completed."

    response.data = {"error": {"message": str(message), "detail": detail}}
    return response
