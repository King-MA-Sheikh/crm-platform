"""
Helpers for encoding/decoding the signed authentication token issued by
the company's Identity Provider (IdP).

Assumption (documented in README): in the real environment the IdP
signs tokens with an asymmetric key (RS256) and this service would
verify against the IdP's published public key / JWKS endpoint. For
local development and this assignment we simulate the IdP with a
shared HMAC secret (HS256) so the whole flow can be exercised without
standing up a real IdP. Swapping HS256 -> RS256 + JWKS lookup is a
localized change confined to this module.
"""

from __future__ import annotations

import time
from typing import Any

import jwt
from django.conf import settings


class InvalidToken(Exception):
    pass


def encode_token(payload: dict[str, Any]) -> str:
    """Sign a payload the same way the IdP would. Used by the local
    dev helper script (scripts/generate_auth_url.py) and by tests."""
    to_encode = {**payload, "iat": int(time.time())}
    return jwt.encode(to_encode, settings.IDP_TOKEN_SECRET, algorithm=settings.IDP_TOKEN_ALGORITHM)


def decode_token(token: str) -> dict[str, Any]:
    """Verify signature + freshness and return the claims.

    Raises InvalidToken for any failure so callers don't need to know
    about PyJWT's exception hierarchy.
    """
    try:
        claims = jwt.decode(
            token,
            settings.IDP_TOKEN_SECRET,
            algorithms=[settings.IDP_TOKEN_ALGORITHM],
        )
    except jwt.PyJWTError as exc:
        raise InvalidToken(str(exc)) from exc

    issued_at = claims.get("iat")
    if issued_at is None:
        raise InvalidToken("token is missing an issued-at claim")

    age = time.time() - issued_at
    if age > settings.IDP_TOKEN_MAX_AGE.total_seconds():
        raise InvalidToken("token has expired")
    if age < -30:  # small clock-skew allowance
        raise InvalidToken("token issued in the future")

    for required in ("sub", "email", "products"):
        if required not in claims:
            raise InvalidToken(f"token is missing required claim '{required}'")

    return claims
