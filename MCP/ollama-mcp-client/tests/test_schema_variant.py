"""--schema-variant: how go_to_detected_object is described to an LLM in the bag/backpack test
(Benchmark/NOTA_BAG_BACKPACK.md)."""

from __future__ import annotations

import ast
import copy
from pathlib import Path

import pytest
from fakes import make_specs
from test_bench_sweep import RunAgent, argv, harness, only_run  # noqa: F401 - harness is a fixture

import bench
import main as main_module
from bench import (
    apply_schema_variant,
    parse_args,
    schedule_fingerprint,
    schema_variant_metadata,
    target_object_values,
)
from helpers import TARGET_PARAM
from tools import ToolSpec

# go_to_detected_object as the MCP server lists it (saved from the robot in MultiStepPlanning/bench_data)
REAL_GOTO = ToolSpec(
    "go_to_detected_object",
    "Drive the robot towards an object detected by the ZED camera (e.g. a person, a backpack, a suitcase). "
    "The goal is sent to the /go_to_detected_object action and the tool returns right after dispatch.\n"
    "Example:\ngo_to_detected_object(target_object='person')",
    {
        "type": "object",
        "additionalProperties": False,
        "properties": {
            "target_object": {
                "default": "",
                "type": "string",
                "description": "Object name ('person', 'backpack', ...) or a ZED label.\n"
                'Empty string means "any detected object".',
            },
            "stop_distance": {"default": 0.6, "type": "number", "description": "Distance in meters."},
            "timeout_sec": {"default": 60.0, "type": "number", "description": "Timeout."},
            "pick_nearest": {"default": True, "type": "boolean", "description": "Nearest."},
        },
    },
    True,
)


def real_specs() -> list[ToolSpec]:
    return [REAL_GOTO if s.name == "go_to_detected_object" else s for s in make_specs()]


def goto(specs):
    return next(s for s in specs if s.name == "go_to_detected_object")


@pytest.mark.parametrize("variant", [None, "server"])
def test_without_a_variant_or_with_server_the_tools_are_untouched(variant):
    specs = real_specs()
    assert apply_schema_variant(specs, variant) == specs


def test_neutral_takes_backpack_out_of_both_descriptions_and_changes_nothing_else():
    specs = real_specs()
    before = copy.deepcopy(REAL_GOTO.input_schema)
    changed = goto(apply_schema_variant(specs, "neutral"))
    assert "(e.g. a person, a laptop, a suitcase)" in changed.description
    arg = changed.input_schema["properties"]["target_object"]
    assert arg["description"].startswith("Object name ('person', 'laptop', ...) or a ZED label.")
    assert "backpack" not in (changed.description + arg["description"]).lower()
    # only those two words changed: the rest of the description, the schema and the other tools are the same
    assert changed.description.replace("a laptop", "a backpack") == REAL_GOTO.description
    original = before["properties"]["target_object"]
    assert arg["description"].replace("'laptop'", "'backpack'") == original["description"]
    assert {k: v for k, v in arg.items() if k != "description"} == {
        k: v for k, v in original.items() if k != "description"
    }
    assert {k: v for k, v in changed.input_schema["properties"].items() if k != "target_object"} == {
        k: v for k, v in before["properties"].items() if k != "target_object"
    }
    assert "enum" not in arg
    assert REAL_GOTO.input_schema == before  # the original is not modified in place
    others = [s for s in apply_schema_variant(specs, "neutral") if s.name != "go_to_detected_object"]
    assert others == [s for s in specs if s.name != "go_to_detected_object"]


def test_enum_gives_the_values_system_one_chooses_from_and_keeps_the_descriptions():
    changed = goto(apply_schema_variant(real_specs(), "enum"))
    arg = changed.input_schema["properties"]["target_object"]
    assert arg["enum"] == target_object_values()
    assert changed.description == REAL_GOTO.description
    assert arg["description"] == REAL_GOTO.input_schema["properties"]["target_object"]["description"]
    assert "enum" not in REAL_GOTO.input_schema["properties"]["target_object"]
    # the enum reaches the LLM in the function schema of the chat request
    ollama = changed.ollama_schema()["function"]["parameters"]["properties"]["target_object"]
    assert ollama["enum"] == target_object_values()


def test_the_enum_is_the_list_of_system_one_with_any_as_the_empty_string():
    values = target_object_values()
    assert len(values) == len(TARGET_PARAM.options) == 13
    assert {"bag", "backpack", "person", ""} <= set(values) and "any" not in values
    assert values.index("bag") < values.index("backpack")  # the order System One sees


def test_a_variant_that_cannot_be_made_is_refused():
    without_goto = [s for s in real_specs() if s.name != "go_to_detected_object"]
    for variant in ("neutral", "enum"):
        with pytest.raises(ValueError, match="no go_to_detected_object"):
            apply_schema_variant(without_goto, variant)
    with pytest.raises(ValueError, match="no longer has 'a backpack'"):
        apply_schema_variant(make_specs(), "neutral")  # the simple test description has no example
    no_arg = [ToolSpec("go_to_detected_object", REAL_GOTO.description, {"type": "object", "properties": {}})]
    with pytest.raises(ValueError, match="has no argument target_object"):
        apply_schema_variant(no_arg, "enum")
    with pytest.raises(ValueError, match="unknown schema variant"):
        apply_schema_variant(real_specs(), "other")


def test_the_server_still_has_the_words_the_neutral_variant_replaces():
    source = Path(__file__).resolve().parents[2] / "ros-mcp-server" / "ros_mcp" / "tools" / "rosbot.py"
    if not source.is_file():
        pytest.skip("ros-mcp-server is not next to the client")
    tree = ast.parse(source.read_text(encoding="utf-8"))
    (node,) = [
        n for n in ast.walk(tree) if isinstance(n, ast.FunctionDef) and n.name == "go_to_detected_object"
    ]
    (description,) = [
        ast.literal_eval(k.value)
        for d in node.decorator_list
        if isinstance(d, ast.Call)
        for k in d.keywords
        if k.arg == "description"
    ]
    assert description == REAL_GOTO.description  # what the LLM is shown, as saved from the robot
    # the description of target_object comes from the Args section of the docstring
    assert "target_object (str): Object name ('person', 'backpack', ...) or a ZED label." in (
        ast.get_docstring(node) or ""
    )


def test_the_option_is_for_the_llm_only_and_is_recorded_only_when_given():
    assert parse_args("llm", []).schema_variant is None
    assert parse_args("llm", ["--schema-variant", "enum"]).schema_variant == "enum"
    with pytest.raises(SystemExit):
        parse_args("s1", ["--schema-variant", "enum"])
    with pytest.raises(SystemExit):
        parse_args("llm", ["--schema-variant", "other"])
    assert schema_variant_metadata(parse_args("llm", [])) == {}
    assert schema_variant_metadata(parse_args("s1", [])) == {}
    meta = schema_variant_metadata(parse_args("llm", ["--schema-variant", "neutral"]))
    assert meta["schema_variant"] == "neutral" and "'a laptop'" in meta["schema_variant_detail"]


def test_the_schedule_of_an_ordinary_run_is_unchanged_and_a_variant_changes_it():
    sets = []
    plain = schedule_fingerprint([], parse_args("llm", []), sets)
    old_style = schedule_fingerprint([], parse_args("s1", []), sets)  # no such attribute at all
    assert plain == old_style  # the runs made before the option can still be resumed
    fingerprints = {
        schedule_fingerprint([], parse_args("llm", ["--schema-variant", v]), sets)
        for v in ("server", "neutral", "enum")
    }
    assert len(fingerprints) == 3 and plain not in fingerprints


@pytest.fixture
def captured(harness, monkeypatch):  # noqa: F811 - the fixture imported above
    """The tools each agent of the run is built with."""
    seen = []

    def build_agent(args, backend, client, mcp, specs, **kwargs):
        seen.append(specs)
        return RunAgent(len(specs), harness["log"])

    monkeypatch.setattr(main_module, "build_agent", build_agent)
    harness["specs"] = seen
    return harness


async def test_a_run_with_enum_shows_the_llm_the_enum_and_says_so_in_run_json(captured):
    args = parse_args("llm", argv(captured, "-n", "1", "--queries", "hard", "--schema-variant", "enum"))
    assert await bench.run(args, "llm") == 0
    _, meta = only_run(captured)
    assert meta["schema_variant"] == "enum" and "enum" in meta["schema_variant_detail"]
    (specs,) = captured["specs"]
    assert goto(specs).input_schema["properties"]["target_object"]["enum"] == target_object_values()
    ordinary = bench.tools_fingerprint(make_specs())
    assert meta["tools"]["fingerprint"] != ordinary  # the analysis can tell the two descriptions apart


async def test_an_ordinary_run_has_no_variant_in_run_json(captured):
    assert await bench.run(parse_args("llm", argv(captured, "-n", "1", "--queries", "hard")), "llm") == 0
    _, meta = only_run(captured)
    assert "schema_variant" not in meta
    (specs,) = captured["specs"]
    assert "enum" not in goto(specs).input_schema["properties"]["target_object"]


async def test_a_variant_that_cannot_be_made_stops_the_run_before_measuring(captured, capsys):
    # the test server's description has no 'backpack' example to replace
    args = parse_args("llm", argv(captured, "-n", "1", "--queries", "hard", "--schema-variant", "neutral"))
    assert await bench.run(args, "llm") == 1
    assert "no longer has 'a backpack'" in capsys.readouterr().out.replace("\n", " ")  # rich wraps lines
    assert captured["log"] == [] and captured["specs"] == []
