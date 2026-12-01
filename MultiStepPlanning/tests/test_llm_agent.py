"""LLM agent: same pipeline as the original client (select, run the first call, naturalize)."""

from __future__ import annotations

import json

from fakes import FakeLLM, FakeTools, tool_call

from llm_agent import (
    LLMAgent,
    extract_tool_payload_from_text,
    fallback_naturalize,
    is_json_text,
    sanitize_arguments,
)
from ollama_api import OllamaError
from prompts import LLM_NATURALIZER_SYSTEM_PROMPT, LLM_SYSTEM_PROMPT


def make_agent(llm, tools, specs, **kwargs):
    return LLMAgent(llm, tools, specs, **kwargs)


def answer(text: str) -> dict:
    return {"content": text}


def selecting(*calls: dict) -> dict:
    return {"content": "", "tool_calls": list(calls)}


# ---------------------------------------------------------------- what the model receives


async def test_all_tools_and_the_neutral_prompt_are_sent(specs):
    llm = FakeLLM(answer("hi"))
    await make_agent(llm, FakeTools(), specs).handle("hello")
    call = llm.calls[0]
    assert [t["function"]["name"] for t in call["tools"]] == [s.name for s in specs]
    assert call["messages"][0] == {"role": "system", "content": LLM_SYSTEM_PROMPT}
    assert call["messages"][-1] == {"role": "user", "content": "hello"}
    assert not any(s.name in LLM_SYSTEM_PROMPT for s in specs)  # no tool is named or suggested


async def test_tool_descriptions_are_the_same_the_system_one_backend_uses(specs):
    llm = FakeLLM(answer("hi"))
    await make_agent(llm, FakeTools(), specs).handle("hello")
    sent = {t["function"]["name"]: t["function"]["description"] for t in llm.calls[0]["tools"]}
    assert sent == {s.name: s.description for s in specs}


# ---------------------------------------------------------------- pipeline


async def test_model_answering_without_tools_is_returned_as_is(specs):
    llm = FakeLLM(answer("  Hello! How can I help?  "))
    tools = FakeTools()
    reply = await make_agent(llm, tools, specs).handle("hello")
    assert reply.text == "Hello! How can I help?" and tools.calls == [] and len(llm.calls) == 1
    assert reply.selected == "no_tool" and not reply.executed


async def test_tool_call_is_executed_and_the_models_words_are_returned_verbatim(specs):
    llm = FakeLLM(selecting(tool_call("get_topics")), answer("There are two topics: /a and /b."))
    tools = FakeTools({"get_topics": {"topics": ["/a", "/b"], "types": []}})
    reply = await make_agent(llm, tools, specs).handle("Which are the available topics?")
    assert tools.calls == [("get_topics", {})]
    assert reply.text == "There are two topics: /a and /b."
    assert reply.result == {"topics": ["/a", "/b"], "types": []}  # raw result is kept too
    assert reply.selected == "get_topics" and reply.executed
    assert {"selection_s", "tool_s", "answer_s", "total_s"} <= set(reply.timings)


async def test_naturalization_call_has_no_tools_and_uses_the_original_prompts(specs):
    llm = FakeLLM(selecting(tool_call("get_topics")), answer("ok"))
    tools = FakeTools({"get_topics": {"topics": ["/a"], "types": []}})
    await make_agent(llm, tools, specs).handle("Which are the available topics?")
    second = llm.calls[1]
    assert second["tools"] is None
    system, user = second["messages"]
    assert system == {"role": "system", "content": LLM_NATURALIZER_SYSTEM_PROMPT}
    assert "User request:\nWhich are the available topics?" in user["content"]
    assert "Tool used:\nget_topics" in user["content"]
    assert json.dumps({"topics": ["/a"], "types": []}) in user["content"]
    assert user["content"].endswith("Write the final answer for the user.")


async def test_only_the_first_tool_call_is_executed(specs):
    llm = FakeLLM(selecting(tool_call("get_topics"), tool_call("get_nodes")), answer("done"))
    tools = FakeTools({"get_topics": {"topics": []}})
    reply = await make_agent(llm, tools, specs).handle("topics and nodes")
    assert tools.calls == [("get_topics", {})] and reply.tool_calls_total == 2


async def test_tool_call_written_as_json_text_is_accepted(specs):
    text = '```json\n{"name": "get_topics", "parameters": {}}\n```'
    llm = FakeLLM({"content": text}, answer("two topics"))
    tools = FakeTools({"get_topics": {"topics": ["/a"]}})
    reply = await make_agent(llm, tools, specs).handle("topics")
    assert tools.calls == [("get_topics", {})] and reply.text == "two topics" and reply.note


async def test_json_text_naming_an_unknown_tool_is_just_text(specs):
    llm = FakeLLM({"content": '{"name": "nope", "parameters": {}}'})
    tools = FakeTools()
    reply = await make_agent(llm, tools, specs).handle("x")
    assert tools.calls == [] and reply.text == '{"name": "nope", "parameters": {}}'


async def test_unknown_tool_from_tool_calls_is_an_error_without_a_call(specs):
    llm = FakeLLM(selecting(tool_call("navigate_to_detected_object", command="go")))
    tools = FakeTools()
    reply = await make_agent(llm, tools, specs).handle("go to the bag")
    assert tools.calls == [] and reply.failed
    assert reply.text == "Error while processing response: Unknown tool: navigate_to_detected_object"
    assert len(llm.calls) == 1  # no naturalization


async def test_arguments_not_declared_by_the_tool_are_dropped(specs):
    llm = FakeLLM(selecting(tool_call("get_battery_state", bogus=1)), answer("83%"))
    tools = FakeTools({"get_battery_state": {"percentage": 83.0}})
    await make_agent(llm, tools, specs).handle("battery?")
    assert tools.calls == [("get_battery_state", {})]


async def test_missing_required_argument_is_reported_to_the_model_not_run(specs):
    llm = FakeLLM(selecting(tool_call("move_robot")), answer("I need a direction."))
    tools = FakeTools()
    reply = await make_agent(llm, tools, specs).handle("move")
    assert tools.calls == [] and reply.text == "I need a direction."
    assert reply.result == {"error": "Missing required tool arguments: direction"} and not reply.executed
    assert "Missing required tool arguments: direction" in llm.calls[1]["messages"][1]["content"]


# ---------------------------------------------------------------- naturalization failures


async def test_json_answer_falls_back_to_local_text(specs):
    llm = FakeLLM(selecting(tool_call("get_topics")), answer('{"topics": ["/a"]}'))
    tools = FakeTools({"get_topics": {"topics": ["/a"], "types": []}})
    reply = await make_agent(llm, tools, specs).handle("topics")
    assert reply.text.startswith("Here is what I found: topics: [/a]") and "fallback" in reply.note


async def test_failing_naturalization_call_falls_back_to_local_text(specs):
    llm = FakeLLM(selecting(tool_call("get_topics")), OllamaError("timeout"))
    tools = FakeTools({"get_topics": {"topics": ["/a"], "types": []}})
    reply = await make_agent(llm, tools, specs).handle("topics")
    assert reply.text.startswith("Here is what I found") and "timeout" in reply.note


async def test_failing_selection_call_propagates(specs):
    import pytest

    with pytest.raises(OllamaError):
        await make_agent(FakeLLM(OllamaError("down")), FakeTools(), specs).handle("x")


async def test_tool_exception_is_naturalized_as_an_error(specs):
    llm = FakeLLM(selecting(tool_call("get_topics")), answer("The robot is unreachable."))
    tools = FakeTools({"get_topics": TimeoutError("boom")})
    reply = await make_agent(llm, tools, specs).handle("topics")
    assert reply.result == {"error": "TimeoutError: boom"} and reply.failed
    assert reply.text == "The robot is unreachable."


async def test_huge_results_are_truncated_before_the_second_call(specs):
    llm = FakeLLM(selecting(tool_call("get_topics")), answer("many"))
    tools = FakeTools({"get_topics": {"topics": ["/x" * 50] * 1000}})
    reply = await make_agent(llm, tools, specs, max_result_chars=500).handle("topics")
    assert "[truncated]" in llm.calls[1]["messages"][1]["content"]
    assert len(reply.result["topics"]) == 1000  # the stored raw result is complete


# ---------------------------------------------------------------- safety


async def test_destructive_tool_needs_confirmation(specs):
    asked = []

    async def confirm(question):
        asked.append(question)
        return False

    llm = FakeLLM(selecting(tool_call("move_robot", direction="forward")))
    tools = FakeTools()
    reply = await make_agent(llm, tools, specs, confirm=confirm).handle("move forward")
    assert tools.calls == [] and reply.text == "Command cancelled." and "move_robot" in asked[0]
    assert len(llm.calls) == 1


async def test_confirmed_destructive_tool_runs(specs):
    async def confirm(question):
        return True

    llm = FakeLLM(selecting(tool_call("move_robot", direction="forward")), answer("Moved."))
    tools = FakeTools({"move_robot": {"success": True}})
    reply = await make_agent(llm, tools, specs, confirm=confirm).handle("move forward")
    assert tools.calls == [("move_robot", {"direction": "forward"})] and reply.text == "Moved."


async def test_yes_flag_skips_confirmation(specs):
    async def confirm(question):  # pragma: no cover - must not be called
        raise AssertionError("should not ask")

    llm = FakeLLM(selecting(tool_call("move_robot", direction="left")), answer("Moved."))
    tools = FakeTools({"move_robot": {"success": True}})
    await make_agent(llm, tools, specs, confirm=confirm, auto_yes=True).handle("left")
    assert len(tools.calls) == 1


async def test_dry_run_records_without_moving_or_asking_the_model_again(specs):
    llm = FakeLLM(selecting(tool_call("move_robot", direction="forward")))
    tools = FakeTools()
    reply = await make_agent(llm, tools, specs, dry_run=True).handle("forward")
    assert tools.calls == [] and not reply.executed and reply.text.startswith("Dry run")
    assert reply.tool == "move_robot" and reply.arguments == {"direction": "forward"}
    assert len(llm.calls) == 1


async def test_read_only_and_stop_tools_are_never_confirmed(specs):
    async def confirm(question):  # pragma: no cover - must not be called
        raise AssertionError("should not ask")

    for tool in ("get_battery_state", "stop_robot"):
        llm = FakeLLM(selecting(tool_call(tool)), answer("ok"))
        tools = FakeTools({tool: {"success": True}})
        await make_agent(llm, tools, specs, confirm=confirm, dry_run=True).handle("x")
        assert tools.calls == [(tool, {})]


async def test_preflight_problem_blocks_the_call(specs):
    llm = FakeLLM(selecting(tool_call("get_topics")))
    tools = FakeTools()
    reply = await make_agent(llm, tools, specs, preflight=lambda: "rosbridge down").handle("topics")
    assert tools.calls == [] and reply.text == "rosbridge down"


# ---------------------------------------------------------------- history


async def test_requests_are_independent_by_default(specs):
    llm = FakeLLM(answer("one"), answer("two"))
    agent = make_agent(llm, FakeTools(), specs)
    await agent.handle("first")
    await agent.handle("second")
    assert [m["content"] for m in llm.calls[1]["messages"]] == [LLM_SYSTEM_PROMPT, "second"]


async def test_history_can_be_kept(specs):
    llm = FakeLLM(answer("one"), answer("two"))
    agent = make_agent(llm, FakeTools(), specs, keep_history=True)
    await agent.handle("first")
    await agent.handle("second")
    assert [m["content"] for m in llm.calls[1]["messages"]] == [LLM_SYSTEM_PROMPT, "first", "one", "second"]


async def test_thinking_is_kept_out_of_the_answer(specs):
    llm = FakeLLM({"content": "Hi", "thinking": "the user greets me"})
    reply = await make_agent(llm, FakeTools(), specs).handle("hello")
    assert reply.text == "Hi" and reply.thinking == "the user greets me"


# ---------------------------------------------------------------- helpers


def test_extract_tool_payload_variants():
    assert extract_tool_payload_from_text('{"name": "a", "arguments": {"x": 1}}') == ("a", {"x": 1})
    assert extract_tool_payload_from_text('{"function": {"name": "a", "parameters": {"x": 1}}}') == (
        "a",
        {"x": 1},
    )
    assert extract_tool_payload_from_text("just text") is None
    assert extract_tool_payload_from_text("[1, 2]") is None
    assert extract_tool_payload_from_text('{"nothing": 1}') is None


def test_sanitize_arguments_for_tools_without_properties(specs):
    spec = next(s for s in specs if s.name == "get_topics")
    assert sanitize_arguments(spec, {"a": 1}) == {}


def test_is_json_text():
    assert is_json_text('{"a": 1}') and is_json_text("[1]")
    assert not is_json_text("plain") and not is_json_text("{not json}")


def test_fallback_naturalize_cases():
    assert fallback_naturalize("") == "The tool completed, but returned no data."
    assert fallback_naturalize('{"error": "x"}') == "The operation failed: x"
    assert fallback_naturalize("[]") == "The tool returned an empty list."
    assert fallback_naturalize("[1,2,3,4]").startswith("I found 4 items. First items: 1; 2; 3")
    assert fallback_naturalize("plain text") == "plain text"
