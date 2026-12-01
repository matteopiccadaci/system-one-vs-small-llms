"""Tool sets of the benchmark sweep: nested levels, random distractors, limits and the bundled file."""

from __future__ import annotations

import json

import pytest
from fakes import make_specs

from tools import ToolSpec
from toolsets import (
    ALL_LABEL,
    S1_MAX_TOOLS,
    ToolSet,
    ToolSetConfig,
    check_backend_limits,
    check_required,
    full_set,
    load_toolset_config,
    random_sets,
    tier_sets,
)

CONFIG = ToolSetConfig(
    families={"topics": ["get_topics", "get_topic_type"], "motion": ["move_robot", "stop_robot"]},
    tiers=[("L1", ["get_battery_state"]), ("L2", ["get_nodes"]), ("L3", ["*"])],
)
REQUIRED = ["get_topics", "get_zed_object_labels"]


def names(tool_set: ToolSet) -> set[str]:
    return set(tool_set.names)


# ---------------------------------------------------------------- tiers


def test_tier_sets_are_nested_and_always_hold_the_required_tools(specs):
    sets, notes = tier_sets(specs, CONFIG, REQUIRED, ["L1", "L2", "L3"])
    assert [s.label for s in sets] == ["L1", "L2", "L3"] and notes == []
    assert names(sets[0]) < names(sets[1]) < names(sets[2])
    assert all(set(REQUIRED) <= names(s) for s in sets)
    assert [s.count for s in sets] == [3, 4, len(specs)]
    assert names(sets[2]) == {s.name for s in specs}


def test_a_level_asked_alone_is_still_cumulative(specs):
    (only,), _ = tier_sets(specs, CONFIG, REQUIRED, ["L2"])
    assert names(only) == set(REQUIRED) | {"get_battery_state", "get_nodes"}


def test_the_tools_of_a_set_keep_the_order_of_the_server(specs):
    (tool_set,), _ = tier_sets(specs, CONFIG, REQUIRED, ["L3"])
    assert tool_set.names == tuple(s.name for s in specs)
    (small,), _ = tier_sets(specs, CONFIG, REQUIRED, ["L1"])
    order = [s.name for s in specs]
    assert list(small.names) == sorted(small.names, key=order.index)


def test_a_level_that_adds_nothing_is_skipped_with_a_note(specs):
    config = ToolSetConfig(tiers=[("L1", ["get_nodes"]), ("L2", ["get_nodes"]), ("L3", ["move_robot"])])
    sets, notes = tier_sets(specs, config, REQUIRED, ["L1", "L2", "L3"])
    assert [s.label for s in sets] == ["L1", "L3"]
    assert len(notes) == 1 and "L2" in notes[0] and "L1" in notes[0]


def test_a_level_is_not_skipped_because_of_one_that_was_not_asked_for(specs):
    config = ToolSetConfig(tiers=[("L1", ["get_nodes"]), ("L2", ["get_nodes"]), ("L3", ["move_robot"])])
    sets, notes = tier_sets(specs, config, REQUIRED, ["L2", "L3"])
    assert [s.label for s in sets] == ["L2", "L3"] and notes == []
    assert names(sets[0]) == set(REQUIRED) | {"get_nodes"}


def test_tier_errors_are_explicit(specs):
    with pytest.raises(ValueError, match="Unknown tool set.*L9"):
        tier_sets(specs, CONFIG, REQUIRED, ["L9"])
    with pytest.raises(ValueError, match="does not have: not_a_tool"):
        tier_sets(specs, CONFIG, ["not_a_tool"], ["L1"])
    bad = ToolSetConfig(tiers=[("L1", ["typo_tool"])])
    with pytest.raises(ValueError, match="Tier L1.*typo_tool"):
        tier_sets(specs, bad, REQUIRED, ["L1"])


# ---------------------------------------------------------------- random distractors


def test_random_sets_have_the_requested_size_and_the_required_tools(specs):
    sets = random_sets(specs, REQUIRED, [3, 5], [1])
    assert [(s.label, s.count, s.seed) for s in sets] == [("n3-s1", 3, 1), ("n5-s1", 5, 1)]
    assert all(set(REQUIRED) <= names(s) for s in sets)


def test_random_sets_of_one_seed_are_nested_and_seeds_differ(specs):
    sets = {s.label: s for s in random_sets(specs, REQUIRED, [3, 5, 7], [1, 2])}
    assert names(sets["n3-s1"]) < names(sets["n5-s1"]) < names(sets["n7-s1"])
    assert names(sets["n5-s1"]) != names(sets["n5-s2"])  # which distractors enter depends on the seed


def test_random_sets_are_reproducible(specs):
    first = [s.names for s in random_sets(specs, REQUIRED, [4, 6], [3])]
    assert first == [s.names for s in random_sets(specs, REQUIRED, [4, 6], [3])]


def test_random_sets_reject_impossible_sizes(specs):
    with pytest.raises(ValueError, match="too small"):
        random_sets(specs, REQUIRED, [1], [0])
    with pytest.raises(ValueError, match="too big"):
        random_sets(specs, REQUIRED, [len(specs) + 1], [0])
    with pytest.raises(ValueError, match="does not have"):
        random_sets(specs, ["not_a_tool"], [3], [0])


def test_full_set_has_everything(specs):
    tool_set = full_set(specs)
    assert tool_set.label == ALL_LABEL and tool_set.count == len(specs) and tool_set.seed is None


# ---------------------------------------------------------------- size and limits


def test_chars_grow_with_the_tools(specs):
    small, big = random_sets(specs, REQUIRED, [3, 8], [0])
    assert 0 < small.chars < big.chars


def test_system_one_takes_at_most_254_tools():
    many = tuple(
        ToolSpec(f"t{i}", "d", {"type": "object", "properties": {}}) for i in range(S1_MAX_TOOLS + 1)
    )
    too_big = ToolSet("huge", many)
    check_backend_limits([too_big], "llm")  # the LLM has no such limit
    with pytest.raises(ValueError, match="at most 254"):
        check_backend_limits([too_big], "s1")
    check_backend_limits([ToolSet("ok", many[:S1_MAX_TOOLS])], "s1")


def test_check_required_names_the_missing_tools(specs):
    check_required(specs, ["get_topics"])
    with pytest.raises(ValueError, match="a, b"):
        check_required(specs, ["a", "b"])


# ---------------------------------------------------------------- config file


def test_config_file_is_read_and_families_relate_tools(tmp_path):
    path = tmp_path / "ts.json"
    path.write_text(json.dumps({"families": {"f": ["a", "b"]}, "tiers": [{"name": "L1", "add": ["a"]}]}))
    config = load_toolset_config(path)
    assert config.tiers == [("L1", ["a"])] and config.related("a", "b") and not config.related("a", "c")


def test_config_tier_names_must_be_unique_and_present(tmp_path):
    path = tmp_path / "ts.json"
    path.write_text(json.dumps({"tiers": [{"name": "L1"}, {"name": "L1"}]}))
    with pytest.raises(ValueError, match="unique"):
        load_toolset_config(path)
    path.write_text(json.dumps({"tiers": [{"add": ["a"]}]}))
    with pytest.raises(ValueError, match="name"):
        load_toolset_config(path)


def test_bundled_file_matches_the_server_tools(server_tool_names):
    config = load_toolset_config()
    assert [label for label, _ in config.tiers] == ["L1", "L2", "L3", "L4", "L5"]
    listed = [t for _, add in config.tiers for t in add if t != "*"]
    assert len(listed) == len(set(listed)), "a tool is in two tiers"
    assert set(listed) <= server_tool_names
    assert {t for tools in config.families.values() for t in tools} <= server_tool_names
    # What the last tier (the wildcard) collects. A new tool on the server shows up here: decide its tier.
    assert server_tool_names - set(listed) == {
        "get_parameter",
        "set_parameter",
        "has_parameter",
        "delete_parameter",
        "get_parameters",
        "get_parameter_details",
        "connect_to_robot",
        "ping_robot",
        "get_verified_robot_spec",
        "get_verified_robots_list",
        "analyze_previously_received_image",
    }


def test_bundled_tiers_grow_to_the_whole_server(server_tool_names):
    config = load_toolset_config()
    real = [ToolSpec(n, "d", {"type": "object", "properties": {}}) for n in sorted(server_tool_names)]
    sets, _ = tier_sets(
        real,
        config,
        ["get_topics", "get_zed_object_labels", "go_to_detected_object"],
        ["L1", "L2", "L3", "L4", "L5"],
    )
    counts = [s.count for s in sets]
    assert counts == sorted(counts) and counts[-1] == len(server_tool_names)


def test_the_fake_catalogue_is_a_subset_of_the_real_one(server_tool_names):
    assert {s.name for s in make_specs()} <= server_tool_names
