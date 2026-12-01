"""confronto_rename.py: il confronto prima/dopo il rename deve essere equo (stessi modelli, condizioni e tool)."""

from __future__ import annotations

import csv
import json
import sys
from pathlib import Path
from types import SimpleNamespace

import pytest

HERE = Path(__file__).resolve()
sys.path.insert(0, str(HERE.parents[1]))  # analysis/

import confronto_rename as cr  # noqa: E402

OLD, NEW = "get_zed_object_labels", "look_around"
FIELDS = ["index", "query", "tool_set", "pass", "error_class", "error", "selected_tool", "first_option",
          "expected_position", "latency_ms", "output_tokens"]
ARGS = SimpleNamespace(allow_condition_mismatch=False, allow_digest_mismatch=False)


def row(query="see", label="L2", index=1, passed=True, failed=False, first="move_robot", position="2",
        selected=None, latency=1000, tokens=10):
    return {
        "index": index, "query": query, "tool_set": label, "pass": "T" if passed else "F",
        "error_class": cr.FAILED if failed else ("ok" if passed else "no_tool"),
        "error": "Ollama chat HTTP 500" if failed else "", "selected_tool": "" if failed else (selected or "x"),
        "first_option": first, "expected_position": position, "latency_ms": latency, "output_tokens": tokens,
    }


def write_run(root: Path, name: str, rows: list[dict], *, model="m", backend="llm", kind="single", digest="abc",
              started="2026-11-01T10:00:00", sets=None, tool=NEW, queries=None, **cond) -> Path:
    folder = root / name
    folder.mkdir(parents=True)
    sets = sets or {"L2": [tool, "move_robot", "get_nodes"]}
    queries = queries or [{"id": "see", "accepted_tools": [tool]}]
    meta = {
        "run_id": name, "model": model, "backend": backend, "model_digest": digest, "started_at": started,
        "tool_order": "shuffle", "seed": 0, "order": "interleaved", "prompts_fingerprint": "pf",
        "selection_only": True, "ollama_options": {"num_ctx": 8192}, "completed": True,
        "tool_sets": [{"label": k, "tools": v} for k, v in sets.items()], "queries_spec": queries,
    }
    if kind == "plan":
        meta.update(kind="planning", max_steps=5)
        meta.pop("selection_only")
    meta.update(cond)
    (folder / "run.json").write_text(json.dumps(meta), encoding="utf-8")
    groups: dict[str, list[dict]] = {}
    for r in rows:
        groups.setdefault("plans" if kind == "plan" else r["query"], []).append(r)
    for stem, rs in groups.items():
        with (folder / f"{stem}.csv").open("w", newline="", encoding="utf-8") as f:
            w = csv.DictWriter(f, fieldnames=FIELDS)
            w.writeheader()
            w.writerows(rs)
    return folder


def run_compare(tmp_path: Path, kind="single", args=ARGS):
    ren = cr.Renamer(OLD, NEW)
    old, _ = cr.load_runs(tmp_path / "old", ren, {}, [])
    new, _ = cr.load_runs(tmp_path / "new", ren, {}, [])
    return cr.compare(kind, old, new, ren, args)


def test_statistics_match_known_values():
    assert cr.fisher(1, 9, 11, 3) == pytest.approx(0.002759, abs=1e-5)
    assert cr.fisher(5, 5, 5, 5) == pytest.approx(1.0)
    assert cr.mcnemar(0, 6) == pytest.approx(2 / 64)
    assert cr.mcnemar(0, 0) is None
    assert cr.holm([0.01, 0.04, 0.03, None]) == pytest.approx([0.03, 0.06, 0.06, None])
    lo, hi = cr.wilson(0, 10)
    assert lo == 0 and hi == pytest.approx(0.2775, abs=1e-3)


def test_sets_are_matched_by_content_after_the_rename_and_another_l1_is_left_out(tmp_path):
    # old L1 has a distractor more (other queries were run with it): it must not be compared with the new L1
    write_run(tmp_path / "old", "o", [row(label="L1"), row(label="L2")], tool=OLD,
              sets={"L1": [OLD, "move_robot", "get_topics"], "L2": [OLD, "move_robot", "get_nodes"]})
    write_run(tmp_path / "new", "n", [row(label="L1"), row(label="L2")],
              sets={"L1": [NEW, "move_robot"], "L2": [NEW, "move_robot", "get_nodes"]})
    res = run_compare(tmp_path)
    assert [(c["set"], c["old_n"], c["new_n"]) for c in res.cells] == [("L2 (3 tool)", 1, 1)]
    assert res.unmatched == {("L1 (3 tool)", "solo nei vecchi"): 1, ("L1 (2 tool)", "solo nei nuovi"): 1}


def test_a_set_with_another_label_but_the_same_tools_is_compared(tmp_path):
    write_run(tmp_path / "old", "o", [row(label="L1")], tool=OLD, sets={"L1": [OLD, "move_robot", "get_nodes"]})
    write_run(tmp_path / "new", "n", [row(label="L2")])
    res = run_compare(tmp_path)
    assert [c["set"] for c in res.cells] == ["L1 vecchio = L2 nuovo (3 tool)"]
    assert res.pairs == []  # another label means another order of the tools: no request-by-request pairs


def test_failed_requests_are_not_counted_as_wrong_choices(tmp_path):
    old_rows = [row(index=i) for i in range(1, 6)] + [row(index=i, passed=False, failed=True) for i in range(6, 11)]
    write_run(tmp_path / "old", "o", old_rows, tool=OLD, sets={"L2": [OLD, "move_robot", "get_nodes"]})
    write_run(tmp_path / "new", "n", [row(index=i) for i in range(1, 11)])
    res = run_compare(tmp_path)
    pooled = res.pooled[0]
    assert (pooled["old_k"], pooled["old_n"], pooled["new_k"], pooled["new_n"]) == (5, 5, 10, 10)
    assert res.failed == [{"model": "m", "query": "see", "old": (5, 10), "new": (0, 10)}]


def test_old_runs_with_other_conditions_are_left_out_and_the_reason_is_given(tmp_path):
    write_run(tmp_path / "old", "o", [row()], tool=OLD, sets={"L2": [OLD, "move_robot", "get_nodes"]},
              tool_order="server", ollama_options={})
    write_run(tmp_path / "new", "n", [row()])
    res = run_compare(tmp_path)
    assert res.pooled == []
    reasons = " ".join(res.checks[0]["reasons"])
    assert "ordine dei tool: server invece di shuffle" in reasons and "num_ctx: None invece di 8192" in reasons
    forced = run_compare(tmp_path, args=SimpleNamespace(allow_condition_mismatch=True, allow_digest_mismatch=False))
    assert len(forced.pooled) == 1


def test_another_build_of_the_model_is_not_compared(tmp_path):
    write_run(tmp_path / "old", "o", [row()], tool=OLD, sets={"L2": [OLD, "move_robot", "get_nodes"]}, digest="old")
    write_run(tmp_path / "new", "n", [row()], digest="new")
    res = run_compare(tmp_path)
    assert res.pooled == [] and not res.checks[0]["same_digest"]
    assert "altro digest (old)" in res.checks[0]["reasons"]


def test_request_by_request_pairs_need_the_same_order_of_the_tools(tmp_path):
    old_rows = [row(index=1, passed=False, first=OLD), row(index=2, passed=False), row(index=3, passed=True)]
    new_rows = [row(index=1, passed=True, first=NEW), row(index=2, passed=True, first="get_nodes"), row(index=3)]
    write_run(tmp_path / "old", "o", old_rows, tool=OLD, sets={"L2": [OLD, "move_robot", "get_nodes"]})
    write_run(tmp_path / "new", "n", new_rows)
    res = run_compare(tmp_path)
    assert res.order_mismatch == {"m": 1}  # index 2: another first tool, so another order
    (pair,) = res.pairs
    assert (pair["pairs"], pair["only_new"], pair["only_old"], pair["both"]) == (2, 1, 0, 1)


def test_when_two_runs_give_the_same_cell_the_latest_is_used(tmp_path):
    write_run(tmp_path / "old", "o", [row()], tool=OLD, sets={"L2": [OLD, "move_robot", "get_nodes"]})
    write_run(tmp_path / "new", "first", [row(passed=False)], started="2026-11-11T10:00:00")
    write_run(tmp_path / "new", "second", [row(passed=True)], started="2026-11-16T10:00:00")
    res = run_compare(tmp_path)
    assert (res.pooled[0]["new_k"], res.pooled[0]["new_n"]) == (1, 1)
    assert any("first ignorato in 1 celle" in d for d in res.duplicates)


def test_planning_queries_are_split_into_those_with_the_tool_and_the_controls(tmp_path):
    queries = [{"id": "look", "steps": [{"tools": [NEW]}, {"tools": ["move_robot"]}]},
               {"id": "move", "steps": [{"tools": ["move_robot"]}]}]
    old_q = json.loads(json.dumps(queries).replace(NEW, OLD))
    rows = [row(query="look"), row(query="move")]
    write_run(tmp_path / "old", "o", rows, kind="plan", tool=OLD, queries=old_q, sets={"L2": [OLD, "move_robot", "get_nodes"]})
    write_run(tmp_path / "new", "n", rows, kind="plan", queries=queries)
    res = run_compare(tmp_path, kind="plan")
    assert {(g["uses_tool"], g["queries"]) for g in res.groups} == {(True, 1), (False, 1)}


def test_main_writes_the_report_and_the_csv(tmp_path):
    sets = {"L2": [OLD, "move_robot", "get_nodes"]}
    write_run(tmp_path / "s_old", "o", [row(index=i, passed=i > 5) for i in range(1, 11)], tool=OLD, sets=sets)
    write_run(tmp_path / "s_new", "n", [row(index=i) for i in range(1, 11)])
    out = tmp_path / "out"
    code = cr.main(["--single-old", str(tmp_path / "s_old"), "--single-new", str(tmp_path / "s_new"),
                    "--plan-old", str(tmp_path / "none"), "--plan-new", str(tmp_path / "none2"), "--out", str(out)])
    assert code == 0
    text = (out / "confronto_rename.md").read_text(encoding="utf-8")
    assert "5/10 (50%)" in text and "10/10 (100%)" in text
    assert "MultiStep (pianificazione): non confrontato" in text
    assert (out / "confronto_query.csv").read_text().count("\n") == 2


def test_decision_time_is_the_one_of_the_reports():
    s1 = {"selection_s": "0.8", "arguments_s": "0.3", "tool_s": "0.5", "latency_ms": "1600"}
    assert cr.decision_s(s1, "single") == pytest.approx(1.1)
    assert cr.decision_s({"latency_ms": "60000", "load_s": "50"}, "plan") == pytest.approx(10.0)
