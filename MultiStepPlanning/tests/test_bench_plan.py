"""The planning runner: rows, summary, a whole run with fake models, tegrastats, interruption and resume, the tool
files."""

from __future__ import annotations

import csv
import json
import stat
from datetime import datetime
from pathlib import Path
from types import SimpleNamespace

import pytest

import bench_plan
from bench import build_tool_sets
from common import NO_TOOL, Usage
from ollama_api import OllamaError
from plan_agents import PlannedStep, PlanReply
from plan_queries import load_plan_queries
from systemone import ChoiceAnswer
from tool_snapshot import load_tool_specs, spec_from_dict, spec_to_dict, write_snapshot
from toolsets import ToolSet, load_toolset_config

REQUEST_OK = "go_to_detected_object>move_robot"


# ---------------------------------------------------------------- a model that plans "go to X, then go right"


class FakeClient:
    """One fake for both kinds of model: it plans the first query (go to the backpack, then right) every time."""

    def __init__(self, interrupt_after_plans: int | None = None, *, wrong: bool = False) -> None:
        self.model = "fake:1b"
        self.model_info = {"digest": "abc123", "size": 1000}
        self.timeout = 300.0
        self.interrupt_after_plans = interrupt_after_plans
        self.wrong = wrong  # stops after the first step
        self.plans = 0
        self.closed = False
        self.questions: list[str] = []

    async def aclose(self):
        self.closed = True

    async def version(self):
        return "0.0-test"

    async def runtime_info(self):
        return {"parameters": "", "context_length_max": None, "loaded_context_length": None}

    def pop_usage(self):
        return Usage(input_tokens=50, output_tokens=5, calls=1, first_input_tokens=50)

    def _next_plan(self):
        self.plans += 1
        if self.interrupt_after_plans is not None and self.plans > self.interrupt_after_plans:
            raise KeyboardInterrupt

    # System One
    async def choose(self, state, instructions, criteria):
        self.questions.append(state)
        done = state.count("\n") - 1 if "Actions already done" in state else 0  # lines of the list of actions
        if done == 0:
            self._next_plan()
        choice = ["go_to_detected_object", "move_robot", NO_TOOL][min(done, 2)]
        if self.wrong and done >= 1:
            choice = NO_TOOL  # stops after the first step
        return ChoiceAnswer(choice, 0.9, {choice: 0.9})

    async def choose_many(self, state, questions):
        values = {"target_object": "backpack", "direction": "right"}
        return {name: ChoiceAnswer(values[name], 0.8, {values[name]: 0.8}) for name in questions}

    # LLM
    async def chat(self, messages, tools=None):
        results = sum(1 for m in messages if m["role"] == "tool")
        if results == 0:
            self._next_plan()
            return {
                "role": "assistant",
                "content": "",
                "tool_calls": [call("go_to_detected_object", target_object="backpack")],
            }
        if results == 1 and not self.wrong:
            return {"role": "assistant", "content": "", "tool_calls": [call("move_robot", direction="right")]}
        return {"role": "assistant", "content": "All done."}


def call(name, **arguments):
    return {"function": {"name": name, "arguments": arguments}}


@pytest.fixture
def patched(monkeypatch):
    """`run` talks to the fake client and checks nothing about the model."""
    holder = SimpleNamespace(client=FakeClient())
    monkeypatch.setattr(bench_plan, "create_client", lambda args, backend: holder.client)

    async def prepare(client, backend, console, margin):
        return None

    monkeypatch.setattr(bench_plan, "prepare_model", prepare)
    return holder


def arguments(tmp_path: Path, *extra: str, backend: str = "s1", tegrastats: bool = False):
    """The first query only (the fake plans it right), two levels, two repetitions, no pauses."""
    board = [] if tegrastats else ["--no-tegrastats"]
    return bench_plan.parse_args(
        [
            "--backend", backend, "--out", str(tmp_path), "--queries", "go_then_right", "--tool-set", "L1", "L2",
            "-n", "2", "--delay", "0", "--no-warmup", "--no-memory-check", *board, *extra,
        ]
    )  # fmt: skip


def fake_tegrastats(folder: Path) -> Path:
    """A command that prints a tegrastats line every 0.1 s, as the Jetson's does every second."""
    script = folder / "fake-tegrastats"
    script.write_text(
        "#!/bin/bash\nwhile true; do\n"
        "  echo \"$(date '+%m-%d-%Y %H:%M:%S') RAM 2100/7617MB (lfb 51x4MB) CPU [20%@729,30%@729] EMC_FREQ 3%@204 "
        'GR3D_FREQ 60%@[305] cpu@50C tj@58.5C VDD_IN 6000mW/6000mW VDD_CPU_GPU_CV 1200mW/1200mW"\n'
        "  sleep 0.1\ndone\n",
        encoding="utf-8",
    )
    script.chmod(script.stat().st_mode | stat.S_IEXEC)
    return script


def run_folder(tmp_path: Path) -> Path:
    [folder] = [p for p in tmp_path.iterdir() if p.is_dir()]
    return folder


def read_plans(folder: Path) -> list[dict[str, str]]:
    with open(folder / "plans.csv", newline="", encoding="utf-8") as handle:
        return list(csv.DictReader(handle))


# ---------------------------------------------------------------- a whole run


@pytest.mark.parametrize("backend", ["s1", "llm"])
async def test_a_run_plans_every_request_and_writes_the_csv_and_run_json(patched, tmp_path, backend):
    status = await bench_plan.run(arguments(tmp_path, backend=backend))
    assert status == 0 and patched.client.closed
    folder = run_folder(tmp_path)
    assert folder.name.endswith(f"_{backend}_fake-1b")
    rows = read_plans(folder)
    assert len(rows) == 4  # 2 tool sets x 1 query x 2 repetitions
    assert {r["tool_set"] for r in rows} == {"L1", "L2"} and {r["tools_count"] for r in rows} == {"5", "10"}
    for row in rows:
        assert (
            row["query"] == "go_then_right" and row["query_text"] == "Go towards the backpack, then go right."
        )
        assert row["selected_tool"] == REQUEST_OK and row["expected_tool"] == REQUEST_OK
        assert (row["pass"], row["tools_ok"], row["args_ok"], row["first_ok"]) == ("T", "T", "T", "T")
        assert (row["steps_made"], row["steps_expected"], row["steps_extra"], row["steps_missing"]) == (
            "2", "2", "0", "0",
        )  # fmt: skip
        assert row["error_class"] == "ok" and row["stop_reason"] == "stopped" and row["error"] == ""
        latency_s = float(row["latency_ms"]) / 1000
        assert (
            latency_s >= float(row["first_step_s"]) >= 0 and row["input_tokens"] == "50"
        )  # fakes are instant
        assert row["selection_input_tokens"] == "50"
        assert json.loads(row["steps_json"])[0]["arguments"] == {"target_object": "backpack"}
        assert row["first_option"] and len(row["order_hash"]) > 0
    meta = json.loads((folder / "run.json").read_text(encoding="utf-8"))
    assert meta["completed"] is True and meta["kind"] == "planning" and meta["executes_tools"] is False
    assert meta["backend"] == backend and meta["requests"] == 4 and meta["model_digest"] == "abc123"
    assert [s["count"] for s in meta["tool_sets"]] == [5, 10]
    assert meta["summary"]["all"]["passed_pct"] == 100.0 and meta["summary"]["all"]["n"] == 4
    assert meta["ollama_options"] == ({"num_ctx": 8192} if backend == "llm" else None)
    assert meta["queries_spec"][0]["steps"][1]["tools"] == ["move_robot"]
    assert meta["tegrastats"]["status"] == "disabled" and "baseline" not in meta


async def test_the_tool_order_is_shuffled_by_default_and_differs_between_requests(patched, tmp_path):
    await bench_plan.run(arguments(tmp_path, "--tool-set", "L2", "-n", "3"))
    rows = read_plans(run_folder(tmp_path))
    assert len({r["order_hash"] for r in rows}) == len(rows) == 3


async def test_a_model_that_stops_early_is_counted_as_too_short(patched, tmp_path):
    patched.client = FakeClient(wrong=True)
    await bench_plan.run(arguments(tmp_path, backend="llm"))
    rows = read_plans(run_folder(tmp_path))
    assert {r["error_class"] for r in rows} == {"too_short"} and {r["pass"] for r in rows} == {"F"}
    assert {r["first_ok"] for r in rows} == {"T"} and {r["steps_missing"] for r in rows} == {"1"}
    meta = json.loads((run_folder(tmp_path) / "run.json").read_text(encoding="utf-8"))
    assert meta["summary"]["all"]["errors"] == {"too_short": 4}
    assert meta["summary"]["all"]["first_ok_pct"] == 100.0 and meta["summary"]["all"]["passed_pct"] == 0.0


async def test_a_request_that_fails_is_a_row_with_the_error_and_the_run_goes_on(patched, tmp_path):
    async def broken(messages, tools=None):
        raise OllamaError("Chat request timed out")

    patched.client.chat = broken
    status = await bench_plan.run(arguments(tmp_path, "-n", "1", backend="llm"))
    rows = read_plans(run_folder(tmp_path))
    assert status == 0 and len(rows) == 2
    assert {r["error_class"] for r in rows} == {"request_failed"} and "timed out" in rows[0]["error"]
    assert {r["pass"] for r in rows} == {"F"}


async def test_the_model_is_warmed_up_once_unless_asked_not_to(patched, tmp_path):
    args = bench_plan.parse_args(
        [
            "--backend", "s1", "--out", str(tmp_path), "--queries", "go_then_right", "--tool-set", "L1",
            "-n", "1", "--delay", "0", "--no-memory-check", "--no-tegrastats",
        ]
    )  # fmt: skip
    await bench_plan.run(args)
    assert patched.client.plans == 2  # the warm-up and the one measured request
    assert len(read_plans(run_folder(tmp_path))) == 1


async def test_check_model_does_not_measure_anything(patched, tmp_path):
    status = await bench_plan.run(arguments(tmp_path, "--check-model"))
    assert status == 0 and list(tmp_path.iterdir()) == [] and patched.client.plans == 0


async def test_an_unknown_query_or_tool_set_is_refused_before_anything_runs(patched, tmp_path):
    assert await bench_plan.run(arguments(tmp_path, "--queries", "nope")) == 1
    assert await bench_plan.run(arguments(tmp_path, "--tool-set", "L9")) == 1
    assert patched.client.plans == 0 and list(tmp_path.iterdir()) == []


# ---------------------------------------------------------------- board load (tegrastats)


async def test_tegrastats_is_recorded_with_an_idle_baseline_before_the_requests(patched, tmp_path):
    script = fake_tegrastats(tmp_path)
    out = tmp_path / "runs"
    args = arguments(out, "--tegrastats-cmd", str(script), "--baseline-seconds", "0.5", tegrastats=True)
    assert await bench_plan.run(args) == 0
    folder = run_folder(out)
    meta = json.loads((folder / "run.json").read_text(encoding="utf-8"))
    assert meta["tegrastats"]["status"] == "recording" and meta["tegrastats_lines"] > 0  # as at the start
    assert meta["baseline"]["start"] <= meta["baseline"]["end"] <= meta["measurement_start"]
    lines = (folder / "tegrastats.log").read_text(encoding="utf-8").splitlines()
    assert lines and "VDD_IN 6000mW" in lines[0] and len(lines) == meta["tegrastats_lines"]


async def test_a_run_that_cannot_record_tegrastats_stops_unless_told_to_go_without(patched, tmp_path):
    args = arguments(tmp_path, "--tegrastats-cmd", str(tmp_path / "nope"), tegrastats=True)
    assert await bench_plan.run(args) == 1
    folder = run_folder(tmp_path)
    assert not (folder / "plans.csv").exists() and patched.client.plans == 0
    meta = json.loads((folder / "run.json").read_text(encoding="utf-8"))
    assert meta["tegrastats"]["status"].startswith("unavailable") and meta["completed"] is False


async def test_a_hot_board_is_waited_for_before_a_request(patched, tmp_path, monkeypatch):
    waited = []

    def cooldown(recorder, max_temp):
        async def wait():
            waited.append(max_temp)

        return wait

    monkeypatch.setattr(bench_plan, "make_cooldown", cooldown)
    assert await bench_plan.run(arguments(tmp_path, "--max-temp", "70")) == 0
    assert waited == [70.0] * 4  # before every measured request


# ---------------------------------------------------------------- interrupted and resumed


async def test_an_interrupted_run_is_resumed_without_repeating_or_losing_requests(patched, tmp_path):
    patched.client = FakeClient(interrupt_after_plans=2)
    with pytest.raises(KeyboardInterrupt):
        await bench_plan.run(arguments(tmp_path))
    folder = run_folder(tmp_path)
    assert len(read_plans(folder)) == 2
    meta = json.loads((folder / "run.json").read_text(encoding="utf-8"))
    assert meta["completed"] is False and meta["requests"] == 2

    patched.client = FakeClient()
    assert await bench_plan.run(arguments(tmp_path, "--resume", str(folder))) == 0
    rows = read_plans(folder)
    assert len(rows) == 4 and len({(r["query"], r["tool_set"], r["index"]) for r in rows}) == 4
    assert patched.client.plans == 2  # only what was missing
    meta = json.loads((folder / "run.json").read_text(encoding="utf-8"))
    assert meta["completed"] is True and len(meta["resumed_at"]) == 1 and meta["summary"]["all"]["n"] == 4


async def test_a_resume_with_other_arguments_is_refused(patched, tmp_path):
    patched.client = FakeClient(interrupt_after_plans=1)
    with pytest.raises(KeyboardInterrupt):
        await bench_plan.run(arguments(tmp_path))
    folder = run_folder(tmp_path)
    patched.client = FakeClient()
    assert await bench_plan.run(arguments(tmp_path, "-n", "5", "--resume", str(folder))) == 1
    assert len(read_plans(folder)) == 1 and patched.client.plans == 0


async def test_a_resume_with_another_model_is_refused(patched, tmp_path):
    patched.client = FakeClient(interrupt_after_plans=1)
    with pytest.raises(KeyboardInterrupt):
        await bench_plan.run(arguments(tmp_path))
    folder = run_folder(tmp_path)
    other = FakeClient()
    other.model_info = {"digest": "different"}
    patched.client = other
    assert await bench_plan.run(arguments(tmp_path, "--resume", str(folder))) == 1


async def test_a_folder_that_is_not_a_run_cannot_be_resumed(patched, tmp_path):
    assert await bench_plan.run(arguments(tmp_path, "--resume", str(tmp_path))) == 1


async def test_a_run_that_stopped_abruptly_loses_only_its_damaged_last_line(patched, tmp_path):
    patched.client = FakeClient(interrupt_after_plans=3)
    with pytest.raises(KeyboardInterrupt):
        await bench_plan.run(arguments(tmp_path))
    folder = run_folder(tmp_path)
    with open(folder / "plans.csv", "ab") as handle:  # what a power cut leaves: a cut line, then NUL bytes
        handle.write(b"9,go_then_right,L1,5,s1,fake:1b,2026\x00\x00\x00")
    patched.client = FakeClient()
    assert await bench_plan.run(arguments(tmp_path, "--resume", str(folder))) == 0
    assert len(read_plans(folder)) == 4


# ---------------------------------------------------------------- rows and summary


ARGUMENTS = {"go_to_detected_object": {"target_object": "backpack"}, "move_robot": {"direction": "right"}}


def reply_with(*tools: str, stop: str = "stopped") -> PlanReply:
    return PlanReply(
        steps=[PlannedStep(t, ARGUMENTS.get(t, {})) for t in tools],
        stop_reason=stop,
        usage=Usage(input_tokens=10, output_tokens=2, calls=2),
        options=["a", "b"],
        first_option="a",
    )


def a_row(reply: PlanReply | None, error: str = "", backend: str = "llm") -> dict[str, str]:
    query = load_plan_queries()["go_then_right"]
    shown = {"go_to_detected_object", "move_robot", "stop_robot"}
    tool_set = ToolSet("L1", tuple(spec for spec in load_tool_specs() if spec.name in shown))
    now = datetime(2026, 10, 29, 12, 0, 0)
    return bench_plan.make_row(
        index=1, query=query, backend=backend, model="m", reply=reply, error=error, started=now, ended=now,
        latency_s=2.5, tool_set=tool_set, known_tools={s.name for s in load_tool_specs()},
    )  # fmt: skip


def test_a_row_has_exactly_the_declared_columns():
    assert list(a_row(reply_with("go_to_detected_object", "move_robot"))) == bench_plan.CSV_FIELDS
    assert list(a_row(None, "timeout")) == bench_plan.CSV_FIELDS
    assert len(set(bench_plan.CSV_FIELDS)) == len(bench_plan.CSV_FIELDS)


def test_the_columns_the_analysis_of_the_first_benchmark_reads_are_there_with_the_same_names():
    for column in ("started_at", "ended_at", "latency_ms", "backend", "model", "query", "expected_tool",
                   "selected_tool", "error_class", "error", "tool_set", "tools_count", "tools_fingerprint",
                   "order_hash", "input_tokens", "output_tokens", "selection_input_tokens", "ctx_fill"):  # fmt: skip
        assert column in bench_plan.CSV_FIELDS, column
    assert bench_plan.CSV_FIELDS[-1] == "pass"


def test_a_system_one_plan_keeps_its_least_confident_choice():
    reply = reply_with("go_to_detected_object", "move_robot")
    reply.steps[0].confidence, reply.steps[1].confidence = 0.9, 0.55
    assert a_row(reply, backend="s1")["confidence"] == "0.5500"


def test_a_right_plan_a_wrong_one_and_a_failed_request():
    right = a_row(reply_with("go_to_detected_object", "move_robot"))
    assert (right["pass"], right["error_class"], right["selected_tool"]) == ("T", "ok", REQUEST_OK)
    assert right["latency_ms"] == "2500.000" and right["started_at"] == "2026-10-29T12:00:00.000"
    wrong = a_row(reply_with("move_robot"))
    assert (wrong["pass"], wrong["error_class"], wrong["first_ok"], wrong["selected_tool"]) == (
        "F", "wrong_tool", "F", "move_robot",
    )  # fmt: skip
    failed = a_row(None, "Chat request timed out")
    assert (failed["error_class"], failed["pass"], failed["selected_tool"], failed["error"]) == (
        "request_failed", "F", "", "Chat request timed out",
    )  # fmt: skip


def test_a_tool_the_model_was_not_shown_is_reported_as_such():
    row = a_row(reply_with("go_to_detected_object", "get_battery_state"))
    assert row["error_class"] == "not_in_set"  # only 3 tools were shown in this set


def test_the_summary_counts_by_tool_set_in_order_of_size_and_by_query():
    def row(tool_set, count, passed, error_class="ok", made="2"):
        return {"tool_set": tool_set, "tools_count": count, "query": "q", "pass": passed, "first_ok": "T",
                "tools_ok": passed, "steps_made": made, "latency_ms": "10000", "input_tokens": "100",
                "error_class": error_class}  # fmt: skip

    rows = [
        row("all", "36", "F", "too_short", "1"),
        row("L1", "5", "T"),
        row("L1", "5", "T"),
        row("all", "36", "T"),
    ]
    summary = bench_plan.summarize_rows(rows)
    assert list(summary["tool_sets"]) == ["L1", "all"]
    assert (
        summary["tool_sets"]["L1"]["passed_pct"] == 100.0
        and summary["tool_sets"]["all"]["passed_pct"] == 50.0
    )
    assert summary["tool_sets"]["all"]["errors"] == {"too_short": 1}
    assert summary["all"]["n"] == 4 and summary["all"]["passed_pct"] == 75.0
    assert summary["all"]["steps_made_mean"] == 1.75 and summary["queries"]["q"]["n"] == 4
    assert summary["all"]["latency_s_mean"] == 10.0
    assert bench_plan.summarize_rows([])["all"] == {"n": 0}


# ---------------------------------------------------------------- the tools and the levels


def test_the_saved_tools_are_the_36_of_the_server_with_the_levels_of_the_first_benchmark():
    specs = load_tool_specs()
    assert len(specs) == 36 and len({s.name for s in specs}) == 36
    queries = list(load_plan_queries().values())
    from plan_queries import required_plan_tools

    sets, notes = build_tool_sets(
        SimpleNamespace(tool_set=list(bench_plan.DEFAULT_TOOL_SETS), tool_count=None, distractor_seeds=[]),
        "s1", specs, required_plan_tools(queries), load_toolset_config(),
    )  # fmt: skip
    # the queries also ask for the topics and the nodes (tools of L2): every level holds them, so L1 has 7
    assert [(s.label, s.count) for s in sets] == [("L1", 7), ("L2", 10), ("L3", 18), ("L4", 25), ("all", 36)]
    assert notes == []
    assert {"get_topics", "get_nodes"} <= set(sets[0].names)
    by_name = {s.name: s for s in specs}
    assert by_name["move_robot"].destructive and by_name["get_battery_state"].read_only
    assert "ZED" in by_name["go_to_detected_object"].description


def test_a_tool_file_survives_being_written_and_read(tmp_path):
    specs = load_tool_specs()[:4]
    path = tmp_path / "tools.json"
    write_snapshot(specs, path, source="test")
    assert load_tool_specs(path) == specs
    assert spec_from_dict(spec_to_dict(specs[0])) == specs[0]
    with pytest.raises(ValueError, match="does not exist"):
        load_tool_specs(tmp_path / "nope.json")
    path.write_text(json.dumps({"tools": []}), encoding="utf-8")
    with pytest.raises(ValueError, match="no 'tools'"):
        load_tool_specs(path)
    path.write_text(json.dumps({"tools": [{"name": "a"}, {"name": "a"}]}), encoding="utf-8")
    with pytest.raises(ValueError, match="twice"):
        load_tool_specs(path)


async def test_the_kind_of_model_is_asked_to_ollama(monkeypatch):
    kinds = {"decision": ("systemone", ""), "chat": ("llm", "")}

    class Probe:
        def __init__(self, host):
            self.kind = kinds["decision" if "s1" in host else "chat"]
            self.closed = False

        async def resolve_model(self):
            return "m"

        async def classify(self):
            return self.kind

        async def aclose(self):
            self.closed = True

    monkeypatch.setattr(bench_plan, "OllamaClient", Probe)
    assert await bench_plan.detect_backend("http://s1") == "s1"
    assert await bench_plan.detect_backend("http://other") == "llm"
    kinds["chat"] = ("unknown", "HTTP 500")
    with pytest.raises(OllamaError, match="give --backend"):
        await bench_plan.detect_backend("http://other")


# ---------------------------------------------------------------- the circuit breaker (--max-consecutive-failures)


async def test_after_n_failed_plans_in_a_row_the_run_stops_early_and_says_so(patched, tmp_path):
    async def broken(messages, tools=None):
        raise OllamaError("llama-server process has terminated: signal: killed")

    patched.client.chat = broken
    status = await bench_plan.run(
        arguments(tmp_path, "-n", "3", "--max-consecutive-failures", "2", backend="llm")
    )
    folder = run_folder(tmp_path)
    rows = read_plans(folder)
    meta = json.loads((folder / "run.json").read_text())
    assert status == 0 and len(rows) == 2  # 6 plans in the schedule, stopped after the 2nd failure
    assert meta["completed"] is True and meta["max_consecutive_failures"] == 2
    assert meta["stopped_early"] == {
        "reason": "consecutive_failures",
        "failures": 2,
        "after_request": 2,
        "of": 6,
    }


async def test_without_the_breaker_every_failed_plan_is_still_run(patched, tmp_path):
    async def broken(messages, tools=None):
        raise OllamaError("timed out")

    patched.client.chat = broken
    status = await bench_plan.run(arguments(tmp_path, "-n", "3", backend="llm"))
    folder = run_folder(tmp_path)
    meta = json.loads((folder / "run.json").read_text())
    assert status == 0 and len(read_plans(folder)) == 6 and "stopped_early" not in meta
