"""Benchmark runner: how often the model picks the right tool, how long it takes, what it costs the board.

For each query it sends N requests, in-process, to the System One or LLM backend (the same agents as the chat
clients) and writes one CSV per query. In parallel it records `tegrastats`. Tools that may move the robot are never
executed (dry-run): what matters is which tool and which arguments the model chose. Read-only tools run for real,
unless `--selection-only` is given (then nothing is executed and the LLM does not write the final answer).

The queries (`bench_data/queries.json`) and the tool sets (`bench_data/toolsets.json`) are data files. By default
the three queries of the first benchmark are run with all the MCP tools. A *sweep* shows the model fewer or more
tools (`--tool-set L1 L2 ...`, or `--tool-count 10 20 30 --distractor-seeds 1 2 3`) so that the choice can be
studied as the number of tools grows. See Benchmark/PIANO_SWEEP_TOOL.md.

Output (one folder per run, default ~/benchmarks/<date>_<backend>_<model>/):
    <query>.csv        one row per request, one file per query; `pass` is the last column
    tegrastats.log     raw tegrastats lines (1 sample per second by default)
    run.json           everything needed to know in which conditions the run was made

Analysis of the runs lives outside this package (Benchmark/ on the computer).
"""

from __future__ import annotations

import argparse
import asyncio
import copy
import csv
import hashlib
import io
import json
import math
import os
import random
import re
import signal
import socket
import subprocess
import sys
from collections.abc import Awaitable, Callable, Mapping, Sequence
from dataclasses import dataclass, replace
from datetime import datetime
from importlib.metadata import version as package_version
from pathlib import Path
from time import perf_counter
from typing import Any

from rich.console import Console

from common import NO_TOOL, Reply
from helpers import HELPERS, TARGET_PARAM
from mcpclient import MCPClient
from memory import available_mb
from ollama_api import OllamaClient, OllamaError
from prompts import (
    LLM_NATURALIZER_SYSTEM_PROMPT,
    LLM_SYSTEM_PROMPT,
    S1_ACTION_INSTRUCTIONS,
    S1_NO_TOOL_DESCRIPTION,
)
from queries import (
    LEGACY_QUERIES,
    QuerySpec,
    argument_matches,
    load_queries,
    normalize_value,  # noqa: F401 - part of this module's interface (the tests import it from here)
    required_tools,
    resolve_langs,
    select_queries,
)
from tegrastats import TegrastatsRecorder
from tools import ToolSpec
from toolsets import (
    ALL_LABEL,
    VARIANT_SEPARATOR,
    ToolSet,
    ToolSetConfig,
    check_backend_limits,
    check_required,
    full_set,
    load_toolset_config,
    random_sets,
    tier_sets,
)

# The three queries of the first benchmark (the default), in the shape the first runner used.
QUERIES = {q.id: q.text for q in LEGACY_QUERIES.values()}
EXPECTED_TOOL = {q.id: q.primary for q in LEGACY_QUERIES.values()}
EXPECTED_ARGS: dict[str, dict[str, set[str]]] = {
    q.id: {arg: set(values) for arg, values in q.args.items()} for q in LEGACY_QUERIES.values() if q.args
}

CSV_FIELDS = [
    "index",
    "started_at",
    "ended_at",
    "latency_ms",
    "error",
    "response_preview",
    "backend",
    "model",
    "query",
    "query_group",
    "query_lang",
    "expected_tool",
    "accepted_tools",
    "selected_tool",
    "tool_ok",
    "tool_calls",
    "arguments",
    "args_ok",
    "args_via_alias",
    "error_class",
    "executed",
    "objects_seen",
    "confidence",
    "first_option",
    "tool_set",
    "tools_count",
    "distractor_seed",
    "tools_chars",
    "tools_fingerprint",
    "expected_position",
    "order_hash",
    "p_accepted",
    "p_top_other",
    "margin",
    "rank_accepted",
    "entropy_bits",
    "selection_s",
    "arguments_s",
    "tool_s",
    "answer_s",
    "input_tokens",
    "output_tokens",
    "selection_input_tokens",
    "ctx_fill",
    "model_s",
    "load_s",  # seconds Ollama spent loading the model inside this request (LLM; e.g. after a crash)
    "note",
    "pass",  # must stay the last column
]

ERROR_CLASSES = (
    "ok",  # the request passed
    "wrong_args",  # right tool, wrong arguments
    "sibling",  # wrong tool of the same family as a right one
    "unrelated",  # wrong tool of another family
    "no_tool",  # no tool chosen although one was needed
    "unexpected_tool",  # a tool chosen although none was needed
    "not_in_set",  # a tool that exists on the server but was not shown to the model
    "unknown_tool",  # a name that does not exist on the server (invented)
    "model_format_error",  # Ollama could not read the tool call the model wrote ("XML syntax error"): a wrong answer
    "request_failed",  # the request failed (timeout, Ollama error)
)

# An Ollama error that is the model's fault, not the runtime's: the model wrote a tool call Ollama cannot parse.
MODEL_FORMAT_ERRORS = ("XML syntax error",)


def is_model_format_error(error: str) -> bool:
    return any(marker in (error or "") for marker in MODEL_FORMAT_ERRORS)


# ctx_fill above this suggests that the prompt was cut to the context size
CTX_WARNING = 0.9


# --------------------------------------------------------------------------------------
# Pass rule
# --------------------------------------------------------------------------------------


@dataclass
class Evaluation:
    tool_ok: bool
    args_ok: bool | None  # None: no arguments are expected (or the tool chosen is not the one they refer to)
    passed: bool
    args_alias: bool = False  # the arguments are right only because the tool understands an alias (`human`)


def selected_tool(reply: Reply | None) -> str:
    """The tool the model chose; '' if it chose none (System One `no_tool`, an LLM that answered by itself)."""
    if reply is None or not reply.selected or reply.selected == NO_TOOL:
        return ""
    return reply.selected


def evaluate(
    query: str, reply: Reply | None, spec: QuerySpec | None = None, strict_args: bool = False
) -> Evaluation:
    """A request passes if a right tool was chosen and, when expected, with the right arguments.

    A query with no accepted tool is passed when the model chooses no tool. Expected arguments are checked
    only for the primary tool; for the ones that name a ZED object the words the tool understands count too
    (`human` for `person`) unless `strict_args`. Whether the tool then ran, or the goal was reached, does not
    matter: the study is about the choice.
    """
    spec = spec or LEGACY_QUERIES[query]
    if reply is None:
        return Evaluation(False, False if spec.args else None, False)
    chosen = selected_tool(reply)
    tool_ok = chosen in spec.accepted_tools if spec.expects_tool else chosen == ""
    args_ok: bool | None = None
    alias = False
    if spec.args and chosen == spec.primary:
        checks = [
            argument_matches(arg, reply.arguments.get(arg), accepted, strict_args)
            for arg, accepted in spec.args.items()
        ]
        args_ok = all(right for right, _ in checks)
        alias = args_ok and any(through_alias for _, through_alias in checks)
    return Evaluation(tool_ok, args_ok, tool_ok and args_ok is not False, alias)


@dataclass
class ChoiceMetrics:
    """What the probabilities of a System One choice say about the right tool(s)."""

    p_accepted: float  # probability of the right tools together
    p_top_other: float  # probability of the best wrong option
    margin: float  # best right option minus best wrong one (> 0: the right tool is the top choice)
    rank_accepted: int  # 1 = a right tool is the most probable option
    entropy_bits: float | None  # of the distribution, if the probabilities add up to about 1


def choice_metrics(spec: QuerySpec, reply: Reply | None) -> ChoiceMetrics | None:
    probabilities = reply.probabilities if reply is not None else {}
    if not probabilities:
        return None
    accepted = set(spec.accepted_tools) if spec.expects_tool else {NO_TOOL}
    best_right = max((probabilities.get(a, 0.0) for a in accepted), default=0.0)
    others = [p for option, p in probabilities.items() if option not in accepted]
    p_top_other = max(others, default=0.0)
    total = sum(probabilities.values())
    entropy = None
    if 0.95 <= total <= 1.05:
        entropy = -sum((p / total) * math.log2(p / total) for p in probabilities.values() if p > 0)
    return ChoiceMetrics(
        p_accepted=sum(probabilities.get(a, 0.0) for a in accepted),
        p_top_other=p_top_other,
        margin=best_right - p_top_other,
        rank_accepted=1 + sum(1 for p in probabilities.values() if p > best_right),
        entropy_bits=entropy,
    )


def classify_error(
    spec: QuerySpec,
    reply: Reply | None,
    *,
    exposed: Sequence[str] | None = None,
    known: set[str] | None = None,
    config: ToolSetConfig | None = None,
    strict_args: bool = False,
) -> str:
    """One of ERROR_CLASSES: how a request went wrong (or `ok`)."""
    if reply is None:
        return "request_failed"
    if evaluate(spec.id, reply, spec, strict_args).passed:
        return "ok"
    chosen = selected_tool(reply)
    if chosen and known is not None and chosen not in known:
        return "unknown_tool"
    if chosen and exposed is not None and chosen not in exposed:
        return "not_in_set"
    if not spec.expects_tool:
        return "unexpected_tool"
    if not chosen:
        return "no_tool"
    if chosen in spec.accepted_tools:
        return "wrong_args"
    if config is not None and any(config.related(chosen, tool) for tool in spec.accepted_tools):
        return "sibling"
    return "unrelated"


# --------------------------------------------------------------------------------------
# Schedule and rows
# --------------------------------------------------------------------------------------


@dataclass(frozen=True)
class Job:
    """One request of the run: a query, its repetition number, and the tool set the model is shown."""

    query: str
    index: int  # repetition, counted per (query, tool set)
    tool_set: ToolSet | None = None  # None: all the tools (the first benchmark)

    @property
    def set_label(self) -> str:
        return self.tool_set.label if self.tool_set is not None else ""

    @property
    def key(self) -> tuple[str, str, int]:
        return (self.query, self.set_label, self.index)


def as_job(item: Job | tuple) -> Job:
    return item if isinstance(item, Job) else Job(item[0], item[1])


def build_schedule(queries: list[str], n: int, order: str, seed: int) -> list[tuple[str, int]]:
    """(query, index) pairs in execution order. `blocks`: all of one query, then the next; `interleaved`: mixed."""
    schedule = [(q, i) for q in queries for i in range(1, n + 1)]
    if order == "interleaved":
        random.Random(seed).shuffle(schedule)
        counters: dict[str, int] = {}
        renumbered = []
        for query, _ in schedule:
            counters[query] = counters.get(query, 0) + 1
            renumbered.append((query, counters[query]))
        return renumbered
    return schedule


def build_sweep_schedule(
    queries: Sequence[str], tool_sets: Sequence[ToolSet | None], n: int, order: str, seed: int
) -> list[Job]:
    """The requests of a run over several tool sets.

    `blocks`: all of one tool set (one query after the other), then the next set. `interleaved`: every request
    mixed with a seeded shuffle, so that time (temperature, battery) does not line up with the number of tools.
    """
    sets = list(tool_sets) or [None]
    jobs = [Job(q, i, ts) for ts in sets for q in queries for i in range(1, n + 1)]
    if order == "interleaved":
        random.Random(seed).shuffle(jobs)
        counters: dict[tuple[str, str], int] = {}
        renumbered = []
        for job in jobs:
            slot = (job.query, job.set_label)
            counters[slot] = counters.get(slot, 0) + 1
            renumbered.append(Job(job.query, counters[slot], job.tool_set))
        return renumbered
    return jobs


def make_order_seed(seed: int) -> Callable[[Job], int]:
    """A seed for the tool order of each request, from the run seed and who the request is.

    Independent of how many requests came before, so a resumed run shows the same orders.
    """

    def derive(job: Job) -> int:
        distractors = job.tool_set.seed if job.tool_set is not None else None
        # the base label: the interface variants of a set (L1~enum, L1~server) see the tools in the same order
        label = job.tool_set.base_label if job.tool_set is not None else ""
        text = f"{seed}|{label}|{distractors}|{job.query}|{job.index}"
        return int.from_bytes(hashlib.sha256(text.encode()).digest()[:8], "big")

    return derive


def _flag(value: bool | None) -> str:
    return "" if value is None else ("T" if value else "F")


def _num(value: float | None, digits: int = 3) -> str:
    return "" if value is None else f"{value:.{digits}f}"


def order_hash(options: Sequence[str]) -> str:
    return hashlib.sha256("|".join(options).encode()).hexdigest()[:12] if options else ""


def make_row(
    *,
    index: int,
    query: str,
    backend: str,
    model: str,
    reply: Reply | None,
    error: str,
    started: datetime,
    ended: datetime,
    latency_s: float,
    spec: QuerySpec | None = None,
    tool_set: ToolSet | None = None,
    tools_fingerprint: str = "",
    known_tools: set[str] | None = None,
    config: ToolSetConfig | None = None,
    num_ctx: int | None = None,
    strict_args: bool = False,
) -> dict[str, str]:
    spec = spec or LEGACY_QUERIES[query]
    ev = evaluate(query, reply, spec, strict_args)
    result = reply.result if reply is not None else None
    objects = ""
    if reply is not None and reply.selected == "look_around" and isinstance(result, dict):
        objects = str(result.get("count", ""))
    timings = reply.timings if reply is not None else {}
    usage = reply.usage if reply is not None else None
    text = (reply.text if reply is not None else "").replace("\n", " ").strip()
    metrics = choice_metrics(spec, reply)
    options = reply.options if reply is not None else []
    # position of the primary right tool (else of the first other right tool that was shown)
    position = next((options.index(t) + 1 for t in spec.accepted_tools if t in options), None)
    selection_tokens = usage.first_input_tokens if usage else 0
    exposed = tool_set.names if tool_set is not None else None
    return {
        "index": str(index),
        "started_at": started.isoformat(timespec="milliseconds"),
        "ended_at": ended.isoformat(timespec="milliseconds"),
        "latency_ms": f"{latency_s * 1000:.3f}",
        "error": error,
        "response_preview": text[:300],
        "backend": backend,
        "model": model,
        "query": query,
        "query_group": spec.group,
        "query_lang": spec.lang,
        "expected_tool": spec.primary,
        "accepted_tools": "|".join(spec.accepted_tools),
        "selected_tool": reply.selected if reply is not None else "",
        "tool_ok": _flag(ev.tool_ok),
        "tool_calls": str(reply.tool_calls_total) if reply is not None and backend == "llm" else "",
        "arguments": json.dumps(reply.arguments, ensure_ascii=False) if reply is not None else "",
        "args_ok": _flag(ev.args_ok),
        "args_via_alias": "" if ev.args_ok is None else _flag(ev.args_alias),
        "error_class": "model_format_error"
        if reply is None and is_model_format_error(error)
        else classify_error(
            spec, reply, exposed=exposed, known=known_tools, config=config, strict_args=strict_args
        ),
        "executed": _flag(reply.executed) if reply is not None else "",
        "objects_seen": objects,
        "confidence": _num(reply.confidence, 4) if reply is not None else "",
        "first_option": reply.first_option if reply is not None else "",
        "tool_set": tool_set.label if tool_set is not None else "",
        "tools_count": str(tool_set.count) if tool_set is not None else "",
        "distractor_seed": "" if tool_set is None or tool_set.seed is None else str(tool_set.seed),
        "tools_chars": str(tool_set.chars) if tool_set is not None else "",
        "tools_fingerprint": tools_fingerprint,
        "expected_position": "" if position is None else str(position),
        "order_hash": order_hash(options),
        "p_accepted": _num(metrics.p_accepted, 4) if metrics else "",
        "p_top_other": _num(metrics.p_top_other, 4) if metrics else "",
        "margin": _num(metrics.margin, 4) if metrics else "",
        "rank_accepted": str(metrics.rank_accepted) if metrics else "",
        "entropy_bits": _num(metrics.entropy_bits, 3) if metrics and metrics.entropy_bits is not None else "",
        "selection_s": _num(timings.get("selection_s")),
        "arguments_s": _num(timings.get("arguments_s")),
        "tool_s": _num(timings.get("tool_s")),
        "answer_s": _num(timings.get("answer_s")),
        "input_tokens": str(usage.input_tokens) if usage else "",
        "output_tokens": str(usage.output_tokens) if usage else "",
        "selection_input_tokens": str(selection_tokens) if selection_tokens else "",
        "ctx_fill": _num(selection_tokens / num_ctx, 3) if selection_tokens and num_ctx else "",
        "model_s": _num(usage.model_s) if usage and usage.model_s else "",
        # LLM: always written, 0 included (no reload); System One does not report it: empty
        "load_s": _num(usage.load_s) if usage and backend == "llm" else "",
        "note": (reply.note if reply is not None else "").replace("\n", " "),
        "pass": "T" if ev.passed else "F",
    }


class RunWriter:
    """One CSV per query, written row by row so that an interrupted run keeps what it measured.

    With `append` the files already in the folder are continued (a resumed run) instead of rewritten.
    """

    def __init__(self, folder: Path, append: bool = False) -> None:
        self.folder = folder
        self.append = append
        self.folder.mkdir(parents=True, exist_ok=True)
        self._files: dict[str, tuple[Any, csv.DictWriter]] = {}

    def write(self, query: str, row: dict[str, str]) -> None:
        if query not in self._files:
            path = self.folder / f"{query}.csv"
            continuing = self.append and path.exists() and path.stat().st_size > 0
            handle = open(path, "a" if continuing else "w", newline="", encoding="utf-8")  # noqa: SIM115
            writer = csv.DictWriter(handle, fieldnames=CSV_FIELDS)
            if not continuing:
                writer.writeheader()
            self._files[query] = (handle, writer)
        handle, writer = self._files[query]
        writer.writerow(row)
        handle.flush()

    def close(self) -> None:
        for handle, _ in self._files.values():
            handle.close()
        self._files.clear()


def intact_part(data: bytes) -> bytes:
    """What a file written by a process that stopped abruptly (power cut, kernel crash, kill -9) still holds.

    Such a file can end with a run of NUL bytes (its size was updated, its data was not) and with a line that was
    cut. The intact part is what comes before the first NUL, up to the last complete line.
    """
    cut = data.find(b"\x00")
    keep = data if cut < 0 else data[:cut]
    if keep and not keep.endswith(b"\n"):
        keep = keep[: keep.rfind(b"\n") + 1]
    return keep


def repair_run_files(folder: Path) -> list[str]:
    """Cut the damaged end of the files of a run that stopped abruptly, before it is resumed.

    A resumed run reads the CSV files back and appends to them and to tegrastats.log: NUL bytes would stop the CSV
    reader, and the new rows would come after the garbage. Returns one line per file that was cut.
    """
    notes = []
    for path in sorted([*folder.glob("*.csv"), folder / "tegrastats.log"]):
        if not path.is_file():
            continue
        data = path.read_bytes()
        keep = intact_part(data)
        if len(keep) == len(data):
            continue
        with open(path, "r+b") as handle:
            handle.truncate(len(keep))
        notes.append(f"{path.name}: {len(data) - len(keep)} byte(s) of damaged end removed")
    return notes


def read_done(folder: Path) -> set[tuple[str, str, int]]:
    """(query, tool set, index) of the requests already in the CSV files of a run folder."""
    done: set[tuple[str, str, int]] = set()
    for path in folder.glob("*.csv"):
        text = intact_part(path.read_bytes()).decode("utf-8", errors="replace")
        for row in csv.DictReader(io.StringIO(text, newline="")):
            try:
                done.add((row.get("query") or path.stem, row.get("tool_set") or "", int(row["index"])))
            except (KeyError, TypeError, ValueError):
                continue
    return done


# --------------------------------------------------------------------------------------
# The measurement loop (kept free of I/O details so it can be tested with fakes)
# --------------------------------------------------------------------------------------


async def run_requests(
    agent: Any,
    schedule: Sequence[Job | tuple],
    *,
    backend: str,
    model: str,
    writer: RunWriter,
    delay_s: float,
    sleep: Callable[[float], Awaitable[None]] = asyncio.sleep,
    before_request: Callable[[], Awaitable[None]] | None = None,
    on_row: Callable[[int, int, dict[str, str]], None] | None = None,
    now: Callable[[], datetime] = datetime.now,
    queries: Mapping[str, QuerySpec] | None = None,
    agent_for: Callable[[ToolSet], Any] | None = None,
    warmup: Callable[[Job], Awaitable[None]] | None = None,
    order_seed: Callable[[Job], int | None] | None = None,
    tools_fingerprints: Mapping[str, str] | None = None,
    known_tools: set[str] | None = None,
    config: ToolSetConfig | None = None,
    num_ctx: int | None = None,
    strict_args: bool = False,
    max_consecutive_failures: int = 0,
    stopped: dict[str, Any] | None = None,
) -> list[dict[str, str]]:
    """Run the schedule.

    `agent_for` gives the agent that shows the model the tools of a job's tool set (without it, `agent` serves
    every job). `warmup` is awaited, unmeasured, when the tool set changes from one request to the next (for
    runs in blocks: the first request with a new set pays for a prompt the model has not seen). `order_seed`
    gives the seed of the tool order of a request, so that it does not depend on the requests before it.
    `max_consecutive_failures` (0 = never): after that many failed requests in a row (the model does not answer:
    killed for lack of memory, not loaded, timed out) the run stops early; the rows measured are kept and
    `stopped`, if given, says why and where.
    """
    queries = queries or LEGACY_QUERIES
    rows = []
    previous_label: str | None = None
    failures_in_a_row = 0
    for position, item in enumerate(schedule, start=1):
        job = as_job(item)
        if before_request is not None:
            await before_request()
        if warmup is not None and previous_label is not None and job.set_label != previous_label:
            await warmup(job)
        previous_label = job.set_label
        spec = queries[job.query]
        current = agent_for(job.tool_set) if agent_for is not None and job.tool_set is not None else agent
        kwargs: dict[str, Any] = {}
        if order_seed is not None:
            seed = order_seed(job)
            if seed is not None:
                kwargs["order_seed"] = seed
        started = now()
        t0 = perf_counter()
        reply: Reply | None = None
        error = ""
        try:
            reply = await current.handle(spec.text, **kwargs)
            error = reply.error_text
        except OllamaError as e:
            error = str(e)
        except Exception as e:  # never lose a run to one bad request
            error = f"{type(e).__name__}: {e}"
        latency_s = perf_counter() - t0
        row = make_row(
            index=job.index,
            query=job.query,
            backend=backend,
            model=model,
            reply=reply,
            error=error,
            started=started,
            ended=now(),
            latency_s=latency_s,
            spec=spec,
            tool_set=job.tool_set,
            tools_fingerprint=(tools_fingerprints or {}).get(job.set_label, ""),
            known_tools=known_tools,
            config=config,
            num_ctx=num_ctx,
            strict_args=strict_args,
        )
        writer.write(job.query, row)
        rows.append(row)
        if on_row is not None:
            on_row(position, len(schedule), row)
        failures_in_a_row = failures_in_a_row + 1 if row.get("error_class") == "request_failed" else 0
        if max_consecutive_failures > 0 and failures_in_a_row >= max_consecutive_failures:
            if stopped is not None:
                stopped.update(
                    reason="consecutive_failures",
                    failures=failures_in_a_row,
                    after_request=position,
                    of=len(schedule),
                )
            break
        if position < len(schedule):
            await sleep(delay_s)
    return rows


def cheapest_job(jobs: Sequence[Job]) -> Job:
    """The request with the fewest tools shown (the first one on a tie): the determinism check does not need the
    biggest, slowest prompt, since the same request is repeated and only the answers are compared."""
    return min(jobs, key=lambda job: job.tool_set.count if job.tool_set is not None else float("inf"))


def make_cooldown(
    recorder: TegrastatsRecorder, max_temp: float | None, sleep=asyncio.sleep, limit_s: float = 600
):
    """Wait before a request while the junction temperature is above `max_temp` (at most `limit_s`)."""

    async def wait() -> None:
        if max_temp is None:
            return
        waited = 0.0
        while waited < limit_s:
            temp = recorder.last_temperature()
            if temp is None or temp <= max_temp:
                return
            await sleep(5)
            waited += 5

    return wait


async def check_determinism(
    agent: Any,
    text: str,
    k: int,
    order_seed: int | None = None,
    on_request: Callable[[int, int, float], None] | None = None,
) -> dict[str, Any]:
    """Send the same request k times and say whether the model answers the same way every time.

    If it does (System One may be deterministic), repeating a request adds no information: the unit of
    replication must then be the paraphrase, the tool set or the tool order.
    `on_request(done, k, seconds)` is told after every request, so that a slow model does not look stuck.
    A request that fails (a timeout, a thinking model that never stops) ends the check there, with what was answered
    so far: the check is a side measurement and must not take the run down with it. `error` says what happened.
    """
    kwargs = {"order_seed": order_seed} if order_seed is not None else {}
    replies = []
    error = ""
    for done in range(1, k + 1):
        started = perf_counter()
        try:
            replies.append(await agent.handle(text, **kwargs))
        except Exception as e:  # never lose a run to one bad request
            error = f"{type(e).__name__}: {e}"
            break
        if on_request is not None:
            on_request(done, k, perf_counter() - started)
    choices = [selected_tool(r) or NO_TOOL for r in replies]
    spread: float | None = None
    distributions = [r.probabilities for r in replies if r.probabilities]
    if len(distributions) == len(replies) and distributions:
        options = set().union(*distributions)
        spread = max(
            max(d.get(o, 0.0) for d in distributions) - min(d.get(o, 0.0) for d in distributions)
            for o in options
        )
    result: dict[str, Any] = {
        "requests": k,
        "text": text,
        "choices": {c: choices.count(c) for c in dict.fromkeys(choices)},
        "identical_choice": len(set(choices)) == 1 if len(choices) >= 2 else None,
        "max_probability_diff": spread,
    }
    if error:
        result.update(answered=len(replies), error=error)
    return result


# --------------------------------------------------------------------------------------
# Metadata
# --------------------------------------------------------------------------------------


def fingerprint(value: Any) -> str:
    return hashlib.sha256(
        json.dumps(value, sort_keys=True, ensure_ascii=False, default=str).encode()
    ).hexdigest()[:16]


def tools_fingerprint(specs: Sequence[ToolSpec]) -> str:
    return fingerprint(sorted((s.name, s.description, s.input_schema) for s in specs))


def prompts_fingerprint(backend: str) -> str:
    if backend == "s1":
        return fingerprint([S1_ACTION_INSTRUCTIONS, S1_NO_TOOL_DESCRIPTION])
    return fingerprint([LLM_SYSTEM_PROMPT, LLM_NATURALIZER_SYSTEM_PROMPT])


def schedule_fingerprint(jobs: Sequence[Job], args: argparse.Namespace, sets: Sequence[ToolSet]) -> str:
    """Identifies a schedule: a resumed run must be asked for the very same one."""
    payload = {
        "jobs": [job.key for job in jobs],
        "sets": [(s.label, s.names) for s in sets],
        "tool_order": args.tool_order,
        "seed": args.seed,
        "selection_only": args.selection_only,
        "order": args.order,
    }
    variant = getattr(args, "schema_variant", None)
    if variant is not None:  # only then: the runs made before the option can still be resumed
        payload["schema_variant"] = variant
    variants = [v.as_dict() for v in interface_variants(args)]
    if variants:  # likewise
        payload["interface_variants"] = variants
    return fingerprint(payload)


def command_output(*command: str) -> str:
    """Output of a system command, or '' if it is not available (e.g. nvpmodel needs root on some images)."""
    for prefix in ([], ["sudo", "-n"]):
        try:
            done = subprocess.run([*prefix, *command], capture_output=True, text=True, timeout=10)
        except (OSError, subprocess.TimeoutExpired):
            continue
        if done.returncode == 0 and done.stdout.strip():
            return done.stdout.strip()
    return ""


def safe_version(package: str) -> str:
    try:
        return package_version(package)
    except Exception:
        return ""


def clock_synchronized() -> bool | None:
    """True/False from systemd, None if it cannot be asked (not a systemd machine)."""
    answer = command_output("timedatectl", "show", "-p", "NTPSynchronized", "--value").strip().lower()
    return None if not answer else answer == "yes"


async def wait_for_clock(
    console: Console,
    timeout_s: float = 180.0,
    sleep: Callable[[float], Awaitable[None]] = asyncio.sleep,
    check: Callable[[], bool | None] = clock_synchronized,
) -> str:
    """The robot has no battery-backed clock: after boot it is at 1970 until NTP answers. The CSV and the
    tegrastats samples are joined by time, so a clock that jumps during a run would break the join."""
    waited = 0.0
    while True:
        state = check()
        if state is None:
            return "unknown"
        if state:
            return "synchronized"
        if waited == 0:
            console.print("Waiting for the system clock to synchronize (it starts at 1970 after boot)...")
        if waited >= timeout_s:
            console.print(
                "[yellow]The clock is still not synchronized: timestamps may jump during the run.[/yellow]"
            )
            return "not synchronized"
        await sleep(5)
        waited += 5


def sanitize(name: str) -> str:
    return re.sub(r"[^A-Za-z0-9._-]+", "-", name).strip("-")


# --------------------------------------------------------------------------------------
# How go_to_detected_object is described to an LLM (the bag/backpack test: Benchmark/NOTA_BAG_BACKPACK.md)
# --------------------------------------------------------------------------------------

# server:  as the MCP server describes it (every other run);
# neutral: 'backpack', the only bag-like example the LLM is shown, becomes 'laptop' in the two places it appears:
#          the tool description ("e.g. a person, a backpack, a suitcase") and the description of target_object
#          ("Object name ('person', 'backpack', ...)"); nothing else changes;
# enum:    target_object gets the very values System One chooses from (helpers.TARGET_PARAM) as an `enum`; the
#          descriptions stay as the server wrote them.
SCHEMA_VARIANTS = ("server", "neutral", "enum")
GOTO_TOOL = "go_to_detected_object"
GOTO_ARG = "target_object"
GOTO_TOOL_EXAMPLE = ("a backpack", "a laptop")  # in the tool description
GOTO_ARG_EXAMPLE = ("'backpack'", "'laptop'")  # in the description of target_object


def target_object_values() -> list[str]:
    """The target_object values System One chooses from, as the tool receives them ('any' is the empty string)."""
    return [str(TARGET_PARAM.values.get(option, option)) for option in TARGET_PARAM.options]


def _swap(text: str, pair: tuple[str, str], where: str) -> str:
    old, new = pair
    if old not in text:
        raise ValueError(f"--schema-variant neutral: {where} of {GOTO_TOOL} no longer has {old!r}")
    return text.replace(old, new)


def apply_schema_variant(specs: Sequence[ToolSpec], variant: str | None) -> list[ToolSpec]:
    """The tools with go_to_detected_object described as `variant` asks; the others untouched.

    Raises ValueError if the variant cannot be made (the tool, its argument or the example in a description is not
    there any more): a variant that silently changes nothing would look like a result.
    """
    if variant in (None, "server"):
        return list(specs)
    if variant not in SCHEMA_VARIANTS:
        raise ValueError(f"unknown schema variant '{variant}' (use {', '.join(SCHEMA_VARIANTS)})")
    if not any(spec.name == GOTO_TOOL for spec in specs):
        raise ValueError(f"--schema-variant {variant}: the server has no {GOTO_TOOL} tool")
    changed = []
    for spec in specs:
        if spec.name != GOTO_TOOL:
            changed.append(spec)
            continue
        if not isinstance(spec.properties.get(GOTO_ARG), dict):
            raise ValueError(f"--schema-variant {variant}: {GOTO_TOOL} has no argument {GOTO_ARG}")
        schema = copy.deepcopy(spec.input_schema)
        argument = schema["properties"][GOTO_ARG]
        description = spec.description
        if variant == "neutral":
            description = _swap(description, GOTO_TOOL_EXAMPLE, "the description")
            argument["description"] = _swap(
                str(argument.get("description", "")), GOTO_ARG_EXAMPLE, f"the description of {GOTO_ARG}"
            )
            if "backpack" in (description + argument["description"]).lower():
                raise ValueError(f"--schema-variant neutral: {GOTO_TOOL} still mentions 'backpack'")
        else:  # enum
            argument["enum"] = target_object_values()
        changed.append(replace(spec, description=description, input_schema=schema))
    return changed


# --------------------------------------------------------------------------------------
# Interface variants: the same tools shown to the model in two (or more) ways, mixed in one run
# --------------------------------------------------------------------------------------
# A run with variants has, for every tool set, one copy per variant: `L1~look_around` and
# `L1~get_zed_object_labels`, or `L1~server` and `L1~enum`. The copies are requests of the same run, mixed by the
# schedule, and they see the tools in the same order (the order seed uses the label without the variant), so two
# requests that differ only by the variant are a perfect pair. The answers are judged on the server's tools: a tool
# shown under another name is mapped back to its own name before the row is written (`tool_set` says what was shown).


def rename_tool(specs: Sequence[ToolSpec], real: str, shown: str) -> list[ToolSpec]:
    """The tools with `real` shown as `shown`: its name and every mention of the name in its own description
    (the example line, `Example:\\nlook_around()`), so that the tool reads as if the server had always called it so."""
    if real == shown:
        raise ValueError(f"--name-variant: the two names are the same ('{real}')")
    if not any(s.name == real for s in specs):
        raise ValueError(f"--name-variant: the tool set has no tool '{real}'")
    if any(s.name == shown for s in specs):
        raise ValueError(f"--name-variant: '{shown}' is already the name of another tool")
    return [
        replace(s, name=shown, description=s.description.replace(real, shown)) if s.name == real else s
        for s in specs
    ]


@dataclass(frozen=True)
class InterfaceVariant:
    label: str  # the suffix of the tool set label
    rename: tuple[str, str] | None = None  # (server name, name shown to the model)
    schema: str | None = None  # server, neutral or enum (see apply_schema_variant)

    def apply(self, specs: Sequence[ToolSpec]) -> list[ToolSpec]:
        shown = list(specs)
        if self.schema not in (None, "server"):
            shown = apply_schema_variant(shown, self.schema)
        if self.rename is not None:
            shown = rename_tool(shown, *self.rename)
        return shown

    def as_dict(self) -> dict[str, Any]:
        return {
            "label": self.label,
            "rename": list(self.rename) if self.rename else None,
            "schema": self.schema,
        }


def parse_name_variant(text: str) -> tuple[str, str]:
    real, sep, shown = (text or "").partition("=")
    real, shown = real.strip(), shown.strip()
    if not sep or not real or not shown:
        raise ValueError(f"--name-variant wants SERVER_NAME=SHOWN_NAME, not '{text}'")
    return real, shown


def interface_variants(args: argparse.Namespace) -> list[InterfaceVariant]:
    """The variants asked for on the command line ([] for an ordinary run).

    --name-variant look_around=get_zed_object_labels: every set twice, with the server's name and with the other one;
    --schema-variants server enum: every set once per description of go_to_detected_object (LLM only).
    """
    name = getattr(args, "name_variant", None)
    schemas = list(dict.fromkeys(getattr(args, "schema_variants", None) or []))
    if name and schemas:
        raise ValueError("--name-variant and --schema-variants go in separate runs")
    if schemas and getattr(args, "schema_variant", None) is not None:
        raise ValueError("--schema-variant and --schema-variants: use one of them")
    if name:
        real, shown = parse_name_variant(name)
        return [InterfaceVariant(real), InterfaceVariant(shown, rename=(real, shown))]
    if schemas:
        bad = [s for s in schemas if s not in SCHEMA_VARIANTS]
        if bad:
            raise ValueError(f"unknown schema variant(s) {', '.join(bad)} (use {', '.join(SCHEMA_VARIANTS)})")
        if len(schemas) < 2:
            raise ValueError("--schema-variants wants at least two variants to compare (e.g. server enum)")
        return [InterfaceVariant(s, schema=s) for s in schemas]
    return []


def expand_variants(sets: Sequence[ToolSet], variants: Sequence[InterfaceVariant]) -> list[ToolSet]:
    """One copy of every tool set per variant (the sets themselves when there are no variants)."""
    if not variants:
        return list(sets)
    out = []
    for s in sets:
        for v in variants:
            if VARIANT_SEPARATOR in v.label or not v.label:
                raise ValueError(f"bad variant label '{v.label}'")
            out.append(
                ToolSet(
                    label=f"{s.label}{VARIANT_SEPARATOR}{v.label}",
                    specs=s.specs,
                    seed=s.seed,
                    shown=tuple(v.apply(s.specs)),
                    variant=v.label,
                )
            )
    return out


def shown_to_real(tool_set: ToolSet) -> dict[str, str]:
    """Names the model is shown that are not the server's: shown name -> server name."""
    return {
        shown.name: real.name for shown, real in zip(tool_set.seen, tool_set.specs) if shown.name != real.name
    }


class AliasCaller:
    """Calls the server's tool when the agent asks for the name it was shown."""

    def __init__(self, caller: Any, names: Mapping[str, str]) -> None:
        self._caller = caller
        self._names = dict(names)

    async def call_tool(self, name: str, arguments: dict[str, Any]) -> dict[str, Any]:
        return await self._caller.call_tool(self._names.get(name, name), arguments)


class CanonicalAgent:
    """An agent shown some tools under other names: its replies are given back with the server's names, so that
    they are judged, classified and counted exactly as in every other run."""

    HIDDEN = " [not shown]"  # appended to a server name the model used although this variant did not show it

    def __init__(self, agent: Any, names: Mapping[str, str]) -> None:
        self.agent = agent
        self._names = dict(names)
        self._hidden = set(self._names.values())

    def _real(self, name: str | None) -> str | None:
        return self._names.get(name, name) if name else name

    def _chosen(self, name: str | None) -> str | None:
        # An LLM may write the server's own name (e.g. look_around) while it was shown another one: it did not see
        # that tool, so the name counts as invented (unknown_tool), not as the right tool.
        if name and name in self._hidden:
            return name + self.HIDDEN
        return self._real(name)

    async def handle(self, request: str, **kwargs: Any) -> Reply:
        reply = await self.agent.handle(request, **kwargs)
        reply.selected = self._chosen(reply.selected) or reply.selected
        reply.tool = self._chosen(reply.tool)
        reply.first_option = self._real(reply.first_option) or ""
        reply.options = [self._real(o) or o for o in reply.options]
        reply.probabilities = {self._real(k) or k: v for k, v in reply.probabilities.items()}
        return reply


def register_helper_aliases(names: Mapping[str, str]) -> None:
    """System One finds how to plan and render a tool by its name: a renamed tool keeps its helper."""
    for shown, real in names.items():
        if real in HELPERS:
            HELPERS.setdefault(shown, HELPERS[real])


ZED_DETECTION_TOPIC = "/zed/zed_node/obj_det/objects"


async def zed_state(mcp: Any, known: set[str], timeout_s: float = 15.0) -> dict[str, Any]:
    """Is the ZED running? Whether the detection topic exists and whether a detection message arrives (read with the
    look_around tool, if the server has it). Recorded in run.json at the start and at the end of a run: the board load
    depends on it, and the analysis can no longer guess it from the idle power."""
    state: dict[str, Any] = {"checked_at": datetime.now().isoformat(timespec="seconds")}

    async def check() -> None:
        if "get_topics" in known:
            topics = await mcp.call_tool("get_topics", {})
            names = topics.get("topics") if isinstance(topics, dict) else None
            state["detection_topic"] = ZED_DETECTION_TOPIC in names if isinstance(names, list) else None
        if "look_around" in known:
            seen = await mcp.call_tool("look_around", {"timeout": 3.0, "observe": 1.0})
            state["publishing"] = isinstance(seen, dict) and "error" not in seen
            if isinstance(seen, dict):
                state["objects"] = seen.get("count")
                if "error" in seen:
                    state["error"] = str(seen["error"])[:200]

    try:
        await asyncio.wait_for(check(), timeout_s)
    except Exception as e:  # the check must never stop a run
        state["error"] = f"{type(e).__name__}: {e}"[:200]
    return state


# --------------------------------------------------------------------------------------
# Command line and main flow
# --------------------------------------------------------------------------------------


def parse_args(backend: str, argv: list[str] | None = None) -> argparse.Namespace:
    from main import add_connection_arguments  # shared with the chat clients

    parser = argparse.ArgumentParser(
        prog=f"rosbot-bench-{backend}",
        description=f"Benchmark of the {'System One' if backend == 's1' else 'LLM'} backend (tool choice, latency, board load)",
    )
    add_connection_arguments(parser)
    queries = parser.add_argument_group("queries")
    queries.add_argument(
        "--queries",
        nargs="+",
        metavar="ID",
        help="Query ids to run (default: the three of the first benchmark)",
    )
    queries.add_argument(
        "--query-tags",
        nargs="+",
        metavar="TAG",
        help="Run the queries that have one of these tags (e.g. ext)",
    )
    queries.add_argument(
        "--query-lang",
        nargs="+",
        metavar="LANG",
        help="Languages of the queries chosen with --query-tags (default: en: the others are hidden; "
        "'all' for every language). --queries always runs the ids it names",
    )
    queries.add_argument(
        "--strict-args",
        action="store_true",
        help="Count an argument as right only if it is the exact word: `human` is then wrong for `person`. "
        "By default the words the tool understands (its aliases) count too",
    )
    queries.add_argument(
        "--queries-file", help="JSON file with the queries (default: bench_data/queries.json)"
    )
    sets = parser.add_argument_group(
        "tool sets (default: all the tools). Several sets turn the run into a sweep over the number of tools"
    )
    sets.add_argument(
        "--tool-set",
        nargs="+",
        metavar="LEVEL",
        help="Nested levels of the toolsets file (e.g. L1 L3 L4), and 'all' for every tool",
    )
    sets.add_argument(
        "--tool-count",
        nargs="+",
        type=int,
        metavar="N",
        help="Sets of N tools: the required ones plus randomly drawn distractors",
    )
    sets.add_argument(
        "--distractor-seeds",
        nargs="+",
        type=int,
        default=[0],
        metavar="SEED",
        help="Seeds of the distractor draw for --tool-count (default: 0)",
    )
    sets.add_argument(
        "--toolsets-file", help="JSON file with tiers and families (default: bench_data/toolsets.json)"
    )
    parser.add_argument(
        "-n", "--n", type=int, default=50, help="Requests per query and tool set (default: 50)"
    )
    parser.add_argument(
        "--name-variant",
        metavar="SERVER_NAME=SHOWN_NAME",
        help="Interface variant mixed into the same run: every tool set is run twice, once with the server's tool "
        "names and once with SERVER_NAME shown as SHOWN_NAME (name and description), in the same tool order. The rows "
        "say which in tool_set (e.g. L1~look_around and L1~get_zed_object_labels)",
    )
    parser.add_argument("--delay", type=float, default=5.0, help="Seconds between requests (default: 5)")
    parser.add_argument(
        "--order",
        choices=("blocks", "interleaved"),
        default="blocks",
        help="blocks: one tool set (and query) after the other; interleaved: all mixed, with --seed",
    )
    parser.add_argument(
        "--selection-only",
        action="store_true",
        help="Do not run the chosen tool and do not ask the LLM for the final answer: measure the choice alone",
    )
    parser.add_argument(
        "--check-determinism",
        type=int,
        default=0,
        metavar="K",
        help="Before measuring, send the same request K times and record whether the answer is always the same",
    )
    parser.add_argument(
        "--resume", metavar="RUN_FOLDER", help="Continue an interrupted run (same arguments) in its folder"
    )
    parser.add_argument(
        "--out", default=str(Path.home() / "benchmarks"), help="Folder for the runs (default: ~/benchmarks)"
    )
    parser.add_argument("--note", default="", help="Free text saved in run.json (scene, conditions...)")
    parser.add_argument("--no-warmup", action="store_true", help="Do not send an unmeasured request first")
    parser.add_argument(
        "--baseline-seconds",
        type=float,
        default=30.0,
        help="Idle time recorded before the first request, to subtract from the load (default: 30)",
    )
    parser.add_argument(
        "--tegrastats-interval", type=int, default=1000, help="Milliseconds between samples (default: 1000)"
    )
    parser.add_argument("--tegrastats-cmd", default="tegrastats", help=argparse.SUPPRESS)
    parser.add_argument("--no-tegrastats", action="store_true", help="Do not record tegrastats")
    parser.add_argument(
        "--require-tegrastats", action="store_true", help="Abort if tegrastats cannot be recorded"
    )
    parser.add_argument(
        "--max-temp",
        type=float,
        default=None,
        help="Wait before a request while tj is above this temperature (C)",
    )
    parser.add_argument(
        "--max-consecutive-failures",
        type=int,
        default=0,
        metavar="N",
        help="Stop the run early after N failed requests in a row (the model does not answer: killed for lack of "
        "memory, not loaded, timed out). The rows measured are kept and run.json says so (stopped_early); the run "
        "counts as complete, so it is not resumed. 0 (default) = never",
    )
    if backend == "llm":
        options = parser.add_argument_group("Ollama options (LLM backend; not set = the model's defaults)")
        options.add_argument("--num-ctx", type=int, help="Context size in tokens: set it, and record it")
        options.add_argument("--temperature", type=float)
        options.add_argument("--model-seed", type=int, help="Sampling seed of the model")
        options.add_argument(
            "--num-predict",
            type=int,
            help="Most tokens the model may generate per answer (thinking included). A thinking model that goes on "
            "and on is cut there: its answer then has no tool call. Not set: no limit but the context",
        )
        options.add_argument(
            "--request-timeout",
            type=float,
            default=None,
            help="Seconds to wait for one answer before the request counts as failed (default: 300)",
        )
        parser.add_argument(
            "--schema-variant",
            choices=SCHEMA_VARIANTS,
            default=None,
            help="How go_to_detected_object is described to the LLM, for the bag/backpack test: server = as the "
            "MCP server says (also when not given); neutral = the example 'backpack' replaced by 'laptop' in the "
            "tool and argument descriptions; enum = the target_object values System One chooses from given as an "
            "enum. A run made with it says so in run.json and is left out of bench_analyze.py "
            "(see Benchmark/NOTA_BAG_BACKPACK.md)",
        )
        parser.add_argument(
            "--schema-variants",
            nargs="+",
            choices=SCHEMA_VARIANTS,
            metavar="VARIANT",
            help="Like --schema-variant, but two or more variants mixed in the same run (e.g. server enum): every tool "
            "set is run once per variant, in the same tool order; tool_set says which (L1~server, L1~enum)",
        )
    return parser.parse_args(argv)


def schema_variant_metadata(args: argparse.Namespace) -> dict[str, Any]:
    """What run.json says about --schema-variant: nothing when it was not given (every ordinary run)."""
    variant = getattr(args, "schema_variant", None)
    if variant is None:
        return {}
    return {
        "schema_variant": variant,
        "schema_variant_detail": {
            "tool": GOTO_TOOL,
            "argument": GOTO_ARG,
            "server": "the description and the schema of the MCP server, unchanged",
            "neutral": f"{GOTO_TOOL_EXAMPLE[0]!r} -> {GOTO_TOOL_EXAMPLE[1]!r} in the tool description, "
            f"{GOTO_ARG_EXAMPLE[0]!r} -> {GOTO_ARG_EXAMPLE[1]!r} in the description of {GOTO_ARG}",
            "enum": f"{GOTO_ARG} given enum {target_object_values()}",
        }[variant],
    }


def ollama_options(args: argparse.Namespace) -> dict[str, Any] | None:
    """The Ollama `options` asked for on the command line (LLM backend), or None."""
    options = {
        "num_ctx": getattr(args, "num_ctx", None),
        "temperature": getattr(args, "temperature", None),
        "seed": getattr(args, "model_seed", None),
        "num_predict": getattr(args, "num_predict", None),
    }
    options = {k: v for k, v in options.items() if v is not None}
    return options or None


def build_tool_sets(
    args: argparse.Namespace,
    backend: str,
    specs: Sequence[ToolSpec],
    required: Sequence[str],
    config: ToolSetConfig,
) -> tuple[list[ToolSet], list[str]]:
    """The tool sets of the run (a single one with all the tools unless a sweep is asked for)."""
    check_required(specs, required)
    sets: list[ToolSet] = []
    notes: list[str] = []
    wanted = list(args.tool_set or [])
    levels = [label for label in wanted if label != ALL_LABEL]
    if levels:
        found, notes = tier_sets(specs, config, required, levels)
        sets += found
    if ALL_LABEL in wanted:  # every tool, as in a run without --tool-set
        everything = full_set(specs)
        same = next((s for s in sets if set(s.names) == set(everything.names)), None)
        if same is not None:
            notes.append(f"{ALL_LABEL} has the same tools as {same.label}: skipped")
        else:
            sets.append(everything)
    if args.tool_count:
        sets += random_sets(specs, required, args.tool_count, args.distractor_seeds)
    if not sets:
        sets = [full_set(specs)]
    labels = [s.label for s in sets]
    if len(set(labels)) != len(labels):
        raise ValueError("Two tool sets have the same name")
    check_backend_limits(sets, backend)
    return sets, notes


def tool_sets_metadata(sets: Sequence[ToolSet]) -> list[dict[str, Any]]:
    out = []
    for s in sets:
        item = {
            "label": s.label,
            "count": s.count,
            "seed": s.seed,
            "chars": s.chars,
            "fingerprint": tools_fingerprint(s.seen),  # of what the model read
            "tools": list(s.names),
        }
        if s.variant:  # an interface variant: the base set, and the names the model was shown
            item.update(variant=s.variant, base_label=s.base_label, shown_tools=[t.name for t in s.seen])
        out.append(item)
    return out


async def collect_metadata(
    args, backend: str, client: OllamaClient, specs: list[ToolSpec], mcp, chosen: Sequence[QuerySpec]
) -> dict[str, Any]:
    battery = None
    try:
        battery = await mcp.call_tool("get_battery_state", {})
    except Exception:
        pass
    runtime = await client.runtime_info()
    options = ollama_options(args)
    return {
        "backend": backend,
        "model": client.model,
        "model_digest": client.model_info.get("digest", ""),
        "model_size_bytes": client.model_info.get("size", ""),
        "ollama_version": await client.version(),
        "ollama_host": args.ollama_host,
        "ollama_options": options,
        "request_timeout_s": getattr(client, "timeout", None) if backend == "llm" else None,
        "ollama_runtime": runtime,
        "hostname": socket.gethostname(),
        "queries": {q.id: q.text for q in chosen},
        "queries_spec": [q.as_dict() for q in chosen],
        "queries_fingerprint": fingerprint([q.as_dict() for q in chosen]),
        "expected_tool": {q.id: q.primary for q in chosen},
        "expected_args": {q.id: {k: sorted(v) for k, v in q.args.items()} for q in chosen},
        "required_tools": required_tools(chosen),
        "n": args.n,
        "delay_s": args.delay,
        "order": args.order,
        "seed": args.seed,
        "tool_order": args.tool_order,
        "selection_only": args.selection_only,
        "strict_args": args.strict_args,
        "max_consecutive_failures": getattr(args, "max_consecutive_failures", 0),
        **schema_variant_metadata(args),
        "dry_run": True,
        "warmup": not args.no_warmup,
        "tools": {"count": len(specs), "fingerprint": tools_fingerprint(specs)},
        "prompts_fingerprint": prompts_fingerprint(backend),
        "nvpmodel": command_output("nvpmodel", "-q"),
        "battery_at_start": battery,
        "memory_available_mb_at_start": round(available_mb() or 0) or None,
        "note": args.note,
        "versions": {
            "python": sys.version.split()[0],
            "mcp": safe_version("mcp"),
            "httpx": safe_version("httpx"),
        },
    }


def effective_num_ctx(options: Mapping[str, Any] | None, runtime: Mapping[str, Any]) -> int | None:
    """The context size to compare the prompt with: the one asked for, else the one Ollama says is loaded."""
    if options and options.get("num_ctx"):
        return int(options["num_ctx"])
    loaded = runtime.get("loaded_context_length")
    return int(loaded) if loaded else None


def print_progress(console: Console):
    def show(position: int, total: int, row: dict[str, str]) -> None:
        mark = "PASS" if row["pass"] == "T" else "FAIL"
        chosen = row["selected_tool"] or "-"
        extra = f"  {row['error'][:60]}" if row["error"] else ""
        label = f" [{row['tool_set']}:{row['tools_count']}]" if row["tool_set"] else ""
        console.print(
            f"[{position:>3}/{total}] {row['query']:<12} #{row['index']:<3}{label} {mark}  {chosen:<24} "
            f"{float(row['latency_ms']):>9.0f} ms{extra}",
            highlight=False,
        )

    return show


def summarize(console: Console, rows: list[dict[str, str]]) -> None:
    sets = list(dict.fromkeys(r.get("tool_set", "") for r in rows))
    multi = len([s for s in sets if s]) > 1
    for label in sets:
        in_set = [r for r in rows if r.get("tool_set", "") == label]
        groups = (
            [("", in_set)]
            if multi
            else [
                (q, [r for r in in_set if r["query"] == q]) for q in dict.fromkeys(r["query"] for r in in_set)
            ]
        )
        for query, part in groups:
            if not part:
                continue
            passed = sum(r["pass"] == "T" for r in part)
            latencies = sorted(float(r["latency_ms"]) for r in part)
            name = f"{label or 'all'}:{part[0].get('tools_count') or ''}" if multi else query
            console.print(
                f"{name:<12} pass {passed}/{len(part)} ({100 * passed / len(part):.0f}%)  "
                f"latency mean {sum(latencies) / len(latencies):.0f} ms, median {latencies[len(latencies) // 2]:.0f} ms",
                highlight=False,
            )
    fills = [float(r["ctx_fill"]) for r in rows if r.get("ctx_fill")]
    if fills and max(fills) >= CTX_WARNING:
        console.print(
            f"[yellow]The prompt filled {100 * max(fills):.0f}% of the context in some requests: it may have been "
            "cut (check the Ollama log, or raise --num-ctx).[/yellow]",
            highlight=False,
        )


async def run(args: argparse.Namespace, backend: str) -> int:
    from main import build_agent, create_client, memory_margin, prepare_model, rosbridge_check, server_params

    console = Console()
    try:
        all_queries = load_queries(args.queries_file)
        chosen = select_queries(all_queries, args.queries, args.query_tags, resolve_langs(args.query_lang))
        config = load_toolset_config(args.toolsets_file)
    except (OSError, ValueError) as e:  # json.JSONDecodeError is a ValueError
        console.print(f"[bold red]{e}[/bold red]")
        return 1
    queries = {q.id: q for q in chosen}
    required = required_tools(chosen)
    resume_folder = Path(args.resume).expanduser() if args.resume else None
    if resume_folder is not None and not (resume_folder / "run.json").is_file():
        console.print(f"[bold red]{resume_folder} is not a run folder (no run.json).[/bold red]")
        return 1
    args.ollama_options = ollama_options(args)

    client = create_client(args, backend)
    try:
        try:
            await prepare_model(client, backend, console, memory_margin(args))
        except OllamaError as e:
            console.print(f"[bold red]{e}[/bold red]")
            return 1
        if args.check_model:
            console.print(f"OK: {backend} backend, model '{client.model}'")
            return 0

        started = datetime.now()
        folder = resume_folder or (
            Path(args.out).expanduser() / f"{started:%Y%m%d-%H%M%S}_{backend}_{sanitize(client.model or '')}"
        )
        resuming = resume_folder is not None
        repaired = repair_run_files(folder) if resuming else []
        for note in repaired:
            console.print(f"[yellow]The run had stopped abruptly; repaired {note}[/yellow]")
        writer = RunWriter(folder, append=resuming)
        recorder = TegrastatsRecorder(
            folder / "tegrastats.log", args.tegrastats_interval, args.tegrastats_cmd, append=resuming
        )
        rows: list[dict[str, str]] = []
        meta: dict[str, Any] = {
            "run_id": folder.name,
            "started_at": started.isoformat(timespec="seconds"),
            "completed": False,
        }
        if resuming:
            meta = json.loads((folder / "run.json").read_text(encoding="utf-8"))
            meta["completed"] = False
            meta.setdefault("resumed_at", []).append(started.isoformat(timespec="seconds"))
            if repaired:
                meta.setdefault("repaired_files", []).append(repaired)
            if meta.get("model_digest") and meta["model_digest"] != client.model_info.get("digest", ""):
                console.print(
                    "[bold red]The installed model is not the one of the run being resumed.[/bold red]"
                )
                return 1
            if meta.get("ollama_options") != args.ollama_options:
                console.print(
                    "[bold red]The Ollama options (--num-ctx, --temperature, --model-seed, --num-predict) differ from the ones "
                    f"of the run being resumed: {meta.get('ollama_options')}.[/bold red]"
                )
                return 1
        log_path = Path.home() / ".cache" / "ollama-mcp-client" / "ros-mcp-server.log"
        log_path.parent.mkdir(parents=True, exist_ok=True)

        def save_meta() -> None:
            """Write run.json as it is now. Called at every step that adds something to it, not only at the end:
            a process that dies at once (lost connection, kill, power cut) never reaches the end, and a folder
            without run.json cannot be resumed."""
            meta["requests"] = len(read_done(folder))  # what is on disk
            folder.mkdir(parents=True, exist_ok=True)
            # Written aside and renamed: a power cut in the middle of the write must not leave a half run.json,
            # which would make the run impossible to resume.
            target = folder / "run.json"
            temporary = folder / "run.json.tmp"
            temporary.write_text(
                json.dumps(meta, indent=2, ensure_ascii=False, default=str), encoding="utf-8"
            )
            os.replace(temporary, target)

        try:
            with open(log_path, "a", encoding="utf-8") as errlog:
                async with MCPClient(server_params(args), errlog=errlog) as mcp:
                    try:
                        specs = apply_schema_variant(
                            await mcp.list_tools(), getattr(args, "schema_variant", None)
                        )
                    except ValueError as e:
                        console.print(f"[bold red]{e}[/bold red]")
                        return 1
                    known = {s.name for s in specs}
                    try:
                        sets, notes = build_tool_sets(args, backend, specs, required, config)
                        variants = interface_variants(args)
                        sets = expand_variants(sets, variants)
                    except ValueError as e:
                        console.print(f"[bold red]{e}[/bold red]")
                        return 1
                    for note in notes:
                        console.print(f"[yellow]{note}[/yellow]")
                    fingerprints = {s.label: tools_fingerprint(s.seen) for s in sets}
                    agents: dict[str, Any] = {}

                    def agent_for(tool_set: ToolSet):
                        if tool_set.label not in agents:
                            renamed = shown_to_real(tool_set)
                            register_helper_aliases(renamed)
                            agent = build_agent(
                                args,
                                backend,
                                client,
                                AliasCaller(mcp, renamed) if renamed else mcp,
                                list(tool_set.seen),
                                preflight=rosbridge_check(args.rosbridge_ip, args.rosbridge_port),
                                dry_run=True,
                                auto_yes=True,
                                planner_tools=known,
                                selection_only=args.selection_only,
                            )
                            agents[tool_set.label] = CanonicalAgent(agent, renamed) if renamed else agent
                        return agents[tool_set.label]

                    jobs = build_sweep_schedule([q.id for q in chosen], sets, args.n, args.order, args.seed)
                    schedule_id = schedule_fingerprint(jobs, args, sets)
                    if resuming:
                        if (meta.get("schedule") or {}).get("fingerprint") != schedule_id:
                            console.print(
                                "[bold red]These arguments do not make the schedule of the run being resumed "
                                "(queries, tool sets, -n, --order, --seed, --tool-order or --selection-only differ).[/bold red]"
                            )
                            return 1
                        done = read_done(folder)
                        todo = [job for job in jobs if job.key not in done]
                        console.print(
                            f"Resuming {folder.name}: {len(jobs) - len(todo)} done, {len(todo)} to go."
                        )
                    else:
                        meta.update(await collect_metadata(args, backend, client, specs, mcp, chosen))
                        meta["tool_sets"] = tool_sets_metadata(sets)
                        if variants:
                            meta["interface_variants"] = [v.as_dict() for v in variants]
                        meta["cache_policy"] = (
                            "warm: the tools are the start of the prompt, so Ollama can reuse its cache inside a block"
                            if args.order == "blocks" and args.tool_order != "shuffle"
                            else "cold: the tools change between requests"
                        )
                        meta["schedule"] = {"requests": len(jobs), "fingerprint": schedule_id}
                        todo = jobs
                    runtime = meta.get("ollama_runtime") or {}
                    num_ctx = effective_num_ctx(meta.get("ollama_options"), runtime)
                    meta["clock"] = await wait_for_clock(console)
                    meta.setdefault("zed_at_start", []).append(await zed_state(mcp, known))
                    meta["tegrastats"] = {"interval_ms": args.tegrastats_interval, "log": "tegrastats.log"}
                    if not args.no_tegrastats:
                        recorder.start()
                        if args.require_tegrastats and not recorder.status.startswith("recording"):
                            console.print(f"[bold red]tegrastats: {recorder.status}[/bold red]")
                            return 1
                    meta["tegrastats"]["status"] = "disabled" if args.no_tegrastats else recorder.status
                    save_meta()  # from here on the run can be resumed, whatever happens to the process
                    console.print(f"Run folder: {folder}\ntegrastats: {meta['tegrastats']['status']}")
                    recording = not args.no_tegrastats and recorder.status.startswith("recording")
                    if not args.no_tegrastats and not recording:
                        console.print(
                            "[yellow]tegrastats is not recording: this run will have no RAM, CPU, GPU, power, "
                            "temperature or energy data (choices and times are saved as usual, and --max-temp does "
                            "nothing). Fix it, or use --require-tegrastats to stop instead of going on.[/yellow]"
                        )
                    pauses = args.delay * max(0, len(todo) - 1)
                    console.print(
                        f"{len(todo)} request(s): {len(sets)} tool set(s) x {len(chosen)} query(ies) x {args.n}; "
                        f"at least {pauses / 60:.0f} min of pauses between requests."
                    )

                    if (
                        args.baseline_seconds > 0 and not resuming and recording
                    ):  # an idle baseline needs tegrastats
                        console.print(f"Recording {args.baseline_seconds:.0f} s of idle baseline...")
                        meta["baseline"] = {"start": datetime.now().isoformat(timespec="seconds")}
                        await asyncio.sleep(args.baseline_seconds)
                        meta["baseline"]["end"] = datetime.now().isoformat(timespec="seconds")
                        save_meta()
                    first = todo[0] if todo else None
                    order_seed = make_order_seed(args.seed) if args.tool_order == "shuffle" else None
                    if first is not None and not args.no_warmup:
                        console.print("Warm-up request (not measured)...")
                        try:
                            await agent_for(first.tool_set).handle(queries[first.query].text)
                        except Exception as e:
                            console.print(f"[yellow]warm-up failed: {e}[/yellow]")
                        await asyncio.sleep(args.delay)
                    if first is not None and args.check_determinism > 0:
                        probe = cheapest_job(todo)  # the smallest tool set: the quickest prompt
                        console.print(
                            f"Checking determinism ({args.check_determinism} identical requests, "
                            f"{probe.set_label or 'all tools'}: {probe.tool_set.count if probe.tool_set else '?'} tools). "
                            "Ctrl+C and DETERMINISM=0 (or --check-determinism 0) skip it."
                        )

                        def show_progress(done: int, total: int, seconds: float) -> None:
                            note = f"  about {seconds * (total - 1) / 60:.1f} min in all" if done == 1 else ""
                            console.print(f"  {done:>3}/{total}  {seconds:5.1f} s{note}", highlight=False)

                        meta["determinism"] = await check_determinism(
                            agent_for(probe.tool_set),
                            queries[probe.query].text,
                            args.check_determinism,
                            order_seed=0 if order_seed is not None else None,
                            on_request=show_progress,
                        )
                        meta["determinism"]["tool_set"] = probe.set_label
                        if meta["determinism"].get("error"):
                            console.print(
                                "[yellow]A request of the determinism check failed, so the check stops here "
                                f"({meta['determinism']['error']}). The run goes on.[/yellow]"
                            )
                        console.print(f"determinism: {meta['determinism']}", highlight=False)
                        save_meta()

                    async def warm_up_new_set(job: Job) -> None:
                        try:
                            await agent_for(job.tool_set).handle(queries[job.query].text)
                        except Exception as e:
                            console.print(f"[yellow]warm-up for {job.set_label} failed: {e}[/yellow]")
                        await asyncio.sleep(args.delay)

                    meta["measurement_start"] = datetime.now().isoformat(timespec="seconds")
                    save_meta()
                    stopped: dict[str, Any] = {}
                    rows = await run_requests(
                        None,
                        todo,
                        backend=backend,
                        model=client.model or "",
                        writer=writer,
                        delay_s=args.delay,
                        before_request=make_cooldown(recorder, args.max_temp),
                        on_row=print_progress(console),
                        queries=queries,
                        agent_for=agent_for,
                        warmup=warm_up_new_set if args.order == "blocks" and not args.no_warmup else None,
                        order_seed=order_seed,
                        tools_fingerprints=fingerprints,
                        known_tools=known,
                        config=config,
                        num_ctx=num_ctx,
                        strict_args=args.strict_args,
                        max_consecutive_failures=getattr(args, "max_consecutive_failures", 0),
                        stopped=stopped,
                    )
                    if stopped:
                        meta["stopped_early"] = stopped
                        console.print(
                            f"[bold yellow]Stopped early: {stopped['failures']} failed requests in a row "
                            f"(after request {stopped['after_request']} of {stopped['of']}). The rows measured "
                            "are kept; the run counts as complete.[/bold yellow]"
                        )
                    meta["zed_at_end"] = await zed_state(mcp, known)
                    meta["completed"] = True
        finally:
            recorder.stop()
            writer.close()
            meta["finished_at"] = datetime.now().isoformat(timespec="seconds")
            meta["tegrastats_lines"] = recorder.lines + (meta.get("tegrastats_lines", 0) if resuming else 0)
            save_meta()  # also after an interruption: `requests` is what is on disk
        summarize(console, rows)
        console.print(f"Saved in {folder}")
        return 0
    finally:
        await client.aclose()


async def run_guarded(args: argparse.Namespace, backend: str) -> int:
    """`run`, but a lost connection (SIGHUP) or a `kill` (SIGTERM) end it the way Ctrl+C does: the rows measured so
    far are kept and run.json is written, so that the run can be resumed. Without this such a signal kills the
    process on the spot."""
    loop = asyncio.get_running_loop()
    task = asyncio.current_task()
    installed = []
    for name in ("SIGTERM", "SIGHUP"):
        number = getattr(signal, name, None)
        if number is None or task is None:
            continue
        try:
            loop.add_signal_handler(number, task.cancel)
            installed.append(number)
        except (
            NotImplementedError,
            RuntimeError,
            ValueError,
        ):  # not the main thread, or no such signals here
            pass
    try:
        return await run(args, backend)
    finally:
        for number in installed:
            loop.remove_signal_handler(number)


def _main(backend: str, argv: list[str] | None = None) -> None:
    try:
        sys.exit(asyncio.run(run_guarded(parse_args(backend, argv), backend)))
    except KeyboardInterrupt:
        print("\nInterrupted: the rows measured so far are saved.")
        sys.exit(130)
    except asyncio.CancelledError:  # SIGTERM or SIGHUP (see run_guarded)
        print("\nStopped by a signal (lost connection or kill): the rows measured so far are saved.")
        sys.exit(143)


def main_s1() -> None:
    _main("s1")


def main_llm() -> None:
    _main("llm")


if __name__ == "__main__":
    if len(sys.argv) < 2 or sys.argv[1] not in ("s1", "llm"):
        sys.exit("usage: python bench.py {s1|llm} [options]")
    _main(sys.argv[1], sys.argv[2:])
