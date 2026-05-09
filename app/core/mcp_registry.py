from __future__ import annotations
from dataclasses import dataclass
from typing import Any, Callable


@dataclass(frozen=True)
class McpTool:
    name: str
    owner_agent: str
    description: str
    handler: Callable[..., Any]


class McpRegistry:
    def __init__(self):
        self._tools: dict[str, McpTool] = {}

    def register(self, name: str, owner_agent: str, description: str, handler: Callable[..., Any]) -> None:
        if name in self._tools:
            raise ValueError(f"MCP tool already registered: {name}")
        self._tools[name] = McpTool(name, owner_agent, description, handler)

    def call(self, name: str, **kwargs) -> Any:
        if name not in self._tools:
            raise KeyError(f"MCP tool not registered: {name}")
        return self._tools[name].handler(**kwargs)

    def list_tools(self) -> list[dict[str, str]]:
        return [{"name": t.name, "owner_agent": t.owner_agent, "description": t.description} for t in self._tools.values()]


registry = McpRegistry()
