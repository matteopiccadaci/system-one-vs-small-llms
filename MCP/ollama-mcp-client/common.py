"""Types and helpers shared by the System One and LLM backends."""

from __future__ import annotations

import json
from collections.abc import Awaitable, Callable
from dataclasses import dataclass, field
from typing import Any, Protocol

NO_TOOL = "no_tool"

# Asked before running a tool that may move or change the robot, when the backend is not sure enough.
Confirm = Callable[[str], Awaitable[bool]]


class ToolCaller(Protocol):
    async def call_tool(self, name: str, arguments: dict[str, Any]) -> dict[str, Any]: ...


@dataclass
class Usage:
    """Work Ollama reports for one request (all the model calls it needed)."""

    input_tokens: int = 0
    output_tokens: int = 0
    model_s: float = 0.0  # time Ollama says it spent (LLM only: total_duration)
    load_s: float = 0.0  # model load time inside that (LLM only)
    calls: int = 0
    first_input_tokens: int = 0  # prompt tokens of the first model call (the tool selection)


@dataclass
class Reply:
    """What a backend did with one user request."""

    text: str  # answer shown to the user (System One: formatted locally; LLM: the model's own words)
    selected: str = NO_TOOL  # tool chosen by the model, or NO_TOOL
    confidence: float | None = None  # System One only
    probabilities: dict[str, float] = field(default_factory=dict)  # System One only
    tool: str | None = None  # tool actually called (or that would have been, in dry-run)
    arguments: dict[str, Any] = field(default_factory=dict)
    result: dict[str, Any] | None = None  # raw tool result
    executed: bool = False
    note: str = ""
    timings: dict[str, float] = field(default_factory=dict)  # seconds, per stage
    thinking: str = ""  # LLM reasoning text, when the model exposes it
    tool_calls_total: int = 0  # LLM: tool calls requested (only the first one is executed)
    error: str = ""  # why nothing useful was done (preflight problem...); tool errors are in `result`
    usage: Usage = field(default_factory=Usage)
    first_option: str = ""  # first tool of the list the model saw (tool order experiments)
    options: list[str] = field(default_factory=list)  # the tools the model saw, in order (no `no_tool`)

    @property
    def failed(self) -> bool:
        return bool(self.result and "error" in self.result)

    @property
    def error_text(self) -> str:
        """Any error of the request, whichever stage produced it."""
        if self.error:
            return self.error
        if self.result and "error" in self.result:
            return str(self.result["error"])
        return ""


def attr(obj: Any, *names: str) -> Any:
    """Read the first existing attribute or key (field names differ between mcp 1.x and 2.x)."""
    for name in names:
        if isinstance(obj, dict) and name in obj:
            return obj[name]
        if hasattr(obj, name):
            return getattr(obj, name)
    return None


def compact_json(value: Any, limit: int = 600) -> str:
    text = json.dumps(value, ensure_ascii=False, default=str)
    return text if len(text) <= limit else text[: limit - 1] + "…"
