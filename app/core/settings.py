"""
Central application settings for MissionOps Sentinel.

Sensitive values must come from environment variables.
Do not hardcode API keys, tokens, passwords, or connection strings.
"""

from __future__ import annotations

import os
from dataclasses import dataclass


@dataclass(frozen=True)
class Settings:
    environment: str
    azure_openai_endpoint: str | None
    azure_openai_api_key: str | None
    azure_openai_deployment: str | None
    azure_ai_search_endpoint: str | None
    azure_ai_search_api_key: str | None
    azure_ai_search_index: str | None
    appinsights_connection_string: str | None
    log_analytics_workspace_id: str | None
    key_vault_name: str | None


def get_settings() -> Settings:
    """
    Load application settings from environment variables.

    This keeps secrets out of source code and supports safer local,
    CI/CD, and Azure deployment workflows.
    """
    return Settings(
        environment=os.getenv("ENVIRONMENT", "dev"),
        azure_openai_endpoint=os.getenv("AZURE_OPENAI_ENDPOINT"),
        azure_openai_api_key=os.getenv("AZURE_OPENAI_API_KEY"),
        azure_openai_deployment=os.getenv("AZURE_OPENAI_DEPLOYMENT"),
        azure_ai_search_endpoint=os.getenv("AZURE_AI_SEARCH_ENDPOINT"),
        azure_ai_search_api_key=os.getenv("AZURE_AI_SEARCH_API_KEY"),
        azure_ai_search_index=os.getenv("AZURE_AI_SEARCH_INDEX"),
        appinsights_connection_string=os.getenv("APPLICATIONINSIGHTS_CONNECTION_STRING"),
        log_analytics_workspace_id=os.getenv("LOG_ANALYTICS_WORKSPACE_ID"),
        key_vault_name=os.getenv("KEY_VAULT_NAME"),
    )


def require_setting(value: str | None, name: str) -> str:
    """
    Require a setting before making a call to an external service.

    Use this for Azure OpenAI, Azure AI Search, App Insights,
    or any service where missing configuration should fail fast.
    """
    if not value:
        raise RuntimeError(f"Missing required environment variable: {name}")

    return value