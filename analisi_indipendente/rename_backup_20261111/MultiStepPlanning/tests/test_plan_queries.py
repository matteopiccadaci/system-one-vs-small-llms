"""Planning queries: the file, and how a plan is judged."""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any

import pytest

from plan_queries import (
    ERROR_CLASSES,
    classify_plan,
    evaluate_plan,
    load_plan_queries,
    make_plan_query,
    parse_plan_queries,
    required_plan_tools,
    select_plan_queries,
)


@dataclass
class Made:
    tool: str
    arguments: dict[str, Any] = field(default_factory=dict)


GO = Made("go_to_detected_object", {"target_object": "backpack"})
RIGHT = Made("move_robot", {"direction": "right"})
LEFT = Made("move_robot", {"direction": "left"})


def go_then_right(**kwargs):
    return make_plan_query(
        "go_then_right",
        "Go towards the backpack, then go right.",
        [
            {"tools": ["go_to_detected_object"], "args": {"target_object": ["backpack"]}},
            {"tools": ["move_robot"], "args": {"direction": ["right"]}},
        ],
        **kwargs,
    )


def battery_and_look(**kwargs):
    return make_plan_query(
        "battery_and_look",
        "Check the battery and tell me what you see.",
        [{"tools": ["get_battery_state"]}, {"tools": ["get_zed_object_labels"]}],
        **kwargs,
    )


# ---------------------------------------------------------------- the file


def test_the_bundled_file_has_the_first_query_with_its_two_steps():
    queries = load_plan_queries()
    query = queries["go_then_right"]
    assert query.text == "Go towards the backpack, then go right."
    assert query.expected == "go_to_detected_object>move_robot"
    assert query.steps[0].args == {"target_object": frozenset({"backpack"})}
    assert query.steps[1].args == {"direction": frozenset({"right"})}
    assert query.ordered


ENGLISH = [
    "go_then_right",
    "battery_then_forward",
    "look_then_person",
    "person_then_stop",
    "left_then_right",
    "battery_and_look",
    "look_backpack_left",
    "topics_nodes_battery",
]


def test_by_default_only_the_english_plan_queries_run_and_ids_are_honoured_in_any_language():
    queries = load_plan_queries()
    assert [q.id for q in select_plan_queries(queries)] == ENGLISH
    assert [q.id for q in select_plan_queries(queries, langs=None)] == [*ENGLISH, "go_then_right_it"]
    assert [q.id for q in select_plan_queries(queries, ids=["go_then_right_it"])] == ["go_then_right_it"]


def test_the_eight_queries_have_the_plans_that_were_agreed():
    queries = load_plan_queries()
    plans = {q: queries[q].expected for q in ENGLISH}
    assert plans == {
        "go_then_right": "go_to_detected_object>move_robot",
        "battery_then_forward": "get_battery_state>move_robot",
        "look_then_person": "get_zed_object_labels>go_to_detected_object",
        "person_then_stop": "go_to_detected_object>stop_robot",
        "left_then_right": "move_robot>move_robot",
        "battery_and_look": "get_battery_state>get_zed_object_labels",
        "look_backpack_left": "get_zed_object_labels>go_to_detected_object>move_robot",
        "topics_nodes_battery": "get_topics>get_nodes>get_battery_state",
    }
    assert [q for q in ENGLISH if not queries[q].ordered] == ["battery_and_look"]
    assert queries["look_backpack_left"].steps[2].args == {"direction": frozenset({"left"})}
    assert queries["person_then_stop"].steps[0].args == {"target_object": frozenset({"person"})}


def test_the_bundled_queries_are_at_most_ten_with_two_or_three_steps_and_need_known_tools():
    from tool_snapshot import load_tool_specs

    queries = load_plan_queries()
    assert len(queries) <= 10 * 2  # at most 10 per language
    known = {s.name for s in load_tool_specs()}
    for query in queries.values():
        assert 2 <= len(query.steps) <= 3, query.id
        assert set(query.tools) <= known, query.id


def test_an_unknown_id_or_tag_is_refused():
    queries = load_plan_queries()
    with pytest.raises(ValueError, match="Unknown query id"):
        select_plan_queries(queries, ids=["nope"])
    with pytest.raises(ValueError, match="No query has the tag"):
        select_plan_queries(queries, tags=["nope"])


@pytest.mark.parametrize(
    "data, message",
    [
        ({"queries": []}, "non-empty"),
        ({"queries": [{"id": "a", "text": " ", "steps": [{"tools": ["x"]}]}]}, "needs an 'id' and a 'text'"),
        ({"queries": [{"id": "a", "text": "t", "steps": []}]}, "no steps"),
        ({"queries": [{"id": "a", "text": "t", "steps": [{"tools": []}]}]}, "at least one tool"),
        (
            {"queries": [{"id": "a", "text": "t", "steps": [{"tools": ["x"]}]}] * 2},
            "Duplicate query id",
        ),
    ],
)
def test_a_badly_made_file_is_refused(data, message):
    with pytest.raises(ValueError, match=message):
        parse_plan_queries(data)


def test_required_tools_are_every_tool_of_every_step_once():
    assert required_plan_tools([go_then_right(), battery_and_look()]) == [
        "go_to_detected_object",
        "move_robot",
        "get_battery_state",
        "get_zed_object_labels",
    ]


# ---------------------------------------------------------------- a right plan


def test_the_right_plan_passes():
    result = evaluate_plan(go_then_right(), [GO, RIGHT])
    assert result.passed and result.tools_ok and result.args_ok is True and result.first_ok
    assert (result.matched, result.made, result.expected, result.extra, result.missing) == (2, 2, 2, 0, 0)
    assert classify_plan(go_then_right(), [GO, RIGHT]) == "ok"


def test_a_word_the_tool_resolves_counts_for_the_object_unless_the_run_is_strict():
    query = make_plan_query(
        "go_to_person",
        "Go to the person, then go right.",
        [
            {"tools": ["go_to_detected_object"], "args": {"target_object": ["person"]}},
            {"tools": ["move_robot"], "args": {"direction": ["right"]}},
        ],
    )
    human = Made("go_to_detected_object", {"target_object": "human"})
    assert evaluate_plan(query, [human, RIGHT]).passed
    assert not evaluate_plan(query, [human, RIGHT], strict_args=True).passed


def test_a_tool_that_is_one_of_the_alternatives_of_a_step_is_right_and_its_arguments_are_not_checked():
    query = make_plan_query(
        "q", "t", [{"tools": ["get_zed_object_labels", "get_topics"]}, {"tools": ["move_robot"]}]
    )
    assert evaluate_plan(query, [Made("get_topics"), Made("move_robot")]).passed
    assert query.expected == "get_zed_object_labels+get_topics>move_robot"


# ---------------------------------------------------------------- the ways a plan goes wrong


def test_a_plan_that_stops_early_is_too_short():
    result = evaluate_plan(go_then_right(), [GO])
    assert not result.passed and result.first_ok and result.missing == 1 and result.matched == 1
    assert classify_plan(go_then_right(), [GO]) == "too_short"


def test_a_plan_with_more_steps_than_expected_is_too_long():
    plan = [GO, RIGHT, Made("stop_robot")]
    result = evaluate_plan(go_then_right(), plan)
    assert not result.passed and result.tools_ok is False and result.extra == 1
    assert classify_plan(go_then_right(), plan) == "too_long"


def test_the_first_step_repeated_is_a_wrong_tool_and_is_counted_as_repeated():
    plan = [GO, GO]
    assert classify_plan(go_then_right(), plan) == "wrong_tool"
    result = evaluate_plan(go_then_right(), plan)
    assert result.repeated == 1 and result.first_ok


def test_the_right_tools_in_the_wrong_order_are_a_wrong_order():
    plan = [RIGHT, GO]
    assert classify_plan(go_then_right(), plan) == "wrong_order"
    result = evaluate_plan(go_then_right(), plan)
    assert not result.passed and not result.first_ok and result.matched == 0


def test_the_right_tools_with_a_wrong_argument_are_wrong_args():
    plan = [GO, LEFT]
    result = evaluate_plan(go_then_right(), plan)
    assert not result.passed and result.tools_ok and result.args_ok is False and result.matched == 1
    assert classify_plan(go_then_right(), plan) == "wrong_args"


def test_a_wrong_tool_nothing_and_a_missing_tool():
    assert classify_plan(go_then_right(), [Made("get_topics"), RIGHT]) == "wrong_tool"
    assert classify_plan(go_then_right(), []) == "no_tool"
    assert not evaluate_plan(go_then_right(), []).first_ok
    # the first step is right, the second is another tool altogether
    assert classify_plan(go_then_right(), [GO, Made("stop_robot")]) == "wrong_tool"


def test_a_tool_the_model_was_not_shown_or_that_does_not_exist():
    plan = [GO, Made("teleport")]
    assert (
        classify_plan(go_then_right(), plan, known={"go_to_detected_object", "move_robot"}) == "unknown_tool"
    )
    shown = {"go_to_detected_object", "stop_robot"}
    plan = [GO, RIGHT]
    assert (
        classify_plan(go_then_right(), plan, exposed=shown, strict_args=False) == "ok"
    )  # a right plan is right
    assert classify_plan(go_then_right(), [GO, Made("get_topics")], exposed=shown) == "not_in_set"


def test_the_same_tool_twice_with_different_arguments_is_not_a_repetition():
    query = make_plan_query(
        "square",
        "Go forward, then turn left.",
        [
            {"tools": ["move_robot"], "args": {"direction": ["forward"]}},
            {"tools": ["move_robot"], "args": {"direction": ["left"]}},
        ],
    )
    result = evaluate_plan(query, [Made("move_robot", {"direction": "forward"}), LEFT])
    assert result.passed and result.repeated == 0
    again = evaluate_plan(query, [LEFT, LEFT])
    assert not again.passed and again.repeated == 1


# ---------------------------------------------------------------- queries without an order


def test_an_unordered_query_accepts_the_steps_in_any_order():
    query = battery_and_look(ordered=False)
    battery, look = Made("get_battery_state"), Made("get_zed_object_labels")
    assert evaluate_plan(query, [battery, look]).passed
    assert evaluate_plan(query, [look, battery]).passed
    assert evaluate_plan(query, [look, battery]).first_ok
    assert classify_plan(query, [look]) == "too_short"
    assert classify_plan(query, [look, battery, Made("stop_robot")]) == "too_long"


def test_the_same_steps_in_another_order_fail_an_ordered_query():
    ordered = battery_and_look()
    battery, look = Made("get_battery_state"), Made("get_zed_object_labels")
    assert evaluate_plan(ordered, [battery, look]).passed
    assert not evaluate_plan(ordered, [look, battery]).passed
    assert classify_plan(ordered, [look, battery]) == "wrong_order"


def test_every_class_a_plan_can_get_is_a_declared_one():
    query = go_then_right()
    known = {"go_to_detected_object", "move_robot", "stop_robot", "get_topics"}
    plans = [[GO, RIGHT], [GO], [GO, RIGHT, GO], [RIGHT, GO], [GO, LEFT], [Made("get_topics"), RIGHT], []]
    for plan in plans:
        assert classify_plan(query, plan, known=known) in ERROR_CLASSES
