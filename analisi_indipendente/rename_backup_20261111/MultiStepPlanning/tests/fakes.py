"""Test doubles: a realistic tool catalogue and fakes for MCP, System One and the LLM."""

from __future__ import annotations

from typing import Any

from systemone import ChoiceAnswer
from tools import ToolSpec


def make_specs() -> list[ToolSpec]:
    return [
        ToolSpec(
            "get_topics",
            "Get list of all available ROS topics.",
            {"type": "object", "properties": {}},
            False,
            True,
        ),
        ToolSpec(
            "get_nodes",
            "Get list of all currently running ROS nodes.",
            {"type": "object", "properties": {}},
            False,
            True,
        ),
        ToolSpec(
            "get_zed_object_labels",
            "List the objects currently detected by the ZED camera.",
            {"type": "object", "properties": {"timeout": {"type": "number", "default": 5.0}}},
            False,
            True,
        ),
        ToolSpec(
            "go_to_detected_object",
            "Drive the robot towards an object detected by the ZED camera.",
            {"type": "object", "properties": {"target_object": {"type": "string", "default": ""}}},
            True,
        ),
        ToolSpec(
            "move_robot",
            "Move the robot for a short time in one direction.",
            {
                "type": "object",
                "properties": {
                    "direction": {"type": "string"},
                    "duration": {"type": "number", "default": 1.0},
                },
                "required": ["direction"],
            },
            True,
        ),
        ToolSpec("stop_robot", "Stop the robot immediately.", {"type": "object", "properties": {}}, False),
        ToolSpec(
            "get_battery_state",
            "Read the robot battery state.",
            {"type": "object", "properties": {}},
            False,
            True,
        ),
        ToolSpec(
            "get_topic_type",
            "Get the message type for a specific topic.",
            {"type": "object", "properties": {"topic": {"type": "string"}}, "required": ["topic"]},
            False,
            True,
        ),
        ToolSpec(
            "publish_once",
            "Publish a single message to a ROS topic.",
            {
                "type": "object",
                "properties": {
                    "topic": {"type": "string", "default": ""},
                    "msg_type": {"type": "string", "default": ""},
                    "msg": {"type": "object", "default": {}},
                },
            },
            True,
        ),
    ]


class FakeTools:
    """MCP stand-in: records calls and answers from a table (or with `default`)."""

    def __init__(
        self, results: dict[str, dict[str, Any]] | None = None, default: dict[str, Any] | None = None
    ):
        self.results = results or {}
        self.default = default if default is not None else {}
        self.calls: list[tuple[str, dict[str, Any]]] = []

    async def call_tool(self, name: str, arguments: dict[str, Any]) -> dict[str, Any]:
        self.calls.append((name, arguments))
        result = self.results.get(name, self.default)
        if isinstance(result, Exception):
            raise result
        return result

    def called(self, name: str) -> list[dict[str, Any]]:
        return [args for tool, args in self.calls if tool == name]


class FakeChooser:
    """System One stand-in with scripted answers: `select` for the tool, `many` for the arguments."""

    def __init__(self, select: tuple[str, float], many: dict[str, tuple[str, float]] | None = None):
        self.select = select
        self.many = many or {}
        self.calls: list[dict[str, Any]] = []

    async def choose(self, state, instructions, criteria):
        self.calls.append(
            {"kind": "choose", "state": state, "instructions": instructions, "criteria": criteria}
        )
        choice, confidence = self.select
        assert choice in criteria, choice
        return ChoiceAnswer(choice, confidence, {choice: confidence})

    async def choose_many(self, state, questions):
        self.calls.append({"kind": "many", "state": state, "questions": questions})
        answers = {}
        for name, (_, criteria) in questions.items():
            choice, confidence = self.many[name]
            assert choice in criteria, (name, choice)
            answers[name] = ChoiceAnswer(choice, confidence, {choice: confidence})
        return answers


class FakeLLM:
    """LLM stand-in: returns the scripted messages in order and records every chat call."""

    def __init__(self, *messages: dict[str, Any] | Exception):
        self.messages = list(messages)
        self.calls: list[dict[str, Any]] = []

    async def chat(self, messages, tools=None):
        self.calls.append({"messages": messages, "tools": tools})
        message = self.messages.pop(0)
        if isinstance(message, Exception):
            raise message
        return message


def tool_call(name: str, **arguments: Any) -> dict[str, Any]:
    return {"function": {"name": name, "arguments": arguments}}
