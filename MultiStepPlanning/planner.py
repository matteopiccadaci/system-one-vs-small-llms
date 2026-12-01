"""Argument planning for System One.

A System One model can only choose among options, so the arguments of the chosen tool have to be
turned into choice questions. For each argument the tool needs, in order of preference:

1. a helper from `helpers.py` (closed sets such as the object to reach or a direction);
2. an `enum` in the tool schema, or a boolean;
3. a list taken from the robot itself: topic, node, service and action names, message types;
4. otherwise the argument is free text (a message body, a parameter value, a goal id...) and
   System One cannot produce it: the tool is reported as selected but not executed.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any

from common import ToolCaller
from helpers import ToolHelper
from tools import ToolSpec

MAX_OPTIONS = 255

# Argument name -> (MCP tool that lists the possible values, key in its result)
ROBOT_SOURCES: dict[str, tuple[str, str]] = {
    "topic": ("get_topics", "topics"),
    "node": ("get_nodes", "nodes"),
    "service": ("get_services", "services"),
    "service_name": ("get_services", "services"),
    "action": ("get_actions", "actions"),
    "action_name": ("get_actions", "actions"),
    "message_type": ("get_topics", "types"),
    "msg_type": ("get_topics", "types"),
}


@dataclass
class Question:
    instructions: str
    criteria: dict[str, str | None]
    values: dict[str, Any] = field(default_factory=dict)  # option -> argument value (default: the option)

    def value_for(self, option: str) -> Any:
        return self.values.get(option, option)


@dataclass
class ArgPlan:
    args: dict[str, Any] = field(default_factory=dict)  # already known
    questions: dict[str, Question] = field(default_factory=dict)  # to ask System One, by argument name
    free_form: list[str] = field(default_factory=list)  # arguments System One cannot produce
    notes: list[str] = field(default_factory=list)


class RobotLists:
    """Names that exist on the robot right now, fetched with the MCP tools and cached per request."""

    def __init__(self, tools: ToolCaller, available: set[str]) -> None:
        self._tools = tools
        self._available = available
        self._results: dict[
            str, dict[str, Any]
        ] = {}  # one call per tool, e.g. get_topics gives topics and types

    async def get(self, arg: str) -> list[str]:
        tool, key = ROBOT_SOURCES[arg]
        if tool not in self._available:
            return []
        if tool not in self._results:
            try:
                result = await self._tools.call_tool(tool, {})
            except Exception:
                result = {}
            self._results[tool] = result if isinstance(result, dict) else {}
        values = self._results[tool].get(key)
        names = [str(v) for v in values] if isinstance(values, list) else []
        return list(dict.fromkeys(names))  # unique, in order


def _effective_schema(prop: dict[str, Any]) -> dict[str, Any]:
    """The schema of an argument, looking through `anyOf: [X, null]` (optional arguments)."""
    for option in prop.get("anyOf") or []:
        if isinstance(option, dict) and option.get("type") != "null":
            return {**prop, **option}
    return prop


def _static_options(prop: dict[str, Any]) -> Question | None:
    schema = _effective_schema(prop)
    enum = schema.get("enum")
    if isinstance(enum, list) and 2 <= len(enum) <= MAX_OPTIONS:
        return Question("", {str(v): None for v in enum}, {str(v): v for v in enum})
    if schema.get("type") == "boolean":
        return Question("", {"true": None, "false": None}, {"true": True, "false": False})
    return None


async def plan_arguments(spec: ToolSpec, helper: ToolHelper, lists: RobotLists) -> ArgPlan:
    plan = ArgPlan(args=dict(helper.args))
    handled = set(helper.args)
    for param in helper.params:
        plan.questions[param.arg] = Question(param.instructions, dict(param.options), dict(param.values))
        handled.add(param.arg)

    for name in spec.needed:
        if name in handled:
            continue
        prop = spec.properties.get(name) or {}
        instructions = (
            f"Select the value of the argument '{name}' of the tool '{spec.name}' "
            "that the user request refers to."
        )
        question = _static_options(prop)
        if question is not None:
            question.instructions = instructions
            plan.questions[name] = question
        elif name in ROBOT_SOURCES:
            values = await lists.get(name)
            if len(values) > MAX_OPTIONS:
                plan.notes.append(
                    f"{name}: only the first {MAX_OPTIONS} of {len(values)} values were offered"
                )
                values = values[:MAX_OPTIONS]
            if not values:
                plan.free_form.append(name)
            elif len(values) == 1:
                plan.args[name] = values[0]
                plan.notes.append(f"{name}: only one possible value ({values[0]})")
            else:
                plan.questions[name] = Question(instructions, {v: None for v in values})
        else:
            plan.free_form.append(name)
    return plan
