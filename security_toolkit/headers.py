"""Review common HTTP security headers for an authorized target."""
from __future__ import annotations

import argparse
from dataclasses import dataclass
from typing import Mapping

import requests

RECOMMENDED_HEADERS = {
    "strict-transport-security": "Enforces HTTPS for future connections.",
    "content-security-policy": "Helps mitigate content injection and XSS.",
    "x-content-type-options": "Prevents MIME-type sniffing.",
    "referrer-policy": "Controls referrer information sent by the browser.",
    "permissions-policy": "Restricts access to browser features.",
    "x-frame-options": "Provides legacy clickjacking protection.",
}


@dataclass(frozen=True)
class HeaderFinding:
    header: str
    present: bool
    value: str | None
    recommendation: str


def audit_headers(headers: Mapping[str, str]) -> list[HeaderFinding]:
    normalized = {key.lower(): value for key, value in headers.items()}
    return [
        HeaderFinding(
            header=name,
            present=name in normalized,
            value=normalized.get(name),
            recommendation=description,
        )
        for name, description in RECOMMENDED_HEADERS.items()
    ]


def main() -> None:
    parser = argparse.ArgumentParser(description="Audit HTTP security headers.")
    parser.add_argument("url", help="URL you own or are authorized to assess")
    args = parser.parse_args()

    if not args.url.startswith(("https://", "http://")):
        parser.error("URL must start with http:// or https://")

    try:
        response = requests.get(args.url, timeout=10, allow_redirects=True)
    except requests.RequestException as exc:
        parser.exit(1, f"Request failed: {exc}\n")

    print(f"Target: {response.url}")
    print(f"HTTP status: {response.status_code}\n")
    for finding in audit_headers(response.headers):
        status = "PRESENT" if finding.present else "MISSING"
        print(f"[{status}] {finding.header}")
        if finding.value:
            print(f"  Value: {finding.value}")
        if not finding.present:
            print(f"  Note: {finding.recommendation}")


if __name__ == "__main__":
    main()
