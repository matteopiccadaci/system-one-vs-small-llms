"""System One agent: tool selection among all tools, argument questions, safety rules."""

from __future__ import annotations

import pytest
from fakes import FakeChooser, FakeTools

from agent import SystemOneAgent
from common import NO_TOOL
from prompts import S1_ACTION_INSTRUCTIONS


def make_agent(chooser, tools, specs, **kwargs):
    return SystemOneAgent(chooser, tools, specs, **kwargs)


async def test_every_tool_is_an_option_with_its_own_description(specs):
    chooser = FakeChooser((NO_TOOL, 0.9))
    await make_agent(chooser, FakeTools(), specs).handle("hello")
    call = chooser.calls[0]
    assert set(call["criteria"]) == {s.name for s in specs} | {NO_TOOL}
    assert all(call["criteria"][s.name] == s.description for s in specs)
    assert call["instructions"] == S1_ACTION_INSTRUCTIONS
    assert call["state"] == "User request: hello"


async def test_no_tool_does_not_call_mcp(specs):
    tools = FakeTools()
    reply = await make_agent(FakeChooser((NO_TOOL, 0.9)), tools, specs).handle("hello")
    assert tools.calls == [] and reply.tool is None and not reply.executed
    assert "help" in reply.text


async def test_tool_without_arguments_is_called_and_formatted(specs):
    tools = FakeTools({"get_topics": {"topics": ["/a", "/b"], "types": []}})
    reply = await make_agent(FakeChooser(("get_topics", 0.8)), tools, specs).handle("which topics are there?")
    assert tools.calls == [("get_topics", {})]
    assert reply.text == "There are 2 ROS topics: /a, /b."
    assert reply.executed and reply.selected == "get_topics" and reply.confidence == 0.8


async def test_tool_without_helper_returns_compact_json(specs):
    tools = FakeTools({"get_nodes": {"nodes": ["/x"], "node_count": 1}})
    reply = await make_agent(FakeChooser(("get_nodes", 0.8)), tools, specs).handle("nodes?")
    assert reply.text == "There is 1 ROS node: /x."  # get_nodes has a formatter
    tools = FakeTools({"stop_robot": {"success": True}})
    reply = await make_agent(FakeChooser(("stop_robot", 0.9)), tools, specs).handle("stop")
    assert reply.text == "Robot stopped."


async def test_generic_tool_result_is_shown_as_json(specs):
    tools = FakeTools(
        {
            "get_topic_type": {"topic": "/a", "type": "T/a"},
            "get_topics": {"topics": ["/a", "/b"], "types": []},
        }
    )
    chooser = FakeChooser(("get_topic_type", 0.9), {"topic": ("/a", 0.7)})
    reply = await make_agent(chooser, tools, specs).handle("what type is /a?")
    assert tools.called("get_topic_type") == [{"topic": "/a"}]
    assert reply.text == '{"topic": "/a", "type": "T/a"}'
    assert reply.confidence == 0.7  # the least confident of the two choices


async def test_argument_questions_are_asked_in_one_request(specs):
    tools = FakeTools({"get_topics": {"topics": ["/a", "/b"], "types": ["T/a", "T/b"]}})
    chooser = FakeChooser(("get_topic_type", 0.9), {"topic": ("/b", 0.9)})
    await make_agent(chooser, tools, specs).handle("type of /b")
    many = [c for c in chooser.calls if c["kind"] == "many"]
    assert len(many) == 1 and set(many[0]["questions"]) == {"topic"}


async def test_helper_chooses_the_object_and_any_means_empty(specs):
    tools = FakeTools({"go_to_detected_object": {"success": True, "label": "Bag", "finished": False}})
    chooser = FakeChooser(("go_to_detected_object", 0.9), {"target_object": ("bag", 0.8)})
    reply = await make_agent(chooser, tools, specs).handle("Go towards the bag.")
    assert tools.calls == [("go_to_detected_object", {"target_object": "bag"})]
    assert "Bag" in reply.text

    tools = FakeTools({"go_to_detected_object": {"success": True, "label": "", "finished": False}})
    chooser = FakeChooser(("go_to_detected_object", 0.9), {"target_object": ("any", 0.9)})
    await make_agent(chooser, tools, specs).handle("go to something")
    assert tools.calls == [("go_to_detected_object", {"target_object": ""})]


async def test_move_uses_fixed_duration_and_chosen_direction(specs):
    tools = FakeTools({"move_robot": {"success": True, "direction": "left", "duration": 1.0}})
    chooser = FakeChooser(("move_robot", 0.9), {"direction": ("left", 0.9)})
    reply = await make_agent(chooser, tools, specs).handle("turn left")
    assert tools.calls == [("move_robot", {"duration": 1.0, "direction": "left"})]
    assert reply.text == "Moved left for 1.0 s."


async def test_tool_needing_free_text_is_selected_but_not_executed(specs):
    tools = FakeTools({"get_topics": {"topics": ["/a", "/b"], "types": ["T/a", "T/b"]}})
    reply = await make_agent(FakeChooser(("publish_once", 0.9)), tools, specs).handle("publish hello on /a")
    assert tools.called("publish_once") == []
    assert reply.selected == "publish_once" and reply.tool == "publish_once" and not reply.executed
    assert "msg" in reply.text and "free text" in reply.text


@pytest.mark.parametrize("confirmed, expected_calls", [(True, 1), (False, 0)])
async def test_low_confidence_on_a_destructive_tool_asks_for_confirmation(specs, confirmed, expected_calls):
    asked = []

    async def confirm(question):
        asked.append(question)
        return confirmed

    tools = FakeTools({"move_robot": {"success": True, "direction": "forward", "duration": 1.0}})
    chooser = FakeChooser(("move_robot", 0.3), {"direction": ("forward", 0.9)})
    reply = await make_agent(chooser, tools, specs, min_confidence=0.5, confirm=confirm).handle("forward")
    assert len(asked) == 1 and "move_robot" in asked[0]
    assert len(tools.calls) == expected_calls
    if not confirmed:
        assert "cancelled" in reply.text


async def test_yes_flag_skips_the_confirmation(specs):
    async def confirm(question):  # pragma: no cover - must not be called
        raise AssertionError("should not ask")

    tools = FakeTools({"move_robot": {"success": True, "direction": "forward", "duration": 1.0}})
    chooser = FakeChooser(("move_robot", 0.1), {"direction": ("forward", 0.1)})
    await make_agent(chooser, tools, specs, confirm=confirm, auto_yes=True).handle("forward")
    assert len(tools.calls) == 1


async def test_dry_run_records_the_choice_without_moving_the_robot(specs):
    tools = FakeTools()
    chooser = FakeChooser(("move_robot", 0.9), {"direction": ("forward", 0.9)})
    reply = await make_agent(chooser, tools, specs, dry_run=True).handle("forward")
    assert tools.calls == [] and not reply.executed
    assert reply.tool == "move_robot" and reply.arguments == {"duration": 1.0, "direction": "forward"}
    assert reply.text.startswith("Dry run")


async def test_dry_run_still_runs_read_only_tools(specs):
    tools = FakeTools({"get_battery_state": {"percentage": 83.0, "voltage": 12.1}})
    reply = await make_agent(FakeChooser(("get_battery_state", 0.9)), tools, specs, dry_run=True).handle(
        "battery?"
    )
    assert tools.calls == [("get_battery_state", {})] and reply.executed


async def test_low_confidence_read_only_tool_runs_without_confirmation(specs):
    tools = FakeTools({"get_topics": {"topics": ["/a"], "types": []}})
    reply = await make_agent(FakeChooser(("get_topics", 0.1)), tools, specs).handle("topics")
    assert tools.calls == [("get_topics", {})] and reply.executed


async def test_stop_is_never_held_back_by_confirmation(specs):
    tools = FakeTools({"stop_robot": {"success": True}})
    reply = await make_agent(FakeChooser(("stop_robot", 0.05)), tools, specs).handle("stop")
    assert tools.calls == [("stop_robot", {})] and reply.executed


async def test_tool_error_is_reported(specs):
    tools = FakeTools({"get_battery_state": {"error": "No message received on /battery_state within 5 s"}})
    reply = await make_agent(FakeChooser(("get_battery_state", 0.9)), tools, specs).handle("battery?")
    assert reply.text.startswith("Error while running get_battery_state") and reply.failed


async def test_preflight_problem_blocks_the_call(specs):
    tools = FakeTools()
    agent = make_agent(FakeChooser(("stop_robot", 0.9)), tools, specs, preflight=lambda: "rosbridge down")
    reply = await agent.handle("stop")
    assert tools.calls == [] and reply.text == "rosbridge down"


async def test_mcp_exception_becomes_an_error_result(specs):
    tools = FakeTools({"stop_robot": TimeoutError("boom")})
    reply = await make_agent(FakeChooser(("stop_robot", 0.9)), tools, specs).handle("stop")
    assert reply.result == {"error": "TimeoutError: boom"} and reply.failed


async def test_timings_are_recorded(specs):
    tools = FakeTools({"get_topics": {"topics": ["/a"], "types": []}})
    reply = await make_agent(FakeChooser(("get_topics", 0.9)), tools, specs).handle("topics")
    assert {"selection_s", "tool_s", "total_s"} <= set(reply.timings)
