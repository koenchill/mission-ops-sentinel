"""
API security helpers for MissionOps Sentinel.

These controls support safe handling of inbound requests, outbound model calls,
and audit logs.

The goal is to prevent secrets, tokens, passwords, private keys, and other
sensitive values from being stored in logs, evidence files, or audit records.
"""

from __future__ import annotations

import hashlib
import hmac
import re
from datetime import datetime, timezone
from typing import Any


SENSITIVE_PATTERNS = [
    r"(?i)api[_-]?key\s*[:=]\s*['\"]?[^'\"\s]+",
    r"(?i)secret\s*[:=]\s*['\"]?[^'\"\s]+",
    r"(?i)password\s*[:=]\s*['\"]?[^'\"\s]+",
    r"(?i)bearer\s+[a-z0-9._\-]+",
    r"(?i)access[_-]?token\s*[:=]\s*['\"]?[^'\"\s]+",
    r"(?i)client[_-]?secret\s*[:=]\s*['\"]?[^'\"\s]+",
    r"(?i)private[_-]?key\s*[:=]\s*['\"]?[^'\"\s]+",
    r"-----BEGIN (RSA |EC |OPENSSH |)PRIVATE KEY-----",
]


SENSITIVE_KEY_TERMS = [
    "password",
    "secret",
    "token",
    "api_key",
    "apikey",
    "access_token",
    "client_secret",
    "private_key",
    "credential",
]


def redact_sensitive_text(value: str) -> str:
    """
    Redact sensitive values from free text.

    This protects logs, prompts, audit records, and evidence outputs from
    storing API keys, bearer tokens, passwords, client secrets, and private keys.
    """
    redacted = value

    for pattern in SENSITIVE_PATTERNS:
        redacted = re.sub(pattern, "[REDACTED]", redacted)

    return redacted


def hash_value(value: str) -> str:
    """
    Return a SHA-256 hash for a value.

    Use this when you need traceability without storing raw content.
    """
    return hashlib.sha256(value.encode("utf-8")).hexdigest()


def constant_time_compare(expected: str, actual: str) -> bool:
    """
    Compare sensitive values using constant time comparison.

    This reduces timing side-channel risk for API key or token comparisons.
    """
    return hmac.compare_digest(expected, actual)


def is_sensitive_key(key: str) -> bool:
    """
    Return True when a payload key appears to contain sensitive data.
    """
    lowered_key = key.lower()

    return any(term in lowered_key for term in SENSITIVE_KEY_TERMS)


def sanitize_payload(payload: dict[str, Any]) -> dict[str, Any]:
    """
    Recursively sanitize a dictionary payload.

    Sensitive keys are replaced with [REDACTED].
    Sensitive strings are redacted.
    Nested dictionaries and lists are sanitized recursively.
    """
    sanitized: dict[str, Any] = {}

    for key, value in payload.items():
        if is_sensitive_key(key):
            sanitized[key] = "[REDACTED]"
            continue

        if isinstance(value, str):
            sanitized[key] = redact_sensitive_text(value)
        elif isinstance(value, dict):
            sanitized[key] = sanitize_payload(value)
        elif isinstance(value, list):
            sanitized[key] = sanitize_list(value)
        else:
            sanitized[key] = value

    return sanitized


def sanitize_list(values: list[Any]) -> list[Any]:
    """
    Sanitize a list that may contain strings, dictionaries, or nested lists.
    """
    sanitized_values: list[Any] = []

    for item in values:
        if isinstance(item, dict):
            sanitized_values.append(sanitize_payload(item))
        elif isinstance(item, list):
            sanitized_values.append(sanitize_list(item))
        elif isinstance(item, str):
            sanitized_values.append(redact_sensitive_text(item))
        else:
            sanitized_values.append(item)

    return sanitized_values


def build_safe_audit_record(
    *,
    actor: str,
    action: str,
    resource: str,
    payload: dict[str, Any],
) -> dict[str, Any]:
    """
    Build a safe audit record.

    The raw payload is never stored.
    The sanitized payload supports review.
    The hash supports traceability and tamper evidence.
    """
    sanitized_payload = sanitize_payload(payload)

    return {
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "actor": actor,
        "action": action,
        "resource": resource,
        "payload_hash": hash_value(str(sanitized_payload)),
        "payload_sanitized": sanitized_payload,
    }