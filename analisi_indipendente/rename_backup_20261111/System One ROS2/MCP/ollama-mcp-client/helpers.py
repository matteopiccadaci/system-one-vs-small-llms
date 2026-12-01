"""Argument helpers and answer formatters for the System One backend.

System One only chooses among options, so it cannot write arguments. For the few tools whose
arguments are a small closed set (an object to reach, a direction) the options are listed here
and chosen with a second question. Every other tool is handled generically by `planner.py`.
The formatters turn raw tool results into the sentence shown to the user (the LLM backend writes
its own sentence instead).
"""

from __future__ import annotations

from collections.abc import Callable
from dataclasses import dataclass, field
from typing import Any

Formatter = Callable[[dict[str, Any]], str]


@dataclass(frozen=True)
class Param:
    """A tool argument chosen by a System One question."""

    arg: str  # tool argument name
    instructions: str
    options: dict[str, str | None]  # option key -> description for the model (None: the key alone)
    values: dict[str, Any] = field(default_factory=dict)  # option key -> argument value (default: the key)


@dataclass(frozen=True)
class ToolHelper:
    args: dict[str, Any] = field(default_factory=dict)  # fixed arguments
    params: tuple[Param, ...] = ()  # arguments chosen by a System One question
    format: Formatter | None = None


# --------------------------------------------------------------------------------------
# Formatters: tool result (dict) -> sentence shown to the user
# --------------------------------------------------------------------------------------


def _plural(n: int, singular: str, plural: str) -> str:
    return singular if n == 1 else plural


def _preview(items: list[str], limit: int = 10) -> str:
    text = ", ".join(items[:limit])
    return text + (f", ... (+{len(items) - limit})" if len(items) > limit else "")


def _list_formatter(key: str, singular: str, plural: str) -> Formatter:
    def fmt(result: dict[str, Any]) -> str:
        items = [str(i) for i in result.get(key, []) or []]
        if not items:
            return f"No {plural} found."
        verb = "is" if len(items) == 1 else "are"
        noun = _plural(len(items), singular, plural)
        return f"There {verb} {len(items)} {noun}: {_preview(items)}."

    return fmt


def format_objects(result: dict[str, Any]) -> str:
    objects = result.get("objects") or []
    if not objects:
        return "The ZED camera does not detect any object right now."
    parts = []
    for obj in objects:
        name = obj.get("sublabel") or obj.get("label") or "object"
        label = obj.get("label") or ""
        if label and label.lower() != name.lower():
            name = f"{name} ({label})"
        if obj.get("distance") is not None:
            name += f" at {obj['distance']:.1f} m"
        parts.append(name)
    return f"I see {len(objects)} {_plural(len(objects), 'object', 'objects')}: {', '.join(parts)}."


def format_go_to(result: dict[str, Any]) -> str:
    target = result.get("label") or "the nearest object"
    if result.get("finished"):
        outcome = "reached" if result.get("success") else "not reached"
        return f"Goal {target} {outcome}. {result.get('message', '')}".strip()
    return f"Heading to: {target}. Type 'stop' to interrupt."


def format_move(result: dict[str, Any]) -> str:
    return f"Moved {result.get('direction', '')} for {result.get('duration', 0):.1f} s."


def format_stop(result: dict[str, Any]) -> str:
    cancel = result.get("cancel") or {}
    text = "Robot stopped."
    count = cancel.get("goals_canceling")
    if count:
        text += f" Cancelled {count} navigation {_plural(count, 'goal', 'goals')}."
    return text


def format_battery(result: dict[str, Any]) -> str:
    parts = []
    if result.get("percentage") is not None:
        parts.append(f"{result['percentage']:.0f}% charge")
    if result.get("voltage") is not None:
        parts.append(f"{result['voltage']:.1f} V")
    return "Battery: " + ", ".join(parts) + "." if parts else "Battery state not available."


# --------------------------------------------------------------------------------------
# Closed argument sets
# --------------------------------------------------------------------------------------

# The options are bare names: no description tells the model which words of the request map to which option.
# `any` is the only one described, because its name alone does not say that it means "no object in particular".
TARGET_PARAM = Param(
    arg="target_object",
    instructions="Which object or person must the robot go to?",
    options={
        "person": None,
        "bag": None,
        "backpack": None,
        "suitcase": None,
        "handbag": None,
        "dog": None,
        "cat": None,
        "bicycle": None,
        "car": None,
        "laptop": None,
        "cellphone": None,
        "ball": None,
        "any": "the nearest detected object, whatever it is",
    },
    values={"any": ""},
)

DIRECTION_PARAM = Param(
    arg="direction",
    instructions="In which direction must the robot move?",
    options={"forward": None, "backward": None, "left": None, "right": None},
)

# Helpers keyed by MCP tool name. Tools not listed here still work: they are handled generically.
HELPERS: dict[str, ToolHelper] = {
    "get_zed_object_labels": ToolHelper(format=format_objects),
    "go_to_detected_object": ToolHelper(params=(TARGET_PARAM,), format=format_go_to),
    "move_robot": ToolHelper(args={"duration": 1.0}, params=(DIRECTION_PARAM,), format=format_move),
    "stop_robot": ToolHelper(format=format_stop),
    "get_battery_state": ToolHelper(format=format_battery),
    "get_topics": ToolHelper(format=_list_formatter("topics", "ROS topic", "ROS topics")),
    "get_nodes": ToolHelper(format=_list_formatter("nodes", "ROS node", "ROS nodes")),
    "get_services": ToolHelper(format=_list_formatter("services", "ROS service", "ROS services")),
    "get_actions": ToolHelper(format=_list_formatter("actions", "ROS action", "ROS actions")),
}
