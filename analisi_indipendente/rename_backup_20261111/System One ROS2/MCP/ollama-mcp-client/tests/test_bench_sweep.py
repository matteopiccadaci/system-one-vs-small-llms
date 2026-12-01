"""The sweep side of the benchmark runner: pass rule with several right tools, choice metrics, error classes,
columns, schedules over tool sets, resume, determinism check and the whole `run` with test doubles."""

from __future__ import annotations

import asyncio
import csv
import json
import math
from datetime import datetime

import pytest
from fakes import make_specs

import bench
import main as main_module
from bench import (
    CSV_FIELDS,
    ERROR_CLASSES,
    Job,
    RunWriter,
    build_sweep_schedule,
    build_tool_sets,
    check_determinism,
    choice_metrics,
    classify_error,
    effective_num_ctx,
    evaluate,
    make_order_seed,
    make_row,
    ollama_options,
    order_hash,
    parse_args,
    read_done,
    run_requests,
    selected_tool,
)
from common import NO_TOOL, Reply, Usage
from queries import make_query
from toolsets import ToolSetConfig, full_set, random_sets

CONFIG = ToolSetConfig(families={"topics": ["get_topics", "get_topic_type"]})


def reply(selected, arguments=None, **kwargs):
    return Reply(text="ok", selected=selected, arguments=arguments or {}, **kwargs)


# ---------------------------------------------------------------- pass rule with several right tools


def test_any_accepted_tool_passes():
    spec = make_query("q", "what do you see", ["get_zed_object_labels", "get_battery_state"])
    assert evaluate("q", reply("get_zed_object_labels"), spec).passed
    assert evaluate("q", reply("get_battery_state"), spec).passed
    assert not evaluate("q", reply("get_topics"), spec).passed


def test_arguments_are_checked_only_for_the_primary_tool():
    spec = make_query("q", "x", ["go_to_detected_object", "move_robot"], {"target_object": ["bag"]})
    ok = evaluate("q", reply("go_to_detected_object", {"target_object": "The bag."}), spec)
    assert ok.passed and ok.args_ok is True
    wrong = evaluate("q", reply("go_to_detected_object", {"target_object": "dog"}), spec)
    assert wrong.tool_ok and wrong.args_ok is False and not wrong.passed
    alternative = evaluate("q", reply("move_robot", {"direction": "left"}), spec)
    assert alternative.passed and alternative.args_ok is None
    assert evaluate("q", None, spec).args_ok is False


def test_a_query_without_tools_is_passed_by_choosing_none():
    spec = make_query("n", "hello")
    assert evaluate("n", reply(NO_TOOL), spec).passed
    assert evaluate("n", Reply(text="hi"), spec).passed  # an LLM that just answers
    ev = evaluate("n", reply("get_topics"), spec)
    assert not ev.passed and not ev.tool_ok
    assert not evaluate("n", None, spec).passed


def test_selected_tool_is_empty_when_no_tool_was_chosen():
    assert (
        selected_tool(None) == ""
        and selected_tool(reply(NO_TOOL)) == ""
        and selected_tool(reply("get_topics")) == "get_topics"
    )


# ---------------------------------------------------------------- choice metrics


def test_metrics_of_a_right_choice():
    spec = make_query("q", "x", ["get_topics"])
    m = choice_metrics(
        spec, reply("get_topics", probabilities={"get_topics": 0.6, "get_nodes": 0.3, NO_TOOL: 0.1})
    )
    assert (m.p_accepted, m.p_top_other, m.rank_accepted) == (0.6, 0.3, 1)
    assert m.margin == pytest.approx(0.3) and m.entropy_bits == pytest.approx(1.2954, abs=1e-3)


def test_metrics_of_a_wrong_choice_have_a_negative_margin_and_a_worse_rank():
    spec = make_query("q", "x", ["get_nodes"])
    m = choice_metrics(
        spec, reply("get_topics", probabilities={"get_topics": 0.6, "get_nodes": 0.3, NO_TOOL: 0.1})
    )
    assert m.margin == pytest.approx(-0.3) and m.rank_accepted == 2 and m.p_accepted == 0.3


def test_metrics_with_several_right_tools_and_for_no_tool_queries():
    probs = {"a": 0.5, "b": 0.3, "c": 0.1, NO_TOOL: 0.1}
    both = choice_metrics(make_query("q", "x", ["a", "b"]), reply("a", probabilities=probs))
    assert both.p_accepted == pytest.approx(0.8) and both.margin == pytest.approx(0.4)
    none = choice_metrics(make_query("n", "hi"), reply(NO_TOOL, probabilities=probs))
    assert (
        none.p_accepted == 0.1 and none.rank_accepted == 3 and none.margin == pytest.approx(-0.4)
    )  # a tie is not worse


def test_metrics_need_probabilities_and_entropy_needs_a_whole_distribution():
    spec = make_query("q", "x", ["a"])
    assert choice_metrics(spec, reply("a")) is None and choice_metrics(spec, None) is None
    partial = choice_metrics(spec, reply("a", probabilities={"a": 0.4}))
    assert partial.entropy_bits is None and partial.p_accepted == 0.4
    sure = choice_metrics(spec, reply("a", probabilities={"a": 1.0, "b": 0.0}))
    assert sure.entropy_bits == 0 and not math.isnan(sure.entropy_bits)


# ---------------------------------------------------------------- error classes


@pytest.mark.parametrize(
    "selected, expected",
    [
        ("get_topics", "ok"),
        ("get_topic_type", "sibling"),
        ("get_battery_state", "unrelated"),
        (NO_TOOL, "no_tool"),
        ("go_fast", "unknown_tool"),
        ("get_nodes", "not_in_set"),
    ],
)
def test_error_classes(selected, expected):
    spec = make_query("q", "x", ["get_topics"])
    exposed = ["get_topics", "get_topic_type", "get_battery_state"]
    known = {*exposed, "get_nodes"}
    assert classify_error(spec, reply(selected), exposed=exposed, known=known, config=CONFIG) == expected


def test_more_error_classes():
    with_args = make_query("q", "x", ["go_to_detected_object"], {"target_object": ["bag"]})
    assert classify_error(with_args, reply("go_to_detected_object", {"target_object": "dog"})) == "wrong_args"
    nothing = make_query("n", "hello")
    assert classify_error(nothing, reply("get_topics")) == "unexpected_tool"
    assert classify_error(nothing, reply(NO_TOOL)) == "ok"
    assert classify_error(nothing, None) == "request_failed"
    assert classify_error(make_query("q", "x", ["a"]), reply("b")) == "unrelated"  # without families
    assert {"ok", "wrong_args", "sibling", "no_tool", "not_in_set", "unknown_tool"} <= set(ERROR_CLASSES)


# ---------------------------------------------------------------- row columns

NOW = datetime(2026, 10, 21, 12, 0, 0)


def row_for(rep, spec=None, tool_set=None, **kwargs):
    return make_row(
        index=1,
        query=(spec.id if spec else "simple"),
        backend="s1",
        model="m",
        reply=rep,
        error="",
        started=NOW,
        ended=NOW,
        latency_s=1.0,
        spec=spec,
        tool_set=tool_set,
        **kwargs,
    )


def test_row_columns_of_a_sweep_request(specs):
    tool_set = random_sets(specs, ["get_topics"], [4], [7])[0]
    spec = make_query("q", "x", ["get_topics", "get_nodes"], group="g", lang="it")
    rep = reply(
        "get_topics",
        probabilities={"get_topics": 0.7, "get_nodes": 0.2, NO_TOOL: 0.1},
        options=["get_battery_state", "get_nodes", "get_topics"],
        usage=Usage(input_tokens=1100, first_input_tokens=1000),
    )
    row = row_for(
        rep, spec, tool_set, tools_fingerprint="abc", known_tools={"get_topics"}, config=CONFIG, num_ctx=4096
    )
    assert list(row) == CSV_FIELDS and CSV_FIELDS[-1] == "pass"
    assert (row["tool_set"], row["tools_count"], row["distractor_seed"]) == ("n4-s7", "4", "7")
    assert row["tools_chars"] == str(tool_set.chars) and row["tools_fingerprint"] == "abc"
    assert (row["query_group"], row["query_lang"], row["accepted_tools"]) == (
        "g",
        "it",
        "get_topics|get_nodes",
    )
    assert row["expected_tool"] == "get_topics" and row["error_class"] == "ok"
    assert row["expected_position"] == "3"  # that of the primary right tool, get_topics (get_nodes is 2nd)
    assert row["order_hash"] == order_hash(rep.options) and len(row["order_hash"]) == 12
    assert (row["p_accepted"], row["p_top_other"], row["margin"], row["rank_accepted"]) == (
        "0.9000",
        "0.1000",
        "0.6000",
        "1",
    )
    assert row["selection_input_tokens"] == "1000" and row["input_tokens"] == "1100"
    assert row["ctx_fill"] == "0.244"


def test_legacy_row_without_a_tool_set_has_blank_sweep_columns():
    row = row_for(reply("get_topics"))
    for column in (
        "tool_set",
        "tools_count",
        "distractor_seed",
        "tools_chars",
        "expected_position",
        "p_accepted",
        "ctx_fill",
    ):
        assert row[column] == ""
    assert row["pass"] == "T" and row["error_class"] == "ok"


def test_context_fill_needs_both_the_tokens_and_the_context():
    rep = reply("get_topics", usage=Usage(first_input_tokens=3900))
    assert row_for(rep)["ctx_fill"] == ""
    assert row_for(rep, num_ctx=4096)["ctx_fill"] == "0.952"
    assert row_for(reply("get_topics"), num_ctx=4096)["ctx_fill"] == ""


def test_effective_context_prefers_what_was_asked_for():
    assert effective_num_ctx({"num_ctx": 8192}, {"loaded_context_length": 4096}) == 8192
    assert effective_num_ctx(None, {"loaded_context_length": 4096}) == 4096
    assert effective_num_ctx(None, {}) is None


# ---------------------------------------------------------------- schedules over tool sets


def two_sets(specs):
    return random_sets(specs, ["get_topics"], [3, 5], [1])


def test_sweep_blocks_go_set_by_set_then_query_by_query(specs):
    a, b = two_sets(specs)
    jobs = build_sweep_schedule(["q1", "q2"], [a, b], 2, "blocks", seed=0)
    assert [(j.set_label, j.query, j.index) for j in jobs] == [
        (s, q, i) for s in ("n3-s1", "n5-s1") for q in ("q1", "q2") for i in (1, 2)
    ]


def test_interleaved_sweep_is_mixed_reproducible_and_numbered_per_query_and_set(specs):
    sets = two_sets(specs)
    first = build_sweep_schedule(["q1", "q2"], sets, 3, "interleaved", seed=5)
    assert [j.key for j in first] == [
        j.key for j in build_sweep_schedule(["q1", "q2"], sets, 3, "interleaved", seed=5)
    ]
    assert [j.key for j in first] != [
        j.key for j in build_sweep_schedule(["q1", "q2"], sets, 3, "blocks", seed=5)
    ]
    assert len({j.set_label for j in first[:4]}) > 1 or len({j.query for j in first[:4]}) > 1
    for s in sets:
        for q in ("q1", "q2"):
            assert [j.index for j in first if (j.set_label, j.query) == (s.label, q)] == [1, 2, 3]


def test_without_tool_sets_the_jobs_have_none():
    jobs = build_sweep_schedule(["q1"], [], 2, "blocks", seed=0)
    assert jobs == [Job("q1", 1), Job("q1", 2)] and jobs[0].set_label == "" and jobs[0].key == ("q1", "", 1)


def test_order_seed_depends_on_who_the_request_is_not_on_when_it_runs(specs):
    a, b = two_sets(specs)
    derive = make_order_seed(3)
    assert derive(Job("q", 1, a)) == derive(Job("q", 1, a)) == make_order_seed(3)(Job("q", 1, a))
    assert (
        len({derive(Job("q", 1, a)), derive(Job("q", 2, a)), derive(Job("p", 1, a)), derive(Job("q", 1, b))})
        == 4
    )
    assert make_order_seed(4)(Job("q", 1, a)) != derive(Job("q", 1, a))
    assert derive(Job("q", 1)) >= 0


# ---------------------------------------------------------------- the measurement loop over jobs


class Agent:
    """Answers each query with a scripted tool and remembers who asked what."""

    def __init__(self, name, log, tools=None):
        self.name, self.log, self.tools = name, log, tools or {}

    async def handle(self, request, **kwargs):
        self.log.append((self.name, request, kwargs))
        return reply(self.tools.get(request, "get_topics"), options=["get_topics"])


async def no_sleep(seconds):
    pass


async def test_each_job_is_served_by_the_agent_of_its_tool_set(specs, tmp_path):
    a, b = two_sets(specs)
    log: list = []
    agents = {a.label: Agent("A", log), b.label: Agent("B", log)}
    queries = {q.id: q for q in [make_query("q1", "first", ["get_topics"])]}
    jobs = build_sweep_schedule(["q1"], [a, b], 1, "blocks", seed=0)
    rows = await run_requests(
        None,
        jobs,
        backend="s1",
        model="m",
        writer=RunWriter(tmp_path),
        delay_s=0,
        sleep=no_sleep,
        queries=queries,
        agent_for=lambda ts: agents[ts.label],
        tools_fingerprints={a.label: "fa", b.label: "fb"},
    )
    assert [(n, text) for n, text, _ in log] == [("A", "first"), ("B", "first")]
    assert [(r["tool_set"], r["tools_count"], r["tools_fingerprint"]) for r in rows] == [
        ("n3-s1", "3", "fa"),
        ("n5-s1", "5", "fb"),
    ]


async def test_warm_up_runs_only_when_the_tool_set_changes(specs, tmp_path):
    a, b = two_sets(specs)
    warmed = []

    async def warmup(job):
        warmed.append(job.set_label)

    queries = {"q1": make_query("q1", "first", ["get_topics"])}
    jobs = build_sweep_schedule(["q1"], [a, b], 2, "blocks", seed=0)
    await run_requests(
        None,
        jobs,
        backend="s1",
        model="m",
        writer=RunWriter(tmp_path),
        delay_s=0,
        sleep=no_sleep,
        queries=queries,
        agent_for=lambda ts: Agent(ts.label, []),
        warmup=warmup,
    )
    assert warmed == ["n5-s1"]  # not before the first request, once at the change


async def test_order_seed_is_given_to_the_agent_only_when_asked_for(specs, tmp_path):
    (a, _) = two_sets(specs)
    log: list = []
    queries = {"q1": make_query("q1", "first", ["get_topics"])}
    kwargs = {"backend": "s1", "model": "m", "delay_s": 0, "sleep": no_sleep, "queries": queries}
    await run_requests(Agent("A", log), [Job("q1", 1, a)], writer=RunWriter(tmp_path / "x"), **kwargs)
    await run_requests(
        Agent("A", log),
        [Job("q1", 1, a)],
        writer=RunWriter(tmp_path / "y"),
        order_seed=make_order_seed(1),
        **kwargs,
    )
    assert log[0][2] == {} and set(log[1][2]) == {"order_seed"}


async def test_old_style_tuples_still_work(tmp_path):
    log: list = []
    rows = await run_requests(
        Agent("A", log, {"What do you see?": "get_zed_object_labels"}),
        [("medium", 1)],
        backend="s1",
        model="m",
        writer=RunWriter(tmp_path),
        delay_s=0,
        sleep=no_sleep,
    )
    assert rows[0]["pass"] == "T" and rows[0]["tool_set"] == "" and (tmp_path / "medium.csv").exists()


# ---------------------------------------------------------------- appending to a run, resume keys


def sample_row(query="simple", index=1, tool_set=None):
    return row_for(reply("get_topics"), make_query(query, "x", ["get_topics"]), tool_set)


def test_writer_can_continue_a_run_without_a_second_header(tmp_path, specs):
    a = full_set(specs)
    writer = RunWriter(tmp_path)
    writer.write("q", sample_row("q", tool_set=a))
    writer.close()
    again = RunWriter(tmp_path, append=True)
    second = sample_row("q", tool_set=a)
    second["index"] = "2"
    again.write("q", second)
    again.write("other", sample_row("other"))  # a file that did not exist yet gets its header
    again.close()
    with open(tmp_path / "q.csv", newline="") as f:
        assert [r["index"] for r in csv.DictReader(f)] == ["1", "2"]
    assert (tmp_path / "q.csv").read_text().count("index,started_at") == 1
    assert (tmp_path / "other.csv").read_text().startswith("index,started_at")
    assert read_done(tmp_path) == {("q", "all", 1), ("q", "all", 2), ("other", "", 1)}


def test_without_append_the_files_are_rewritten(tmp_path):
    for _ in range(2):
        writer = RunWriter(tmp_path)
        writer.write("q", sample_row("q"))
        writer.close()
    assert len((tmp_path / "q.csv").read_text().splitlines()) == 2


def test_read_done_skips_damaged_rows(tmp_path):
    (tmp_path / "q.csv").write_text("query,tool_set,index\nq,all,1\nq,all,notanumber\nq,all,2\n")
    assert read_done(tmp_path) == {("q", "all", 1), ("q", "all", 2)}


# ---------------------------------------------------------------- determinism


class Scripted:
    def __init__(self, replies):
        self.replies = list(replies)
        self.kwargs = []

    async def handle(self, text, **kwargs):
        self.kwargs.append(kwargs)
        return self.replies.pop(0)


async def test_identical_answers_are_reported_as_deterministic():
    p = {"a": 0.7, "b": 0.3}
    result = await check_determinism(Scripted([reply("a", probabilities=p) for _ in range(3)]), "x", 3)
    assert (
        result["identical_choice"] and result["choices"] == {"a": 3} and result["max_probability_diff"] == 0
    )


async def test_different_answers_are_reported_with_their_spread():
    replies = [reply("a", probabilities={"a": 0.7, "b": 0.3}), reply("b", probabilities={"a": 0.4, "b": 0.6})]
    result = await check_determinism(Scripted(replies), "x", 2, order_seed=1)
    assert not result["identical_choice"] and result["choices"] == {"a": 1, "b": 1}
    assert result["max_probability_diff"] == pytest.approx(0.3)


async def test_llm_answers_have_no_probability_spread():
    agent = Scripted([reply("a"), reply(NO_TOOL)])
    result = await check_determinism(agent, "x", 2, order_seed=5)
    assert result["max_probability_diff"] is None and result["choices"] == {"a": 1, NO_TOOL: 1}
    assert agent.kwargs == [{"order_seed": 5}, {"order_seed": 5}]


# ---------------------------------------------------------------- command line and tool set building


def test_defaults_keep_the_first_benchmark():
    args = parse_args("s1", [])
    assert (args.queries, args.query_tags, args.tool_set, args.tool_count) == (None, None, None, None)
    assert (args.n, args.order, args.selection_only, args.check_determinism, args.resume) == (
        50,
        "blocks",
        False,
        0,
        None,
    )
    assert args.distractor_seeds == [0] and ollama_options(args) is None


def test_sweep_options():
    args = parse_args(
        "llm",
        [
            "--tool-set",
            "L1",
            "L3",
            "--tool-count",
            "10",
            "20",
            "--distractor-seeds",
            "1",
            "2",
            "--selection-only",
        ]
        + [
            "--num-ctx",
            "8192",
            "--temperature",
            "0",
            "--model-seed",
            "5",
            "--query-tags",
            "ext",
            "--resume",
            "/x",
        ],
    )
    assert args.tool_set == ["L1", "L3"] and args.tool_count == [10, 20] and args.distractor_seeds == [1, 2]
    assert args.selection_only and args.query_tags == ["ext"] and args.resume == "/x"
    assert ollama_options(args) == {"num_ctx": 8192, "temperature": 0.0, "seed": 5}


def test_ollama_options_belong_to_the_llm_backend_only():
    with pytest.raises(SystemExit):
        parse_args("s1", ["--num-ctx", "4096"])


def test_default_is_one_set_with_all_the_tools(specs):
    sets, notes = build_tool_sets(parse_args("s1", []), "s1", specs, ["get_topics"], ToolSetConfig())
    assert [s.label for s in sets] == ["all"] and sets[0].count == len(specs) and notes == []


def test_levels_and_counts_can_be_combined(specs):
    config = ToolSetConfig(tiers=[("L1", ["get_nodes"]), ("L2", ["*"])])
    args = parse_args("llm", ["--tool-set", "L1", "--tool-count", "4", "--distractor-seeds", "9"])
    sets, _ = build_tool_sets(args, "llm", specs, ["get_topics"], config)
    assert [s.label for s in sets] == ["L1", "n4-s9"]


def test_two_sets_with_the_same_name_are_rejected(specs):
    args = parse_args("llm", ["--tool-count", "4", "4"])  # the same size twice is one set, not two
    assert [s.label for s in build_tool_sets(args, "llm", specs, ["get_topics"], ToolSetConfig())[0]] == [
        "n4-s0"
    ]
    args = parse_args("llm", ["--tool-count", "4", "--distractor-seeds", "1", "1"])
    with pytest.raises(ValueError, match="same name"):
        build_tool_sets(args, "llm", specs, ["get_topics"], ToolSetConfig())


def test_tool_sets_too_big_for_system_one_are_rejected(specs, monkeypatch):
    import toolsets

    monkeypatch.setattr(toolsets, "S1_MAX_TOOLS", 3)
    with pytest.raises(ValueError, match="at most 3"):
        build_tool_sets(parse_args("s1", []), "s1", specs, ["get_topics"], ToolSetConfig())
    build_tool_sets(parse_args("llm", []), "llm", specs, ["get_topics"], ToolSetConfig())


# ---------------------------------------------------------------- the whole run, with test doubles

TEXT_TO_TOOL = {
    "Which are the available topics?": "get_topics",
    "What do you see?": "get_zed_object_labels",
    "Go towards the bag.": "go_to_detected_object",
    "Drive to the person.": "go_to_detected_object",
}
# what a model writes for the object (the default is "bag")
ARGUMENTS = {"Drive to the person.": {"target_object": "human"}}


class FakeRecorder:
    def __init__(self, path, interval_ms=1000, command="tegrastats", append=False):
        self.path, self.status, self.lines, self.append = path, "recording", 0, append

    def start(self, *args, **kwargs):
        return True

    def stop(self):
        pass

    def last_temperature(self):
        return None


class FakeMCP:
    def __init__(self, *args, **kwargs):
        pass

    async def __aenter__(self):
        return self

    async def __aexit__(self, *exc):
        return False

    async def list_tools(self):
        return make_specs()

    async def call_tool(self, name, arguments):
        return {"percentage": 80.0}


class FakeClient:
    model = "m1"

    def __init__(self):
        self.model_info = {"digest": "d1"}

    async def version(self):
        return "0.40"

    async def runtime_info(self):
        return {"parameters": "", "context_length_max": 8192, "loaded_context_length": 4096}

    async def aclose(self):
        pass


class RunAgent:
    def __init__(self, count, log, crash_after=None, hook=None):
        self.count, self.log, self.crash_after, self.hook = count, log, crash_after, hook

    async def handle(self, text, order_seed=None):
        self.log.append((self.count, text))
        if self.hook is not None:
            self.hook(len(self.log))
            await asyncio.sleep(
                0.05
            )  # a real request waits for the network: the event loop gets to see signals
        if self.crash_after is not None and len([1 for c, _ in self.log if c is not None]) > self.crash_after:
            raise KeyboardInterrupt
        tool = TEXT_TO_TOOL.get(text, NO_TOOL)
        arguments = ARGUMENTS.get(text) or (
            {"target_object": "bag"} if tool == "go_to_detected_object" else {}
        )
        return Reply(
            text="x",
            selected=tool,
            arguments=arguments,
            options=["get_topics", "get_nodes"],
            probabilities={tool: 0.8, "get_nodes": 0.2},
            usage=Usage(input_tokens=1200, first_input_tokens=1000, calls=1),
        )


@pytest.fixture
def harness(monkeypatch, tmp_path):
    """Replaces what needs a robot: MCP, Ollama, tegrastats, the clock and the agents."""
    monkeypatch.setenv("HOME", str(tmp_path / "home"))
    state = {"log": [], "builds": [], "crash_after": None, "on_call": None}

    def build_agent(args, backend, client, mcp, specs, **kwargs):
        state["builds"].append((len(specs), kwargs))
        return RunAgent(len(specs), state["log"], state["crash_after"], state["on_call"])

    async def prepare_model(client, backend, console, margin):
        return None

    async def no_clock(console, **kwargs):
        return "unknown"

    monkeypatch.setattr(bench, "MCPClient", FakeMCP)
    monkeypatch.setattr(bench, "TegrastatsRecorder", FakeRecorder)
    monkeypatch.setattr(bench, "wait_for_clock", no_clock)
    monkeypatch.setattr(bench, "command_output", lambda *c: "")
    monkeypatch.setattr(bench, "available_mb", lambda: 4000.0)
    monkeypatch.setattr(main_module, "create_client", lambda args, backend: FakeClient())
    monkeypatch.setattr(main_module, "prepare_model", prepare_model)
    monkeypatch.setattr(main_module, "build_agent", build_agent)
    monkeypatch.setattr(main_module, "server_params", lambda args: None)
    monkeypatch.setattr(main_module, "rosbridge_check", lambda ip, port: lambda: None)
    state["out"] = tmp_path / "runs"
    return state


def argv(harness, *extra):
    base = [
        "--out",
        str(harness["out"]),
        "--delay",
        "0",
        "--baseline-seconds",
        "0",
        "--no-tegrastats",
        "--no-warmup",
    ]
    return [*base, *extra]


def only_run(harness):
    (folder,) = list(harness["out"].iterdir())
    return folder, json.loads((folder / "run.json").read_text())


async def test_a_default_run_is_the_first_benchmark_with_the_new_columns(harness):
    assert await bench.run(parse_args("s1", argv(harness, "-n", "2")), "s1") == 0
    folder, meta = only_run(harness)
    assert sorted(p.name for p in folder.glob("*.csv")) == ["hard.csv", "medium.csv", "simple.csv"]
    with open(folder / "simple.csv", newline="") as f:
        rows = list(csv.DictReader(f))
    assert len(rows) == 2 and {r["pass"] for r in rows} == {"T"} and {r["tool_set"] for r in rows} == {"all"}
    assert rows[0]["tools_count"] == str(len(make_specs())) and rows[0]["ctx_fill"] == "0.244"
    assert meta["completed"] and meta["requests"] == 6 and meta["schedule"]["requests"] == 6
    assert [s["label"] for s in meta["tool_sets"]] == ["all"] and meta["selection_only"] is False
    assert meta["queries_fingerprint"] and meta["required_tools"] and "cache_policy" in meta
    assert meta["ollama_runtime"]["loaded_context_length"] == 4096
    # the planner can use every tool, and the agent is built once for the one set
    assert len(harness["builds"]) == 1 and harness["builds"][0][1]["planner_tools"] == {
        s.name for s in make_specs()
    }


async def test_a_sweep_runs_every_tool_set_and_warms_up_at_each_change(harness):
    args = parse_args(
        "llm",
        argv(
            harness,
            "-n",
            "2",
            "--queries",
            "simple",
            "medium",
            "--tool-count",
            "3",
            "5",
            "--distractor-seeds",
            "1",
            "2",
        ),
    )
    args.no_warmup = False
    assert await bench.run(args, "llm") == 0
    folder, meta = only_run(harness)
    assert [s["label"] for s in meta["tool_sets"]] == ["n3-s1", "n5-s1", "n3-s2", "n5-s2"]
    assert meta["requests"] == 4 * 2 * 2 and meta["schedule"]["requests"] == 16
    with open(folder / "simple.csv", newline="") as f:
        rows = list(csv.DictReader(f))
    assert {(r["tool_set"], r["tools_count"], r["distractor_seed"]) for r in rows} == {
        ("n3-s1", "3", "1"),
        ("n5-s1", "5", "1"),
        ("n3-s2", "3", "2"),
        ("n5-s2", "5", "2"),
    }
    assert len({r["tools_fingerprint"] for r in rows}) == 4
    sizes = sorted(len(s["tools"]) for s in meta["tool_sets"])
    assert sizes == [3, 3, 5, 5]
    # one agent per set; the warm-up of the run plus one at each of the three changes of set
    assert len(harness["builds"]) == 4 and len(harness["log"]) == 16 + 1 + 3


async def test_selection_only_and_ollama_options_reach_the_agent_and_the_metadata(harness):
    args = parse_args(
        "llm", argv(harness, "-n", "1", "--selection-only", "--num-ctx", "2048", "--temperature", "0")
    )
    assert await bench.run(args, "llm") == 0
    _, meta = only_run(harness)
    assert harness["builds"][0][1]["selection_only"] is True
    assert meta["selection_only"] is True and meta["ollama_options"] == {"num_ctx": 2048, "temperature": 0.0}
    with open(next(only_run(harness)[0].glob("simple.csv")), newline="") as f:
        assert next(csv.DictReader(f))["ctx_fill"] == "0.488"  # 1000 tokens in a 2048 context


async def test_determinism_check_is_saved(harness):
    assert await bench.run(parse_args("s1", argv(harness, "-n", "1", "--check-determinism", "3")), "s1") == 0
    _, meta = only_run(harness)
    assert meta["determinism"]["requests"] == 3 and meta["determinism"]["identical_choice"] is True
    assert len(harness["log"]) == 3 + 3  # the check and the three requests


async def test_a_bad_query_or_tool_set_stops_before_measuring(harness, capsys):
    assert await bench.run(parse_args("s1", argv(harness, "--queries", "nope")), "s1") == 1
    assert await bench.run(parse_args("s1", argv(harness, "--tool-set", "L9")), "s1") == 1
    assert await bench.run(parse_args("s1", argv(harness, "--tool-count", "1")), "s1") == 1
    assert not harness["out"].exists() or not any(harness["out"].glob("*/simple.csv"))


async def test_an_interrupted_run_can_be_resumed_without_repeating_requests(harness):
    sweep = ["-n", "2", "--queries", "simple", "medium", "--tool-count", "3", "5"]
    harness["crash_after"] = 5
    with pytest.raises(KeyboardInterrupt):
        await bench.run(parse_args("llm", argv(harness, *sweep)), "llm")
    folder, meta = only_run(harness)
    assert meta["completed"] is False and meta["requests"] == 5
    done_before = read_done(folder)
    assert len(done_before) == 5

    harness["crash_after"] = None
    harness["log"].clear()
    assert await bench.run(parse_args("llm", argv(harness, *sweep, "--resume", str(folder))), "llm") == 0
    _, meta = only_run(harness)
    assert meta["completed"] is True and meta["requests"] == 8 and len(meta["resumed_at"]) == 1
    assert len(harness["log"]) == 3  # only what was missing
    assert len(read_done(folder)) == 8
    for query in ("simple", "medium"):
        text = (folder / f"{query}.csv").read_text()
        assert text.count("index,started_at") == 1
        assert len(list(csv.DictReader(text.splitlines()))) == 4


async def test_resume_refuses_different_arguments_and_foreign_folders(harness):
    assert await bench.run(parse_args("llm", argv(harness, "-n", "1", "--tool-count", "3")), "llm") == 0
    folder, _ = only_run(harness)
    different = parse_args("llm", argv(harness, "-n", "2", "--tool-count", "3", "--resume", str(folder)))
    assert await bench.run(different, "llm") == 1
    other_options = parse_args(
        "llm", argv(harness, "-n", "1", "--tool-count", "3", "--num-ctx", "1024", "--resume", str(folder))
    )
    assert await bench.run(other_options, "llm") == 1
    assert await bench.run(parse_args("llm", argv(harness, "--resume", str(folder / "missing"))), "llm") == 1


def test_summary_warns_when_the_prompt_may_have_been_cut():
    from rich.console import Console

    rows = [dict(row_for(reply("get_topics", usage=Usage(first_input_tokens=3900)), num_ctx=4096))]
    console = Console(record=True, width=120)
    bench.summarize(console, rows)
    text = console.export_text()
    assert "pass 1/1" in text and "cut" in text


# ---------------------------------------------------------------- tegrastats log of a resumed run


def test_tegrastats_log_is_continued_not_rewritten_when_appending(tmp_path):
    import stat
    import time

    from tegrastats import TegrastatsRecorder

    script = tmp_path / "fake-tegrastats"
    script.write_text(
        '#!/bin/bash\nwhile true; do echo "05-25-2026 09:34:43 RAM 1/2MB tj@50.0C"; sleep 0.05; done\n'
    )
    script.chmod(script.stat().st_mode | stat.S_IEXEC)
    log = tmp_path / "tegrastats.log"
    log.write_text("OLD LINE\n")
    recorder = TegrastatsRecorder(log, interval_ms=50, command=str(script), append=True)
    assert recorder.start()
    time.sleep(0.3)
    recorder.stop()
    lines = log.read_text().splitlines()
    assert lines[0] == "OLD LINE" and len(lines) >= 3
    rewritten = TegrastatsRecorder(log, interval_ms=50, command=str(script))
    assert rewritten.start()
    rewritten.stop()
    assert "OLD LINE" not in log.read_text()


# ---------------------------------------------------------------- the words the tool understands for an object


def go_to(argument, strict=False):
    spec = make_query("q", "x", ["go_to_detected_object"], {"target_object": ["person"]})
    return evaluate("q", reply("go_to_detected_object", {"target_object": argument}), spec, strict)


def test_an_alias_of_the_tool_is_a_right_argument_and_is_marked():
    exact, alias = go_to("person"), go_to("human")
    assert exact.passed and exact.args_ok is True and exact.args_alias is False
    assert alias.passed and alias.args_ok is True and alias.args_alias is True
    assert go_to("people").passed and go_to("The Person.").args_alias is False


def test_strict_arguments_reject_the_alias():
    strict = go_to("human", strict=True)
    assert not strict.passed and strict.args_ok is False and strict.args_alias is False
    assert go_to("person", strict=True).passed


def test_another_object_is_still_wrong():
    assert not go_to("dog").passed and not go_to("backpack").passed and not go_to("").passed


def test_the_alias_column_and_the_error_class_of_a_request():
    spec = make_query("q", "x", ["go_to_detected_object"], {"target_object": ["person"]})
    right = reply("go_to_detected_object", {"target_object": "human"})
    assert row_for(right, spec)["args_via_alias"] == "T" and row_for(right, spec)["pass"] == "T"
    assert row_for(right, spec, strict_args=True)["pass"] == "F"
    assert row_for(right, spec, strict_args=True)["error_class"] == "wrong_args"
    exact = reply("go_to_detected_object", {"target_object": "person"})
    assert row_for(exact, spec)["args_via_alias"] == "F" and row_for(exact, spec)["error_class"] == "ok"
    assert row_for(reply("get_topics"), make_query("n", "x", ["get_topics"]))["args_via_alias"] == ""


def test_strict_args_option_and_its_default():
    assert parse_args("s1", []).strict_args is False
    assert parse_args("llm", ["--strict-args"]).strict_args is True


async def test_a_run_counts_the_alias_unless_it_is_strict(harness):
    assert (
        await bench.run(parse_args("s1", argv(harness, "-n", "2", "--queries", "goto_person_en")), "s1") == 0
    )
    folder, meta = only_run(harness)
    with open(folder / "goto_person_en.csv", newline="") as f:
        rows = list(csv.DictReader(f))
    assert {(r["pass"], r["args_via_alias"], r["arguments"]) for r in rows} == {
        ("T", "T", '{"target_object": "human"}')
    }
    assert meta["strict_args"] is False

    # another output folder: two runs of the same second would share the folder (its name is date, backend, model)
    strict_out = harness["out"].parent / "strict_runs"
    strict = argv(
        harness, "-n", "2", "--queries", "goto_person_en", "--strict-args", "--out", str(strict_out)
    )
    assert await bench.run(parse_args("s1", strict), "s1") == 0
    (strict_folder,) = list(strict_out.iterdir())
    with open(strict_folder / "goto_person_en.csv", newline="") as f:
        strict_rows = list(csv.DictReader(f))
    assert {(r["pass"], r["error_class"]) for r in strict_rows} == {("F", "wrong_args")}
    assert json.loads((strict_folder / "run.json").read_text())["strict_args"] is True


# ---------------------------------------------------------------- a board without tegrastats


class MissingRecorder(FakeRecorder):
    """tegrastats is not on the robot (or not allowed): it cannot record."""

    def start(self, *args, **kwargs):
        self.status = "unavailable: 'tegrastats' not found"
        return False


def with_tegrastats(harness, *extra):
    """The arguments of `argv`, but with tegrastats on and a short idle baseline."""
    base = ["--out", str(harness["out"]), "--delay", "0", "--baseline-seconds", "0.01", "--no-warmup"]
    return [*base, "-n", "1", "--queries", "simple", *extra]


async def test_a_run_without_tegrastats_says_so_and_skips_the_idle_baseline(harness, monkeypatch, capsys):
    monkeypatch.setattr(bench, "TegrastatsRecorder", MissingRecorder)
    assert await bench.run(parse_args("s1", with_tegrastats(harness)), "s1") == 0
    out = capsys.readouterr().out
    assert "tegrastats is not recording" in " ".join(out.split()) and "no RAM, CPU, GPU, power" in " ".join(
        out.split()
    )
    folder, meta = only_run(harness)
    assert meta["tegrastats"]["status"].startswith("unavailable") and "baseline" not in meta
    assert (
        meta["completed"] is True and (folder / "simple.csv").exists()
    )  # the choices are saved all the same


async def test_with_tegrastats_the_baseline_is_recorded(harness):
    assert await bench.run(parse_args("s1", with_tegrastats(harness)), "s1") == 0
    _, meta = only_run(harness)
    assert meta["tegrastats"]["status"] == "recording" and set(meta["baseline"]) == {"start", "end"}


async def test_require_tegrastats_stops_the_run_before_measuring(harness, monkeypatch, capsys):
    monkeypatch.setattr(bench, "TegrastatsRecorder", MissingRecorder)
    assert await bench.run(parse_args("s1", with_tegrastats(harness, "--require-tegrastats")), "s1") == 1
    assert "not found" in capsys.readouterr().out and harness["log"] == []


async def test_tegrastats_switched_off_on_purpose_is_not_a_warning(harness, capsys):
    assert await bench.run(parse_args("s1", with_tegrastats(harness, "--no-tegrastats")), "s1") == 0
    assert "not recording" not in capsys.readouterr().out
    assert only_run(harness)[1]["tegrastats"]["status"] == "disabled"


# ---------------------------------------------------------------- `all` next to the levels


def sets_for(*argv_, specs=None):
    from toolsets import ToolSetConfig

    config = ToolSetConfig(tiers=[("L1", ["get_nodes"]), ("L2", ["move_robot", "stop_robot"]), ("L3", ["*"])])
    args = parse_args("s1", list(argv_))
    return build_tool_sets(args, "s1", specs or make_specs(), ["get_topics"], config)


def test_all_can_be_asked_for_next_to_the_levels():
    sets, notes = sets_for("--tool-set", "L1", "L2", "all")
    assert [s.label for s in sets] == ["L1", "L2", "all"] and notes == []
    assert [s.count for s in sets] == [2, 4, len(make_specs())]  # few tools to every tool


def test_all_alone_is_the_full_set_with_its_usual_name():
    sets, _ = sets_for("--tool-set", "all")
    assert [(s.label, s.count) for s in sets] == [("all", len(make_specs()))]


def test_all_is_left_out_when_a_level_already_holds_every_tool():
    sets, notes = sets_for("--tool-set", "L1", "L3", "all")
    assert [s.label for s in sets] == ["L1", "L3"]
    assert notes == ["all has the same tools as L3: skipped"]


def test_all_can_be_combined_with_sets_of_random_distractors():
    sets, _ = sets_for("--tool-set", "L1", "all", "--tool-count", "5", "--distractor-seeds", "1")
    assert [s.label for s in sets] == ["L1", "all", "n5-s1"]


async def test_a_run_tests_every_level_and_all_in_one_go(harness):
    # the fake catalogue of the tests has 9 tools, so the real tiers (36 tools) do not apply: use a file
    tiers = harness["out"].parent / "tiers.json"
    tiers.parent.mkdir(parents=True, exist_ok=True)
    tiers.write_text(
        json.dumps({"tiers": [{"name": "L1", "add": ["get_nodes"]}, {"name": "L2", "add": ["move_robot"]}]})
    )
    args = parse_args(
        "s1",
        argv(
            harness,
            "-n",
            "2",
            "--queries",
            "simple",
            "--toolsets-file",
            str(tiers),
            "--tool-set",
            "L1",
            "L2",
            "all",
        ),
    )
    assert await bench.run(args, "s1") == 0
    folder, meta = only_run(harness)
    assert [s["label"] for s in meta["tool_sets"]] == ["L1", "L2", "all"]
    with open(folder / "simple.csv", newline="") as f:
        rows = list(csv.DictReader(f))
    assert len(rows) == 6 and {(r["tool_set"], r["tools_count"]) for r in rows} == {
        ("L1", "2"),
        ("L2", "3"),
        ("all", "9"),
    }


# ---------------------------------------------------------------- a slow model must not look stuck


async def test_the_determinism_check_tells_after_every_request():
    seen = []
    agent = Scripted([reply("a"), reply("a"), reply("a")])
    await check_determinism(
        agent, "x", 3, on_request=lambda done, total, seconds: seen.append((done, total, seconds))
    )
    assert [(d, t) for d, t, _ in seen] == [(1, 3), (2, 3), (3, 3)] and all(s >= 0 for _, _, s in seen)


def test_the_check_uses_the_job_with_the_fewest_tools(specs):
    big, small = (
        random_sets(specs, ["get_topics"], [6, 3], [1])[1],
        random_sets(specs, ["get_topics"], [3], [1])[0],
    )
    mid = random_sets(specs, ["get_topics"], [5], [1])[0]
    jobs = [Job("q", 1, mid), Job("q", 1, big), Job("q", 1, small), Job("q", 2, small)]
    assert bench.cheapest_job(jobs) == Job("q", 1, small)  # the first of the smallest
    assert bench.cheapest_job([Job("q", 1), Job("q", 2, mid)]) == Job(
        "q", 2, mid
    )  # no set = all the tools = the most


async def test_in_a_sweep_the_check_runs_on_the_smallest_set_and_shows_its_progress(harness, capsys):
    specs = make_specs()
    sets = random_sets(specs, ["get_topics"], [3, 6], [1])
    seed = next(
        s
        for s in range(200)
        if build_sweep_schedule(["simple"], sets, 2, "interleaved", s)[0].tool_set.count == 6
    )  # a run whose first request would use the big set
    argv_ = argv(
        harness, "--queries", "simple", "-n", "2", "--tool-count", "3", "6", "--distractor-seeds", "1"
    )
    argv_ += ["--order", "interleaved", "--seed", str(seed), "--check-determinism", "3"]
    assert await bench.run(parse_args("s1", argv_), "s1") == 0
    out = " ".join(capsys.readouterr().out.split())
    assert (
        "Checking determinism (3 identical requests, n3-s1: 3 tools)" in out and "1/3" in out and "3/3" in out
    )
    assert "in all" in out and "DETERMINISM=0" in out
    first_three = [count for count, _ in harness["log"][:3]]
    assert first_three == [3, 3, 3]  # the check never used the 6-tool agent
    _, meta = only_run(harness)
    assert meta["determinism"]["requests"] == 3 and meta["determinism"]["tool_set"] == "n3-s1"


# ---------------------------------------------------------------- a process that dies must leave a run that can be resumed


def run_json_of(harness) -> dict:
    (folder,) = list(harness["out"].iterdir())
    return json.loads((folder / "run.json").read_text(encoding="utf-8"))


async def test_run_json_exists_while_the_run_is_going_on(harness):
    seen = {}

    def look(call_number):
        if call_number == 3:  # in the middle of the measurements
            seen["meta"] = run_json_of(harness)

    harness["on_call"] = look
    sweep = ["-n", "3", "--queries", "simple", "--tool-count", "3"]
    assert await bench.run(parse_args("llm", argv(harness, *sweep)), "llm") == 0
    meta = seen["meta"]
    assert meta["completed"] is False  # not finished, but there: a resume needs it
    assert {"schedule", "tool_sets", "model_digest", "ollama_options", "queries_fingerprint"} <= set(meta)
    assert meta["tegrastats"]["status"] == "disabled" and meta["measurement_start"]


async def test_a_run_killed_without_a_chance_to_save_can_still_be_resumed(harness):
    """After a kill, a power cut or a freeze only what was saved before is on disk: the rows of the CSV files and
    the run.json of the last step. That must be enough."""
    sweep = ["-n", "2", "--queries", "simple", "medium", "--tool-count", "3", "5"]
    stash = {}

    def remember(call_number):
        if call_number == 1:  # the first measured request: run.json of the checkpoints is already there
            (folder,) = list(harness["out"].iterdir())
            stash["path"] = folder / "run.json"
            stash["text"] = stash["path"].read_text(encoding="utf-8")

    harness["on_call"] = remember
    harness["crash_after"] = 5
    with pytest.raises(KeyboardInterrupt):
        await bench.run(parse_args("llm", argv(harness, *sweep)), "llm")
    folder = stash["path"].parent
    stash["path"].write_text(
        stash["text"], encoding="utf-8"
    )  # as if the process had not reached its `finally`
    assert len(read_done(folder)) == 5 and json.loads(stash["path"].read_text())["completed"] is False

    harness["on_call"] = None
    harness["crash_after"] = None
    harness["log"].clear()
    assert await bench.run(parse_args("llm", argv(harness, *sweep, "--resume", str(folder))), "llm") == 0
    assert len(harness["log"]) == 3 and len(read_done(folder)) == 8  # only what was missing
    assert json.loads((folder / "run.json").read_text())["completed"] is True


async def test_a_lost_connection_ends_the_run_like_ctrl_c_and_saves_it(harness):
    import os
    import signal

    handler_before = signal.getsignal(signal.SIGHUP)

    def hang_up(call_number):
        if call_number == 3:
            os.kill(os.getpid(), signal.SIGHUP)  # what the robot gets when the ssh connection drops

    harness["on_call"] = hang_up
    sweep = ["-n", "4", "--queries", "simple", "--tool-count", "3"]
    with pytest.raises(asyncio.CancelledError):
        await bench.run_guarded(parse_args("llm", argv(harness, *sweep)), "llm")
    folder, meta = only_run(harness)
    assert (
        meta["completed"] is False and 2 <= meta["requests"] < 4
    )  # the request cut short is not counted and "finished_at" in meta
    assert len(read_done(folder)) == meta["requests"]
    assert signal.getsignal(signal.SIGHUP) == handler_before  # the handlers installed for the run are gone

    harness["on_call"] = None
    harness["log"].clear()
    assert await bench.run(parse_args("llm", argv(harness, *sweep, "--resume", str(folder))), "llm") == 0
    assert json.loads((folder / "run.json").read_text())["completed"] is True


async def test_run_guarded_is_a_plain_run_when_nothing_happens(harness):
    assert (
        await bench.run_guarded(parse_args("s1", argv(harness, "-n", "1", "--queries", "simple")), "s1") == 0
    )
    assert only_run(harness)[1]["completed"] is True


# ---------------------------------------------------------------- a slow LLM: one failed request must not end the run


class Failing:
    """Answers `good` times and then fails: what a thinking model that never stops does after the timeout."""

    def __init__(self, good):
        self.good, self.calls = good, 0

    async def handle(self, text, **kwargs):
        self.calls += 1
        if self.calls > self.good:
            from ollama_api import OllamaError

            raise OllamaError("Chat request timed out: no answer after 300 s")
        return reply("a")


async def test_a_failed_request_ends_the_determinism_check_with_what_was_answered():
    agent = Failing(good=2)
    result = await check_determinism(agent, "x", 10)
    assert agent.calls == 3  # it does not go on: every further request would wait for the timeout again
    assert result["answered"] == 2 and result["requests"] == 10
    assert result["choices"] == {"a": 2} and result["identical_choice"] is True
    assert "timed out" in result["error"] and result["error"].startswith("OllamaError")


async def test_with_fewer_than_two_answers_the_check_does_not_claim_anything():
    result = await check_determinism(Failing(good=1), "x", 5)
    assert result["answered"] == 1 and result["identical_choice"] is None
    result = await check_determinism(Failing(good=0), "x", 5)
    assert result["answered"] == 0 and result["choices"] == {} and result["identical_choice"] is None


async def test_a_check_without_failures_has_no_error_fields():
    result = await check_determinism(Scripted([reply("a"), reply("a")]), "x", 2)
    assert "error" not in result and "answered" not in result


async def test_a_timeout_in_the_determinism_check_does_not_take_the_run_down(harness):
    from ollama_api import OllamaError

    def time_out(call_number):
        if call_number == 3:
            raise OllamaError("Chat request timed out: no answer after 300 s")

    harness["on_call"] = time_out
    sweep = ["-n", "2", "--queries", "simple", "--tool-count", "3", "--check-determinism", "4"]
    assert await bench.run(parse_args("llm", argv(harness, *sweep)), "llm") == 0
    folder, meta = only_run(harness)
    assert meta["completed"] is True and meta["requests"] == 2  # the measurements were all made
    check = meta["determinism"]
    assert check["answered"] == 2 and check["requests"] == 4 and "timed out" in check["error"]


def test_the_llm_runner_has_options_for_a_model_that_thinks_too_long():
    args = parse_args("llm", ["--num-predict", "1024", "--request-timeout", "900", "--num-ctx", "4096"])
    assert args.request_timeout == 900 and ollama_options(args) == {"num_ctx": 4096, "num_predict": 1024}
    assert ollama_options(parse_args("llm", [])) is None  # nothing asked: the model's own defaults
    with pytest.raises(SystemExit):  # a System One model has no such options
        parse_args("s1", ["--num-predict", "1024"])


def test_the_client_of_the_runner_uses_the_timeout_asked_for():
    base = parse_args("llm", [])
    assert main_module.create_client(base, "llm").timeout == 300.0  # unchanged default
    slow = parse_args("llm", ["--request-timeout", "900", "--num-predict", "512"])
    slow.ollama_options = ollama_options(slow)
    client = main_module.create_client(slow, "llm")
    assert client.timeout == 900 and client.options == {"num_predict": 512}


async def test_run_json_records_the_timeout_of_an_llm_run(harness):
    sweep = ["-n", "1", "--queries", "simple", "--tool-count", "3", "--check-determinism", "0"]
    assert await bench.run(parse_args("llm", argv(harness, *sweep, "--request-timeout", "900")), "llm") == 0
    assert "request_timeout_s" in only_run(harness)[1]


# ---------------------------------------------------------------- a robot that stopped abruptly leaves damaged files


def test_the_intact_part_of_a_damaged_file_ends_at_its_last_complete_line():
    from bench import intact_part

    assert intact_part(b"a,b\n1,2\n3,4\n") == b"a,b\n1,2\n3,4\n"  # nothing wrong: nothing cut
    assert (
        intact_part(b"a,b\n1,2\n3,4\n" + b"\x00" * 600) == b"a,b\n1,2\n3,4\n"
    )  # the NUL tail of a power cut
    assert intact_part(b"a,b\n1,2\n3,") == b"a,b\n1,2\n"  # a line that was cut
    assert intact_part(b"a,b\n1,2\n3,4" + b"\x00" * 9) == b"a,b\n1,2\n"  # cut, and then NULs
    assert intact_part(b"\x00\x00") == b"" and intact_part(b"") == b""


def test_repairing_a_run_folder_cuts_only_the_damaged_files(tmp_path):
    from bench import repair_run_files

    good = b"index,query\n1,a\n2,a\n"
    (tmp_path / "ok.csv").write_bytes(good)
    (tmp_path / "bad.csv").write_bytes(good + b"3,a\n" + b"\x00" * 648)
    (tmp_path / "cut.csv").write_bytes(good + b"3,")
    (tmp_path / "tegrastats.log").write_bytes(b"line one\nline two\nline th" + b"\x00" * 53)
    (tmp_path / "run.json").write_text("{}")  # not a data file: left alone
    notes = repair_run_files(tmp_path)
    assert len(notes) == 3 and all("damaged end removed" in n for n in notes)
    assert (tmp_path / "ok.csv").read_bytes() == good
    assert (tmp_path / "bad.csv").read_bytes() == good + b"3,a\n"
    assert (tmp_path / "cut.csv").read_bytes() == good
    assert (tmp_path / "tegrastats.log").read_bytes() == b"line one\nline two\n"
    assert repair_run_files(tmp_path) == []  # a second time there is nothing to do
    assert repair_run_files(tmp_path / "missing") == []


def test_the_requests_already_done_are_read_from_a_damaged_file(tmp_path):
    header = ",".join(["index", "query", "tool_set"])
    (tmp_path / "q.csv").write_bytes(f"{header}\n1,q,L1\n2,q,L1\n3,q,".encode() + b"\x00" * 40)
    assert read_done(tmp_path) == {("q", "L1", 1), ("q", "L1", 2)}  # the cut third row is not a row


async def test_a_run_that_stopped_abruptly_is_resumed_after_its_files_are_repaired(harness):
    sweep = ["-n", "2", "--queries", "simple", "medium", "--tool-count", "3", "5"]
    harness["crash_after"] = 5
    with pytest.raises(KeyboardInterrupt):
        await bench.run(parse_args("llm", argv(harness, *sweep)), "llm")
    folder, _ = only_run(harness)
    # what a power cut leaves: the last row half written, then NUL bytes, in every file that was being written
    for name in ("simple.csv", "medium.csv"):
        with open(folder / name, "ab") as handle:
            handle.write(b"9,half a row" + b"\x00" * 300)
    with open(folder / "tegrastats.log", "ab") as handle:
        handle.write(b"10-27-2026 16:43:00 RAM 58" + b"\x00" * 53)

    harness["crash_after"] = None
    harness["log"].clear()
    assert await bench.run(parse_args("llm", argv(harness, *sweep, "--resume", str(folder))), "llm") == 0
    _, meta = only_run(harness)
    assert meta["completed"] is True and meta["requests"] == 8 and len(harness["log"]) == 3
    assert len(meta["repaired_files"]) == 1 and len(meta["repaired_files"][0]) >= 2  # said in run.json
    for query in ("simple", "medium"):
        data = (folder / f"{query}.csv").read_bytes()
        assert b"\x00" not in data and b"half a row" not in data
        assert (
            len(list(csv.DictReader(data.decode().splitlines()))) == 4
        )  # and the new rows follow the good ones
    assert not list(folder.glob("*.tmp"))  # run.json is written aside and renamed: no leftover


async def test_run_json_is_replaced_whole_and_leaves_nothing_behind(harness):
    assert await bench.run(parse_args("llm", argv(harness, "-n", "1", "--tool-count", "3")), "llm") == 0
    folder, meta = only_run(harness)
    assert meta["completed"] is True and sorted(p.name for p in folder.glob("run.json*")) == ["run.json"]
