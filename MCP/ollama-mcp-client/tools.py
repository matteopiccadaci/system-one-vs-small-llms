"""Catalogue of the tools exposed by the ROS MCP server.

Both backends see the very same tools with the very same descriptions: the LLM receives them as
function schemas, System One as the options of a choice question.
"""

from __future__ import annotations

import random
from dataclasses import dataclass, field
from typing import Any

from common import attr


@dataclass(frozen=True)
class ToolSpec:
    name: str
    description: str
    input_schema: dict[str, Any] = field(default_factory=dict)
    destructive: bool = False  # may move or change the robot (MCP annotations)
    read_only: bool = False

    @property
    def properties(self) -> dict[str, Any]:
        return self.input_schema.get("properties") or {}

    @property
    def required(self) -> list[str]:
        return list(self.input_schema.get("required") or [])

    @property
    def needed(self) -> list[str]:
        """Arguments that must be given for the call to be meaningful.

        The schema `required` list plus the arguments whose default is empty (`""`, `{}`, `[]`):
        several server tools declare e.g. `topic: str = ""` although they cannot work without it.
        """
        names = self.required
        for name, prop in self.properties.items():
            if name in names or not isinstance(prop, dict) or "default" not in prop:
                continue
            if prop["default"] in ("", {}, []):
                names.append(name)
        return names

    def ollama_schema(self) -> dict[str, Any]:
        """The tool as Ollama expects it in a chat request (same shape the original client sent)."""
        return {
            "type": "function",
            "function": {
                "name": self.name,
                "description": self.description,
                "parameters": {
                    "type": "object",
                    "properties": self.properties,
                    "required": self.required,
                },
            },
        }


def spec_from_mcp(tool: Any) -> ToolSpec:
    """Build a ToolSpec from an `mcp.types.Tool`."""
    annotations = attr(tool, "annotations")
    destructive_hint = attr(annotations, "destructiveHint", "destructive_hint") if annotations else None
    read_only_hint = attr(annotations, "readOnlyHint", "read_only_hint") if annotations else None
    # MCP default: a tool that is not read-only is assumed destructive unless it says otherwise.
    destructive = destructive_hint is True or (destructive_hint is None and read_only_hint is not True)
    return ToolSpec(
        name=tool.name,
        description=(attr(tool, "description") or "").strip(),
        input_schema=attr(tool, "inputSchema", "input_schema") or {},
        destructive=destructive,
        read_only=read_only_hint is True,
    )


TOOL_ORDERS = ("server", "reverse", "alphabetical", "shuffle")

# Tools that change something but are always safe to run, even in a dry run: stopping the robot must work.
SAFE_IN_DRY_RUN = frozenset({"stop_robot"})


def blocked_in_dry_run(spec: ToolSpec) -> bool:
    """A dry run executes only what is marked read-only (and the stop command).

    "Destructive" is not enough as a criterion: a tool that is not marked destructive can still change
    the robot or the connection (e.g. `connect_to_robot` repoints rosbridge).
    """
    return not spec.read_only and spec.name not in SAFE_IN_DRY_RUN


def order_tools(specs: list[ToolSpec], mode: str, rng: random.Random) -> list[ToolSpec]:
    """The tools in the order the model will see them.

    server: as the MCP server lists them; reverse: the opposite; alphabetical: by name; shuffle: a new random
    order on every call. Used to check whether the position of a tool changes the choice.
    """
    if mode == "server":
        return list(specs)
    if mode == "reverse":
        return list(reversed(specs))
    if mode == "alphabetical":
        return sorted(specs, key=lambda s: s.name)
    if mode == "shuffle":
        shuffled = list(specs)
        rng.shuffle(shuffled)
        return shuffled
    raise ValueError(f"Unknown tool order '{mode}' (use one of: {', '.join(TOOL_ORDERS)})")
