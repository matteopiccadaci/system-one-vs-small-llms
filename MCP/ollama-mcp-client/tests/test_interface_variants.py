"""Interface variants mixed in one run (--name-variant, --schema-variants), load_s and model_format_error."""

from __future__ import annotations

import csv
import json
import random
from datetime import datetime

import pytest
from fakes import make_specs
from test_bench_sweep import argv, harness, only_run  # noqa: F401 - harness is a fixture

import bench
import main as main_module
from bench import (
    AliasCaller,
    CanonicalAgent,
    InterfaceVariant,
    Job,
    expand_variants,
    interface_variants,
    make_order_seed,
    make_row,
    parse_args,
    rename_tool,
    schedule_fingerprint,
    shown_to_real,
)
from common import Reply, Usage
from queries import LEGACY_QUERIES
from toolsets import ToolSet, full_set

OLD = "get_zed_object_labels"
NEW = "look_around"


def look(specs):
    return next(s for s in specs if s.name in (NEW, OLD))


# ---------------------------------------------------------------- the tools as shown


def test_a_renamed_tool_changes_its_name_and_the_name_in_its_own_description_only():
    specs = [s if s.name != NEW else s.__class__(NEW, f"Read the ZED.\nExample:\n{NEW}()", s.input_schema, s.destructive, s.read_only) for s in make_specs()]  # fmt: skip
    shown = rename_tool(specs, NEW, OLD)
    assert look(shown).name == OLD and look(shown).description == f"Read the ZED.\nExample:\n{OLD}()"
    assert look(shown).input_schema == look(specs).input_schema and look(shown).read_only == look(specs).read_only
    assert [s for s in shown if s.name != OLD] == [s for s in specs if s.name != NEW]
    assert [s.name for s in shown].index(OLD) == [s.name for s in specs].index(NEW)  # same place in the list


@pytest.mark.parametrize(
    "real, shown, message",
    [(NEW, NEW, "the same"), ("missing", OLD, "has no tool"), (NEW, "get_topics", "already the name")],
)
def test_a_rename_that_cannot_be_made_is_refused(real, shown, message):
    with pytest.raises(ValueError, match=message):
        rename_tool(make_specs(), real, shown)


def test_every_set_gets_one_copy_per_variant_with_the_servers_tools_kept_for_judging():
    base = full_set(make_specs())
    sets = expand_variants([base], [InterfaceVariant(NEW), InterfaceVariant(OLD, rename=(NEW, OLD))])
    assert [s.label for s in sets] == [f"all~{NEW}", f"all~{OLD}"]
    assert all(s.base_label == "all" and s.specs == base.specs and s.names == base.names for s in sets)
    assert NEW in [t.name for t in sets[0].seen] and OLD in [t.name for t in sets[1].seen]
    assert shown_to_real(sets[0]) == {} and shown_to_real(sets[1]) == {OLD: NEW}
    assert expand_variants([base], []) == [base]  # an ordinary run: untouched


def test_the_variants_of_a_set_see_the_same_tool_order_and_ordinary_runs_keep_their_seeds():
    base = full_set(make_specs())
    a, b = expand_variants([base], [InterfaceVariant("server", schema="server"), InterfaceVariant("enum", schema="enum")])
    derive = make_order_seed(0)
    assert derive(Job("medium", 3, a)) == derive(Job("medium", 3, b)) == derive(Job("medium", 3, base))
    assert derive(Job("medium", 3, a)) != derive(Job("medium", 4, a))
    other = ToolSet("L1", base.specs)
    assert derive(Job("medium", 3, other)) != derive(Job("medium", 3, base))


def test_variants_from_the_command_line():
    assert interface_variants(parse_args("s1", [])) == []
    names = interface_variants(parse_args("s1", ["--name-variant", f"{NEW}={OLD}"]))
    assert [(v.label, v.rename) for v in names] == [(NEW, None), (OLD, (NEW, OLD))]
    schemas = interface_variants(parse_args("llm", ["--schema-variants", "server", "enum"]))
    assert [(v.label, v.schema) for v in schemas] == [("server", "server"), ("enum", "enum")]
    for bad in (
        ["--name-variant", "look_around"],
        ["--schema-variants", "enum"],
        ["--name-variant", f"{NEW}={OLD}", "--schema-variants", "server", "enum"],
        ["--schema-variant", "enum", "--schema-variants", "server", "enum"],
    ):
        with pytest.raises(ValueError):
            interface_variants(parse_args("llm", bad))
    with pytest.raises(SystemExit):  # System One has no schema variants
        parse_args("s1", ["--schema-variants", "server", "enum"])


def test_the_variants_change_the_schedule_fingerprint_only_when_given():
    sets = [full_set(make_specs())]
    plain = schedule_fingerprint([], parse_args("s1", []), sets)
    named = schedule_fingerprint([], parse_args("s1", ["--name-variant", f"{NEW}={OLD}"]), sets)
    assert plain != named


# ---------------------------------------------------------------- the answers, judged with the server's names


class ShownAgent:
    """Chooses the tool that shows the ZED objects, under whatever name it was shown (or a fixed name)."""

    def __init__(self, specs, answer=None):
        self.specs, self.answer = list(specs), answer

    async def handle(self, text, order_seed=None):
        names = [s.name for s in self.specs]
        random.Random(order_seed).shuffle(names)
        chosen = self.answer or next(n for n in names if n in (NEW, OLD))
        return Reply(text="x", selected=chosen, options=names, first_option=names[0],
                     probabilities={chosen: 0.9}, usage=Usage(calls=1, load_s=2.5))  # fmt: skip


async def test_a_renamed_choice_is_given_back_with_the_servers_name():
    agent = CanonicalAgent(ShownAgent(rename_tool(make_specs(), NEW, OLD)), {OLD: NEW})
    reply = await agent.handle("What do you see?", order_seed=7)
    assert reply.selected == NEW and NEW in reply.options and OLD not in reply.options
    assert reply.probabilities == {NEW: 0.9}


async def test_the_servers_name_used_although_it_was_not_shown_counts_as_invented():
    agent = CanonicalAgent(ShownAgent(rename_tool(make_specs(), NEW, OLD), answer=NEW), {OLD: NEW})
    reply = await agent.handle("What do you see?")
    assert reply.selected == f"{NEW} [not shown]"
    row = make_row(index=1, query="medium", backend="llm", model="m", reply=reply, error="",
                   started=datetime.now(), ended=datetime.now(), latency_s=1.0,
                   known_tools={s.name for s in make_specs()})  # fmt: skip
    assert row["pass"] == "F" and row["error_class"] == "unknown_tool"


async def test_the_alias_caller_runs_the_servers_tool():
    calls = []

    class Caller:
        async def call_tool(self, name, arguments):
            calls.append(name)
            return {}

    await AliasCaller(Caller(), {OLD: NEW}).call_tool(OLD, {})
    await AliasCaller(Caller(), {OLD: NEW}).call_tool("get_topics", {})
    assert calls == [NEW, "get_topics"]


def test_rows_have_load_s_and_a_tool_call_ollama_cannot_read_is_a_wrong_answer_not_a_failure():
    now = datetime.now()
    reply = Reply(text="x", selected=NEW, usage=Usage(calls=1, load_s=2.5))
    row = make_row(index=1, query="medium", backend="llm", model="m", reply=reply, error="",
                   started=now, ended=now, latency_s=3.0)  # fmt: skip
    assert row["load_s"] == "2.500" and list(row)[-1] == "pass"
    no_reload = make_row(index=1, query="medium", backend="llm", model="m", reply=Reply(text="x", selected=NEW, usage=Usage(calls=1)),
                         error="", started=now, ended=now, latency_s=3.0)  # fmt: skip
    s1 = make_row(index=1, query="medium", backend="s1", model="m", reply=Reply(text="", selected=NEW, usage=Usage(calls=1)),
                  error="", started=now, ended=now, latency_s=3.0)  # fmt: skip
    assert no_reload["load_s"] == "0.000" and s1["load_s"] == ""  # System One does not report a load time
    xml = make_row(index=1, query="medium", backend="llm", model="m", reply=None,
                   error="Ollama chat HTTP 500: XML syntax error on line 5: element <function> closed by </parameter>",
                   started=now, ended=now, latency_s=3.0)  # fmt: skip
    assert xml["error_class"] == "model_format_error" and xml["pass"] == "F"
    crash = make_row(index=1, query="medium", backend="llm", model="m", reply=None,
                     error="Ollama chat HTTP 500: model runner has unexpectedly stopped",
                     started=now, ended=now, latency_s=3.0)  # fmt: skip
    assert crash["error_class"] == "request_failed"
    assert LEGACY_QUERIES["medium"].accepted_tools == (NEW,)


# ---------------------------------------------------------------- a whole run


@pytest.fixture
def shown(harness, monkeypatch):  # noqa: F811 - the fixture imported above
    built = []

    def build_agent(args, backend, client, mcp, specs, **kwargs):
        built.append((list(specs), mcp))
        return ShownAgent(specs)

    monkeypatch.setattr(main_module, "build_agent", build_agent)
    harness["built"] = built
    return harness


async def test_a_run_with_a_name_variant_mixes_both_names_in_pairs_and_judges_both_with_the_servers_tools(shown):
    args = parse_args("s1", argv(shown, "-n", "3", "--queries", "medium", "--order", "interleaved",
                                 "--tool-order", "shuffle", "--name-variant", f"{NEW}={OLD}"))  # fmt: skip
    assert await bench.run(args, "s1") == 0
    folder, meta = only_run(shown)
    with open(folder / "medium.csv", newline="") as f:
        rows = list(csv.DictReader(f))
    assert sorted({r["tool_set"] for r in rows}) == [f"all~{OLD}", f"all~{NEW}"] and len(rows) == 6
    assert {r["selected_tool"] for r in rows} == {NEW} and {r["pass"] for r in rows} == {"T"}
    by = {(r["tool_set"], r["index"]): r for r in rows}
    for i in ("1", "2", "3"):  # pairs: the same tool order for the two names
        assert by[(f"all~{NEW}", i)]["expected_position"] == by[(f"all~{OLD}", i)]["expected_position"]
        assert by[(f"all~{NEW}", i)]["first_option"] == by[(f"all~{OLD}", i)]["first_option"]
    assert by[(f"all~{NEW}", "1")]["tools_fingerprint"] != by[(f"all~{OLD}", "1")]["tools_fingerprint"]
    assert meta["interface_variants"] == [
        {"label": NEW, "rename": None, "schema": None},
        {"label": OLD, "rename": [NEW, OLD], "schema": None},
    ]
    old = next(s for s in meta["tool_sets"] if s["label"] == f"all~{OLD}")
    assert OLD in old["shown_tools"] and NEW in old["tools"] and old["base_label"] == "all"
    agents = {tuple(s.name for s in specs): mcp for specs, mcp in shown["built"]}
    assert any(OLD in names for names in agents) and any(NEW in names for names in agents)
    assert isinstance(next(m for n, m in agents.items() if OLD in n), AliasCaller)
    assert "zed_at_start" in meta and "zed_at_end" in meta
    json.dumps(meta)  # run.json stays plain JSON
