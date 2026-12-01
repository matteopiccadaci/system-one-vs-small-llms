"""Planners: System One and the LLMs asked for the *whole sequence* of tools a request needs, without running them.

Both work in a loop, one step after the other, and stop when the model says nothing is left to do or after
`max_steps` steps (the same limit for both):

* **System One** answers a choice question over all the tools plus `no_tool`. After every step the same question is
  asked again, with the actions already done in the `state`; `no_tool` ends the plan. The first question is exactly
  the one of the single-choice benchmark (state = the request). The arguments of each tool are chosen, as always,
  by a second question (`planner.py`).
* **An LLM** gets the request and the tools; every tool call it asks for is recorded, "run" by `MockTools`, and its
  result goes back into the conversation. The plan ends with an answer that has no tool call. A model that asks for
  several tools in one answer has them all recorded, in order.

Nothing is run on the robot: see `mock_tools.py`. The question is whether the model *plans* the request.
"""

from __future__ import annotations

import json
import random
from dataclasses import dataclass, field
from time import perf_counter
from typing import Any, Protocol

from agent import Chooser
from common import NO_TOOL, ToolCaller, Usage
from helpers import HELPERS, ToolHelper
from llm_agent import extract_tool_payload_from_text, parse_tool_call, sanitize_arguments
from plan_prompts import (
    PLAN_LLM_SYSTEM_PROMPT,
    PLAN_S1_INSTRUCTIONS,
    PLAN_S1_NO_TOOL_DESCRIPTION,
    actions_done_state,
)
from planner import RobotLists, plan_arguments
from tools import ToolSpec, order_tools

DEFAULT_MAX_STEPS = 5

# Why a plan ended.
STOPPED = "stopped"  # the model said that nothing is left to do (System One: `no_tool`; LLM: an answer, no tool call)
MAX_STEPS = "max_steps"  # the limit of steps was reached while the model still wanted more


@dataclass
class PlannedStep:
    tool: str
    arguments: dict[str, Any] = field(default_factory=dict)
    confidence: float | None = None  # System One: of the choice of the tool (and arguments)
    seconds: float = 0.0  # System One: time of this step (choice + arguments)
    note: str = ""


@dataclass
class PlanReply:
    steps: list[PlannedStep] = field(default_factory=list)
    stop_reason: str = ""
    text: str = ""  # LLM: what the model said when it stopped
    thinking: str = ""  # LLM: reasoning text, when the model exposes it
    note: str = ""
    timings: dict[str, float] = field(
        default_factory=dict
    )  # plan_s, first_s (first step known), stop_s (the stop)
    model_calls: int = 0
    usage: Usage = field(default_factory=Usage)
    first_option: str = ""  # first tool of the list the model saw (tool order experiments)
    options: list[str] = field(default_factory=list)  # the tools the model saw, in order (no `no_tool`)

    @property
    def tools(self) -> list[str]:
        return [step.tool for step in self.steps]


def format_call(tool: str, arguments: dict[str, Any]) -> str:
    return f"{tool}({', '.join(f'{k}={v!r}' for k, v in arguments.items())})"


class Planner(Protocol):
    async def plan(self, request: str, order_seed: int | None = None) -> PlanReply: ...


class SystemOnePlanner:
    def __init__(
        self,
        chooser: Chooser,
        tools: ToolCaller,
        specs: list[ToolSpec],
        tool_order: str = "shuffle",
        seed: int = 0,
        max_steps: int = DEFAULT_MAX_STEPS,
        planner_tools: set[str] | None = None,
    ) -> None:
        self.chooser = chooser
        self.tools = tools
        self.specs = {spec.name: spec for spec in specs}
        self.spec_list = list(specs)
        self.tool_order = tool_order
        self._rng = random.Random(seed)
        order_tools(self.spec_list, tool_order, self._rng)  # fail early on an unknown order
        self.max_steps = max_steps
        # Tools the argument planner may call to list topics, nodes... (default: the ones the model sees).
        self.planner_tools = set(planner_tools) if planner_tools is not None else set(self.specs)

    def _criteria(self, order_seed: int | None) -> tuple[dict[str, str | None], list[str]]:
        rng = random.Random(order_seed) if order_seed is not None else self._rng
        ordered = order_tools(self.spec_list, self.tool_order, rng)
        criteria: dict[str, str | None] = {s.name: s.description or s.name for s in ordered}
        criteria[NO_TOOL] = PLAN_S1_NO_TOOL_DESCRIPTION
        return criteria, [s.name for s in ordered]

    async def plan(self, request: str, order_seed: int | None = None) -> PlanReply:
        started = perf_counter()
        self._pop_usage()
        criteria, names = self._criteria(order_seed)  # one order for the whole plan
        reply = PlanReply(first_option=names[0] if names else "", options=names)
        done: list[str] = []
        while True:
            step_started = perf_counter()
            state = actions_done_state(request, done)
            action = await self.chooser.choose(state, PLAN_S1_INSTRUCTIONS, criteria)
            reply.model_calls += 1
            spec = self.specs.get(action.choice)
            if spec is None:  # no_tool: the plan is complete
                reply.stop_reason = STOPPED
                reply.timings["stop_s"] = perf_counter() - step_started
                break
            if len(reply.steps) >= self.max_steps:  # it still wants more: the step is not recorded
                reply.stop_reason = MAX_STEPS
                break
            step = await self._arguments(spec, action.confidence, state, reply)
            step.seconds = perf_counter() - step_started
            if not reply.steps:
                reply.timings["first_s"] = perf_counter() - started
            reply.steps.append(step)
            done.append(format_call(step.tool, step.arguments))
        reply.timings["plan_s"] = perf_counter() - started
        reply.usage = self._pop_usage() or reply.usage
        return reply

    async def _arguments(
        self, spec: ToolSpec, confidence: float, state: str, reply: PlanReply
    ) -> PlannedStep:
        helper = HELPERS.get(spec.name, ToolHelper())
        plan = await plan_arguments(spec, helper, RobotLists(self.tools, self.planner_tools))
        arguments = dict(plan.args)
        notes = list(plan.notes)
        if plan.free_form:
            notes.append(f"free text needed for {', '.join(plan.free_form)}: not chosen")
        if plan.questions:
            questions = {name: (q.instructions, q.criteria) for name, q in plan.questions.items()}
            answers = await self.chooser.choose_many(state, questions)
            reply.model_calls += 1
            for name, answer in answers.items():
                arguments[name] = plan.questions[name].value_for(answer.choice)
                confidence = min(confidence, answer.confidence)  # as reliable as its least confident choice
        return PlannedStep(spec.name, arguments, confidence, note="; ".join(notes))

    def _pop_usage(self) -> Usage | None:
        pop = getattr(self.chooser, "pop_usage", None)
        return pop() if pop else None


class Chat(Protocol):
    async def chat(
        self, messages: list[dict[str, Any]], tools: list[dict[str, Any]] | None = None
    ) -> dict[str, Any]: ...


class LLMPlanner:
    def __init__(
        self,
        llm: Chat,
        tools: ToolCaller,
        specs: list[ToolSpec],
        system_prompt: str = PLAN_LLM_SYSTEM_PROMPT,
        tool_order: str = "shuffle",
        seed: int = 0,
        max_steps: int = DEFAULT_MAX_STEPS,
    ) -> None:
        self.llm = llm
        self.tools = tools
        self.specs = {spec.name: spec for spec in specs}
        self.spec_list = list(specs)
        self.tool_order = tool_order
        self._rng = random.Random(seed)
        order_tools(self.spec_list, tool_order, self._rng)  # fail early on an unknown order
        self.system_prompt = system_prompt
        self.max_steps = max_steps

    async def plan(self, request: str, order_seed: int | None = None) -> PlanReply:
        started = perf_counter()
        self._pop_usage()
        rng = random.Random(order_seed) if order_seed is not None else self._rng
        ordered = order_tools(self.spec_list, self.tool_order, rng)
        schemas = [spec.ollama_schema() for spec in ordered]
        reply = PlanReply(first_option=ordered[0].name if ordered else "", options=[s.name for s in ordered])
        messages: list[dict[str, Any]] = [
            {"role": "system", "content": self.system_prompt},
            {"role": "user", "content": request},
        ]
        thinking: list[str] = []
        while True:
            call_started = perf_counter()
            message = await self.llm.chat(list(messages), tools=schemas)
            call_s = perf_counter() - call_started
            reply.model_calls += 1
            if message.get("thinking"):
                thinking.append(str(message["thinking"]))
            content = str(message.get("content") or "")
            calls = [parse_tool_call(c) for c in message.get("tool_calls") or []]
            calls = [(name, args) for name, args in calls if name]
            if not calls:
                payload = extract_tool_payload_from_text(content)
                if payload is not None and payload[0] in self.specs:
                    calls = [payload]
                    reply.note = "tool call written as text by the model"
            if not calls:  # an answer without a tool: the plan is complete
                reply.stop_reason = STOPPED
                reply.text = content.strip()
                reply.timings["stop_s"] = call_s
                break
            if "first_s" not in reply.timings:
                reply.timings["first_s"] = perf_counter() - started
            messages.append({"role": "assistant", **{k: v for k, v in message.items() if k != "role"}})
            for name, arguments in calls:
                if len(reply.steps) >= self.max_steps:
                    reply.stop_reason = MAX_STEPS
                    break
                spec = self.specs.get(name)
                arguments = sanitize_arguments(spec, arguments) if spec is not None else arguments
                reply.steps.append(PlannedStep(name, arguments))
                result = (
                    await self.tools.call_tool(name, arguments)
                    if spec is not None
                    else {"error": f"Unknown tool: {name}"}
                )
                messages.append(
                    {
                        "role": "tool",
                        "tool_name": name,
                        "content": json.dumps(result, ensure_ascii=False, default=str),
                    }
                )
            if reply.stop_reason == MAX_STEPS:
                break
        reply.thinking = "\n---\n".join(thinking)
        reply.timings["plan_s"] = perf_counter() - started
        reply.usage = self._pop_usage() or reply.usage
        return reply

    def _pop_usage(self) -> Usage | None:
        pop = getattr(self.llm, "pop_usage", None)
        return pop() if pop else None
