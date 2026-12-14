"""Benchmark runner: pass rule, schedule, CSV rows, measurement loop and tegrastats recorder."""

from __future__ import annotations

import csv
import stat
from datetime import datetime

import pytest

import bench
from bench import (
    CSV_FIELDS,
    EXPECTED_TOOL,
    QUERIES,
    RunWriter,
    build_schedule,
    evaluate,
    make_cooldown,
    make_row,
    normalize_value,
    run_requests,
    tools_fingerprint,
)
from common import Reply, Usage
from ollama_api import OllamaError
from tegrastats import TegrastatsRecorder

# real tegrastats lines (JetPack 6), as recorded on the robot
TEGRASTATS_LINE = (
    "05-25-2026 09:34:43 RAM 2071/7617MB (lfb 51x4MB) CPU [14%@729,11%@729,14%@729,11%@729,13%@1344,9%@729] "
    "EMC_FREQ 3%@204 GR3D_FREQ 0%@[305] NVDEC off NVJPG off NVJPG1 off VIC off OFA off APE 200 "
    "cpu@53.812C soc2@52.125C soc0@54.031C gpu@54.718C tj@54.718C soc1@54.406C "
    "VDD_IN 3747mW/3747mW VDD_CPU_GPU_CV 676mW/676mW VDD_SOC 1116mW/1116mW"
)


def reply(selected, arguments=None, **kwargs):
    return Reply(text="ok", selected=selected, arguments=arguments or {}, **kwargs)


# ---------------------------------------------------------------- pass rule


@pytest.mark.parametrize(
    "text, expected",
    [
        ("bag", "bag"),
        ("Bag", "bag"),
        ("the bag.", "bag"),
        ("  'A Bag' ", "bag"),
        (None, ""),
        ("backpack", "backpack"),
    ],
)
def test_normalize_value(text, expected):
    assert normalize_value(text) == expected


def test_each_query_passes_with_its_expected_tool():
    assert evaluate("simple", reply("get_topics")).passed
    assert evaluate("medium", reply("look_around")).passed
    assert evaluate("hard", reply("go_to_detected_object", {"target_object": "bag"})).passed


def test_wrong_tool_fails():
    ev = evaluate("simple", reply("get_actions"))
    assert not ev.tool_ok and not ev.passed and ev.args_ok is None


def test_hard_query_needs_the_right_argument():
    ev = evaluate("hard", reply("go_to_detected_object", {"target_object": "backpack"}))
    assert ev.tool_ok and ev.args_ok is False and not ev.passed
    assert not evaluate("hard", reply("go_to_detected_object", {})).passed
    assert evaluate("hard", reply("go_to_detected_object", {"target_object": "The bag"})).passed


def test_a_failed_request_fails():
    assert not evaluate("simple", None).passed
    assert not evaluate("hard", None).passed


def test_execution_errors_do_not_count_against_the_choice():
    r = reply("look_around", result={"error": "no message"}, executed=True)
    assert evaluate("medium", r).passed


# ---------------------------------------------------------------- schedule


def test_blocks_schedule_keeps_the_query_order():
    schedule = build_schedule(["simple", "medium"], 3, "blocks", seed=1)
    assert schedule == [
        ("simple", 1),
        ("simple", 2),
        ("simple", 3),
        ("medium", 1),
        ("medium", 2),
        ("medium", 3),
    ]


def test_interleaved_schedule_is_mixed_reproducible_and_numbered_per_query():
    a = build_schedule(list(QUERIES), 5, "interleaved", seed=4)
    assert a == build_schedule(list(QUERIES), 5, "interleaved", seed=4)
    assert a != build_schedule(list(QUERIES), 5, "blocks", seed=4)
    for query in QUERIES:
        assert [i for q, i in a if q == query] == [1, 2, 3, 4, 5]


# ---------------------------------------------------------------- rows and files


_DEFAULT = object()


def make(query="simple", rep=_DEFAULT, error="", index=1):
    now = datetime(2026, 10, 20, 12, 0, 0, 123000)
    if rep is _DEFAULT:
        rep = reply("get_topics", timings={"selection_s": 1.5, "tool_s": 0.25})
    return make_row(
        index=index,
        query=query,
        backend="s1",
        model="tev1:0.8b",
        reply=rep,
        error=error,
        started=now,
        ended=now,
        latency_s=1.75,
    )


def test_row_has_exactly_the_csv_fields_and_pass_is_last():
    row = make()
    assert list(row) == CSV_FIELDS and CSV_FIELDS[-1] == "pass"
    assert row["pass"] == "T" and row["tool_ok"] == "T" and row["latency_ms"] == "1750.000"
    assert row["started_at"] == "2026-10-20T12:00:00.123" and row["selection_s"] == "1.500"


def test_row_of_a_request_that_raised():
    row = make(rep=None, error="timeout")
    assert row["pass"] == "F" and row["error"] == "timeout" and row["selected_tool"] == ""


def test_row_records_usage_confidence_and_objects_seen():
    rep = reply(
        "look_around",
        confidence=0.8,
        usage=Usage(input_tokens=1800, output_tokens=3, model_s=2.2),
        result={"objects": [], "count": 2},
        first_option="get_actions",
    )
    row = make("medium", rep)
    assert (row["input_tokens"], row["output_tokens"], row["model_s"]) == ("1800", "3", "2.200")
    assert (row["confidence"], row["objects_seen"], row["first_option"]) == ("0.8000", "2", "get_actions")


def test_row_text_is_one_line_and_truncated():
    rep = reply("get_topics")
    rep.text = "line1\nline2 " + "x" * 400
    row = make(rep=rep)
    assert "\n" not in row["response_preview"] and len(row["response_preview"]) == 300


def test_writer_creates_one_csv_per_query_with_header(tmp_path):
    writer = RunWriter(tmp_path / "run")
    writer.write("simple", make("simple"))
    writer.write("hard", make("hard", reply("go_to_detected_object", {"target_object": "bag"})))
    writer.write("simple", make("simple", index=2))
    writer.close()
    with open(tmp_path / "run" / "simple.csv", newline="") as f:
        rows = list(csv.DictReader(f))
    assert [r["index"] for r in rows] == ["1", "2"] and list(rows[0]) == CSV_FIELDS
    assert (tmp_path / "run" / "hard.csv").exists() and not (tmp_path / "run" / "medium.csv").exists()


# ---------------------------------------------------------------- measurement loop


class ScriptedAgent:
    def __init__(self, behaviours):
        self.behaviours = list(behaviours)
        self.requests = []

    async def handle(self, request):
        self.requests.append(request)
        behaviour = self.behaviours.pop(0)
        if isinstance(behaviour, Exception):
            raise behaviour
        return behaviour


async def test_run_requests_writes_rows_pauses_between_requests_and_survives_errors(tmp_path):
    agent = ScriptedAgent(
        [
            reply("get_topics"),
            OllamaError("timeout"),
            RuntimeError("boom"),
            reply("look_around"),
        ]
    )
    sleeps, seen = [], []

    async def fake_sleep(seconds):
        sleeps.append(seconds)

    schedule = [("simple", 1), ("simple", 2), ("simple", 3), ("medium", 1)]
    writer = RunWriter(tmp_path)
    rows = await run_requests(
        agent,
        schedule,
        backend="llm",
        model="m",
        writer=writer,
        delay_s=5.0,
        sleep=fake_sleep,
        on_row=lambda pos, total, row: seen.append((pos, total, row["pass"])),
    )
    writer.close()
    assert agent.requests == [QUERIES["simple"]] * 3 + [QUERIES["medium"]]
    assert [r["pass"] for r in rows] == ["T", "F", "F", "T"]
    assert rows[1]["error"] == "timeout" and rows[2]["error"] == "RuntimeError: boom"
    assert sleeps == [5.0, 5.0, 5.0]  # between requests, not after the last one
    assert seen == [(1, 4, "T"), (2, 4, "F"), (3, 4, "F"), (4, 4, "T")]
    assert (tmp_path / "simple.csv").exists() and (tmp_path / "medium.csv").exists()


async def test_tool_errors_are_recorded_in_the_error_column(tmp_path):
    rep = reply("look_around", result={"error": "No message received"}, executed=True)
    rows = await run_requests(
        ScriptedAgent([rep]),
        [("medium", 1)],
        backend="s1",
        model="m",
        writer=RunWriter(tmp_path),
        delay_s=0,
    )
    assert rows[0]["error"] == "No message received" and rows[0]["pass"] == "T"


async def test_before_request_hook_runs_before_every_request(tmp_path):
    calls = []

    async def hook():
        calls.append(1)

    await run_requests(
        ScriptedAgent([reply("get_topics")] * 2),
        [("simple", 1), ("simple", 2)],
        backend="s1",
        model="m",
        writer=RunWriter(tmp_path),
        delay_s=0,
        before_request=hook,
    )
    assert len(calls) == 2


async def test_cooldown_waits_while_the_board_is_hot():
    class Recorder:
        def __init__(self):
            self.temps = [80.0, 75.0, 60.0]

        def last_temperature(self):
            return self.temps.pop(0)

    slept = []

    async def fake_sleep(s):
        slept.append(s)

    await make_cooldown(Recorder(), 70.0, sleep=fake_sleep)()
    assert slept == [5, 5]


async def test_cooldown_is_off_without_a_limit():
    await make_cooldown(TegrastatsRecorder("/nonexistent/x.log"), None)()


async def test_cooldown_gives_up_after_the_limit():
    class Hot:
        def last_temperature(self):
            return 99.0

    async def fake_sleep(s):
        pass

    await make_cooldown(Hot(), 70.0, sleep=fake_sleep, limit_s=20)()


# ---------------------------------------------------------------- fingerprints


def test_tools_fingerprint_does_not_depend_on_order_but_on_descriptions(specs):
    assert tools_fingerprint(specs) == tools_fingerprint(specs[::-1])
    changed = list(specs)
    changed[0] = type(changed[0])(changed[0].name, "other text", changed[0].input_schema)
    assert tools_fingerprint(changed) != tools_fingerprint(specs)


def test_expected_tools_exist_in_the_realistic_catalogue(specs):
    assert set(EXPECTED_TOOL.values()) <= {s.name for s in specs}
    assert bench.EXPECTED_ARGS["hard"]["target_object"] == {"bag", "bags"}


# ---------------------------------------------------------------- tegrastats recorder


def fake_tegrastats(tmp_path, body):
    script = tmp_path / "fake-tegrastats"
    script.write_text("#!/bin/bash\n" + body)
    script.chmod(script.stat().st_mode | stat.S_IEXEC)
    return str(script)


def test_recorder_writes_the_lines_untouched_and_reads_the_temperature(tmp_path):
    command = fake_tegrastats(tmp_path, f'while true; do echo "{TEGRASTATS_LINE}"; sleep 0.05; done\n')
    log = tmp_path / "out" / "tegrastats.log"
    recorder = TegrastatsRecorder(log, interval_ms=50, command=command)
    assert recorder.start() and recorder.status == "recording"
    import time

    time.sleep(0.4)
    recorder.stop()
    lines = log.read_text().splitlines()
    assert len(lines) >= 3 and set(lines) == {TEGRASTATS_LINE}
    assert recorder.last_temperature() == 54.718 and recorder.status == "stopped" and recorder.lines >= 3


def test_recorder_reports_a_missing_command(tmp_path):
    recorder = TegrastatsRecorder(tmp_path / "x.log", command="definitely-not-tegrastats")
    assert (
        not recorder.start() and recorder.status.startswith("unavailable") and "not found" in recorder.status
    )


def test_recorder_reports_a_command_that_fails(tmp_path):
    command = fake_tegrastats(tmp_path, 'echo "tegrastats: permission denied" >&2\nexit 1\n')
    recorder = TegrastatsRecorder(tmp_path / "x.log", command=command)
    assert not recorder.start(first_line_timeout=2) and "permission denied" in recorder.status
    recorder.stop()  # harmless when nothing is running


def test_stop_without_start_is_harmless(tmp_path):
    TegrastatsRecorder(tmp_path / "x.log").stop()


# ---------------------------------------------------------------- system clock


async def test_clock_wait_returns_when_synchronized():
    states = [False, False, True]
    slept = []

    async def fake_sleep(s):
        slept.append(s)

    from rich.console import Console

    result = await bench.wait_for_clock(Console(record=True), sleep=fake_sleep, check=lambda: states.pop(0))
    assert result == "synchronized" and slept == [5, 5]


async def test_clock_wait_gives_up_with_a_warning():
    from rich.console import Console

    async def fake_sleep(s):
        pass

    console = Console(record=True, width=120)
    result = await bench.wait_for_clock(console, timeout_s=10, sleep=fake_sleep, check=lambda: False)
    assert result == "not synchronized" and "timestamps may jump" in console.export_text()


async def test_clock_state_unknown_does_not_block():
    from rich.console import Console

    assert await bench.wait_for_clock(Console(record=True), check=lambda: None) == "unknown"


# ---------------------------------------------------------------- the circuit breaker (--max-consecutive-failures)


async def test_after_n_failures_in_a_row_the_run_stops_early_and_keeps_its_rows(tmp_path):
    agent = ScriptedAgent(
        [reply("get_topics"), OllamaError("killed"), OllamaError("killed"), OllamaError("killed")]
    )
    sleeps, stopped = [], {}

    async def fake_sleep(seconds):
        sleeps.append(seconds)

    writer = RunWriter(tmp_path)
    rows = await run_requests(
        agent,
        [("simple", i) for i in range(1, 7)],
        backend="s1",
        model="m",
        writer=writer,
        delay_s=5.0,
        sleep=fake_sleep,
        max_consecutive_failures=3,
        stopped=stopped,
    )
    writer.close()
    assert len(rows) == 4 and len(agent.requests) == 4  # the 5th and 6th requests are never sent
    assert stopped == {"reason": "consecutive_failures", "failures": 3, "after_request": 4, "of": 6}
    assert sleeps == [5.0, 5.0, 5.0]  # no pause after the last request
    assert len((tmp_path / "simple.csv").read_text().splitlines()) == 5  # header + the 4 rows measured


async def test_an_answer_resets_the_count_of_failures_in_a_row(tmp_path):
    behaviours = [OllamaError("x"), OllamaError("x"), reply("get_topics"), OllamaError("x"), OllamaError("x")]
    stopped = {}
    rows = await run_requests(
        ScriptedAgent(behaviours),
        [("simple", i) for i in range(1, 6)],
        backend="s1",
        model="m",
        writer=RunWriter(tmp_path),
        delay_s=0,
        max_consecutive_failures=3,
        stopped=stopped,
    )
    assert len(rows) == 5 and stopped == {}


async def test_without_the_option_failures_never_stop_the_run(tmp_path):
    rows = await run_requests(
        ScriptedAgent([OllamaError("x")] * 5),
        [("simple", i) for i in range(1, 6)],
        backend="s1",
        model="m",
        writer=RunWriter(tmp_path),
        delay_s=0,
    )
    assert len(rows) == 5


def test_the_option_is_offered_by_both_runners_and_defaults_to_never():
    from bench import parse_args

    for backend in ("s1", "llm"):
        assert parse_args(backend, []).max_consecutive_failures == 0
        assert parse_args(backend, ["--max-consecutive-failures", "10"]).max_consecutive_failures == 10
