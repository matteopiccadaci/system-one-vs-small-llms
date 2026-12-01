"""Benchmark queries: loading, selection and the bundled file."""

from __future__ import annotations

import json

import pytest

from queries import (
    argument_matches,
    LEGACY_QUERIES,
    load_queries,
    make_query,
    normalize_value,
    parse_queries,
    required_tools,
    resolve_langs,
    select_queries,
)


def test_legacy_queries_are_the_ones_of_the_first_benchmark():
    assert list(LEGACY_QUERIES) == ["simple", "medium", "hard"]
    hard = LEGACY_QUERIES["hard"]
    assert hard.primary == "go_to_detected_object" and hard.args == {"target_object": {"bag", "bags"}}


def test_normalize_value():
    assert normalize_value("The bag.") == "bag" and normalize_value(None) == ""


def test_a_query_without_tools_expects_no_tool_and_no_arguments():
    query = make_query("n", "hello")
    assert not query.expects_tool and query.primary == "" and query.group == "no_tool"
    with pytest.raises(ValueError, match="arguments are expected"):
        make_query("bad", "x", [], {"a": ["b"]})


def test_group_defaults_to_the_primary_tool_and_arguments_are_normalized():
    query = make_query("q", "x", ["get_topics", "get_nodes"], {"a": ["The Bag."]})
    assert query.group == "get_topics" and query.args == {"a": {"bag"}}
    assert query.as_dict()["accepted_tools"] == ["get_topics", "get_nodes"]


def test_parse_errors():
    with pytest.raises(ValueError, match="non-empty"):
        parse_queries({"queries": []})
    with pytest.raises(ValueError, match="id.*text"):
        parse_queries({"queries": [{"id": "a"}]})
    with pytest.raises(ValueError, match="Duplicate"):
        parse_queries({"queries": [{"id": "a", "text": "x"}, {"id": "a", "text": "y"}]})


def test_select_by_id_tag_and_default():
    queries = parse_queries(
        {
            "queries": [
                {"id": "a", "text": "x", "accepted_tools": ["t1"], "tags": ["legacy"]},
                {"id": "b", "text": "y", "accepted_tools": ["t2"], "tags": ["ext"]},
                {"id": "c", "text": "z", "tags": ["ext", "no_tool"]},
            ]
        }
    )
    assert [q.id for q in select_queries(queries)] == ["a"]
    assert [q.id for q in select_queries(queries, tags=["ext"])] == ["b", "c"]
    assert [q.id for q in select_queries(queries, ids=["c", "a"])] == ["c", "a"]
    with pytest.raises(ValueError, match="Unknown query id.*zzz"):
        select_queries(queries, ids=["zzz"])
    with pytest.raises(ValueError, match="No query has"):
        select_queries(queries, tags=["nothing"])


def test_required_tools_are_the_union_of_the_accepted_ones_in_order():
    queries = parse_queries(
        {
            "queries": [
                {"id": "a", "text": "x", "accepted_tools": ["t1", "t2"]},
                {"id": "b", "text": "y", "accepted_tools": ["t2", "t3"]},
                {"id": "c", "text": "z"},
            ]
        }
    )
    assert required_tools(queries.values()) == ["t1", "t2", "t3"]


def test_missing_default_file_falls_back_to_the_legacy_queries(monkeypatch, tmp_path):
    import queries as module

    monkeypatch.setattr(module, "DEFAULT_QUERIES_FILE", tmp_path / "nope.json")
    assert load_queries() == dict(LEGACY_QUERIES)


def test_bundled_file_has_the_legacy_queries_unchanged():
    queries = load_queries()
    for qid, legacy in LEGACY_QUERIES.items():
        assert queries[qid].text == legacy.text and queries[qid].accepted_tools == legacy.accepted_tools
        assert queries[qid].args == legacy.args
    assert [q.id for q in select_queries(queries)] == ["simple", "medium", "hard"]


def test_bundled_extended_set(server_tool_names):
    queries = load_queries()
    extended = select_queries(queries, tags=["ext"], langs=None)  # the whole file, whatever the language
    assert len(extended) >= 25
    needed = required_tools(extended)
    assert set(needed) <= server_tool_names
    assert len(needed) == 10
    groups = {}
    for q in extended:
        groups.setdefault(q.group, []).append(q)
    assert all(len(g) >= 2 for g in groups.values()), "every tool has paraphrases"
    assert sum(1 for q in extended if not q.expects_tool) >= 3
    assert {q.lang for q in extended} == {"en", "it"}
    assert len({q.text for q in queries.values()}) == len(queries), "two queries have the same text"


def test_queries_in_other_languages_are_hidden_unless_asked_for():
    queries = load_queries()
    visible = select_queries(queries, tags=["ext"])
    assert visible and {q.lang for q in visible} == {"en"}
    assert "topics_it" not in {q.id for q in visible}
    italian = select_queries(queries, tags=["ext"], langs=["it"])
    assert italian and {q.lang for q in italian} == {"it"}
    both = select_queries(queries, tags=["ext"], langs=None)
    assert len(both) == len(visible) + len(italian)
    assert [q.id for q in select_queries(queries, ids=["topics_it"])] == ["topics_it"]  # an id is explicit


def test_a_tag_without_queries_in_the_language_says_so():
    queries = parse_queries({"queries": [{"id": "a", "text": "x", "lang": "it", "tags": ["ext"]}]})
    with pytest.raises(ValueError, match="in en"):
        select_queries(queries, tags=["ext"])


def test_resolve_langs():
    assert resolve_langs(None) == ("en",) and resolve_langs([]) == ("en",)
    assert resolve_langs(["IT", "en"]) == ("it", "en")
    assert resolve_langs(["en", "all"]) is None


def test_the_command_line_hides_other_languages_by_default():
    from bench import parse_args

    assert parse_args("s1", []).query_lang is None
    assert parse_args("s1", ["--query-lang", "it"]).query_lang == ["it"]


def test_file_roundtrip(tmp_path):
    path = tmp_path / "q.json"
    path.write_text(
        json.dumps({"queries": [{"id": "a", "text": "x", "accepted_tools": ["t"], "lang": "it"}]})
    )
    assert load_queries(path)["a"].lang == "it"


# ---------------------------------------------------------------- arguments that name an object


def test_the_exact_word_always_counts():
    assert argument_matches("target_object", "The Person.", {"person"}) == (True, False)
    assert argument_matches("target_object", "bags", {"bag", "bags"}) == (True, False)
    assert argument_matches("direction", "Forward", {"forward"}) == (True, False)


def test_the_words_the_tool_understands_count_for_an_object_argument():
    assert argument_matches("target_object", "human", {"person"}) == (True, True)
    assert argument_matches("target_object", "people", {"person"}) == (True, True)
    assert argument_matches("target_object", "go to the human", {"person"}) == (True, True)


def test_a_different_object_or_an_unknown_word_does_not():
    assert argument_matches("target_object", "backpack", {"bag", "bags"}) == (False, False)  # another label
    assert argument_matches("target_object", "dog", {"person"}) == (False, False)
    assert argument_matches("target_object", "", {"person"}) == (False, False)
    assert argument_matches("target_object", None, {"person"}) == (False, False)


def test_strict_mode_wants_the_exact_word():
    assert argument_matches("target_object", "human", {"person"}, strict=True) == (False, False)
    assert argument_matches("target_object", "person", {"person"}, strict=True) == (True, False)


def test_other_arguments_have_no_aliases():
    assert argument_matches("direction", "ahead", {"forward"}) == (False, False)
    assert argument_matches("direction", "human", {"person"}) == (False, False)
