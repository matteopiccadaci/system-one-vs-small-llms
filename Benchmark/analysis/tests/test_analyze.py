from __future__ import annotations

import csv
import json
import sys
from datetime import datetime, timedelta
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import bench_analyze as ba  # noqa: E402

# a real tegrastats line (JetPack 6) recorded on the robot
REAL_LINE = (
    "05-25-2026 09:34:43 RAM 2071/7617MB (lfb 51x4MB) CPU [14%@729,11%@729,14%@729,11%@729,13%@1344,9%@729] "
    "EMC_FREQ 3%@204 GR3D_FREQ 0%@[305] NVDEC off NVJPG off NVJPG1 off VIC off OFA off APE 200 "
    "cpu@53.812C soc2@52.125C soc0@54.031C gpu@54.718C tj@54.718C soc1@54.406C "
    "VDD_IN 3747mW/3747mW VDD_CPU_GPU_CV 676mW/676mW VDD_SOC 1116mW/1116mW"
)


def tegra_line(t: datetime, ram=2000, cpu=10, gpu=0, power=3000, tj=50.0) -> str:
    return (
        f"{t:%m-%d-%Y %H:%M:%S} RAM {ram}/7617MB (lfb 51x4MB) CPU [{cpu}%@729,{cpu}%@729] "
        f"EMC_FREQ 3%@204 GR3D_FREQ {gpu}%@[305] NVDEC off APE 200 cpu@50C tj@{tj}C "
        f"VDD_IN {power}mW/{power}mW VDD_CPU_GPU_CV 600mW/600mW"
    )


# ---------------------------------------------------------------- tegrastats parsing


def test_parse_real_tegrastats_line():
    s = ba.parse_tegrastats_line(REAL_LINE)
    assert s.t == datetime(2026, 5, 25, 9, 34, 43)
    assert (s.ram_used_mb, s.ram_total_mb) == (2071, 7617)
    assert s.cpu_load_pct == pytest.approx((14 + 11 + 14 + 11 + 13 + 9) / 6) and s.cpu_max_load_pct == 14
    assert s.gr3d_load_pct == 0 and s.emc_load_pct == 3
    assert s.temps_c["tj"] == 54.718 and s.temps_c["gpu"] == 54.718
    assert s.power_mw["VDD_IN"] == 3747 and s.power_mw["VDD_CPU_GPU_CV"] == 676


def test_lines_without_a_timestamp_are_ignored():
    assert ba.parse_tegrastats_line("garbage") is None
    assert ba.parse_tegrastats_line("") is None


def test_window_widens_to_whole_seconds_and_falls_back_to_the_nearest_sample():
    t0 = datetime(2026, 10, 20, 12, 0, 0)
    samples = [
        ba.parse_tegrastats_line(tegra_line(t0 + timedelta(seconds=i), ram=1000 + i)) for i in range(10)
    ]
    got = ba.window(
        samples,
        t0 + timedelta(seconds=2, milliseconds=300),
        t0 + timedelta(seconds=4, milliseconds=100),
    )
    assert [s.ram_used_mb for s in got] == [1002, 1003, 1004, 1005]
    short = ba.window(
        samples,
        t0 + timedelta(seconds=20),
        t0 + timedelta(seconds=20, milliseconds=500),
    )
    assert [s.ram_used_mb for s in short] == [1009]  # nothing inside: nearest sample
    assert ba.window([], t0, t0) == []


# ---------------------------------------------------------------- statistics


def test_percentile_and_wilson():
    assert ba.percentile([1, 2, 3, 4, 5], 90) == 5 and ba.percentile([], 50) is None
    low, high = ba.wilson(50, 100)
    assert 40 < low < 41 and 59 < high < 60
    assert ba.wilson(0, 0) == (0.0, 0.0)
    low, high = ba.wilson(10, 10)
    assert low > 69 and high == pytest.approx(100.0)


# ---------------------------------------------------------------- a whole run


T0 = datetime(2026, 10, 20, 12, 0, 0)


def row(
    query,
    index,
    start_s,
    dur_s,
    passed,
    tool,
    model="tev1:0.8b",
    backend="s1",
    error="",
    **extra,
):
    started = T0 + timedelta(seconds=start_s)
    base = {
        "index": index,
        "started_at": started.isoformat(timespec="milliseconds"),
        "ended_at": (started + timedelta(seconds=dur_s)).isoformat(timespec="milliseconds"),
        "latency_ms": f"{dur_s * 1000:.3f}",
        "error": error,
        "backend": backend,
        "model": model,
        "query": query,
        "expected_tool": {
            "simple": "get_topics",
            "medium": "get_zed_object_labels",
            "hard": "go_to_detected_object",
        }[query],
        "selected_tool": tool,
        "selection_s": "1.0",
        "input_tokens": "1800",
        "output_tokens": "3",
        "confidence": "0.9",
        "pass": "T" if passed else "F",
    }
    base.update(extra)
    return base


def write_run(
    folder: Path,
    rows_by_query: dict[str, list[dict]],
    samples: list[str],
    meta: dict | None = None,
):
    folder.mkdir(parents=True)
    for query, rows in rows_by_query.items():
        with open(folder / f"{query}.csv", "w", newline="") as f:
            writer = csv.DictWriter(f, fieldnames=list(rows[0]))
            writer.writeheader()
            writer.writerows(rows)
    (folder / "tegrastats.log").write_text("\n".join(samples) + "\n")
    (folder / "run.json").write_text(json.dumps(meta or {}))


@pytest.fixture
def run_folder(tmp_path):
    # baseline 12:00:00-12:00:04 (power 3000, ram 2000); requests then run on a busier board
    samples = [
        tegra_line(T0 + timedelta(seconds=i), ram=2000, cpu=10, gpu=0, power=3000, tj=50) for i in range(5)
    ]
    samples += [
        tegra_line(T0 + timedelta(seconds=i), ram=2600, cpu=40, gpu=60, power=6000, tj=58)
        for i in range(10, 22)
    ]
    meta = {
        "run_id": "r1",
        "backend": "s1",
        "model": "tev1:0.8b",
        "completed": True,
        "baseline": {
            "start": T0.isoformat(),
            "end": (T0 + timedelta(seconds=4)).isoformat(),
        },
        "tools": {"fingerprint": "abc"},
        "tool_order": "server",
        "tegrastats": {"status": "recording"},
    }
    rows = {
        "simple": [
            row("simple", 1, 10, 2, True, "get_topics"),
            row("simple", 2, 14, 2, False, "get_actions"),
        ],
        "hard": [row("hard", 1, 18, 3, True, "go_to_detected_object")],
    }
    folder = tmp_path / "runs" / "r1"
    write_run(folder, rows, samples, meta)
    return tmp_path / "runs"


def test_request_gets_the_samples_of_its_own_window(run_folder):
    run = ba.load_run(run_folder / "r1")
    records = ba.resources_for_requests(run)
    first = records[0]
    assert first["run_id"] == "r1" and first["model"] == "tev1:0.8b"
    assert first["ram_used_mb_mean"] == 2600 and first["power_vdd_in_mw_mean"] == 6000
    assert first["cpu_load_pct_mean"] == 40 and first["gr3d_load_pct_mean"] == 60
    assert first["tegrastats_samples"] >= 2 and first["temp_tj_c_max"] == 58


def test_energy_is_power_times_decision_time_and_above_baseline(run_folder):
    first = ba.resources_for_requests(ba.load_run(run_folder / "r1"))[0]
    # the request lasted 2 s, the decision (selection_s, no arguments) 1 s: the energy is the decision's
    assert first["energy_mj_total"] == pytest.approx(6000 * 1.0)
    assert first["energy_mj_above_baseline"] == pytest.approx((6000 - 3000) * 1.0)


def test_gpu_load_is_read_with_or_without_the_frequency():
    orin = REAL_LINE.replace("GR3D_FREQ 0%@[305]", "GR3D_FREQ 84%")  # the format of the robot's Orin
    assert ba.parse_tegrastats_line(orin).gr3d_load_pct == 84
    two = REAL_LINE.replace("GR3D_FREQ 0%@[305]", "GR3D_FREQ 37%@[305,305]")
    assert ba.parse_tegrastats_line(two).gr3d_load_pct == 37


def test_the_request_after_a_failed_one_is_out_of_the_decision_time_and_the_energy():
    samples = [ba.parse_tegrastats_line(tegra_line(T0 + timedelta(seconds=i), power=5000)) for i in range(60)]
    base = {"model": "m", "backend": "llm", "query": "medium", "tool_order": "shuffle", "tools_fingerprint": "f",
            "tool_set": "L1", "tools_count": "5", "run_id": "r", "pass": "T"}  # fmt: skip

    def req(start_s, selection_s, error_class="ok"):
        t = T0 + timedelta(seconds=start_s)
        latency = selection_s or 50.0
        return dict(base, **{"started_at": t.isoformat(timespec="milliseconds"),
                             "ended_at": (t + timedelta(seconds=latency)).isoformat(timespec="milliseconds"),
                             "latency_ms": f"{latency * 1000:.3f}", "selection_s": str(selection_s or ""),
                             "error_class": error_class})  # fmt: skip

    # out of time order on purpose: the files of a run are one per query
    rows = [req(40, 2.0), req(0, 2.0), req(5, None, "request_failed"), req(10, 30.0)]
    ba.mark_after_failure(rows)
    assert [r["after_failure"] for r in rows] == ["F", "F", "F", "T"]
    assert ba.decision_ms(rows[3]) is None  # 30 s: the model reloaded after the crash, then the choice
    records = ba.resources_for_requests(ba.Run(Path("r"), {"run_id": "r"}, rows, samples))
    assert records[3]["energy_mj_total"] is None and records[0]["energy_mj_total"] == pytest.approx(5000 * 2.0)
    (summary,) = ba.pass_summary(records, per_run=False)
    assert (summary["n"], summary["failed"], summary["after_failure"]) == (3, 1, 1)
    assert summary["pass_percentage"] == "100.00"  # still a choice: in the pass rate
    assert summary["decision_ms_mean"] == "2000.00"  # out of the time


def test_pass_summary(run_folder):
    run = ba.load_run(run_folder / "r1")
    summary = ba.pass_summary(ba.resources_for_requests(run), per_run=False)
    simple = next(r for r in summary if r["query"] == "simple")
    assert (
        simple["n"],
        simple["pass_count"],
        simple["pass_percentage"],
        simple["pass@1"],
    ) == (2, 1, "50.00", "T")
    assert simple["latency_ms_mean"] == "2000.00" and simple["input_tokens_mean"] == "1800.0"
    assert [r["query"] for r in summary] == [
        "simple",
        "hard",
    ]  # simple, medium, hard order


def test_tool_selection_counts(run_folder):
    run = ba.load_run(run_folder / "r1")
    tools = ba.tool_selection(ba.resources_for_requests(run), per_run=False)
    simple = {r["selected_tool"]: r for r in tools if r["query"] == "simple"}
    assert simple["get_actions"]["count"] == 1 and simple["get_topics"]["percentage"] == "50.00"
    assert simple["get_actions"]["expected_tool"] == "get_topics"


def test_resource_summary_uses_the_baseline(run_folder):
    run = ba.load_run(run_folder / "r1")
    records = ba.resources_for_requests(run)
    summary = ba.resource_summary(records, {run.run_id: run}, per_run=False)
    simple = next(r for r in summary if r["query"] == "simple")
    assert simple["power_vdd_in_mw_baseline"] == "3000" and simple["power_above_baseline_mw"] == "3000"
    assert simple["ram_used_mb_baseline"] == "2000.0" and simple["gr3d_load_pct_mean"] == "60.00"


def test_analyze_writes_all_the_outputs(run_folder, tmp_path):
    out = tmp_path / "results"
    result = ba.analyze(run_folder, out)
    assert result["runs"] == 1 and result["requests"] == 3
    for name in (
        "pass_summary.csv",
        "tool_selection.csv",
        "resource_summary.csv",
        "requests.csv",
        "report.md",
    ):
        assert (out / name).exists()
    with open(out / "pass_summary.csv", newline="") as f:
        header = next(csv.reader(f))
    assert header[:3] == ["model", "backend", "query"] and "pass_ci95_low" in header
    assert "Benchmark report" in (out / "report.md").read_text()


def test_requests_csv_keeps_the_pass_column_and_adds_resources(run_folder, tmp_path):
    ba.analyze(run_folder, tmp_path / "res")
    with open(tmp_path / "res" / "requests.csv", newline="") as f:
        rows = list(csv.DictReader(f))
    assert rows[0]["pass"] == "T" and rows[0]["power_vdd_in_mw_mean"] == "6000.000"


def test_runs_of_the_same_model_are_merged_unless_per_run(run_folder, tmp_path):
    samples = [tegra_line(T0 + timedelta(seconds=i)) for i in range(20)]
    meta2 = {"run_id": "r2", "tools": {"fingerprint": "abc"}, "tool_order": "server"}
    write_run(
        run_folder / "r2",
        {"simple": [row("simple", 1, 2, 1, True, "get_topics")]},
        samples,
        meta2,
    )
    merged = ba.analyze(run_folder, tmp_path / "a")
    assert merged["requests"] == 4
    with open(tmp_path / "a" / "pass_summary.csv", newline="") as f:
        simple = [r for r in csv.DictReader(f) if r["query"] == "simple"]
    assert len(simple) == 1 and simple[0]["n"] == "3"
    ba.analyze(run_folder, tmp_path / "b", per_run=True)
    with open(tmp_path / "b" / "pass_summary.csv", newline="") as f:
        assert {r["run_id"] for r in csv.DictReader(f)} == {"r1", "r2"}


def test_a_run_without_tegrastats_still_gives_the_choice_statistics(tmp_path):
    folder = tmp_path / "runs" / "r"
    folder.mkdir(parents=True)
    with open(folder / "simple.csv", "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(row("simple", 1, 0, 1, True, "get_topics")))
        w.writeheader()
        w.writerow(row("simple", 1, 0, 1, True, "get_topics"))
    result = ba.analyze(tmp_path / "runs", tmp_path / "out")
    assert result["requests"] == 1
    with open(tmp_path / "out" / "resource_summary.csv", newline="") as f:
        assert next(csv.DictReader(f))["power_vdd_in_mw_mean"] == ""


def test_old_style_semicolon_csv_is_readable(tmp_path):
    path = tmp_path / "simple.csv"
    path.write_text(
        "index;started_at;ended_at;latency_ms;pass\n1;2026-10-20T12:00:00;2026-10-20T12:00:01;1000.0;T\n"
    )
    assert ba.read_csv_rows(path)[0]["pass"] == "T"


def test_manual_pass_edits_are_respected(run_folder, tmp_path):
    path = run_folder / "r1" / "simple.csv"
    text = path.read_text().replace(",F\n", ",T\n")  # the user corrects a row by hand
    path.write_text(text)
    run = ba.load_run(run_folder / "r1")
    simple = next(r for r in ba.pass_summary(ba.resources_for_requests(run), False) if r["query"] == "simple")
    assert simple["pass_count"] == 2


def test_cli(run_folder, tmp_path, capsys):
    assert ba.main(["--runs", str(run_folder), "--out", str(tmp_path / "o")]) == 0
    assert "1 run(s), 3 request(s)" in capsys.readouterr().out
    assert ba.main(["--runs", str(tmp_path / "missing")]) == 1
    empty = tmp_path / "empty"
    empty.mkdir()
    assert ba.main(["--runs", str(empty), "--out", str(tmp_path / "o2")]) == 1


def test_runs_with_another_tool_order_or_tool_set_are_never_merged(run_folder, tmp_path):
    samples = [tegra_line(T0 + timedelta(seconds=i)) for i in range(20)]
    for name, order, fp in (("r2", "shuffle", "abc"), ("r3", "server", "zzz")):
        meta = {"run_id": name, "tools": {"fingerprint": fp}, "tool_order": order}
        write_run(
            run_folder / name,
            {"simple": [row("simple", 1, 2, 1, True, "get_topics")]},
            samples,
            meta,
        )
    ba.analyze(run_folder, tmp_path / "out")
    with open(tmp_path / "out" / "pass_summary.csv", newline="") as f:
        simple = [r for r in csv.DictReader(f) if r["query"] == "simple"]
    assert sorted((r["tool_order"], r["tools_fingerprint"], r["n"]) for r in simple) == [
        ("server", "abc", "2"),
        ("server", "zzz", "1"),
        ("shuffle", "abc", "1"),
    ]


# ---------------------------------------------------------------- the sweep over the number of tools


def sweep_row(
    query,
    index,
    tool_set,
    count,
    seed,
    passed,
    *,
    position=1,
    p=0.9,
    margin=0.5,
    cls=None,
    fp=None,
    **extra,
):
    fingerprint = fp or f"fp-{tool_set}"
    base = row(
        query if query in ("simple", "medium", "hard") else "simple",
        index,
        10 + index * 3,
        2,
        passed,
        "get_topics" if passed else "get_topic_type",
        tool_set=tool_set,
        tools_count=str(count),
        distractor_seed=str(seed),
        tools_fingerprint=fingerprint,
        expected_position=str(position),
        order_hash=f"o{index}",
        p_accepted=str(p),
        margin=str(margin),
        rank_accepted="1" if passed else "2",
        error_class=cls or ("ok" if passed else "sibling"),
        selection_input_tokens=str(count * 100),
        ctx_fill=str(count / 100),
        tools_chars=str(count * 400),
        **extra,
    )
    base["query"] = query
    return base


def sweep_folder(tmp_path):
    samples = [tegra_line(T0 + timedelta(seconds=i), power=3000) for i in range(80)]
    rows = {
        "topics_en": [
            sweep_row("topics_en", 1, "n9-s1", 9, 1, True, position=1),
            sweep_row("topics_en", 2, "n9-s1", 9, 1, True, position=5),
            sweep_row("topics_en", 1, "n10-s1", 10, 1, True, position=9),
            sweep_row("topics_en", 2, "n10-s1", 10, 1, False, position=10, p=0.2, margin=-0.4),
            sweep_row(
                "topics_en",
                1,
                "n10-s2",
                10,
                2,
                False,
                position=2,
                p=0.1,
                margin=-0.6,
                cls="unrelated",
            ),
            sweep_row("topics_en", 2, "n10-s2", 10, 2, True, position=3),
        ],
        "none_hello": [sweep_row("none_hello", 1, "n10-s1", 10, 1, True, cls="ok")],
    }
    meta = {
        "run_id": "sw",
        "backend": "s1",
        "model": "m",
        "tool_order": "server",
        "tools": {"count": 36, "fingerprint": "all"},
        "tool_sets": [{"label": "n9-s1"}, {"label": "n10-s1"}, {"label": "n10-s2"}],
        "selection_only": True,
        "determinism": {"identical_choice": True},
        "ollama_options": {"num_ctx": 4096},
        "baseline": {
            "start": T0.isoformat(),
            "end": (T0 + timedelta(seconds=4)).isoformat(),
        },
    }
    write_run(tmp_path / "runs" / "sw", rows, samples, meta)
    return tmp_path / "runs"


def test_every_query_csv_of_a_run_is_read_and_other_csv_files_are_ignored(tmp_path):
    runs = sweep_folder(tmp_path)
    (runs / "sw" / "notes.csv").write_text("a,b\n1,2\n")
    run = ba.load_run(runs / "sw")
    assert {r["query"] for r in run.rows} == {"topics_en", "none_hello"} and len(run.rows) == 7
    assert [p.name for p in ba.query_files(runs / "sw")] == [
        "none_hello.csv",
        "notes.csv",
        "topics_en.csv",
    ]


def test_legacy_queries_come_first_then_the_others_by_name(tmp_path):
    folder = tmp_path / "f"
    folder.mkdir()
    for name in ("zeta", "hard", "alpha", "simple"):
        (folder / f"{name}.csv").write_text("pass\nT\n")
    assert [p.stem for p in ba.query_files(folder)] == [
        "simple",
        "hard",
        "alpha",
        "zeta",
    ]


def test_requests_carry_their_tool_set_and_count(tmp_path):
    records = ba.resources_for_requests(ba.load_run(sweep_folder(tmp_path) / "sw"))
    assert {(r["tool_set"], r["tools_count"]) for r in records} == {
        ("n9-s1", "9"),
        ("n10-s1", "10"),
        ("n10-s2", "10"),
    }  # per request, the seed stays
    assert next(r for r in records if r["tool_set"] == "n9-s1")["tools_fingerprint"] == "fp-n9-s1"


def test_sweep_summary_pools_queries_and_seeds_and_sorts_the_counts_as_numbers(
    tmp_path,
):
    records = ba.resources_for_requests(ba.load_run(sweep_folder(tmp_path) / "sw"))
    rows = ba.sweep_summary(records)
    assert [(r["tool_set"], r["tools_count"]) for r in rows] == [
        ("n9", "9"),
        ("n10", "10"),
    ]  # 9 before 10
    nine, ten = rows
    assert (
        nine["n"],
        nine["pass_count"],
        nine["pass_percentage"],
        nine["distractor_seeds"],
    ) == (2, 2, "100.00", 1)
    # n10: seed 1 has 3 requests (2 passed), seed 2 has 2 (1 passed): five requests, three of them right
    assert (ten["n"], ten["queries"], ten["pass_count"], ten["distractor_seeds"]) == (
        5,
        2,
        3,
        2,
    )
    assert ten["configurations"] == 5 and ten["pass_percentage"] == "60.00"
    assert (ten["pass_seed_min"], ten["pass_seed_max"]) == ("50.00", "66.67")
    assert ten["p_accepted_mean"] == "0.600" and ten["margin_mean"] == "0.100"
    assert (
        ten["selection_input_tokens_mean"] == "1000.0"
        and ten["tools_chars_mean"] == "4000"
        and ten["ctx_fill_max"] == "0.100"
    )
    assert float(ten["pass_ci95_low"]) < 60 < float(ten["pass_ci95_high"])


def test_seed_spread_and_set_labels():
    assert ba.seed_spread([]) == (None, None, 0)
    items = [
        {"distractor_seed": "1", "pass": "T"},
        {"distractor_seed": "1", "pass": "F"},
        {"distractor_seed": "2", "pass": "T"},
    ]
    assert ba.seed_spread(items) == (50.0, 100.0, 2)
    assert ba.seed_spread([{"distractor_seed": "", "pass": "T"}]) == (None, None, 0)
    base = {"tools_fingerprint": "abcdef123456", "tool_set": ""}
    assert (
        ba.set_label({**base, "tool_set": "n20-s13"}) == "n20"
        and ba.set_label({**base, "tool_set": "L3"}) == "L3"
    )
    assert (
        ba.set_label(base) == "fp-abcdef12" and ba.set_label({"tool_set": "", "tools_fingerprint": ""}) == ""
    )


def test_pass_summary_shows_the_tool_set_and_count_and_the_choice_probabilities(
    tmp_path,
):
    records = ba.resources_for_requests(ba.load_run(sweep_folder(tmp_path) / "sw"))
    summary = ba.pass_summary(records, per_run=False)
    first = summary[0]
    assert (first["tool_set"], first["tools_count"], first["query"]) == (
        "n9-s1",
        "9",
        "topics_en",
    )
    assert first["p_accepted_mean"] == "0.900" and first["selection_input_tokens_mean"] == "900.0"
    assert [(r["tool_set"], r["query"]) for r in summary] == [
        ("n9-s1", "topics_en"),
        ("n10-s1", "none_hello"),
        ("n10-s1", "topics_en"),
        ("n10-s2", "topics_en"),
    ]


def test_error_classes_are_counted_per_tool_set(tmp_path):
    records = ba.resources_for_requests(ba.load_run(sweep_folder(tmp_path) / "sw"))
    classes = {(r["tool_set"], r["error_class"]): r for r in ba.error_classes(records)}
    assert classes[("n10", "ok")]["count"] == 3 and classes[("n10", "sibling")]["percentage"] == "20.00"
    assert classes[("n10", "unrelated")]["count"] == 1 and ("n9", "sibling") not in classes


def test_position_summary_uses_thirds_of_the_list(tmp_path):
    records = ba.resources_for_requests(ba.load_run(sweep_folder(tmp_path) / "sw"))
    positions = {(r["tool_set"], r["position"]): r for r in ba.position_summary(records)}
    assert (
        positions[("n10", "last third")]["n"] == 2
        and positions[("n10", "last third")]["pass_percentage"] == "50.00"
    )
    assert positions[("n9", "first third")]["n"] == 1 and positions[("n9", "middle third")]["n"] == 1
    assert ba.position_bin(1, 9) == "first third" and ba.position_bin(9, 9) == "last third"
    assert ba.position_bin(0, 9) is None and ba.position_bin(10, 9) is None and ba.position_bin(1, 0) is None


def test_runs_before_the_sweep_get_a_label_from_their_fingerprint(run_folder):
    records = ba.resources_for_requests(ba.load_run(run_folder / "r1"))
    (row_,) = ba.sweep_summary(records)
    assert row_["tool_set"] == "fp-abc" and row_["n"] == 3 and row_["tools_count"] == ""
    assert ba.error_classes(records) == [] and ba.position_summary(records) == []


def test_analyze_writes_the_sweep_outputs_and_the_report_sections(tmp_path):
    out = tmp_path / "results"
    result = ba.analyze(sweep_folder(tmp_path), out)
    assert result["runs"] == 1 and result["requests"] == 7
    with open(out / "sweep_summary.csv", newline="") as f:
        assert [r["tool_set"] for r in csv.DictReader(f)] == ["n9", "n10"]
    for name in ("sweep_summary.csv", "error_classes.csv", "position_summary.csv"):
        assert (out / name).exists()
    with open(out / "requests.csv", newline="") as f:
        header = next(csv.reader(f))
    assert {
        "tool_set",
        "tools_count",
        "expected_position",
        "p_accepted",
        "error_class",
        "ctx_fill",
    } <= set(header)
    report = (out / "report.md").read_text()
    for section in (
        "Sweep over the number of tools",
        "How the requests went wrong",
        "Position of the right tool",
    ):
        assert section in report
    assert "n10" in report and "independent" in report and "pass_seed_min" in report


def test_old_runs_still_produce_a_report_without_the_sweep_sections(run_folder, tmp_path):
    ba.analyze(run_folder, tmp_path / "o")
    report = (tmp_path / "o" / "report.md").read_text()
    assert "Tool choice and decision time" in report and "How the requests went wrong" not in report


def test_passes_that_depend_on_an_alias_are_counted(tmp_path):
    samples = [tegra_line(T0 + timedelta(seconds=i)) for i in range(40)]
    rows = {
        "goto_person_en": [
            sweep_row("goto_person_en", 1, "n9-s1", 9, 1, True, args_via_alias="T"),
            sweep_row("goto_person_en", 2, "n9-s1", 9, 1, True, args_via_alias="F"),
            sweep_row("goto_person_en", 3, "n9-s1", 9, 1, False, args_via_alias=""),
            sweep_row("goto_person_en", 4, "n9-s2", 9, 2, True, args_via_alias="T"),
        ]
    }
    write_run(
        tmp_path / "runs" / "al",
        rows,
        samples,
        {"run_id": "al", "backend": "s1", "model": "m", "tool_order": "server"},
    )
    records = ba.resources_for_requests(ba.load_run(tmp_path / "runs" / "al"))
    assert ba.via_alias(records) == 2
    (sweep,) = ba.sweep_summary(records)
    assert sweep["args_via_alias"] == 2 and sweep["n"] == 4
    per_query = ba.pass_summary(records, per_run=False)
    assert sum(r["args_via_alias"] for r in per_query) == 2  # one row per seed: 1 + 1
    assert ba.via_alias([{"args_via_alias": "t"}, {}, {"args_via_alias": ""}]) == 1


# ---------------------------------------------------------------- files of a robot that stopped abruptly


def test_a_csv_that_ends_in_nul_bytes_is_read_up_to_its_last_complete_row(tmp_path, capsys):
    path = tmp_path / "q.csv"
    path.write_bytes(b"index,pass\n1,T\n2,F\n3,T" + b"\x00" * 648)
    rows = ba.read_csv_rows(path)
    assert [r["index"] for r in rows] == [
        "1",
        "2",
    ]  # the third row was cut: it is not a row
    assert "damaged" in capsys.readouterr().err


def test_tegrastats_lines_of_the_damaged_end_are_ignored(tmp_path):
    t = datetime(2026, 5, 25, 9, 0, 0)
    log = tmp_path / "tegrastats.log"
    log.write_bytes(
        (tegra_line(t) + "\n" + tegra_line(t + timedelta(seconds=1)) + "\n" + tegra_line(t)[:40]).encode()
        + b"\x00" * 53
    )
    assert len(ba.read_tegrastats(log)) == 2


def test_decision_time_is_choosing_the_tool_and_its_arguments_without_running_the_tool():
    s1 = {"selection_s": "0.8", "arguments_s": "0.3", "tool_s": "0.5", "answer_s": "", "latency_ms": "1600"}
    llm = {"selection_s": "12.0", "arguments_s": "", "tool_s": "", "latency_ms": "12000"}
    assert ba.decision_ms(s1) == pytest.approx(1100)  # System One: its own stage for the arguments, no tool
    assert ba.decision_ms(llm) == pytest.approx(12000)  # an LLM: the arguments come with the choice
    assert ba.decision_ms({"latency_ms": "900"}) == pytest.approx(900)  # very old rows: no time per stage
    assert ba.decision_ms({"error_class": "request_failed", "selection_s": "1", "latency_ms": "300000"}) is None


def test_the_load_time_is_taken_out_when_recorded_and_the_request_after_a_failure_kept():
    # runs since 25/11: the LLM rows have load_s (0 without a reload)
    reloaded = {"selection_s": "40.0", "load_s": "34.5", "after_failure": "T", "latency_ms": "40000"}
    assert ba.decision_ms(reloaded) == pytest.approx(5500)
    assert ba.decision_ms({"selection_s": "5.0", "load_s": "0.000", "after_failure": "F"}) == pytest.approx(5000)
    # a tool call Ollama could not read: no time per stage, the latency without the reload
    assert ba.decision_ms({"latency_ms": "9000", "load_s": "4.0", "error_class": "model_format_error"}) == pytest.approx(5000)
    # older runs (no load_s): the request after a failure is left out
    assert ba.decision_ms({"selection_s": "40.0", "after_failure": "T"}) is None


def test_failed_requests_are_left_out_of_pass_rates_intervals_and_times_and_counted_apart():
    base = {"model": "m", "backend": "llm", "query": "medium", "tool_order": "shuffle", "tools_fingerprint": "f",
            "tool_set": "L1", "tools_count": "5", "run_id": "r", "expected_position": "1",
            "selected_tool": "look_around"}  # fmt: skip
    ok = dict(base, **{"pass": "T", "error_class": "ok", "latency_ms": "2000", "selection_s": "2.0"})
    wrong = dict(base, **{"pass": "F", "error_class": "no_tool", "latency_ms": "4000", "selection_s": "4.0",
                          "selected_tool": ""})  # fmt: skip
    crash = dict(base, **{"pass": "F", "error_class": "request_failed", "error": "Ollama chat HTTP 500",
                          "latency_ms": "50000", "selected_tool": ""})  # fmt: skip
    records = [ok, wrong, crash, crash]
    (summary,) = ba.pass_summary(records, per_run=False)
    # a crash of Ollama is not a wrong choice: 1 right of the 2 answered, not 1 of 4
    assert (summary["n"], summary["failed"], summary["pass_count"], summary["pass_percentage"]) == (2, 2, 1, "50.00")
    assert summary["latency_ms_mean"] == "3000.00" and summary["decision_ms_mean"] == "3000.00"
    assert summary["errors"] == 2
    (sweep,) = ba.sweep_summary(records)
    assert (sweep["n"], sweep["failed"], sweep["pass_percentage"]) == (2, 2, "50.00")
    (position,) = ba.position_summary(records)
    assert position["n"] == 2
    tools = {r["selected_tool"]: r["count"] for r in ba.tool_selection(records, per_run=False)}
    assert tools == {"look_around": 1, "(none)": 1, "(request failed)": 2}  # a crash is not "no tool"
    (empty,) = ba.pass_summary([crash], per_run=False)
    assert (empty["n"], empty["failed"], empty["pass_percentage"]) == (0, 1, "")  # no rate at all, not 0 %
