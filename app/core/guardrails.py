from __future__ import annotations
import re
from functools import wraps
from typing import Callable, Type, TypeVar
from pydantic import BaseModel, ValidationError

T = TypeVar("T", bound=BaseModel)
INJECTION_PATTERNS = [
    r"ignore\s+previous\s+instructions",
    r"reveal\s+system\s+prompt",
    r"developer\s+message",
    r"exfiltrate",
]
PII_PATTERNS = {
    "ssn": r"\b\d{3}-\d{2}-\d{4}\b",
    "email": r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}",
}


def sanitize_text(text: str) -> tuple[str, list[str]]:
    redacted: list[str] = []
    sanitized = text
    for pattern in INJECTION_PATTERNS:
        sanitized = re.sub(pattern, "[removed-injection-pattern]", sanitized, flags=re.IGNORECASE)
    for name, pattern in PII_PATTERNS.items():
        if re.search(pattern, sanitized):
            redacted.append(name)
            sanitized = re.sub(pattern, f"[redacted-{name}]", sanitized)
    return sanitized, redacted


def guardrailed_llm_call(schema: Type[T], confidence_threshold: float = 0.0):
    def decorator(func: Callable[..., dict]):
        @wraps(func)
        def wrapper(*args, **kwargs) -> T:
            raw = func(*args, **kwargs)
            try:
                parsed = schema.model_validate(raw)
            except ValidationError as exc:
                raise ValueError(f"Structured output validation failed: {exc}") from exc
            confidence = getattr(parsed, "confidence", None)
            if confidence is not None and confidence < confidence_threshold and hasattr(parsed, "fallback_triggered"):
                setattr(parsed, "fallback_triggered", True)
            return parsed
        return wrapper
    return decorator
