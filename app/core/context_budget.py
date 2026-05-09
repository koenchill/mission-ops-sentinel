from __future__ import annotations
from functools import wraps
from typing import Callable


def estimate_tokens(value: object) -> int:
    text = str(value)
    return max(1, len(text) // 4)


def context_budget_guard(max_tokens: int):
    def decorator(func: Callable):
        @wraps(func)
        def wrapper(*args, **kwargs):
            token_count = estimate_tokens({"args": args[1:], "kwargs": kwargs})
            if token_count > max_tokens:
                raise ValueError(f"Context budget exceeded: {token_count} > {max_tokens}")
            return func(*args, **kwargs)
        return wrapper
    return decorator
