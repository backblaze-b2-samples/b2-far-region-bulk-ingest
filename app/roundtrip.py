"""The demo's pure helpers: no network, so `make test` covers them offline."""

from __future__ import annotations

import hashlib
import re
import secrets

_PREFIX = re.compile(r"[A-Za-z0-9_.-]+(?:/[A-Za-z0-9_.-]+)*")


def resolve_prefix(value: str | None) -> str:
    """Return a validated relative B2 prefix with exactly one trailing slash."""
    if value is None:
        return f"b2-far-region-bulk-ingest/{secrets.token_hex(8)}/"
    prefix = value.rstrip("/")
    if not _PREFIX.fullmatch(prefix) or ".." in prefix or "." in prefix.split("/"):
        raise ValueError("--prefix / PREFIX must be a nonempty relative path with ASCII letters, digits, "
                         "underscores, hyphens or periods in each segment, with no '.' segment or '..'")
    return prefix + "/"


def sha256_hex(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def roundtrip_line(key: str, data: bytes) -> str:
    """The one machine-checked line `make demo` prints."""
    return f"B2_ROUNDTRIP ok key={key} bytes={len(data)} sha256={sha256_hex(data)}"
