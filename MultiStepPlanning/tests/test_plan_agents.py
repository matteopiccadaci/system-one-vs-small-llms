"""Planners: System One and the LLM asked for a sequence of tools, with nothing run."""

from __future__ import annotations

import json

from fakes import FakeLLM, tool_call

from common import NO_TOOL, Usage
from mock_tools import MockTools, canned_result
from plan_agents import MAX_STEPS, STOPPED, LLMPlanner, SystemOnePlanner, format_call
from plan_prompts import (
    PLAN_LLM_SYSTEM_PROMPT,
    PLAN_S1_INSTRUCTIONS,
    PLAN_S1_NO_TOOL_DESCRIPTION,
    actions_done_state,
)
from systemone import ChoiceAnswer

REQUEST = "Go towards the backpack, then go right."


class ScriptedChooser:
    """System One stand-in: the tool chosen at each question comes from a list, the arguments from a table."""

    def __init__(self, choices, arguments=None):
        self.choices = list(choices)
        self.arguments = arguments or {}
        self.asked: list[dict] = []  # the choice questions
        self.argument_questions: list[dict] = []

    async def choose(self, state, instructions, criteria):
        self.asked.append({"state": state, "instructions": instructions, "criteria": criteria})
        choice = self.choices.pop(0)
        assert choice in criteria, choice
        return ChoiceAnswer(choice, 0.9, {choice: 0.9})

    async def choose_many(self, state, questions):
        self.argument_questions.append({"state": state, "questions": questions})
        return {
            name: ChoiceAnswer(self.arguments[name], 0.8, {self.arguments[name]: 0.8}) for name in questions
        }

    def pop_usage(self):
        return Usage(input_tokens=10, calls=len(self.asked))


def system_one(chooser, specs, **kwargs):
    kwargs.setdefault("tool_order", "server")
    return SystemOnePlanner(chooser, MockTools(), specs, **kwargs)


def llm(model, specs, **kwargs):
    kwargs.setdefault("tool_order", "server")
    return LLMPlanner(model, MockTools(), specs, **kwargs)


# ---------------------------------------------------------------- the prompts


def test_the_prompts_name_no_tool_and_are_shared(specs):
    for text in (PLAN_S1_INSTRUCTIONS, PLAN_S1_NO_TOOL_DESCRIPTION, PLAN_LLM_SYSTEM_PROMPT):
        assert not any(spec.name in text for spec in specs)
    assert "no_tool" in PLAN_S1_INSTRUCTIONS  # System One says it has finished by choosing the no_tool option
    for text in (PLAN_S1_INSTRUCTIONS, PLAN_LLM_SYSTEM_PROMPT):
        assert "everything the user asked has been done" in text  # the same idea for both backends


def test_the_state_lists_the_actions_already_done():
    assert actions_done_state(f"  {REQUEST} ", []) == f"User request: {REQUEST}"
    assert actions_done_state(REQUEST, ["a()", "b(x=1)"]) == (
        f"User request: {REQUEST}\nActions already done:\n1. a()\n2. b(x=1)"
    )


# ---------------------------------------------------------------- System One


async def test_system_one_plans_two_steps_and_stops_with_no_tool(specs):
    chooser = ScriptedChooser(
        ["go_to_detected_object", "move_robot", NO_TOOL],
        {"target_object": "backpack", "direction": "right"},
    )
    reply = await system_one(chooser, specs).plan(REQUEST)
    assert reply.tools == ["go_to_detected_object", "move_robot"]
    assert [s.arguments for s in reply.steps] == [
        {"target_object": "backpack"},
        {"duration": 1.0, "direction": "right"},
    ]
    assert reply.stop_reason == STOPPED and reply.model_calls == 5  # 3 choices + 2 argument questions
    assert reply.timings["plan_s"] >= reply.timings["first_s"] > 0 and "stop_s" in reply.timings
    assert all(0 < s.confidence <= 0.9 for s in reply.steps)
    assert reply.usage.calls == 3


async def test_the_first_question_is_the_one_of_the_single_choice_benchmark_and_the_next_list_what_is_done(
    specs,
):
    chooser = ScriptedChooser(
        ["go_to_detected_object", "move_robot", NO_TOOL], {"target_object": "backpack", "direction": "right"}
    )
    await system_one(chooser, specs).plan(REQUEST)
    states = [q["state"] for q in chooser.asked]
    assert states[0] == f"User request: {REQUEST}"  # exactly what the first benchmark sends
    assert (
        states[1] == f"{states[0]}\nActions already done:\n1. go_to_detected_object(target_object='backpack')"
    )
    assert states[2].endswith("2. move_robot(duration=1.0, direction='right')")
    assert all(q["instructions"] == PLAN_S1_INSTRUCTIONS for q in chooser.asked)


async def test_the_options_are_every_tool_and_no_tool_described_for_the_plan_and_the_order_does_not_change(
    specs,
):
    chooser = ScriptedChooser(["stop_robot", "stop_robot", NO_TOOL])
    reply = await system_one(chooser, specs, tool_order="shuffle").plan("stop twice", order_seed=7)
    first, second, _ = [list(q["criteria"]) for q in chooser.asked]
    assert first == second  # one order for the whole plan
    assert sorted(first[:-1]) == sorted(s.name for s in specs) and first[-1] == NO_TOOL
    assert chooser.asked[0]["criteria"][NO_TOOL] == PLAN_S1_NO_TOOL_DESCRIPTION
    assert reply.options == first[:-1] and reply.first_option == first[0]
    again = ScriptedChooser(["stop_robot", NO_TOOL])
    await system_one(again, specs, tool_order="shuffle").plan("stop", order_seed=7)
    assert list(again.asked[0]["criteria"]) == first  # the same seed, the same order


async def test_a_request_that_needs_no_tool_gives_an_empty_plan(specs):
    reply = await system_one(ScriptedChooser([NO_TOOL]), specs).plan("Hello")
    assert reply.steps == [] and reply.stop_reason == STOPPED and reply.model_calls == 1


async def test_system_one_goes_on_asking_up_to_the_limit_and_the_extra_step_is_not_recorded(specs):
    chooser = ScriptedChooser(["stop_robot"] * 4)
    reply = await system_one(chooser, specs, max_steps=3).plan("stop")
    assert reply.tools == ["stop_robot"] * 3 and reply.stop_reason == MAX_STEPS
    assert len(chooser.asked) == 4


async def test_system_one_may_stop_after_the_last_step_allowed(specs):
    chooser = ScriptedChooser(["stop_robot", NO_TOOL])
    reply = await system_one(chooser, specs, max_steps=1).plan("stop")
    assert reply.tools == ["stop_robot"] and reply.stop_reason == STOPPED


async def test_a_tool_with_a_free_text_argument_is_planned_without_it_and_the_plan_goes_on(specs):
    chooser = ScriptedChooser(
        ["publish_once", NO_TOOL], {"topic": "/cmd_vel", "msg_type": "geometry_msgs/msg/Twist"}
    )
    reply = await system_one(chooser, specs).plan("publish something")
    step = reply.steps[0]
    assert reply.tools == ["publish_once"] and "free text needed for msg" in step.note
    assert step.arguments == {"topic": "/cmd_vel", "msg_type": "geometry_msgs/msg/Twist"}
    assert reply.stop_reason == STOPPED


async def test_the_arguments_that_are_names_on_the_robot_are_chosen_among_what_the_robot_has(specs):
    chooser = ScriptedChooser(["get_topic_type", NO_TOOL], {"topic": "/scan"})
    reply = await system_one(chooser, specs).plan("what is the type of /scan?")
    assert reply.steps[0].arguments == {"topic": "/scan"}
    options = chooser.argument_questions[0]["questions"]["topic"][1]
    assert "/scan" in options and "/cmd_vel" in options  # the canned list of MockTools


async def test_a_wrong_tool_order_name_fails_early(specs):
    import pytest

    with pytest.raises(ValueError, match="Unknown tool order"):
        SystemOnePlanner(ScriptedChooser([]), MockTools(), specs, tool_order="sideways")


# ---------------------------------------------------------------- LLM


def calling(*calls):
    return {"role": "assistant", "content": "", "tool_calls": list(calls)}


def saying(text):
    return {"role": "assistant", "content": text}


async def test_an_llm_plans_one_tool_per_answer_and_gets_each_result_back(specs):
    model = FakeLLM(
        calling(tool_call("go_to_detected_object", target_object="backpack")),
        calling(tool_call("move_robot", direction="right")),
        saying("Done: I went to the backpack and turned right."),
    )
    reply = await llm(model, specs).plan(REQUEST)
    assert reply.tools == ["go_to_detected_object", "move_robot"]
    assert [s.arguments for s in reply.steps] == [{"target_object": "backpack"}, {"direction": "right"}]
    assert reply.stop_reason == STOPPED and reply.model_calls == 3
    assert reply.text == "Done: I went to the backpack and turned right."
    assert reply.timings["plan_s"] >= reply.timings["first_s"] > 0 and "stop_s" in reply.timings

    second = model.calls[1]["messages"]  # what the model saw before its second answer
    assert [m["role"] for m in second] == ["system", "user", "assistant", "tool"]
    assert second[0]["content"] == PLAN_LLM_SYSTEM_PROMPT and second[1]["content"] == REQUEST
    assert second[2]["tool_calls"] == [tool_call("go_to_detected_object", target_object="backpack")]
    assert second[3]["tool_name"] == "go_to_detected_object"
    assert json.loads(second[3]["content"]) == canned_result(
        "go_to_detected_object", {"target_object": "backpack"}
    )
    assert [m["role"] for m in model.calls[2]["messages"]] == [
        "system",
        "user",
        "assistant",
        "tool",
        "assistant",
        "tool",
    ]


async def test_the_model_always_sees_every_tool_and_in_one_order(specs):
    model = FakeLLM(calling(tool_call("stop_robot")), saying("ok"))
    await llm(model, specs, tool_order="shuffle").plan("stop", order_seed=3)
    first, second = [[t["function"]["name"] for t in call["tools"]] for call in model.calls]
    assert first == second and sorted(first) == sorted(s.name for s in specs)
    again = FakeLLM(saying("hi"))
    await llm(again, specs, tool_order="shuffle").plan("stop", order_seed=3)
    assert [t["function"]["name"] for t in again.calls[0]["tools"]] == first


async def test_several_tool_calls_in_one_answer_are_all_planned_in_order(specs):
    model = FakeLLM(
        calling(
            tool_call("go_to_detected_object", target_object="backpack"),
            tool_call("move_robot", direction="right"),
        ),
        saying("Done."),
    )
    tools = MockTools()
    reply = await LLMPlanner(model, tools, specs, tool_order="server").plan(REQUEST)
    assert reply.tools == ["go_to_detected_object", "move_robot"] and reply.model_calls == 2
    assert [name for name, _ in tools.calls] == ["go_to_detected_object", "move_robot"]
    roles = [m["role"] for m in model.calls[1]["messages"]]
    assert roles == ["system", "user", "assistant", "tool", "tool"]


async def test_an_llm_that_answers_at_once_has_an_empty_plan(specs):
    reply = await llm(FakeLLM(saying("  Hello!  ")), specs).plan("Hello")
    assert reply.steps == [] and reply.text == "Hello!" and reply.stop_reason == STOPPED


async def test_an_llm_that_never_stops_is_cut_at_the_limit(specs):
    model = FakeLLM(*[calling(tool_call("stop_robot")) for _ in range(5)])
    reply = await llm(model, specs, max_steps=3).plan("stop")
    assert reply.tools == ["stop_robot"] * 3 and reply.stop_reason == MAX_STEPS
    assert len(model.calls) == 4  # asked again after the third, and it still wanted more


async def test_calls_beyond_the_limit_in_one_answer_are_dropped(specs):
    model = FakeLLM(calling(*[tool_call("stop_robot")] * 4))
    reply = await llm(model, specs, max_steps=2).plan("stop")
    assert len(reply.steps) == 2 and reply.stop_reason == MAX_STEPS and len(model.calls) == 1


async def test_a_call_written_as_json_text_is_accepted(specs):
    text = '```json\n{"name": "stop_robot", "parameters": {}}\n```'
    model = FakeLLM({"content": text}, saying("done"))
    reply = await llm(model, specs).plan("stop")
    assert reply.tools == ["stop_robot"] and reply.note


async def test_a_tool_that_does_not_exist_is_recorded_and_the_model_is_told(specs):
    model = FakeLLM(calling(tool_call("teleport", where="home")), saying("sorry"))
    tools = MockTools()
    reply = await LLMPlanner(model, tools, specs, tool_order="server").plan("go home")
    assert reply.tools == ["teleport"] and tools.calls == []
    told = model.calls[1]["messages"][-1]
    assert told["role"] == "tool" and "Unknown tool: teleport" in told["content"]


async def test_arguments_the_tool_does_not_declare_are_dropped_as_in_the_single_choice_benchmark(specs):
    model = FakeLLM(calling(tool_call("stop_robot", speed=3)), saying("ok"))
    reply = await llm(model, specs).plan("stop")
    assert reply.steps[0].arguments == {}


async def test_the_thinking_of_every_answer_is_kept_and_the_usage_is_reported(specs):
    class Counting(FakeLLM):
        def pop_usage(self):
            return Usage(input_tokens=100, output_tokens=7, calls=len(self.calls))

    model = Counting(
        {**calling(tool_call("stop_robot")), "thinking": "first"}, {**saying("ok"), "thinking": "second"}
    )
    reply = await llm(model, specs).plan("stop")
    assert (
        reply.thinking == "first\n---\nsecond" and reply.usage.input_tokens == 100 and reply.usage.calls == 2
    )


def test_a_call_is_written_like_the_single_choice_agents_write_it():
    assert format_call("move_robot", {"duration": 1.0, "direction": "right"}) == (
        "move_robot(duration=1.0, direction='right')"
    )
    assert format_call("stop_robot", {}) == "stop_robot()"


# ---------------------------------------------------------------- the tools that run nothing


async def test_mock_tools_answer_at_once_and_remember_the_calls():
    tools = MockTools()
    assert (await tools.call_tool("get_battery_state", {}))["percentage"] == 76.0
    assert (await tools.call_tool("move_robot", {"direction": "right"}))["direction"] == "right"
    assert (await tools.call_tool("something_else", {})) == {"success": True}
    assert (await tools.call_tool("go_to_detected_object", {"target_object": "human"}))["label"] == "Person"
    assert [name for name, _ in tools.calls] == [
        "get_battery_state",
        "move_robot",
        "something_else",
        "go_to_detected_object",
    ]
