from __future__ import annotations

import csv
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import bag_ablation as bag  # noqa: E402
import bench_analyze as ba  # noqa: E402

FIELDS = [
    "index",
    "started_at",
    "ended_at",
    "latency_ms",
    "error",
    "backend",
    "model",
    "query",
    "selected_tool",
    "arguments",
    "error_class",
    "tool_set",
    "selection_input_tokens",
    "pass",
]


def request(i, target=None, tool="go_to_detected_object", failed=False, tokens=1000, tool_set="L1"):
    if failed:
        return {
            "index": i,
            "started_at": "2026-11-05T10:00:00",
            "ended_at": "2026-11-05T10:00:05",
            "latency_ms": "5000",
            "error": "HTTP 500",
            "backend": "llm",
            "model": "granite4:3b",
            "query": "hard",
            "selected_tool": "",
            "arguments": "",
            "error_class": "request_failed",
            "tool_set": tool_set,
            "selection_input_tokens": "",
            "pass": "F",
        }
    arguments = {"target_object": target} if target is not None else {}
    right = tool == "go_to_detected_object" and target in ("bag", "Bag", "bags")
    return {
        "index": i,
        "started_at": "2026-11-05T10:00:00",
        "ended_at": "2026-11-05T10:00:04",
        "latency_ms": "4000",
        "error": "",
        "backend": "llm",
        "model": "granite4:3b",
        "query": "hard",
        "selected_tool": tool,
        "arguments": json.dumps(arguments),
        "error_class": "ok" if right else ("wrong_args" if tool == "go_to_detected_object" else "unrelated"),
        "tool_set": tool_set,
        "selection_input_tokens": str(tokens),
        "pass": "T" if right else "F",
    }


def write_run(folder: Path, rows: list[dict], meta: dict) -> None:
    folder.mkdir(parents=True)
    with open(folder / "hard.csv", "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=FIELDS)
        writer.writeheader()
        writer.writerows(rows)
    (folder / "run.json").write_text(json.dumps({"backend": "llm", "model": "granite4:3b", **meta}))


def make_runs(root: Path) -> None:
    october = [request(i, "backpack") for i in range(6)] + [request(6, "bag"), request(7, failed=True)]
    write_run(root / "runs" / "oct", october, {"run_id": "oct"})
    server = [request(i, "backpack") for i in range(5)] + [request(5, "bag"), request(6, tool="get_topics")]
    write_run(root / "runs_bag" / "server", server, {"run_id": "s", "schema_variant": "server"})
    enum = [request(i, "bag", tokens=1040) for i in range(6)] + [request(6, "backpack", tokens=1040)]
    write_run(root / "runs_bag" / "enum", enum, {"run_id": "e", "schema_variant": "enum"})
    # a System One model without runs of the test: left out unless --all-models
    s1 = [{**request(0, "bag"), "model": "tev1:4b-q4_K_M", "backend": "s1"}]
    write_run(root / "runs" / "s1", s1, {"run_id": "t", "backend": "s1", "model": "tev1:4b-q4_K_M"})


def test_the_runs_are_grouped_by_variant_and_the_models_without_variants_are_left_out(tmp_path):
    make_runs(tmp_path)
    data = bag.collect([tmp_path / "runs", tmp_path / "runs_bag"], all_models=False)
    assert list(data) == ["granite4:3b"]
    groups = data["granite4:3b"]
    assert set(groups) == {"originale", "server", "enum"}
    october, server, enum = groups["originale"], groups["server"], groups["enum"]
    assert (october.n, october.failed, october.passed, october.bag) == (8, 1, 1, (1, 7))
    assert (server.n, server.passed, server.bag) == (7, 1, (1, 6))
    assert server.other_tools == {"get_topics": 1}
    assert (enum.passed, enum.bag) == (6, (6, 7))
    assert enum.tokens_by_set() == {"L1": 1040} and server.tokens_by_set() == {"L1": 1000}
    everything = bag.collect([tmp_path / "runs", tmp_path / "runs_bag"], all_models=True)
    assert set(everything) == {"granite4:3b", "tev1:4b-q4_K_M"}


def test_the_report_compares_each_variant_with_the_server_control(tmp_path):
    make_runs(tmp_path)
    report = bag.build_report(bag.collect([tmp_path / "runs", tmp_path / "runs_bag"], all_models=False))
    assert "| granite4:3b | enum | server | 6/7 vs 1/6 |" in report
    # 8 requests, 1 failed: the pass is on the 7 answered (a crash is not a wrong choice)
    assert "| granite4:3b | originale | 1 | 8 | 1 | 1/7 (14 %) | 1/7 (14 %) | backpack 6, bag 1 |" in report
    # the October run is a group of its own, not compared as a variant
    assert "| granite4:3b | originale | server |" not in report


def test_fisher_exact_test():
    assert abs(bag.fisher(6, 7, 1, 6) - 0.029) < 0.001
    assert bag.fisher(5, 10, 5, 10) == 1.0
    assert bag.fisher(0, 0, 1, 2) is None


def test_target_of_reads_and_normalizes_the_argument():
    assert bag.target_of({"arguments": '{"target_object": "The Bag."}'}) == "bag"
    assert bag.target_of({"arguments": "{}"}) == ""
    assert bag.target_of({"arguments": "not json"}) is None


def test_the_main_analysis_leaves_the_runs_of_the_test_out(tmp_path, capsys):
    make_runs(tmp_path / "all")  # the runs of the test copied by mistake next to the others
    result = ba.analyze(tmp_path / "all", tmp_path / "results")
    assert result["runs"] == 2  # October and the System One run; server and enum left out
    assert "2 run(s) of the bag/backpack test" in capsys.readouterr().err
    with open(tmp_path / "results" / "requests.csv", newline="") as f:
        assert {r["run_id"] for r in csv.DictReader(f)} == {"oct", "t"}


def test_cli_writes_the_report(tmp_path):
    make_runs(tmp_path)
    out = tmp_path / "bag.md"
    assert bag.main(["--runs", str(tmp_path / "runs"), str(tmp_path / "runs_bag"), "--out", str(out)]) == 0
    assert out.read_text().startswith("# Prova bag/backpack")
