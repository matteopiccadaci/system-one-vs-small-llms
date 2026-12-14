"""Planning benchmark: can System One and the LLMs plan a request that needs two or three tools in a row?

Each request is a sentence such as "Go towards the backpack, then go right." The model plans the whole sequence of
tools (see `plan_agents.py`); nothing is run, no robot, camera or ROS is needed, only Ollama with ONE model installed
(System One or an LLM: the runner asks Ollama which). The tools shown to the model are the ones of the real ROS MCP
server, saved in `bench_data/tool_specs.json` (`tool_snapshot.py`), in the same levels as the single-choice
benchmark: L1, L2, L3, L4, all (36 tools); every level also holds the tools the queries need.

    python bench_plan.py                                  # every plan query, 5 tool levels, 3 repetitions
    python bench_plan.py --queries go_then_right -n 2 --tool-set L1 all
    python bench_plan.py --resume runs/<folder>           # continue an interrupted run (same arguments)

A run is a folder `runs/<date>_<s1|llm>_<model>/` with `plans.csv` (one row per request), `tegrastats.log` and
`run.json`, read by the same analysis as the single-choice benchmark (`analysis/bench_analyze.py`,
`analysis/bench_report_simple.py`): the columns have the same names, `selected_tool` and `expected_tool` hold plans
(`a>b`). Shorter than the single-choice runs on purpose: no determinism check and no extended queries.
"""

from __future__ import annotations

import argparse
import asyncio
import csv
import json
import os
import signal
import socket
import sys
from collections import Counter
from collections.abc import Awaitable, Callable, Mapping, Sequence
from datetime import datetime
from pathlib import Path
from time import perf_counter
from types import SimpleNamespace
from typing import Any

from rich.console import Console
from rich.table import Table

from bench import (
    Job,
    build_sweep_schedule,
    build_tool_sets,
    command_output,
    fingerprint,
    make_cooldown,
    make_order_seed,
    ollama_options,
    order_hash,
    read_done,
    repair_run_files,
    safe_version,
    sanitize,
    tool_sets_metadata,
    tools_fingerprint,
    wait_for_clock,
)
from main import create_client, memory_margin, prepare_model
from memory import DEFAULT_MARGIN_MB, available_mb
from mock_tools import MockTools
from ollama_api import SYSTEM_ONE, UNKNOWN, OllamaClient, OllamaError
from plan_agents import DEFAULT_MAX_STEPS, LLMPlanner, PlanReply, SystemOnePlanner
from plan_prompts import PLAN_LLM_SYSTEM_PROMPT, PLAN_S1_INSTRUCTIONS, PLAN_S1_NO_TOOL_DESCRIPTION
from plan_queries import (
    PlanQuery,
    classify_plan,
    evaluate_plan,
    load_plan_queries,
    required_plan_tools,
    select_plan_queries,
)
from queries import resolve_langs
from tegrastats import TegrastatsRecorder
from tool_snapshot import load_tool_specs
from tools import TOOL_ORDERS
from toolsets import ToolSet, load_toolset_config

HERE = Path(__file__).resolve().parent
LABELS = {"s1": "System One", "llm": "LLM"}
DEFAULT_TOOL_SETS = ("L1", "L2", "L3", "L4", "all")
# The 36 tools need about 3.7k tokens; a smaller context cuts the prompt without telling.
DEFAULT_NUM_CTX = 8192

# The names of the single-choice benchmark where the meaning is the same, so that its analysis reads these runs.
CSV_FIELDS = [
    "index",  # repetition, counted per (query, tool set)
    "started_at",
    "ended_at",
    "latency_ms",  # the whole plan, measured by the runner
    "error",
    "response_preview",  # LLM: what the model said when it stopped
    "backend",
    "model",
    "query",
    "query_text",
    "query_lang",
    "expected_tool",  # the expected plan, `a>b` (`a+b`: either tool is right for that step)
    "selected_tool",  # the plan the model made, `a>b` (empty: no tool)
    "steps_expected",
    "steps_made",
    "steps_matched",  # expected steps met (tool and arguments)
    "steps_extra",  # steps beyond the expected number
    "steps_missing",
    "steps_repeated",  # steps identical (tool and arguments) to an earlier one
    "tools_ok",  # the right tools in the right number, arguments aside
    "args_ok",
    "first_ok",  # the first step is a right one
    "error_class",
    "stop_reason",  # stopped (the model said it had finished) or max_steps
    "confidence",  # System One: the least confident choice of the plan
    "first_option",
    "tool_set",
    "tools_count",
    "tools_chars",
    "tools_fingerprint",
    "order_hash",
    "first_step_s",  # until the first step was known
    "stop_s",  # the call that ended the plan (the model's last word)
    "model_calls",
    "input_tokens",
    "output_tokens",
    "selection_input_tokens",  # prompt of the first model call
    "ctx_fill",  # selection_input_tokens / num_ctx
    "model_s",
    "load_s",
    "steps_json",
    "note",
    "pass",  # exactly the expected steps (tools in order, arguments right); the last column, as in the first benchmark
]


def flag(value: bool | None) -> str:
    return "" if value is None else ("T" if value else "F")


def num(value: float | None, digits: int = 3) -> str:
    return "" if value is None else f"{value:.{digits}f}"


def make_row(
    *,
    index: int,
    query: PlanQuery,
    backend: str,
    model: str,
    reply: PlanReply | None,
    error: str,
    started: datetime,
    ended: datetime,
    latency_s: float,
    tool_set: ToolSet | None,
    tools_fp: str = "",
    known_tools: set[str] | None = None,
    num_ctx: int | None = None,
    strict_args: bool = False,
) -> dict[str, str]:
    steps = reply.steps if reply is not None else []
    evaluation = evaluate_plan(query, steps, strict_args)
    exposed = set(tool_set.names) if tool_set is not None else None
    error_class = (
        "request_failed"
        if reply is None
        else classify_plan(query, steps, exposed=exposed, known=known_tools, strict_args=strict_args)
    )
    usage = reply.usage if reply is not None else None
    timings = reply.timings if reply is not None else {}
    selection_tokens = usage.first_input_tokens if usage else 0
    confidences = [s.confidence for s in steps if s.confidence is not None]
    return {
        "index": str(index),
        "started_at": started.isoformat(timespec="milliseconds"),
        "ended_at": ended.isoformat(timespec="milliseconds"),
        "latency_ms": f"{latency_s * 1000:.3f}",
        "error": error,
        "response_preview": (reply.text if reply is not None else "").replace("\n", " ").strip()[:300],
        "backend": backend,
        "model": model,
        "query": query.id,
        "query_text": query.text,
        "query_lang": query.lang,
        "expected_tool": query.expected,
        "selected_tool": ">".join(step.tool for step in steps),
        "steps_expected": str(evaluation.expected),
        "steps_made": str(evaluation.made),
        "steps_matched": str(evaluation.matched),
        "steps_extra": str(evaluation.extra),
        "steps_missing": str(evaluation.missing),
        "steps_repeated": str(evaluation.repeated),
        "tools_ok": flag(evaluation.tools_ok and reply is not None),
        "args_ok": flag(evaluation.args_ok),
        "first_ok": flag(evaluation.first_ok),
        "error_class": error_class,
        "stop_reason": reply.stop_reason if reply is not None else "",
        "confidence": num(min(confidences), 4) if confidences else "",
        "first_option": reply.first_option if reply is not None else "",
        "tool_set": tool_set.label if tool_set is not None else "",
        "tools_count": str(tool_set.count) if tool_set is not None else "",
        "tools_chars": str(tool_set.chars) if tool_set is not None else "",
        "tools_fingerprint": tools_fp,
        "order_hash": order_hash(reply.options) if reply is not None and reply.options else "",
        "first_step_s": num(timings.get("first_s")),
        "stop_s": num(timings.get("stop_s")),
        "model_calls": str(reply.model_calls) if reply is not None else "",
        "input_tokens": str(usage.input_tokens) if usage else "",
        "output_tokens": str(usage.output_tokens) if usage else "",
        "selection_input_tokens": str(selection_tokens) if selection_tokens else "",
        "ctx_fill": num(selection_tokens / num_ctx, 3) if selection_tokens and num_ctx else "",
        "model_s": num(usage.model_s) if usage and usage.model_s else "",
        "load_s": num(usage.load_s) if usage and usage.load_s else "",
        "steps_json": json.dumps(
            [
                {
                    "tool": s.tool,
                    "arguments": s.arguments,
                    **({"confidence": round(s.confidence, 4)} if s.confidence is not None else {}),
                    **({"seconds": round(s.seconds, 3)} if s.seconds else {}),
                    **({"note": s.note} if s.note else {}),
                }
                for s in steps
            ],
            ensure_ascii=False,
        ),
        "note": (reply.note if reply is not None else "").replace("\n", " "),
        "pass": "T" if evaluation.passed and reply is not None else "F",
    }


class PlanWriter:
    """`plans.csv`, written row by row so that an interrupted run keeps what it measured."""

    def __init__(self, folder: Path, append: bool = False) -> None:
        folder.mkdir(parents=True, exist_ok=True)
        path = folder / "plans.csv"
        continuing = append and path.exists() and path.stat().st_size > 0
        self._handle = open(path, "a" if continuing else "w", newline="", encoding="utf-8")  # noqa: SIM115
        self._writer = csv.DictWriter(self._handle, fieldnames=CSV_FIELDS)
        if not continuing:
            self._writer.writeheader()
            self._handle.flush()

    def write(self, row: dict[str, str]) -> None:
        self._writer.writerow(row)
        self._handle.flush()

    def close(self) -> None:
        self._handle.close()


# --------------------------------------------------------------------------------------
# The measurement loop (free of I/O details so that it can be tested with fakes)
# --------------------------------------------------------------------------------------


async def run_plan_requests(
    schedule: Sequence[Job],
    *,
    backend: str,
    model: str,
    writer: PlanWriter,
    queries: Mapping[str, PlanQuery],
    planner_for: Callable[[ToolSet], Any],
    delay_s: float = 0.0,
    sleep: Callable[[float], Awaitable[None]] = asyncio.sleep,
    before_request: Callable[[], Awaitable[None]] | None = None,
    on_row: Callable[[int, int, dict[str, str]], None] | None = None,
    now: Callable[[], datetime] = datetime.now,
    order_seed: Callable[[Job], int | None] | None = None,
    tools_fingerprints: Mapping[str, str] | None = None,
    known_tools: set[str] | None = None,
    num_ctx: int | None = None,
    strict_args: bool = False,
    max_consecutive_failures: int = 0,
    stopped: dict[str, Any] | None = None,
) -> list[dict[str, str]]:
    """Run the schedule. `max_consecutive_failures` (0 = never): after that many failed plans in a row (the model
    does not answer: killed for lack of memory, not loaded, timed out) the run stops early; the rows measured are
    kept and `stopped`, if given, says why and where."""
    rows: list[dict[str, str]] = []
    failures_in_a_row = 0
    for position, job in enumerate(schedule, start=1):
        if before_request is not None:
            await before_request()
        query = queries[job.query]
        kwargs: dict[str, Any] = {}
        if order_seed is not None:
            seed = order_seed(job)
            if seed is not None:
                kwargs["order_seed"] = seed
        started = now()
        t0 = perf_counter()
        reply: PlanReply | None = None
        error = ""
        try:
            reply = await planner_for(job.tool_set).plan(query.text, **kwargs)
        except OllamaError as e:
            error = str(e)
        except Exception as e:  # never lose a run to one bad request
            error = f"{type(e).__name__}: {e}"
        latency_s = perf_counter() - t0
        row = make_row(
            index=job.index,
            query=query,
            backend=backend,
            model=model,
            reply=reply,
            error=error,
            started=started,
            ended=now(),
            latency_s=latency_s,
            tool_set=job.tool_set,
            tools_fp=(tools_fingerprints or {}).get(job.set_label, ""),
            known_tools=known_tools,
            num_ctx=num_ctx,
            strict_args=strict_args,
        )
        writer.write(row)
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


# --------------------------------------------------------------------------------------
# Summary printed at the end of a run (the full analysis is in analysis/)
# --------------------------------------------------------------------------------------


def _mean(values: list[float]) -> float | None:
    return sum(values) / len(values) if values else None


def _floats(rows: Sequence[Mapping[str, str]], column: str) -> list[float]:
    values = []
    for row in rows:
        try:
            values.append(float(row[column]))
        except (KeyError, TypeError, ValueError):
            pass
    return values


def summarize_rows(rows: Sequence[Mapping[str, str]]) -> dict[str, Any]:
    """Per tool set (from few tools to many), per query and in all: how many plans were right, how the others failed."""

    def stats(group: Sequence[Mapping[str, str]]) -> dict[str, Any]:
        n = len(group)
        latency = _mean(_floats(group, "latency_ms"))
        return {
            "n": n,
            "passed_pct": 100.0 * sum(r["pass"] == "T" for r in group) / n,
            "first_ok_pct": 100.0 * sum(r["first_ok"] == "T" for r in group) / n,
            "tools_ok_pct": 100.0 * sum(r["tools_ok"] == "T" for r in group) / n,
            "steps_made_mean": _mean(_floats(group, "steps_made")),
            "latency_s_mean": None if latency is None else latency / 1000,
            "input_tokens_mean": _mean(_floats(group, "input_tokens")),
            "errors": dict(Counter(r["error_class"] for r in group if r["error_class"] != "ok")),
        }

    if not rows:
        return {"all": {"n": 0}, "tool_sets": {}, "queries": {}}

    def order(label: str, group: Sequence[Mapping[str, str]]) -> tuple[float, str]:
        counts = _floats(group, "tools_count")
        return (counts[0] if counts else float("inf"), label)

    by_set: dict[str, list[Mapping[str, str]]] = {}
    by_query: dict[str, list[Mapping[str, str]]] = {}
    for row in rows:
        by_set.setdefault(row["tool_set"], []).append(row)
        by_query.setdefault(row["query"], []).append(row)
    ordered_sets = sorted(by_set, key=lambda label: order(label, by_set[label]))
    return {
        "all": stats(rows),
        "tool_sets": {label: stats(by_set[label]) for label in ordered_sets},
        "queries": {query: stats(group) for query, group in by_query.items()},
    }


def _pct(value: float | None) -> str:
    return "-" if value is None else f"{value:.0f} %"


def _sec(value: float | None) -> str:
    return "-" if value is None else f"{value:.1f}"


def print_summary(console: Console, rows: Sequence[Mapping[str, str]]) -> dict[str, Any]:
    summary = summarize_rows(rows)
    if not rows:
        console.print("No request measured.")
        return summary
    table = Table(title="Plans")
    for column in ("tool set", "n", "plan right", "first step right", "steps made", "latency (s)", "errors"):
        table.add_column(column, justify="left" if column in ("tool set", "errors") else "right")
    groups = [*summary["tool_sets"].items(), ("TOTAL", summary["all"])]
    for label, s in groups:
        errors = ", ".join(f"{k} {v}" for k, v in sorted(s["errors"].items(), key=lambda kv: -kv[1]))
        table.add_row(
            label,
            str(s["n"]),
            _pct(s["passed_pct"]),
            _pct(s["first_ok_pct"]),
            "-" if s["steps_made_mean"] is None else f"{s['steps_made_mean']:.1f}",
            _sec(s["latency_s_mean"]),
            errors or "-",
        )
    console.print(table)
    return summary


def print_progress(console: Console, started: float | None = None):
    clock = started if started is not None else perf_counter()

    def show(position: int, total: int, row: Mapping[str, str]) -> None:
        elapsed = perf_counter() - clock
        eta = elapsed / position * (total - position)
        verdict = "ok" if row["pass"] == "T" else row["error_class"]
        console.print(
            f"{position:>4}/{total}  {row['query']:<20} {row['tool_set']:<4} "
            f"plan {row['selected_tool'] or '-'}  [{verdict}]  {float(row['latency_ms'] or 0) / 1000:.1f} s  "
            f"(about {eta / 60:.0f} min to go)",
            highlight=False,
        )

    return show


# --------------------------------------------------------------------------------------
# Command line
# --------------------------------------------------------------------------------------


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    env = os.environ.get
    parser = argparse.ArgumentParser(
        prog="bench_plan",
        description="Planning benchmark: System One and LLMs asked for a sequence of tools (nothing is run)",
    )
    parser.add_argument("--ollama-host", default=env("OLLAMA_HOST", "http://127.0.0.1:11434"))
    parser.add_argument(
        "--backend",
        choices=("auto", "s1", "llm"),
        default="auto",
        help="Kind of the model installed in Ollama (default: auto, Ollama is asked)",
    )
    queries = parser.add_argument_group("queries")
    queries.add_argument(
        "--queries", nargs="+", metavar="ID", help="Query ids to run (default: all the plan ones)"
    )
    queries.add_argument(
        "--query-tags", nargs="+", metavar="TAG", help="Run the queries with one of these tags"
    )
    queries.add_argument(
        "--query-lang",
        nargs="+",
        metavar="LANG",
        help="Languages of the queries chosen by tag (default: en; 'all' for every language)",
    )
    queries.add_argument(
        "--queries-file", help="JSON file with the queries (default: bench_data/plan_queries.json)"
    )
    parser.add_argument(
        "--tool-specs",
        help="JSON file with the tools of the MCP server (default: bench_data/tool_specs.json)",
    )
    parser.add_argument(
        "--toolsets-file", help="JSON file with tiers and families (default: bench_data/toolsets.json)"
    )
    parser.add_argument(
        "--tool-set",
        nargs="+",
        default=list(DEFAULT_TOOL_SETS),
        metavar="LEVEL",
        help="Tool levels to run: L1 L2 L3 L4 all (default: all of them)",
    )
    parser.add_argument("-n", "--n", type=int, default=3, help="Requests per query and tool set (default: 3)")
    parser.add_argument(
        "--max-steps", type=int, default=DEFAULT_MAX_STEPS, help="Most steps of a plan (default: 5)"
    )
    parser.add_argument(
        "--tool-order",
        choices=TOOL_ORDERS,
        default="shuffle",
        help="Order in which the model sees the tools (default: shuffle, a new order for every request)",
    )
    parser.add_argument(
        "--seed", type=int, default=0, help="Seed of the schedule and of the tool orders (default: 0)"
    )
    parser.add_argument(
        "--order",
        choices=("blocks", "interleaved"),
        default="interleaved",
        help="blocks: one tool set after the other; interleaved: all mixed, with --seed (default)",
    )
    parser.add_argument(
        "--delay",
        type=float,
        default=5.0,
        help="Seconds between requests, so that the board settles (default: 5, as the first benchmark)",
    )
    parser.add_argument(
        "--strict-args", action="store_true", help="An object word the tool resolves (human) is not enough"
    )
    parser.add_argument("--no-warmup", action="store_true", help="Do not send an unmeasured request first")
    parser.add_argument(
        "--resume", metavar="RUN_FOLDER", help="Continue an interrupted run (same arguments) in its folder"
    )
    parser.add_argument("--out", default=str(HERE / "runs"), help="Folder for the runs (default: ./runs)")
    parser.add_argument("--note", default="", help="Free text saved in run.json")
    parser.add_argument(
        "--no-memory-check", action="store_true", help="Do not refuse a model that may not fit in memory"
    )
    parser.add_argument("--memory-margin-mb", type=float, default=DEFAULT_MARGIN_MB)
    parser.add_argument(
        "--check-model",
        action="store_true",
        help="Only check that Ollama has one model that suits, then exit",
    )
    board = parser.add_argument_group("board load (tegrastats)")
    board.add_argument(
        "--no-tegrastats",
        action="store_true",
        help="Do not record tegrastats (no board load in the report). Without it, a run that cannot record stops",
    )
    board.add_argument(
        "--baseline-seconds",
        type=float,
        default=30.0,
        help="Idle time recorded before the first request, to compare the load with (default: 30)",
    )
    board.add_argument(
        "--tegrastats-interval", type=int, default=1000, help="Milliseconds between samples (default: 1000)"
    )
    board.add_argument("--tegrastats-cmd", default="tegrastats", help=argparse.SUPPRESS)
    board.add_argument(
        "--max-temp",
        type=float,
        default=None,
        help="Wait before a request while tj is above this temperature (C); default: no wait",
    )
    parser.add_argument(
        "--max-consecutive-failures",
        type=int,
        default=0,
        metavar="N",
        help="Stop the run early after N failed plans in a row (the model does not answer: killed for lack of "
        "memory, not loaded, timed out). The rows measured are kept and run.json says so (stopped_early); the run "
        "counts as complete, so it is not resumed. 0 (default) = never",
    )
    options = parser.add_argument_group("Ollama options (LLM only)")
    options.add_argument(
        "--num-ctx",
        type=int,
        default=DEFAULT_NUM_CTX,
        help=f"Context size in tokens (default: {DEFAULT_NUM_CTX}; 0: Ollama's own)",
    )
    options.add_argument("--temperature", type=float)
    options.add_argument("--model-seed", type=int, help="Sampling seed of the model")
    options.add_argument(
        "--num-predict",
        type=int,
        help="Most tokens per answer, thinking included (a model cut there has no tool call). Default: no limit",
    )
    options.add_argument(
        "--request-timeout",
        type=float,
        default=None,
        help="Seconds to wait for ONE model answer before the request counts as failed (default: 300)",
    )
    args = parser.parse_args(argv)
    if args.num_ctx == 0:
        args.num_ctx = None
    return args


# --------------------------------------------------------------------------------------
# Metadata and run
# --------------------------------------------------------------------------------------


def prompts_fingerprint() -> str:
    return fingerprint(
        {
            "s1_instructions": PLAN_S1_INSTRUCTIONS,
            "s1_no_tool": PLAN_S1_NO_TOOL_DESCRIPTION,
            "llm_system": PLAN_LLM_SYSTEM_PROMPT,
        }
    )


def schedule_fingerprint(jobs: Sequence[Job], args: argparse.Namespace, sets: Sequence[ToolSet]) -> str:
    return fingerprint(
        {
            "jobs": [job.key for job in jobs],
            "sets": {s.label: s.names for s in sets},
            "n": args.n,
            "order": args.order,
            "seed": args.seed,
            "tool_order": args.tool_order,
            "max_steps": args.max_steps,
        }
    )


async def detect_backend(host: str) -> str:
    """`s1` or `llm`, depending on the model installed in Ollama."""
    probe = OllamaClient(host=host)
    try:
        await probe.resolve_model()
        kind, detail = await probe.classify()
    finally:
        await probe.aclose()
    if kind == UNKNOWN:
        raise OllamaError(
            f"Could not tell what kind of model is installed ({detail}): give --backend s1 or llm."
        )
    return "s1" if kind == SYSTEM_ONE else "llm"


async def collect_metadata(
    args: argparse.Namespace,
    backend: str,
    client: OllamaClient,
    specs: Sequence[Any],
    chosen: Sequence[PlanQuery],
    options: dict[str, Any] | None,
) -> dict[str, Any]:
    return {
        "kind": "planning",
        "backend": backend,
        "model": client.model,
        "model_digest": client.model_info.get("digest", ""),
        "model_size_bytes": client.model_info.get("size", ""),
        "ollama_version": await client.version(),
        "ollama_host": args.ollama_host,
        "ollama_options": options,
        "request_timeout_s": getattr(client, "timeout", None) if backend == "llm" else None,
        "max_consecutive_failures": getattr(args, "max_consecutive_failures", 0),
        "ollama_runtime": await client.runtime_info(),
        "hostname": socket.gethostname(),
        "queries": {q.id: q.text for q in chosen},
        "queries_spec": [q.as_dict() for q in chosen],
        "queries_fingerprint": fingerprint([q.as_dict() for q in chosen]),
        "required_tools": required_plan_tools(chosen),
        "n": args.n,
        "max_steps": args.max_steps,
        "delay_s": args.delay,
        "order": args.order,
        "seed": args.seed,
        "tool_order": args.tool_order,
        "strict_args": args.strict_args,
        "executes_tools": False,
        "warmup": not args.no_warmup,
        "tools": {"count": len(specs), "fingerprint": tools_fingerprint(specs)},
        "prompts_fingerprint": prompts_fingerprint(),
        "prompts": {
            "s1_instructions": PLAN_S1_INSTRUCTIONS,
            "s1_no_tool": PLAN_S1_NO_TOOL_DESCRIPTION,
            "llm_system": PLAN_LLM_SYSTEM_PROMPT,
        },
        "nvpmodel": command_output("nvpmodel", "-q"),
        "memory_available_mb_at_start": round(available_mb() or 0) or None,
        "note": args.note,
        "versions": {"python": sys.version.split()[0], "httpx": safe_version("httpx")},
    }


async def run(args: argparse.Namespace) -> int:
    console = Console()
    try:
        chosen = select_plan_queries(
            load_plan_queries(args.queries_file),
            args.queries,
            args.query_tags,
            resolve_langs(args.query_lang),
        )
        specs = load_tool_specs(args.tool_specs)
        config = load_toolset_config(args.toolsets_file)
    except (OSError, ValueError) as e:  # json.JSONDecodeError is a ValueError
        console.print(f"[bold red]{e}[/bold red]")
        return 1
    if len(chosen) > 10:
        console.print(
            f"[yellow]{len(chosen)} queries: the plan was meant for 10 at most (slow on an LLM).[/yellow]"
        )
    queries = {q.id: q for q in chosen}
    resume_folder = Path(args.resume).expanduser() if args.resume else None
    if resume_folder is not None and not (resume_folder / "run.json").is_file():
        console.print(f"[bold red]{resume_folder} is not a run folder (no run.json).[/bold red]")
        return 1

    try:
        backend = args.backend if args.backend != "auto" else await detect_backend(args.ollama_host)
    except OllamaError as e:
        console.print(f"[bold red]{e}[/bold red]")
        return 1
    options = ollama_options(args) if backend == "llm" else None
    args.ollama_options = options
    try:
        sets, notes = build_tool_sets(
            SimpleNamespace(tool_set=args.tool_set, tool_count=None, distractor_seeds=[]),
            backend,
            specs,
            required_plan_tools(chosen),
            config,
        )
    except ValueError as e:
        console.print(f"[bold red]{e}[/bold red]")
        return 1
    for note in notes:
        console.print(f"[yellow]{note}[/yellow]")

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
            if meta.get("ollama_options") != options:
                console.print(
                    "[bold red]The Ollama options differ from the ones of the run being resumed: "
                    f"{meta.get('ollama_options')}.[/bold red]"
                )
                return 1

        def save_meta() -> None:
            """run.json as it is now, written aside and renamed (a power cut must not leave half a file)."""
            meta["requests"] = len(read_done(folder))
            folder.mkdir(parents=True, exist_ok=True)
            temporary = folder / "run.json.tmp"
            temporary.write_text(
                json.dumps(meta, indent=2, ensure_ascii=False, default=str), encoding="utf-8"
            )
            os.replace(temporary, folder / "run.json")

        known = {s.name for s in specs}
        mock = MockTools()
        planners: dict[str, Any] = {}

        def planner_for(tool_set: ToolSet):
            if tool_set.label not in planners:
                if backend == "s1":
                    planners[tool_set.label] = SystemOnePlanner(
                        client,  # type: ignore[arg-type]
                        mock,
                        list(tool_set.specs),
                        tool_order=args.tool_order,
                        seed=args.seed,
                        max_steps=args.max_steps,
                        planner_tools=known,
                    )
                else:
                    planners[tool_set.label] = LLMPlanner(
                        client,  # type: ignore[arg-type]
                        mock,
                        list(tool_set.specs),
                        tool_order=args.tool_order,
                        seed=args.seed,
                        max_steps=args.max_steps,
                    )
            return planners[tool_set.label]

        jobs = build_sweep_schedule([q.id for q in chosen], sets, args.n, args.order, args.seed)
        schedule_id = schedule_fingerprint(jobs, args, sets)
        if resuming:
            if (meta.get("schedule") or {}).get("fingerprint") != schedule_id:
                console.print(
                    "[bold red]These arguments do not make the schedule of the run being resumed "
                    "(queries, tool sets, -n, --order, --seed, --tool-order or --max-steps differ).[/bold red]"
                )
                return 1
            done = read_done(folder)
            todo = [job for job in jobs if job.key not in done]
            console.print(f"Resuming {folder.name}: {len(jobs) - len(todo)} done, {len(todo)} to go.")
        else:
            meta.update(await collect_metadata(args, backend, client, specs, chosen, options))
            meta["tool_sets"] = tool_sets_metadata(sets)
            meta["schedule"] = {"requests": len(jobs), "fingerprint": schedule_id}
            todo = jobs
        runtime = meta.get("ollama_runtime") or {}
        num_ctx = (options or {}).get("num_ctx") or runtime.get("loaded_context_length")

        recorder = TegrastatsRecorder(
            folder / "tegrastats.log", args.tegrastats_interval, args.tegrastats_cmd, append=resuming
        )
        writer: PlanWriter | None = None
        rows: list[dict[str, str]] = []
        try:
            meta["clock"] = await wait_for_clock(console)
            meta["tegrastats"] = {"interval_ms": args.tegrastats_interval, "log": "tegrastats.log"}
            if not args.no_tegrastats:
                recorder.start()
                if not recorder.status.startswith("recording"):
                    meta["tegrastats"]["status"] = recorder.status
                    console.print(
                        f"[bold red]tegrastats: {recorder.status}. The report needs it for the board load: fix "
                        "it, or give --no-tegrastats to measure the plans alone.[/bold red]"
                    )
                    return 1
            meta["tegrastats"]["status"] = "disabled" if args.no_tegrastats else recorder.status
            save_meta()  # from here on the run can be resumed, whatever happens to the process
            recording = recorder.status.startswith("recording")
            console.print(
                f"Run folder: {folder}\n{LABELS[backend]} model '{client.model}': {len(todo)} request(s) = "
                f"{len(sets)} tool set(s) x {len(chosen)} query(ies) x {args.n}; nothing is run on the robot. "
                f"tegrastats: {meta['tegrastats']['status']}."
            )
            if args.baseline_seconds > 0 and not resuming and recording:  # an idle baseline needs tegrastats
                console.print(f"Recording {args.baseline_seconds:.0f} s of idle baseline...")
                meta["baseline"] = {"start": datetime.now().isoformat(timespec="seconds")}
                await asyncio.sleep(args.baseline_seconds)
                meta["baseline"]["end"] = datetime.now().isoformat(timespec="seconds")
                save_meta()

            if todo and not args.no_warmup and not resuming:
                console.print("Warm-up request (not measured)...")
                try:
                    await planner_for(todo[0].tool_set).plan(queries[todo[0].query].text)
                except Exception as e:
                    console.print(f"[yellow]warm-up failed: {e}[/yellow]")
                await asyncio.sleep(args.delay)

            writer = PlanWriter(folder, append=resuming)
            meta["measurement_start"] = datetime.now().isoformat(timespec="seconds")
            save_meta()
            stopped: dict[str, Any] = {}
            rows = await run_plan_requests(
                todo,
                backend=backend,
                model=client.model or "",
                writer=writer,
                queries=queries,
                planner_for=planner_for,
                delay_s=args.delay,
                before_request=make_cooldown(recorder, args.max_temp),
                on_row=print_progress(console),
                order_seed=make_order_seed(args.seed) if args.tool_order == "shuffle" else None,
                tools_fingerprints={s.label: tools_fingerprint(s.specs) for s in sets},
                known_tools=known,
                num_ctx=num_ctx,
                strict_args=args.strict_args,
                max_consecutive_failures=getattr(args, "max_consecutive_failures", 0),
                stopped=stopped,
            )
            if stopped:
                meta["stopped_early"] = stopped
                console.print(
                    f"[bold yellow]Stopped early: {stopped['failures']} failed plans in a row "
                    f"(after plan {stopped['after_request']} of {stopped['of']}). The rows measured are kept; "
                    "the run counts as complete.[/bold yellow]"
                )
            meta["completed"] = True
        finally:
            recorder.stop()
            if writer is not None:
                writer.close()
            meta["finished_at"] = datetime.now().isoformat(timespec="seconds")
            meta["tegrastats_lines"] = recorder.lines + (meta.get("tegrastats_lines", 0) if resuming else 0)
            save_meta()  # also after an interruption: `requests` is what is on disk
        every_row = _read_rows(folder / "plans.csv") if resuming else rows
        meta["summary"] = print_summary(console, every_row)
        save_meta()
        console.print(f"Saved in {folder}")
        return 0
    finally:
        await client.aclose()


def _read_rows(path: Path) -> list[dict[str, str]]:
    with open(path, newline="", encoding="utf-8") as handle:
        return list(csv.DictReader(handle))


async def run_guarded(args: argparse.Namespace) -> int:
    """`run`, but a lost connection (SIGHUP) or a `kill` (SIGTERM) end it the way Ctrl+C does: the rows measured so
    far are kept and run.json is written, so that the run can be resumed."""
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
        return await run(args)
    finally:
        for number in installed:
            loop.remove_signal_handler(number)


def main(argv: list[str] | None = None) -> None:
    try:
        sys.exit(asyncio.run(run_guarded(parse_args(argv))))
    except KeyboardInterrupt:
        print("\nInterrupted: the rows measured so far are saved.")
        sys.exit(130)
    except asyncio.CancelledError:  # SIGTERM or SIGHUP (see run_guarded)
        print("\nStopped by a signal (lost connection or kill): the rows measured so far are saved.")
        sys.exit(143)


if __name__ == "__main__":
    main()
