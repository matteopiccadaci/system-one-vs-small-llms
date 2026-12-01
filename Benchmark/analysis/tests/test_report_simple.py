"""bench_report_simple.py: il report ridotto che si legge senza conoscere il progetto."""

from __future__ import annotations

import csv
import json
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import bench_report_simple as brs  # noqa: E402


def req(model="m", query="simple", ok=True, latency=1000, tokens=300, tool_set="L1", count=6, **extra):
    row = {
        "backend": "s1",
        "model": model,
        "query": query,
        "expected_tool": "get_topics",
        "selected_tool": "get_topics" if ok else "get_nodes",
        "pass": "T" if ok else "F",
        "error_class": "ok" if ok else "sibling",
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


def test_only_the_three_historic_queries_have_a_type_of_their_own():
    assert [brs.query_type(q) for q in ("simple", "medium", "hard", "topics_en", "none_hello")] == [
        "simple",
        "medium",
        "hard",
        "ext",
        "ext",
    ]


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


# ---------------------------------------------------------------- scelta e latenza


def test_choice_table_leaves_failed_requests_out_of_the_right_answers_and_the_latency():
    rows = [
        req(latency=1000),
        req(latency=3000),
        req(ok=False, latency=2000),
        req(ok=False, latency=300000, error_class="request_failed"),
    ]
    text = brs.section_choice(rows)
    # 4 richieste, 1 fallita: 2 giuste sulle 3 che hanno risposto; latenza media su quelle 3: 2 s
    assert "| m | simple | 4 | 66,7 % | 2,00 | 1 |" in text
    assert "| m | simple | 1 | – | – | 1 |" in brs.section_choice([rows[-1]])  # tutte fallite: nessuna percentuale


def test_every_ext_query_and_tool_set_is_pooled_in_one_row_of_the_choice_table():
    rows = [
        req(query="topics_en", tool_set="L1", count=10),
        req(query="nodes_en", tool_set="all", count=36, ok=False),
    ]
    text = brs.section_choice(rows)
    assert "| m | ext | 2 | 50,0 % |" in text and "topics_en" not in text


def test_the_types_follow_simple_medium_hard_ext_and_system_one_comes_before_llms():
    rows = [
        req(query="x_en"),
        req(query="hard"),
        req(query="simple"),
        req(query="medium"),
        req(model="a-llm", backend="llm"),
    ]
    text = brs.section_choice(rows)
    order = [text.index(f"| m | {kind} |") for kind in ("simple", "medium", "hard", "ext")]
    assert order == sorted(order) and text.index("| m |") < text.index("| a-llm |")


# ---------------------------------------------------------------- errori


def test_repeated_mistakes_are_listed_and_isolated_ones_are_summed():
    rows = [
        req(query="see_en", ok=False, expected_tool="get_zed_object_labels", selected_tool="move_robot")
        for _ in range(3)
    ]
    rows += [req(query="medium", ok=False, expected_tool="get_zed_object_labels", selected_tool="move_robot")]
    rows += [
        req(query="topics_en", ok=False, selected_tool="get_nodes"),
        req(query="nodes_en", ok=False, selected_tool="get_services"),
    ]
    rows += [req() for _ in range(14)]  # 20 richieste in tutto
    text = brs.section_tools(rows)
    assert "| m | get_zed_object_labels | move_robot | 4 | 20,0 % | see_en, medium |" in text
    assert "| m | altri errori | (sparsi) | 2 | 10,0 % | – |" in text
    assert "get_services" not in text  # l'errore isolato non compare con il suo nome


def test_mistake_labels_say_what_happened_in_words():
    no_tool = brs.mistake_label(req(ok=False, expected_tool="", selected_tool="get_topics"))
    assert no_tool == (brs.NO_TOOL, "get_topics")
    assert brs.mistake_label(req(ok=False, selected_tool="no_tool")) == ("get_topics", brs.NO_TOOL)
    assert brs.mistake_label(req(ok=False, selected_tool="get_topics", error_class="wrong_args")) == (
        "get_topics",
        "get_topics (argomenti sbagliati)",
    )


def test_a_model_without_mistakes_says_so():
    assert "| m | – | nessun errore | 0 | 0 % | – |" in brs.section_tools([req(), req()])


def test_failed_requests_are_not_mistakes_and_the_share_is_on_the_answered_ones():
    failed = req(ok=False, selected_tool="", error_class="request_failed")
    text = brs.section_tools([req(), req(ok=False), req(ok=False), failed])
    assert "| m | get_topics | get_nodes | 2 | 66,7 % | simple |" in text  # 2 of the 3 answered, not of 4
    assert "(richiesta fallita)" not in text
    assert "nessun errore" in brs.section_tools([req(), failed])


def test_the_final_table_counts_the_answered_requests_and_shows_the_failed_ones():
    failed = req(ok=False, selected_tool="", error_class="request_failed", latency=300000, tokens=900)
    text = brs.section_final([req(), req(ok=False), failed])
    assert "| simple | L1 (6 tool) | 50,0 | 1000 | 300 | 2 | 1 |" in text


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
    assert "indicativi" in text


def test_board_load_without_tegrastats_says_there_is_no_data():
    assert "Nessun dato di tegrastats" in brs.section_board([])


# ---------------------------------------------------------------- glossario e tabella finale


def test_the_glossary_explains_every_level_and_every_query_type():
    rows = [req(query="topics_en"), req(query="nodes_en"), req(query="simple")]
    text = brs.section_glossary(rows)
    for name in (
        "**L1**",
        "**L2**",
        "**L3**",
        "**L4**",
        "**all** (L5)",
        "**simple**",
        "**medium**",
        "**hard**",
    ):
        assert name in text
    assert "**ext**: 2 frasi diverse" in text


def test_random_sets_are_explained_only_when_they_are_in_the_data():
    assert "nN-sS" not in brs.section_glossary([req()])
    assert "nN-sS" in brs.section_glossary([req(tool_set="n10-s1", count=10)])


def test_the_glossary_matches_the_tiers_of_the_toolsets_file():
    if not brs.TOOLSETS_FILE.is_file():
        pytest.skip("toolsets.json non trovato")
    tiers = [t["name"] for t in json.loads(brs.TOOLSETS_FILE.read_text())["tiers"]]
    assert tiers == ["L1", "L2", "L3", "L4", "L5"], (
        "i livelli sono cambiati: aggiorna TIER_TEXT e il glossario"
    )
    assert set(tiers[:-1]) == set(brs.TIER_TEXT)
    sizes = brs.tier_sizes()
    assert sizes["L1"] == "+5 tool" and sizes["L5"] == "tutti gli altri"
    assert "**L1** (+5 tool)" in brs.section_glossary([req()])


def test_the_final_table_has_one_row_per_query_type_and_tool_set_sorted_by_size():
    rows = [
        req(query="medium", tool_set="all", count=36, latency=3000, tokens=900),
        req(query="simple", tool_set="L2", count=10, latency=2000, tokens=300),
        req(query="simple", tool_set="L1", count=6, latency=1000, tokens=200),
        req(query="simple", tool_set="L1", count=6, latency=3000, tokens=300, ok=False),
        req(query="topics_en", tool_set="L1", count=10, latency=500, tokens=310),
    ]
    text = brs.section_final(rows)
    assert "### m" in text
    assert "| simple | L1 (6 tool) | 50,0 | 2000 | 250 | 2 |" in text
    assert "| simple | L2 (10 tool) | 100,0 | 2000 | 300 | 1 |" in text
    assert "| medium | all (36 tool) | 100,0 | 3000 | 900 | 1 |" in text
    assert "| ext | L1 (10 tool) | 100,0 | 500 | 310 | 1 |" in text
    positions = [text.index(f"| {x}") for x in ("simple | L1", "simple | L2", "medium | all", "ext | L1")]
    assert positions == sorted(positions)
    assert "pass_percentage (%)" in text and "decision_ms_mean (ms)" in text and "input_tokens_mean" in text


# ---------------------------------------------------------------- il report intero


def test_the_report_has_the_three_sections_then_the_glossary_and_the_final_table_in_this_order():
    text = brs.build_report([req(), req(query="topics_en")], [res()])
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
    rows = [req(model="d1:latest"), req(model="d1:3b", query="topics_en")]
    text = brs.build_report(
        rows, [res(model="d1:latest", n=5), res(model="d1:3b", n=5)], {"d1:latest": "d1:3b"}
    )
    assert "Nomi riuniti: d1:latest = d1:3b." in text
    assert "d1:latest" not in text.replace("Nomi riuniti: d1:latest = d1:3b.", "")
    assert "2 richieste, 1 modelli: d1:3b" in text
    assert "| d1:3b | 10 |" in text  # la scheda: 5 + 5 richieste di due righe dello stesso modello


# ---------------------------------------------------------------- riga di comando


def results_folder(tmp_path: Path) -> Path:
    folder = tmp_path / "results"
    folder.mkdir()
    write(folder / "requests.csv", [req(), req(query="topics_en", ok=False)])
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


def test_cli_can_analyze_the_runs_first(tmp_path):
    from test_analyze import sweep_folder

    runs = sweep_folder(tmp_path)
    results = tmp_path / "res"
    assert brs.main(["--runs", str(runs), "--results", str(results)]) == 0
    text = (results / "report_semplice.md").read_text(encoding="utf-8")
    assert "## Tool choice and decision time" in text and "tev1:0.8b" in text and "n10-s1 (10 tool)" in text
    assert (results / "report.md").exists()  # l'analisi completa è stata fatta


def test_cli_with_a_missing_runs_folder_fails_cleanly(tmp_path, capsys):
    assert brs.main(["--runs", str(tmp_path / "no"), "--results", str(tmp_path / "res")]) == 1
    assert "non trovata" in capsys.readouterr().err


# ---------------------------------------------------------------- modelli lasciati fuori


def test_an_excluded_model_disappears_from_every_section_but_the_others_stay():
    rows = [req(model="a"), req(model="b", query="topics_en", ok=False)]
    text = brs.build_report(rows, [res(model="a"), res(model="b")], exclude=["b"])
    assert "| a |" in text and "### a" in text
    assert "| b |" not in text and "### b" not in text
    assert "1 richieste, 1 modelli: a" in text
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


def test_the_glossary_names_the_right_tool_as_the_runs_recorded_it():
    # after the tool was renamed, the description of "medium" must not keep the old name
    renamed = brs.section_glossary([req(query="medium", expected_tool="look_around")])
    assert "«What do you see?» (giusto: `look_around`)" in renamed and "get_zed_object_labels" not in renamed
    original = brs.section_glossary([req(query="medium", expected_tool="get_zed_object_labels")])
    assert "(giusto: `get_zed_object_labels`)" in original
