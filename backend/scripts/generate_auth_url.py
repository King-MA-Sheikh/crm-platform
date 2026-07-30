#!/usr/bin/env python3
"""
Simulates the company Identity Provider for local development.

In production, an employee is redirected to the CRM by the real IdP,
which appends a signed token to the URL, e.g.:

    https://crm.internal.company.com/?token=<signed-jwt>

There is no login page in this application — the frontend simply
reads that token from the URL on first load. This script signs a
token the same way the IdP would (see apps/authentication/utils.py)
and prints the URL a reviewer can open in a browser to "log in" as a
given employee, without needing a real IdP running.

Usage:
    python scripts/generate_auth_url.py --email alice@company.com \\
        --name "Alice Admin" --role admin --products edupulse,cloudmetric

    python scripts/generate_auth_url.py --email bob@company.com \\
        --name "Bob Agent" --role agent --products edupulse
"""

from __future__ import annotations

import argparse
import os
import sys
from urllib.parse import urlencode

# Make the Django project importable when run as `python scripts/generate_auth_url.py`
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "config.settings")

import django  # noqa: E402

django.setup()

from apps.authentication.utils import encode_token  # noqa: E402
from django.conf import settings  # noqa: E402


def main() -> None:
    parser = argparse.ArgumentParser(description="Generate a local IdP-signed auth URL")
    parser.add_argument("--email", required=True, help="Employee email, used as the token subject")
    parser.add_argument("--name", default=None, help="Display name (defaults to the part before @ in email)")
    parser.add_argument("--role", default="agent", choices=["agent", "admin"])
    parser.add_argument(
        "--products",
        default="edupulse,cloudmetric",
        help="Comma-separated product slugs this employee is authorized for",
    )
    args = parser.parse_args()

    name = args.name or args.email.split("@")[0].replace(".", " ").title()
    products = [p.strip() for p in args.products.split(",") if p.strip()]

    token = encode_token(
        {
            "sub": args.email,
            "email": args.email,
            "name": name,
            "role": args.role,
            "products": products,
        }
    )

    url = f"{settings.FRONTEND_URL}/?{urlencode({'token': token})}"

    print(f"Employee : {name} <{args.email}>")
    print(f"Role     : {args.role}")
    print(f"Products : {', '.join(products)}")
    print()
    print("Open this URL in your browser to sign in as this employee:")
    print(url)


if __name__ == "__main__":
    main()
