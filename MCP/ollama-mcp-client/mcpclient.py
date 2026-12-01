"""Stdio client for the ROS MCP server."""

from __future__ import annotations

import json
from contextlib import AsyncExitStack
from datetime import timedelta
from importlib.metadata import version
from typing import Any, TextIO

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client

from common import attr
from tools import ToolSpec, spec_from_mcp

# mcp < 2 expects read_timeout_seconds as a timedelta, mcp >= 2 as float seconds.
_TIMEOUT_AS_TIMEDELTA = int(version("mcp").split(".")[0]) < 2


class MCPClient:
    def __init__(self, server_params: StdioServerParameters, errlog: TextIO) -> None:
        self.server_params = server_params
        self.errlog = errlog
        self.session: ClientSession | None = None
        self._stack = AsyncExitStack()

    async def __aenter__(self) -> "MCPClient":
        read, write = await self._stack.enter_async_context(
            stdio_client(self.server_params, errlog=self.errlog)
        )
        self.session = await self._stack.enter_async_context(ClientSession(read, write))
        await self.session.initialize()
        return self

    async def __aexit__(self, *exc_info) -> None:
        self.session = None
        await self._stack.aclose()

    async def list_tools(self) -> list[ToolSpec]:
        """All the tools exposed by the server, with their descriptions, schemas and annotations."""
        assert self.session is not None, "MCP client not connected"
        result = await self.session.list_tools()
        return [spec_from_mcp(tool) for tool in result.tools]

    async def call_tool(self, name: str, arguments: dict[str, Any], timeout: float = 90.0) -> dict[str, Any]:
        """Call a tool and return its result as a dict ({"error": ...} on failure)."""
        assert self.session is not None, "MCP client not connected"
        result = await self.session.call_tool(
            name,
            arguments=arguments,
            read_timeout_seconds=timedelta(seconds=timeout) if _TIMEOUT_AS_TIMEDELTA else timeout,
        )
        texts = [c.text for c in result.content if getattr(c, "type", "") == "text"]
        parsed: Any = None
        if len(texts) == 1:
            try:
                parsed = json.loads(texts[0])
            except json.JSONDecodeError:
                parsed = None
        if not isinstance(parsed, dict):
            structured = attr(result, "structured_content", "structuredContent")
            if isinstance(structured, dict):
                parsed = structured.get("result", structured) if len(structured) == 1 else structured
        if not isinstance(parsed, dict):
            parsed = {"text": "\n".join(texts)}
        if attr(result, "is_error", "isError") and "error" not in parsed:
            parsed["error"] = parsed.pop("text", "") or "tool error"
        return parsed
