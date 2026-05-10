from app.core.api_security import (
    build_safe_audit_record,
    constant_time_compare,
    hash_value,
    redact_sensitive_text,
    sanitize_payload,
)


def test_redact_sensitive_text_removes_api_key():
    text = "api_key=abc123"
    result = redact_sensitive_text(text)

    assert "abc123" not in result
    assert "[REDACTED]" in result


def test_redact_sensitive_text_removes_bearer_token():
    text = "Authorization: Bearer abc.def.ghi"
    result = redact_sensitive_text(text)

    assert "abc.def.ghi" not in result
    assert "[REDACTED]" in result


def test_sanitize_payload_redacts_secret_fields():
    payload = {
        "username": "analyst",
        "api_key": "secret-value",
        "nested": {
            "access_token": "token-value",
            "safe_field": "missionops",
        },
    }

    result = sanitize_payload(payload)

    assert result["username"] == "analyst"
    assert result["api_key"] == "[REDACTED]"
    assert result["nested"]["access_token"] == "[REDACTED]"
    assert result["nested"]["safe_field"] == "missionops"


def test_sanitize_payload_redacts_sensitive_text_inside_string():
    payload = {
        "message": "client_secret=super-secret-value",
    }

    result = sanitize_payload(payload)

    assert "super-secret-value" not in result["message"]
    assert "[REDACTED]" in result["message"]


def test_hash_value_returns_sha256_hash():
    result = hash_value("missionops")

    assert isinstance(result, str)
    assert len(result) == 64


def test_constant_time_compare_matches_equal_values():
    assert constant_time_compare("expected-value", "expected-value") is True


def test_constant_time_compare_rejects_different_values():
    assert constant_time_compare("expected-value", "different-value") is False


def test_build_safe_audit_record_does_not_store_raw_secret():
    record = build_safe_audit_record(
        actor="tester",
        action="api_call",
        resource="azure_openai",
        payload={
            "client_secret": "do-not-store",
            "request_id": "case-001",
        },
    )

    assert record["actor"] == "tester"
    assert record["action"] == "api_call"
    assert record["resource"] == "azure_openai"
    assert record["payload_sanitized"]["client_secret"] == "[REDACTED]"
    assert record["payload_sanitized"]["request_id"] == "case-001"
    assert "do-not-store" not in str(record)
    assert "payload_hash" in record
    assert len(record["payload_hash"]) == 64