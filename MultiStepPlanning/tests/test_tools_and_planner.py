from __future__ import annotations

from types import SimpleNamespace

import pytest
from fakes import FakeTools

from helpers import HELPERS, ToolHelper
from planner import RobotLists, plan_arguments
from tools import ToolSpec, spec_from_mcp


def mcp_tool(name="t", description="  desc \n", schema=None, **annotations):
    return SimpleNamespace(
        name=name,
        description=description,
        inputSchema=schema or {"type": "object", "properties": {}},
        annotations=SimpleNamespace(**annotations) if annotations else None,
    )


# ---------------------------------------------------------------- spec_from_mcp


def test_spec_is_read_only_when_annotated_so():
    spec = spec_from_mcp(mcp_tool(readOnlyHint=True))
    assert spec.read_only and not spec.destructive
    assert spec.description == "desc"


def test_spec_destructive_flag_follows_the_annotation():
    assert spec_from_mcp(mcp_tool(destructiveHint=True)).destructive
    assert not spec_from_mcp(mcp_tool(destructiveHint=False)).destructive


def test_spec_without_annotations_is_treated_as_destructive():
    assert spec_from_mcp(mcp_tool()).destructive  # MCP default: not read-only means may be destructive


def test_ollama_schema_matches_what_the_original_client_sent():
    spec = ToolSpec(
        "x",
        "does x",
        {"type": "object", "properties": {"a": {"type": "string"}}, "required": ["a"], "title": "T"},
    )
    assert spec.ollama_schema() == {
        "type": "function",
        "function": {
            "name": "x",
            "description": "does x",
            "parameters": {"type": "object", "properties": {"a": {"type": "string"}}, "required": ["a"]},
        },
    }


def test_needed_includes_required_and_empty_default_arguments():
    spec = ToolSpec(
        "publish_once",
        "",
        {
            "properties": {
                "topic": {"type": "string", "default": ""},
                "msg": {"type": "object", "default": {}},
                "rate": {"type": "number", "default": 2.0},
                "name": {"type": "string"},
            },
            "required": ["name"],
        },
    )
    assert spec.needed == ["name", "topic", "msg"]


# ---------------------------------------------------------------- planner


def robot_lists(results: dict, available=("get_topics", "get_nodes", "get_services", "get_actions")):
    return RobotLists(FakeTools(results), set(available))


async def plan(spec: ToolSpec, tools_results: dict | None = None):
    helper = HELPERS.get(spec.name, ToolHelper())
    return await plan_arguments(spec, helper, robot_lists(tools_results or {}))


async def test_tool_without_arguments_needs_nothing(specs):
    result = await plan(specs[0])
    assert result.args == {} and not result.questions and not result.free_form


async def test_helper_params_become_questions_with_fixed_args(specs):
    by_name = {s.name: s for s in specs}
    move = await plan(by_name["move_robot"])
    assert move.args == {"duration": 1.0}
    assert set(move.questions["direction"].criteria) == {"forward", "backward", "left", "right"}

    go_to = await plan(by_name["go_to_detected_object"])
    assert "bag" in go_to.questions["target_object"].criteria
    assert go_to.questions["target_object"].value_for("any") == ""
    assert go_to.questions["target_object"].value_for("bag") == "bag"
    assert not go_to.free_form


async def test_topic_argument_is_chosen_among_the_robot_topics(specs):
    by_name = {s.name: s for s in specs}
    result = await plan(
        by_name["get_topic_type"], {"get_topics": {"topics": ["/a", "/b", "/a"], "types": []}}
    )
    assert result.questions["topic"].criteria == {"/a": None, "/b": None}
    assert not result.free_form


async def test_single_possible_value_is_used_without_asking(specs):
    by_name = {s.name: s for s in specs}
    result = await plan(by_name["get_topic_type"], {"get_topics": {"topics": ["/only"], "types": []}})
    assert result.args == {"topic": "/only"} and not result.questions and result.notes


async def test_no_topics_available_means_free_form(specs):
    by_name = {s.name: s for s in specs}
    result = await plan(by_name["get_topic_type"], {"get_topics": {"topics": [], "types": []}})
    assert result.free_form == ["topic"]


async def test_free_text_arguments_cannot_be_produced(specs):
    by_name = {s.name: s for s in specs}
    result = await plan(
        by_name["publish_once"], {"get_topics": {"topics": ["/a", "/b"], "types": ["T/a", "T/b"]}}
    )
    assert result.free_form == [
        "msg"
    ]  # topic and msg_type come from the robot, the message body is free text
    assert set(result.questions) == {"topic", "msg_type"}


async def test_enum_and_boolean_arguments():
    spec = ToolSpec(
        "t",
        "",
        {
            "properties": {
                "mode": {"enum": ["fast", "slow"]},
                "flag": {"anyOf": [{"type": "boolean"}, {"type": "null"}]},
            },
            "required": ["mode", "flag"],
        },
    )
    result = await plan(spec)
    assert result.questions["mode"].criteria == {"fast": None, "slow": None}
    assert result.questions["flag"].value_for("true") is True
    assert result.questions["flag"].value_for("false") is False


async def test_lists_are_fetched_once_per_request():
    tools = FakeTools({"get_topics": {"topics": ["/a", "/b"], "types": ["T/a", "T/b"]}})
    lists = RobotLists(tools, {"get_topics"})
    await lists.get("topic")
    await lists.get("msg_type")
    await lists.get("topic")
    assert len(tools.called("get_topics")) == 1


async def test_missing_list_tool_gives_empty_list():
    lists = RobotLists(FakeTools(), set())
    assert await lists.get("topic") == []


async def test_failing_list_tool_gives_empty_list():
    lists = RobotLists(FakeTools({"get_topics": RuntimeError("boom")}), {"get_topics"})
    assert await lists.get("topic") == []


@pytest.mark.parametrize("count, truncated", [(255, False), (300, True)])
async def test_long_lists_are_capped_at_255_options(count, truncated):
    topics = [f"/t{i}" for i in range(count)]
    spec = ToolSpec(
        "get_topic_type", "", {"properties": {"topic": {"type": "string"}}, "required": ["topic"]}
    )
    result = await plan(spec, {"get_topics": {"topics": topics, "types": []}})
    assert len(result.questions["topic"].criteria) == 255
    assert bool(result.notes) is truncated
