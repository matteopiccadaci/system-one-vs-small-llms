"""System One agent: picks a tool among all the MCP tools, fills its arguments, and runs it.

1. one choice question whose options are all the tools (plus `no_tool`), described exactly as the
   LLM backend sees them;
2. if the chosen tool needs arguments, a second request with one choice question per argument
   (see `planner.py`); tools that need free text are reported but not executed;
3. the tool is called through MCP and the result is formatted locally (System One writes no text).
"""

from __future__ import annotations

import random
from collections.abc import Callable
from time import perf_counter
from typing import Any, Protocol

from common import NO_TOOL, Confirm, Reply, ToolCaller, compact_json
from helpers import HELPERS, ToolHelper
from planner import RobotLists, plan_arguments
from prompts import S1_ACTION_INSTRUCTIONS, S1_NO_TOOL_DESCRIPTION
from systemone import ChoiceAnswer
from tools import ToolSpec, blocked_in_dry_run, order_tools


class Chooser(Protocol):
    async def choose(
        self, state: str, instructions: str, criteria: dict[str, str | None]
    ) -> ChoiceAnswer: ...

    async def choose_many(
        self, state: str, questions: dict[str, tuple[str, dict[str, str | None]]]
    ) -> dict[str, ChoiceAnswer]: ...


class SystemOneAgent:
    def __init__(
        self,
        chooser: Chooser,
        tools: ToolCaller,
        specs: list[ToolSpec],
        min_confidence: float = 0.5,
        confirm: Confirm | None = None,
        preflight: Callable[[], str | None] | None = None,
        auto_yes: bool = False,
        dry_run: bool = False,
        tool_order: str = "server",
        seed: int = 0,
        planner_tools: set[str] | None = None,
        selection_only: bool = False,
    ) -> None:
        self.chooser = chooser
        self.tools = tools
        self.specs = {spec.name: spec for spec in specs}
        self.min_confidence = min_confidence
        self.confirm = confirm
        self.preflight = preflight
        self.auto_yes = auto_yes
        self.dry_run = dry_run
        self.spec_list = list(specs)
        self.tool_order = tool_order
        self._rng = random.Random(seed)
        order_tools(self.spec_list, tool_order, self._rng)  # fail early on an unknown order
        # Tools the argument planner may call to list topics, nodes... (default: the ones the model sees).
        # A benchmark that shows the model only a subset of the tools still wants the planner to use them all.
        self.planner_tools = set(planner_tools) if planner_tools is not None else set(self.specs)
        self.selection_only = selection_only

    def _criteria(self, order_seed: int | None = None) -> tuple[dict[str, str | None], list[str]]:
        """The options of the first question, in the configured order, and the tool names in that order.

        `order_seed` makes the order of this request reproducible on its own (`shuffle` order only);
        without it the agent's own random generator is used.
        """
        rng = random.Random(order_seed) if order_seed is not None else self._rng
        ordered = order_tools(self.spec_list, self.tool_order, rng)
        criteria: dict[str, str | None] = {s.name: s.description or s.name for s in ordered}
        criteria[NO_TOOL] = S1_NO_TOOL_DESCRIPTION
        return criteria, [s.name for s in ordered]

    async def handle(self, request: str, order_seed: int | None = None) -> Reply:
        started = perf_counter()
        self._pop_usage()  # forget the work of any earlier request
        state = f"User request: {request.strip()}"
        criteria, names = self._criteria(order_seed)
        action = await self.chooser.choose(state, S1_ACTION_INSTRUCTIONS, criteria)
        reply = Reply(
            text="",
            selected=action.choice,
            confidence=action.confidence,
            probabilities=action.probabilities,
            first_option=names[0] if names else "",
            options=names,
        )
        reply.timings["selection_s"] = perf_counter() - started

        spec = self.specs.get(action.choice)
        if spec is None:
            reply.text = "I did not recognize a robot command. Type 'help' to see the available tools."
            return self._done(reply, started)

        helper = HELPERS.get(spec.name, ToolHelper())
        lists = RobotLists(self.tools, self.planner_tools)
        plan = await plan_arguments(spec, helper, lists)
        arguments = dict(plan.args)
        reply.note = "; ".join(plan.notes)
        reply.tool, reply.arguments = spec.name, arguments

        if plan.free_form:
            reply.text = (
                f"I selected '{spec.name}', but it needs {', '.join(plan.free_form)} as free text, "
                "which a System One model cannot produce. Not executed."
            )
            return self._done(reply, started)

        if plan.questions:
            step = perf_counter()
            questions = {name: (q.instructions, q.criteria) for name, q in plan.questions.items()}
            answers = await self.chooser.choose_many(state, questions)
            reply.timings["arguments_s"] = perf_counter() - step
            for name, answer in answers.items():
                arguments[name] = plan.questions[name].value_for(answer.choice)
                # The call is as reliable as its least confident choice.
                reply.confidence = min(reply.confidence or 0.0, answer.confidence)

        # Dry run: only read-only tools (and stop_robot) run; see tools.blocked_in_dry_run.
        if self.dry_run and blocked_in_dry_run(spec):
            reply.text = f"Dry run: would call {spec.name}({_format_args(arguments)})."
            return self._done(reply, started)
        if self.selection_only:
            reply.text = f"Selection only: would call {spec.name}({_format_args(arguments)})."
            return self._done(reply, started)
        if spec.destructive:
            if (reply.confidence or 0.0) < self.min_confidence and not self.auto_yes:
                question = f"Run {spec.name}({_format_args(arguments)})?"
                if self.confirm is None or not await self.confirm(question):
                    reply.text = "Command cancelled: I was not confident enough that I understood."
                    return self._done(reply, started)

        if self.preflight is not None:
            problem = self.preflight()
            if problem:
                reply.text = reply.error = problem
                return self._done(reply, started)

        step = perf_counter()
        try:
            result = await self.tools.call_tool(spec.name, arguments)
        except Exception as e:  # MCP transport errors, timeouts
            result = {"error": f"{type(e).__name__}: {e}"}
        reply.timings["tool_s"] = perf_counter() - step
        reply.executed = True
        reply.result = result
        reply.text = render(spec.name, helper, result)
        return self._done(reply, started)

    def _pop_usage(self):
        pop = getattr(self.chooser, "pop_usage", None)
        return pop() if pop else None

    def _done(self, reply: Reply, started: float) -> Reply:
        reply.timings["total_s"] = perf_counter() - started
        usage = self._pop_usage()
        if usage is not None:
            reply.usage = usage
        return reply


def render(tool: str, helper: ToolHelper, result: dict[str, Any]) -> str:
    if "error" in result:
        return f"Error while running {tool}: {result['error']}"
    if helper.format is not None:
        try:
            return helper.format(result)
        except Exception:
            pass
    return compact_json(result, limit=1500)


def _format_args(arguments: dict[str, Any]) -> str:
    return ", ".join(f"{k}={v!r}" for k, v in arguments.items())
