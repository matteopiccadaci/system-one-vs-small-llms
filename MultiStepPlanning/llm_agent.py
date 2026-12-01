"""LLM agent: the same pipeline as the first client of this project, on top of Ollama chat.

1. tool selection: the request and *all* the MCP tools (as function schemas) go to the model;
2. the first tool call the model asks for is executed through MCP (any further call is ignored,
   as in the original client; some models write the call as JSON text, which is accepted too);
3. naturalization: a second call turns the raw tool output into the final answer. The model's
   words are returned as they are; if that call fails or returns JSON, a local fallback is used.

Each request is independent by default (like System One, which has no memory); `keep_history`
carries the previous turns along instead.
"""

from __future__ import annotations

import json
import random
from collections.abc import Callable
from time import perf_counter
from typing import Any, Protocol

from common import Confirm, Reply, ToolCaller
from prompts import LLM_NATURALIZER_SYSTEM_PROMPT, LLM_SYSTEM_PROMPT, naturalizer_user_prompt
from tools import ToolSpec, blocked_in_dry_run, order_tools

MAX_HISTORY_MESSAGES = 20


class Chat(Protocol):
    async def chat(
        self, messages: list[dict[str, Any]], tools: list[dict[str, Any]] | None = None
    ) -> dict[str, Any]: ...


class LLMAgent:
    def __init__(
        self,
        llm: Chat,
        tools: ToolCaller,
        specs: list[ToolSpec],
        system_prompt: str = LLM_SYSTEM_PROMPT,
        confirm: Confirm | None = None,
        preflight: Callable[[], str | None] | None = None,
        auto_yes: bool = False,
        dry_run: bool = False,
        keep_history: bool = False,
        max_result_chars: int = 20000,
        tool_order: str = "server",
        seed: int = 0,
        selection_only: bool = False,
    ) -> None:
        self.llm = llm
        self.tools = tools
        self.specs = {spec.name: spec for spec in specs}
        self.spec_list = list(specs)
        self.tool_order = tool_order
        self._rng = random.Random(seed)
        order_tools(self.spec_list, tool_order, self._rng)  # fail early on an unknown order
        self.system_prompt = system_prompt
        self.confirm = confirm
        self.preflight = preflight
        self.auto_yes = auto_yes
        self.dry_run = dry_run
        self.keep_history = keep_history
        self.max_result_chars = max_result_chars
        self.selection_only = selection_only
        self.history: list[dict[str, Any]] = []

    async def handle(self, request: str, order_seed: int | None = None) -> Reply:
        """`order_seed` makes the tool order of this request reproducible on its own (`shuffle` only)."""
        started = perf_counter()
        self._pop_usage()  # forget the work of any earlier request
        rng = random.Random(order_seed) if order_seed is not None else self._rng
        ordered = order_tools(self.spec_list, self.tool_order, rng)
        reply = Reply(
            text="",
            first_option=ordered[0].name if ordered else "",
            options=[spec.name for spec in ordered],
        )
        messages = [
            {"role": "system", "content": self.system_prompt},
            *self.history,
            {"role": "user", "content": request},
        ]

        step = perf_counter()
        message = await self.llm.chat(messages, tools=[spec.ollama_schema() for spec in ordered])
        reply.timings["selection_s"] = perf_counter() - step
        reply.thinking = str(message.get("thinking") or "")
        content = str(message.get("content") or "")

        calls = message.get("tool_calls") or []
        reply.tool_calls_total = len(calls)
        name, arguments = parse_tool_call(calls[0]) if calls else (None, {})
        if name is None:
            payload = extract_tool_payload_from_text(content)
            if payload is not None and payload[0] in self.specs:
                name, arguments = payload
                reply.tool_calls_total = 1
                reply.note = "tool call written as text by the model"

        if name is None:  # no tool wanted: the model answered by itself
            reply.text = content.strip()
            return self._done(reply, request, started)

        reply.selected = name
        if name not in self.specs:
            reply.result = {"error": f"Unknown tool: {name}"}
            reply.text = f"Error while processing response: Unknown tool: {name}"
            return self._done(reply, request, started)

        spec = self.specs[name]
        arguments = sanitize_arguments(spec, arguments)
        reply.tool, reply.arguments = name, arguments

        missing = [key for key in spec.required if key not in arguments]
        if missing:
            result: dict[str, Any] = {"error": f"Missing required tool arguments: {', '.join(missing)}"}
        else:
            # Dry run: only read-only tools (and stop_robot) run; see tools.blocked_in_dry_run.
            if self.dry_run and blocked_in_dry_run(spec):
                reply.text = f"Dry run: would call {name}({_format_args(arguments)})."
                return self._done(reply, request, started)
            if self.selection_only:
                reply.text = f"Selection only: would call {name}({_format_args(arguments)})."
                return self._done(reply, request, started)
            if spec.destructive and not self.auto_yes:
                question = f"Run {name}({_format_args(arguments)})?"
                if self.confirm is None or not await self.confirm(question):
                    reply.text = "Command cancelled."
                    return self._done(reply, request, started)
            if self.preflight is not None:
                problem = self.preflight()
                if problem:
                    reply.text = reply.error = problem
                    return self._done(reply, request, started)
            step = perf_counter()
            try:
                result = await self.tools.call_tool(name, arguments)
            except Exception as e:  # MCP transport errors, timeouts
                result = {"error": f"{type(e).__name__}: {e}"}
            reply.timings["tool_s"] = perf_counter() - step
            reply.executed = True
        reply.result = result

        step = perf_counter()
        reply.text = await self._naturalize(request, name, result, reply)
        reply.timings["answer_s"] = perf_counter() - step
        return self._done(reply, request, started)

    def _pop_usage(self):
        pop = getattr(self.llm, "pop_usage", None)
        return pop() if pop else None

    def _done(self, reply: Reply, request: str, started: float) -> Reply:
        reply.timings["total_s"] = perf_counter() - started
        usage = self._pop_usage()
        if usage is not None:
            reply.usage = usage
        if self.keep_history:
            self.history += [
                {"role": "user", "content": request},
                {"role": "assistant", "content": reply.text},
            ]
            self.history = self.history[-MAX_HISTORY_MESSAGES:]
        return reply

    async def _naturalize(self, request: str, tool: str, result: dict[str, Any], reply: Reply) -> str:
        raw = json.dumps(result, ensure_ascii=False, default=str)
        if len(raw) > self.max_result_chars:
            raw = raw[: self.max_result_chars] + " ...[truncated]"
        messages = [
            {"role": "system", "content": LLM_NATURALIZER_SYSTEM_PROMPT},
            {"role": "user", "content": naturalizer_user_prompt(request, tool, raw)},
        ]
        try:
            answer = await self.llm.chat(messages)
            candidate = str(answer.get("content") or "").strip()
            if candidate and not is_json_text(candidate):
                return candidate
            reply.note = (
                reply.note + "; " if reply.note else ""
            ) + "answer was empty or JSON: local fallback used"
        except Exception as e:
            reply.note = (
                reply.note + "; " if reply.note else ""
            ) + f"answer call failed ({e}): local fallback used"
        return fallback_naturalize(raw)


# --------------------------------------------------------------------------------------
# Parsing of the model output
# --------------------------------------------------------------------------------------


def parse_tool_call(call: Any) -> tuple[str | None, dict[str, Any]]:
    function = call.get("function") if isinstance(call, dict) else None
    if not isinstance(function, dict):
        return None, {}
    name = function.get("name")
    arguments = function.get("arguments")
    if isinstance(arguments, str):
        try:
            arguments = json.loads(arguments)
        except json.JSONDecodeError:
            arguments = {}
    return (str(name) if name else None), (arguments if isinstance(arguments, dict) else {})


def extract_tool_payload_from_text(content: str) -> tuple[str, dict[str, Any]] | None:
    """Some models write the tool call as JSON text instead of using tool_calls."""
    text = (content or "").strip()
    if not text:
        return None
    candidate = text
    if text.startswith("```") and text.endswith("```"):
        lines = text.splitlines()
        if len(lines) >= 3:
            candidate = "\n".join(lines[1:-1]).strip()
        if candidate.lower().startswith("json"):
            candidate = candidate[4:].strip()
    try:
        parsed = json.loads(candidate)
    except (json.JSONDecodeError, TypeError):
        return None
    if not isinstance(parsed, dict):
        return None
    if isinstance(parsed.get("function"), dict):
        function = parsed["function"]
        name = function.get("name")
        arguments = function.get("arguments", function.get("parameters", {}))
    else:
        name = parsed.get("name")
        arguments = parsed.get("parameters", parsed.get("arguments", {}))
    if not name:
        return None
    return str(name), (arguments if isinstance(arguments, dict) else {})


def sanitize_arguments(spec: ToolSpec, arguments: dict[str, Any]) -> dict[str, Any]:
    """Keep only the arguments the tool declares (a tool without properties gets none)."""
    if not spec.properties:
        return {}
    return {key: value for key, value in arguments.items() if key in spec.properties}


def is_json_text(text: str) -> bool:
    value = (text or "").strip()
    if not (
        (value.startswith("{") and value.endswith("}")) or (value.startswith("[") and value.endswith("]"))
    ):
        return False
    try:
        json.loads(value)
        return True
    except (json.JSONDecodeError, TypeError):
        return False


# --------------------------------------------------------------------------------------
# Local fallback used when the naturalization call fails (ported from the original client)
# --------------------------------------------------------------------------------------


def _summarize_value(value: Any, max_items: int = 3) -> str:
    if value is None:
        return "null"
    if isinstance(value, (bool, int, float, str)):
        return str(value)
    if isinstance(value, dict):
        if not value:
            return "{}"
        pairs = []
        for idx, (key, item) in enumerate(value.items()):
            if idx >= max_items:
                pairs.append("...")
                break
            pairs.append(f"{key}={_summarize_value(item, max_items)}")
        return ", ".join(pairs)
    if isinstance(value, list):
        if not value:
            return "[]"
        chunks = [_summarize_value(item, max_items) for item in value[:max_items]]
        if len(value) > max_items:
            chunks.append("...")
        return f"[{'; '.join(chunks)}]"
    return str(value)


def fallback_naturalize(raw_text: str) -> str:
    text = (raw_text or "").strip()
    if not text:
        return "The tool completed, but returned no data."
    try:
        parsed = json.loads(text)
    except (json.JSONDecodeError, TypeError):
        return text
    if isinstance(parsed, dict):
        if "error" in parsed:
            return f"The operation failed: {parsed['error']}"
        if "warning" in parsed:
            return f"Warning: {parsed['warning']}"
        if not parsed:
            return "The tool returned an empty object."
        parts = []
        for idx, (key, value) in enumerate(parsed.items()):
            if idx >= 6:
                parts.append("...")
                break
            parts.append(f"{key}: {_summarize_value(value)}")
        return "Here is what I found: " + "; ".join(parts)
    if isinstance(parsed, list):
        if not parsed:
            return "The tool returned an empty list."
        preview = "; ".join(_summarize_value(item) for item in parsed[:3])
        if len(parsed) > 3:
            return f"I found {len(parsed)} items. First items: {preview}; ..."
        return f"I found {len(parsed)} items: {preview}"
    return str(parsed)


def _format_args(arguments: dict[str, Any]) -> str:
    return ", ".join(f"{k}={v!r}" for k, v in arguments.items())
