"""bench_report_simple.py: il report ridotto dei piani, che si legge senza conoscere il progetto."""

from __future__ import annotations

import csv
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve()
sys.path.insert(0, str(HERE.parents[1]))  # analysis/
sys.path.insert(0, str(HERE.parents[2]))  # the project (bench_plan and the rest)
sys.path.insert(0, str(HERE.parents[2] / "tests"))  # the fakes of the runner's tests

import bench_report_simple as brs  # noqa: E402

PLAN = "go_to_detected_object>move_robot"


def req(model="m", query="go_then_right", ok=True, latency=1000, tokens=300, tool_set="L1", count=7, **extra):
    row = {
        "backend": "s1",
        "model": model,
        "query": query,
        "query_text": "Go towards the backpack, then go right.",
        "expected_tool": PLAN,
        "selected_tool": PLAN if ok else "go_to_detected_object",
        "steps_expected": "2",
        "pass": "T" if ok else "F",
        "first_ok": "T",
        "error_class": "ok" if ok else "too_short",
        "latency_ms": str(latency),
        "input_tokens": str(tokens),
        "tool_set": tool_set,
        "tools_count": str(count),
    }
    row.update(extra)
    return row


def res(model="m", n=10, **extra):
    row = {
        "model": model,
        "n": str(n),
        "ram_used_mb_baseline": "3000",
        "ram_used_mb_mean": "5000",
        "ram_used_mb_max": "6000",
        "cpu_load_pct_baseline": "10",
        "cpu_load_pct_mean": "30",
        "power_vdd_in_mw_baseline": "5000",
        "power_vdd_in_mw_mean": "8000",
        "energy_mj_per_request": "20000",
        "energy_mj_above_baseline_per_request": "6000",
        "temp_tj_c_max": "60",
    }
    row.update(extra)
    return row


def write(path: Path, rows: list[dict]) -> None:
    fields = list(dict.fromkeys(k for r in rows for k in r))
    with path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)


# ---------------------------------------------------------------- piccoli pezzi


def test_the_type_of_query_is_the_number_of_tools_it_needs():
    assert brs.query_type(req()) == "2 tool"
    assert brs.query_type(req(steps_expected="3")) == "3 tool"
    assert brs.query_type(req(steps_expected="")) == "?"
    assert brs.type_order([req(steps_expected="3"), req(), req(steps_expected="3")]) == ["2 tool", "3 tool"]


def test_a_plan_is_written_with_arrows_and_an_empty_one_says_no_tool():
    assert brs.plan_text("a>b>c") == "a → b → c" and brs.plan_text("") == brs.NO_TOOL


def test_numbers_use_the_decimal_comma_and_missing_values_a_dash():
    assert (
        brs.fmt(94.3) == "94,3"
        and brs.fmt(2.0, 2) == "2,00"
        and brs.fmt(7357.2, 0) == "7357"
        and brs.fmt(None) == "–"
    )


def test_a_weighted_mean_ignores_missing_values_and_zero_weights():
    assert brs.weighted([(10.0, 1), (20.0, 3), (None, 5), (99.0, 0)]) == pytest.approx(17.5)
    assert brs.weighted([(None, 1)]) is None


def test_the_tool_set_label_carries_the_number_of_tools():
    assert brs.tool_set_label({"tool_set": "L3", "tools_count": "18"}) == "L3 (18 tool)"
    assert brs.tool_set_label({"tool_set": "", "tools_count": "36"}) == "tutti (36 tool)"


def test_the_queries_follow_the_order_of_the_queries_file():
    rows = [req(query="topics_nodes_battery"), req(query="zzz_other"), req(query="go_then_right")]
    assert brs.query_order(rows) == ["go_then_right", "topics_nodes_battery", "zzz_other"]


# ---------------------------------------------------------------- piano giusto e latenza


def test_choice_table_leaves_failed_requests_out_of_the_plans_the_first_steps_and_the_latency():
    rows = [
        req(latency=1000),
        req(latency=3000),
        req(ok=False, latency=2000, first_ok="F"),
        req(ok=False, latency=300000, error_class="request_failed", first_ok=""),
    ]
    text = brs.section_choice(rows)
    # 4 richieste, 1 fallita: sulle 3 che hanno risposto 2 piani giusti e 2 primi passi giusti; latenza media 2 s
    assert "| m | go_then_right | 2 tool | 4 | 66,7 % | 66,7 % | 2,00 | 1 |" in text


def test_every_tool_set_of_a_query_is_pooled_in_one_row_and_system_one_comes_before_llms():
    rows = [
        req(tool_set="L1", count=7),
        req(tool_set="all", count=36, ok=False),
        req(query="topics_nodes_battery", steps_expected="3"),
        req(model="a-llm", backend="llm"),
    ]
    text = brs.section_choice(rows)
    assert "| m | go_then_right | 2 tool | 2 | 50,0 % |" in text
    assert "| m | topics_nodes_battery | 3 tool | 1 |" in text
    assert text.index("| m | go_then_right") < text.index("| m | topics_nodes_battery")
    assert text.index("| m |") < text.index("| a-llm |")


# ---------------------------------------------------------------- errori


def test_repeated_mistakes_are_listed_with_their_kind_and_isolated_ones_are_summed():
    rows = [req(ok=False) for _ in range(3)]  # si ferma dopo il primo passo
    rows += [req(query="person_then_stop", ok=False, expected_tool="go_to_detected_object>stop_robot",
                 selected_tool="go_to_detected_object>move_robot", error_class="wrong_tool")]  # fmt: skip
    rows += [req(query="left_then_right", ok=False, expected_tool="move_robot>move_robot",
                 selected_tool="move_robot>move_robot", error_class="wrong_args")]  # fmt: skip
    rows += [req() for _ in range(15)]  # 20 richieste in tutto
    text = brs.section_tools(rows)
    assert (
        "| m | go_to_detected_object → move_robot | go_to_detected_object (si ferma prima) | 3 | 15,0 % "
        "| go_then_right |" in text
    )
    assert "| m | altri errori | (sparsi) | 2 | 10,0 % | – |" in text
    assert "stop_robot" not in text  # l'errore isolato non compare con il suo nome


def test_mistake_labels_say_what_happened_in_words():
    assert brs.mistake_label(req(ok=False, selected_tool="", error_class="no_tool")) == (
        "go_to_detected_object → move_robot",
        brs.NO_TOOL,
    )
    assert brs.mistake_label(req(ok=False, selected_tool=PLAN, error_class="wrong_args"))[1] == (
        "go_to_detected_object → move_robot (argomenti sbagliati)"
    )
    assert brs.mistake_label(req(ok=False, selected_tool="move_robot>go_to_detected_object",
                                 error_class="wrong_order"))[1].endswith("(ordine sbagliato)")  # fmt: skip
    assert brs.mistake_label(req(ok=False, selected_tool=PLAN + ">stop_robot", error_class="too_long"))[
        1
    ].endswith("(passi in più)")
    assert brs.mistake_label(req(ok=False, selected_tool="get_topics>get_nodes", error_class="wrong_tool"))[
        1
    ] == ("get_topics → get_nodes")


def test_a_model_without_mistakes_says_so():
    assert "| m | – | nessun errore | 0 | 0 % | – |" in brs.section_tools([req(), req()])


def test_failed_requests_are_not_mistakes_and_the_share_is_on_the_answered_ones():
    failed = req(ok=False, selected_tool="", error_class="request_failed", first_ok="")
    text = brs.section_tools([req(), req(ok=False), req(ok=False), failed])
    assert "| 2 | 66,7 % | go_then_right |" in text  # 2 of the 3 answered, not of 4
    assert "(richiesta fallita)" not in text
    assert "nessun errore" in brs.section_tools([req(), failed])


def test_the_final_table_counts_the_answered_requests_and_shows_the_failed_ones():
    failed = req(ok=False, selected_tool="", error_class="request_failed", latency=300000, tokens=900)
    text = brs.section_final([req(), req(ok=False), failed])
    assert "| 50,0 | 1000 | 300 | 2 | 1 |" in text


# ---------------------------------------------------------------- scheda


def test_board_load_averages_the_runs_of_a_model_weighted_by_their_requests():
    resources = [
        res(n=10, ram_used_mb_mean="4000", energy_mj_per_request="10000", temp_tj_c_max="55"),
        res(
            n=30,
            ram_used_mb_mean="6000",
            energy_mj_per_request="30000",
            ram_used_mb_max="7000",
            temp_tj_c_max="70",
        ),
    ]
    text = brs.section_board(resources)
    assert "| m | 40 | 3000 → 5500 (max 7000) |" in text  # (10*4000 + 30*6000) / 40
    assert "| 10,0 → 30,0 | 5,00 → 8,00 |" in text  # CPU e potenza: riposo → carico
    assert "| 25,0 | 6,0 | 70,0 |" in text  # energia 25 J, oltre il riposo 6 J, temperatura massima
    assert "indicativi" in text and "piano intero" in text


def test_board_load_without_tegrastats_says_there_is_no_data():
    assert "Nessun dato di tegrastats" in brs.section_board([])


# ---------------------------------------------------------------- glossario e tabella finale


def test_the_glossary_explains_every_level_and_every_query_with_its_plan():
    rows = [req(), req(query="battery_and_look", tool_set="L2", count=10), req(query="look_backpack_left",
            steps_expected="3")]  # fmt: skip
    text = brs.section_glossary(rows)
    for name in ("**L1** (7 tool)", "**L2** (10 tool)", "**L3**", "**L4**", "**all** (L5)"):
        assert name in text
    assert (
        "- **go_then_right** (2 tool): «Go towards the backpack, then go right.» → giusto: "
        "`go_to_detected_object(backpack) → move_robot(right)`." in text
    )
    assert "`get_battery_state → look_around` (in qualsiasi ordine)." in text
    assert "**look_backpack_left** (3 tool)" in text
    assert "L1 ha 7 tool e non 5" in text


def test_a_query_missing_from_the_file_is_described_from_the_results():
    text = brs.section_glossary([req(query="custom", query_text="Do two things.", expected_tool="a>b")])
    assert "- **custom** (2 tool): «Do two things.» → giusto: `a → b`." in text


def test_the_glossary_matches_the_tiers_of_the_toolsets_file():
    import json

    tiers = [t["name"] for t in json.loads(brs.TOOLSETS_FILE.read_text())["tiers"]]
    assert tiers == ["L1", "L2", "L3", "L4", "L5"], (
        "i livelli sono cambiati: aggiorna TIER_TEXT e il glossario"
    )
    assert set(tiers[:-1]) == set(brs.TIER_TEXT)
    assert brs.tier_sizes() == {"L1": 5, "L2": 5, "L3": 8, "L4": 7, "L5": 0}
    assert "L1 ha" not in brs.section_glossary([req(count=5)])  # nessuna nota se L1 ha i suoi 5 tool


def test_the_final_table_has_one_row_per_query_type_and_tool_set_sorted_by_size():
    rows = [
        req(
            query="topics_nodes_battery",
            steps_expected="3",
            tool_set="all",
            count=36,
            latency=3000,
            tokens=900,
        ),
        req(tool_set="L2", count=10, latency=2000, tokens=300),
        req(tool_set="L1", count=7, latency=1000, tokens=200),
        req(tool_set="L1", count=7, latency=3000, tokens=300, ok=False),
        req(query="left_then_right", tool_set="L1", count=7, latency=500, tokens=310),
    ]
    text = brs.section_final(rows)
    assert "### m" in text
    assert "| 2 tool | L1 (7 tool) | 66,7 | 1500 | 270 | 3 |" in text
    assert "| 2 tool | L2 (10 tool) | 100,0 | 2000 | 300 | 1 |" in text
    assert "| 3 tool | all (36 tool) | 100,0 | 3000 | 900 | 1 |" in text
    positions = [text.index(f"| {x}") for x in ("2 tool | L1", "2 tool | L2", "3 tool | all")]
    assert positions == sorted(positions)
    assert "pass_percentage (%)" in text and "decision_ms_mean (ms)" in text and "input_tokens_mean" in text


# ---------------------------------------------------------------- il report intero


def test_the_report_has_the_three_sections_then_the_glossary_and_the_final_table_in_this_order():
    text = brs.build_report([req(), req(query="left_then_right")], [res()])
    assert text.startswith("# Report semplificato dei test di pianificazione")
    heads = [
        "## Tool choice and decision time",
        "## Tools chosen",
        "## Board load",
        "## Come leggere le tabelle",
        "## Tabella finale",
    ]
    positions = [text.index(h) for h in heads]
    assert positions == sorted(positions) and len(set(positions)) == 5


def test_two_names_of_the_same_model_are_merged_everywhere():
    rows = [req(model="d1:latest"), req(model="d1:3b", query="left_then_right")]
    text = brs.build_report(
        rows, [res(model="d1:latest", n=5), res(model="d1:3b", n=5)], {"d1:latest": "d1:3b"}
    )
    assert "Nomi riuniti: d1:latest = d1:3b." in text
    assert "d1:latest" not in text.replace("Nomi riuniti: d1:latest = d1:3b.", "")
    assert "2 richieste, 1 modello: d1:3b" in text
    assert "| d1:3b | 10 |" in text  # la scheda: 5 + 5 richieste di due righe dello stesso modello


# ---------------------------------------------------------------- riga di comando


def results_folder(tmp_path: Path) -> Path:
    folder = tmp_path / "results"
    folder.mkdir()
    write(folder / "requests.csv", [req(), req(query="left_then_right", ok=False)])
    write(folder / "resource_summary.csv", [res()])
    return folder


def test_cli_writes_report_semplice_next_to_the_results(tmp_path, capsys):
    folder = results_folder(tmp_path)
    assert brs.main(["--results", str(folder)]) == 0
    assert (folder / "report_semplice.md").read_text(encoding="utf-8").startswith("# Report semplificato")
    assert "2 richieste" in capsys.readouterr().out


def test_cli_can_write_somewhere_else_and_merge_names(tmp_path):
    folder = results_folder(tmp_path)
    out = tmp_path / "altro.md"
    assert brs.main(["--results", str(folder), "--out", str(out), "--merge", "m=altro-nome"]) == 0
    assert "altro-nome" in out.read_text(encoding="utf-8")


def test_cli_without_results_says_what_to_do(tmp_path, capsys):
    assert brs.main(["--results", str(tmp_path / "vuota")]) == 1
    assert "bench_analyze.py" in capsys.readouterr().err


def test_a_malformed_merge_is_refused():
    with pytest.raises(SystemExit):
        brs.parse_merges(["senza-uguale"])


def test_cli_with_a_missing_runs_folder_fails_cleanly(tmp_path, capsys):
    assert brs.main(["--runs", str(tmp_path / "no"), "--results", str(tmp_path / "res")]) == 1
    assert "non trovata" in capsys.readouterr().err


# ---------------------------------------------------------------- dalla corsa ai due report


async def test_a_planning_run_gives_both_reports_with_the_board_load(tmp_path, monkeypatch):
    """bench_plan.py with a fake model and a fake tegrastats, then bench_analyze.py and this script."""
    from test_bench_plan import FakeClient, fake_tegrastats

    import bench_plan

    client = FakeClient()
    monkeypatch.setattr(bench_plan, "create_client", lambda args, backend: client)

    async def prepare(client, backend, console, margin):
        return None

    monkeypatch.setattr(bench_plan, "prepare_model", prepare)
    runs = tmp_path / "runs"
    args = bench_plan.parse_args(
        [
            "--backend", "s1", "--out", str(runs), "--queries", "go_then_right", "left_then_right",
            "--tool-set", "L1", "all", "-n", "2", "--delay", "0.2", "--no-warmup", "--no-memory-check",
            "--tegrastats-cmd", str(fake_tegrastats(tmp_path)), "--baseline-seconds", "0.5",
        ]
    )  # fmt: skip
    assert await bench_plan.run(args) == 0

    results = tmp_path / "results"
    assert brs.main(["--runs", str(runs), "--results", str(results)]) == 0
    full = (results / "report.md").read_text(encoding="utf-8")
    assert full.startswith("# Planning benchmark report")
    for head in ("## Runs", "## Sweep over the number of tools", "## How the requests went wrong",
                 "## Tool choice and decision time", "## Tools chosen", "## Board load"):  # fmt: skip
        assert head in full, head
    assert "| go_then_right | go_to_detected_object>move_robot | go_to_detected_object>move_robot |" in full
    assert "| left_then_right | move_robot>move_robot | go_to_detected_object>move_robot |" in full

    simple = (results / "report_semplice.md").read_text(encoding="utf-8")
    assert "8 richieste, 1 modello: fake:1b" in simple  # 2 frasi x 2 livelli x 2
    assert "| fake:1b | go_then_right | 2 tool | 4 | 100,0 % | 100,0 % |" in simple
    assert "| fake:1b | left_then_right | 2 tool | 4 | 0,0 % | 0,0 % |" in simple
    assert "| fake:1b | move_robot → move_robot | go_to_detected_object → move_robot | 4 |" in simple
    board = simple[simple.index("## Board load") : simple.index("## Come leggere")]
    assert "Nessun dato" not in board and "| fake:1b | 8 |" in board and "6,00" in board  # VDD_IN 6000 mW
    assert "| 2 tool | L1 (5 tool) | 50,0 |" in simple and "| 2 tool | all (36 tool) | 50,0 |" in simple


# ---------------------------------------------------------------- modelli lasciati fuori


def test_an_excluded_model_disappears_from_every_section_but_the_others_stay():
    rows = [req(model="a"), req(model="b", query="left_then_right", ok=False)]
    text = brs.build_report(rows, [res(model="a"), res(model="b")], exclude=["b"])
    assert "| a |" in text and "### a" in text
    assert "| b |" not in text and "### b" not in text
    assert "1 richieste, 1 modello: a" in text
    assert "lasciati fuori da questo report" in text and text.count("fuori da questo report") == 1


def test_excluding_works_after_two_names_have_been_merged():
    rows = [req(model="d1:latest"), req(model="x")]
    text = brs.build_report(rows, [], {"d1:latest": "d1:3b"}, exclude=["x"])
    assert "### d1:3b" in text and "### x" not in text


def test_a_wrong_name_to_exclude_lists_the_models_that_exist():
    with pytest.raises(SystemExit) as error:
        brs.build_report([req(model="a"), req(model="b")], [], exclude=["c"])
    assert "non trovato: c" in str(error.value) and "Presenti: a, b" in str(error.value)


def test_it_refuses_to_exclude_everything():
    with pytest.raises(SystemExit):
        brs.build_report([req(model="a")], [], exclude=["a"])


def test_cli_exclude_leaves_the_result_files_alone(tmp_path):
    folder = tmp_path / "results"
    folder.mkdir()
    write(folder / "requests.csv", [req(model="a"), req(model="b")])
    write(folder / "resource_summary.csv", [res(model="a"), res(model="b")])
    before = (folder / "requests.csv").read_bytes()
    assert brs.main(["--results", str(folder), "--exclude", "b"]) == 0
    assert "### b" not in (folder / "report_semplice.md").read_text(encoding="utf-8")
    assert (folder / "requests.csv").read_bytes() == before
