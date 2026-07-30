from django.contrib.auth.models import User
from django.utils import timezone
from rest_framework import authentication, exceptions

from .models import EmployeeProfile
from .utils import InvalidToken, decode_token


class SignedTokenAuthentication(authentication.BaseAuthentication):
    """Authenticates a request using the signed token issued by the
    company IdP, instead of Django sessions or a login form.

    The frontend never shows a login page. It reads the token from the
    URL the IdP redirected the user to, stores it, and sends it on
    every request as ``Authorization: Bearer <token>``. This class
    verifies the signature/freshness and auto-provisions a local
    ``User`` + ``EmployeeProfile`` on first sight, keyed on the
    token's ``sub`` claim.
    """

    keyword = "Bearer"

    def authenticate(self, request):
        auth_header = authentication.get_authorization_header(request).decode("utf-8")
        if not auth_header:
            return None

        parts = auth_header.split()
        if len(parts) != 2 or parts[0] != self.keyword:
            return None

        token = parts[1]
        try:
            claims = decode_token(token)
        except InvalidToken as exc:
            raise exceptions.AuthenticationFailed(f"Invalid authentication token: {exc}") from exc

        user, profile = self._resolve_employee(claims)
        return user, {"claims": claims, "profile": profile}

    def _resolve_employee(self, claims: dict):
        subject = claims["sub"]
        email = claims["email"]
        products = claims.get("products", [])
        role = claims.get("role", "agent")
        name = claims.get("name", email)

        profile = EmployeeProfile.objects.filter(idp_subject=subject).first()
        if profile is None:
            user = User.objects.create(
                username=subject,
                email=email,
                first_name=name.split(" ")[0][:30],
            )
            profile = EmployeeProfile.objects.create(
                user=user,
                idp_subject=subject,
                role=role,
                authorized_products=products,
            )
        else:
            user = profile.user
            # The IdP is the source of truth for role/authorizations,
            # so refresh them on every login in case they changed.
            profile.role = role
            profile.authorized_products = products
            profile.last_login_at = timezone.now()
            profile.save(update_fields=["role", "authorized_products", "last_login_at"])

        return user, profile

    def authenticate_header(self, request):
        return self.keyword
