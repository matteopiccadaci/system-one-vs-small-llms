#!/usr/bin/env python3
"""Report semplificato dei benchmark, per chi non conosce il progetto.

`bench_analyze.py` scrive in `Benchmark/results/` (o dove dici con `--out`) un `report.md` molto dettagliato. Questo script
legge gli stessi risultati (`requests.csv` e `resource_summary.csv`) e ne scrive uno ridotto, `report_semplice.md`:

1. Tool choice and decision time: per modello e tipo di query, quanto spesso sceglie il tool giusto e quanto ci mette a
   decidere (tool e argomenti, senza eseguire il tool);
2. Tools chosen: gli errori più frequenti (cosa avrebbe dovuto scegliere e cosa ha scelto);
3. Board load: carico della scheda rispetto al riposo;
4. il significato di L1, L2... e dei tipi di query, e una tabella finale per modello (tipo di query x tool set).

    python3 Benchmark/analysis/bench_report_simple.py                         # legge Benchmark/results/
    python3 Benchmark/analysis/bench_report_simple.py --results Benchmark/results_system_one
    python3 Benchmark/analysis/bench_report_simple.py --runs Benchmark/runs   # analizza i run e poi semplifica
    python3 Benchmark/analysis/bench_report_simple.py --merge d1:latest=d1:3b # due nomi dello stesso modello
"""

from __future__ import annotations

import argparse
import csv
import json
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
BENCHMARK = HERE.parent
TOOLSETS_FILE = BENCHMARK.parent / "MCP" / "ollama-mcp-client" / "bench_data" / "toolsets.json"

if str(HERE) not in sys.path:
    sys.path.insert(0, str(HERE))
from bench_analyze import decision_ms  # noqa: E402  (la stessa definizione del report completo)

QUERY_TYPES = ("simple", "medium", "hard")
TYPE_ORDER = (*QUERY_TYPES, "ext")
NO_TOOL = "(nessun tool)"
TOP_ERRORS = 5

QUERY_TEXT = {
    "simple": "«Which are the available topics?» (giusto: `get_topics`)",
    "medium": "«What do you see?» (giusto: `get_zed_object_labels`)",
    "hard": "«Go towards the bag.» (giusto: `go_to_detected_object` con l'argomento «bag»)",
}
TIER_TEXT = {
    "L1": "i tool del robot (vedere con la ZED, andare verso un oggetto, fermarsi, muoversi, leggere la batteria) e quelli che la domanda richiede",
    "L2": "in più la lettura di topic, nodi, servizi, azioni e della versione di ROS",
    "L3": "in più i tool di dettaglio su topic, nodi, servizi e azioni",
    "L4": "in più la sottoscrizione ai messaggi e i tool che comandano il robot o ne cambiano lo stato (pubblicare messaggi, chiamare servizi, mandare o annullare azioni)",
}


# --------------------------------------------------------------------------------------
# Lettura
# --------------------------------------------------------------------------------------


def read_rows(path: Path) -> list[dict]:
    with path.open(newline="", encoding="utf-8-sig") as handle:
        return list(csv.DictReader(handle))


def num(value) -> float | None:
    try:
        return float(value)
    except (TypeError, ValueError):
        return None


def mean(values) -> float | None:
    values = [v for v in values if v is not None]
    return sum(values) / len(values) if values else None


def weighted(pairs) -> float | None:
    """Media di (valore, peso), ignorando i valori mancanti."""
    pairs = [(v, w) for v, w in pairs if v is not None and w]
    total = sum(w for _, w in pairs)
    return sum(v * w for v, w in pairs) / total if total else None


def fmt(value: float | None, digits: int = 1) -> str:
    if value is None:
        return "–"
    return f"{value:.{digits}f}".replace(".", ",") if digits else f"{value:.0f}"


def merge_models(rows: list[dict], merges: dict[str, str]) -> None:
    for row in rows:
        row["model"] = merges.get(row["model"], row["model"])


def query_type(query: str) -> str:
    return query if query in QUERY_TYPES else "ext"


def passed(row: dict) -> bool:
    return row.get("pass") == "T"


def tool_set_label(row: dict) -> str:
    name = row.get("tool_set") or "tutti"
    count = row.get("tools_count")
    return f"{name} ({count} tool)" if count else name


def sort_models(rows: list[dict]) -> list[str]:
    backend = {}
    for row in rows:
        backend.setdefault(row["model"], row.get("backend", ""))
    return sorted(backend, key=lambda m: (backend[m] != "s1", m))


def table(header: list[str], body: list[list[str]]) -> str:
    lines = ["| " + " | ".join(header) + " |", "| " + " | ".join("---" for _ in header) + " |"]
    lines += ["| " + " | ".join(row) + " |" for row in body]
    return "\n".join(lines) + "\n"


# --------------------------------------------------------------------------------------
# Sezioni
# --------------------------------------------------------------------------------------


def section_choice(rows: list[dict]) -> str:
    body = []
    for model in sort_models(rows):
        for kind in TYPE_ORDER:
            items = [r for r in rows if r["model"] == model and query_type(r["query"]) == kind]
            if not items:
                continue
            answered = [r for r in items if r.get("error_class") != "request_failed"]
            failed = len(items) - len(answered)
            decision = mean(decision_ms(r) for r in answered)
            right = 100 * sum(passed(r) for r in answered) / len(answered) if answered else None
            body.append(
                [
                    model,
                    kind,
                    str(len(items)),
                    fmt(right) + " %" if right is not None else "–",
                    fmt(decision / 1000, 2) if decision is not None else "–",
                    str(failed),
                ]
            )
    out = ["## Tool choice and decision time (scelta del tool e tempo di decisione)\n"]
    out.append(
        "Ogni *richiesta* è una frase data al modello, che deve scegliere il tool giusto tra un elenco. "
        "La tabella riunisce tutte le richieste di un tipo di query, qualunque fosse la lunghezza dell'elenco "
        "(il dettaglio per elenco è nella tabella finale). Il *tempo di decisione* è il tempo per scegliere il tool e i "
        "suoi argomenti, senza eseguire il tool né scrivere la risposta: la stessa misura per System One e per gli LLM. "
        "*Scelta giusta* e tempo sono calcolati sulle richieste a cui il modello ha risposto: una richiesta *fallita* "
        "(Ollama si è bloccato o non ha risposto in tempo) non è una scelta sbagliata ed è contata a parte.\n"
    )
    out.append(
        table(
            [
                "Modello",
                "Tipo di query",
                "Richieste",
                "Scelta giusta",
                "Tempo di decisione medio (s)",
                "Richieste fallite",
            ],
            body,
        )
    )
    return "\n".join(out)


def mistake_label(row: dict) -> tuple[str, str]:
    expected = row.get("expected_tool") or NO_TOOL
    chosen = row.get("selected_tool") or NO_TOOL
    if chosen == "no_tool":
        chosen = NO_TOOL
    if chosen == expected and chosen != NO_TOOL:
        chosen = f"{chosen} (argomenti sbagliati)"
    return expected, chosen


def section_tools(rows: list[dict]) -> str:
    body = []
    for model in sort_models(rows):
        # le richieste fallite non sono scelte sbagliate: sono contate nella prima tabella, non qui
        items = [r for r in rows if r["model"] == model and r.get("error_class") != "request_failed"]
        wrong = [r for r in items if not passed(r)]
        if not wrong:
            body.append([model, "–", "nessun errore", "0", "0 %", "–"])
            continue
        counts: Counter = Counter(mistake_label(r) for r in wrong)
        queries: dict[tuple[str, str], Counter] = defaultdict(Counter)
        for r in wrong:
            queries[mistake_label(r)][r["query"]] += 1
        # Solo gli errori che si ripetono: quelli isolati sono rumore e vanno in una riga sola.
        shown = [(key, count) for key, count in counts.most_common(TOP_ERRORS) if count >= 2]
        for (expected, chosen), count in shown:
            where = ", ".join(q for q, _ in queries[(expected, chosen)].most_common(2))
            body.append([model, expected, chosen, str(count), fmt(100 * count / len(items)) + " %", where])
        rest = len(wrong) - sum(count for _, count in shown)
        if rest:
            body.append(
                [model, "altri errori", "(sparsi)", str(rest), fmt(100 * rest / len(items)) + " %", "–"]
            )
    out = ["## Tools chosen (errori più frequenti)\n"]
    out.append(
        f"Per ogni modello, gli errori che si ripetono (al massimo {TOP_ERRORS}, almeno 2 volte): il tool che *doveva* scegliere, "
        "quello che ha scelto, quante volte, la quota sulle richieste del modello e le query in cui capita più spesso. Gli errori "
        "isolati sono sommati in «altri errori». «(nessun tool)» vuol dire che il modello ha deciso che nessun tool serve, "
        "oppure che nessuno era previsto. Le richieste fallite non sono errori di scelta: sono fuori da questa tabella "
        "(la quota è sulle richieste a cui il modello ha risposto) e sono contate nella prima.\n"
    )
    out.append(
        table(["Modello", "Doveva scegliere", "Ha scelto", "Volte", "Quota", "Query più colpite"], body)
    )
    return "\n".join(out)


def section_board(resources: list[dict]) -> str:
    out = ["## Board load (carico della scheda, rispetto al riposo)\n"]
    if not resources:
        out.append("_Nessun dato di tegrastats nei risultati._\n")
        return "\n".join(out)
    body = []
    for model in sort_models(resources):
        items = [r for r in resources if r["model"] == model]

        def w(key: str) -> float | None:
            return weighted((num(r.get(key)), num(r.get("n"))) for r in items)

        ram_max = max((num(r.get("ram_used_mb_max")) or 0 for r in items), default=0)
        tj_max = max((num(r.get("temp_tj_c_max")) or 0 for r in items), default=0)
        power_idle, power_now = w("power_vdd_in_mw_baseline"), w("power_vdd_in_mw_mean")
        energy, above = w("energy_mj_per_request"), w("energy_mj_above_baseline_per_request")
        body.append(
            [
                model,
                str(int(sum(num(r.get("n")) or 0 for r in items))),
                f"{fmt(w('ram_used_mb_baseline'), 0)} → {fmt(w('ram_used_mb_mean'), 0)} (max {fmt(ram_max or None, 0)})",
                f"{fmt(w('cpu_load_pct_baseline'))} → {fmt(w('cpu_load_pct_mean'))}",
                f"{fmt(power_idle / 1000 if power_idle is not None else None, 2)} → "
                f"{fmt(power_now / 1000 if power_now is not None else None, 2)}",
                fmt(energy / 1000 if energy is not None else None, 1),
                fmt(above / 1000 if above is not None else None, 1),
                fmt(tj_max) if tj_max else "–",
            ]
        )
    out.append(
        table(
            [
                "Modello",
                "Richieste",
                "RAM (MB): riposo → carico",
                "CPU (%): riposo → carico",
                "Potenza (W): riposo → carico",
                "Energia per richiesta (J)",
                "…di cui oltre il riposo (J)",
                "Temp. max (°C)",
            ],
            body,
        )
    )
    out.append(
        "*Riposo* = la scheda ferma, misurata per 30 secondi all'inizio di ogni run: cambia da un run all'altro, quindi i confronti "
        "tra modelli sono indicativi. L'energia è la potenza media dell'intera scheda × il tempo di decisione, non solo "
        "quella del modello; le richieste fallite e quelle subito dopo (con il ricaricamento del modello) non hanno energia. "
        "Sulle richieste più brevi di ~2 s si hanno 1-2 campioni e il valore è poco affidabile.\n"
    )
    return "\n".join(out)


def tier_sizes() -> dict[str, str]:
    """«(+N tool)» per ogni livello, letto da toolsets.json se si trova."""
    try:
        config = json.loads(TOOLSETS_FILE.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return {}
    sizes = {}
    for tier in config.get("tiers", []):
        add = tier.get("add", [])
        sizes[tier["name"]] = "tutti gli altri" if "*" in add else f"+{len(add)} tool"
    return sizes


def section_glossary(rows: list[dict]) -> str:
    sizes = tier_sizes()
    out = ["## Come leggere le tabelle\n"]
    out.append(
        "Il robot offre al modello un elenco di *tool* (strumenti), fino a 36. Per vedere se un elenco lungo confonde il modello, "
        "ogni domanda viene provata con elenchi via via più lunghi, ciascuno contenuto nel successivo. Il **tool set** dice quale:\n"
    )
    for name in ("L1", "L2", "L3", "L4"):
        extra = f" ({sizes[name]})" if name in sizes else ""
        out.append(f"- **{name}**{extra}: {TIER_TEXT[name]}.")
    out.append("- **all** (L5): tutti i tool del server, 36 in tutto.")
    if any(re.fullmatch(r"n\d+-s\d+", r.get("tool_set", "")) for r in rows):
        out.append(
            "- **nN-sS**: N tool scelti a caso (S è il seme del sorteggio), sempre con il tool giusto dentro."
        )
    out.append(
        "\nIl numero di tool di un livello dipende dal tipo di query (ad esempio L1 ne ha 5-6 per simple/medium/hard e 10 per ext), "
        "perché in ogni elenco deve esserci il tool giusto per quelle domande: nelle tabelle è scritto tra parentesi.\n"
    )
    out.append("**Tipi di query**\n")
    for kind in QUERY_TYPES:
        text = QUERY_TEXT[kind]
        # il tool giusto come lo registrano i run (dopo un rename del tool il testo fisso sarebbe sbagliato)
        expected = {r.get("expected_tool") for r in rows if r.get("query") == kind and r.get("expected_tool")}
        if len(expected) == 1:
            text = re.sub(r"\(giusto: `[^`]+`", f"(giusto: `{expected.pop()}`", text)
        out.append(f"- **{kind}**: {text}.")
    ext = {r["query"] for r in rows if query_type(r["query"]) == "ext"}
    if ext:
        out.append(
            f"- **ext**: {len(ext)} frasi diverse (topic, nodi, servizi, azioni, batteria, vedere, andare, fermarsi, muoversi, versione di ROS) "
            "e alcune a cui nessun tool deve rispondere."
        )
    out.append(
        "\n**Colonne**: *scelta giusta* (`pass_percentage`) è la quota di richieste in cui il modello ha scelto un tool accettabile e, "
        "dove richiesto, l'argomento giusto (per le domande senza tool: nessun tool); *tempo di decisione* (`decision_ms_mean`) è il "
        "tempo medio per scegliere il tool e i suoi argomenti, in millisecondi, senza l'esecuzione del tool, senza le richieste "
        "fallite e senza quelle subito dopo una fallita (Ollama vi ricarica il modello e il tempo di caricamento non è registrato); "
        "*token di input* (`input_tokens_mean`) è la lunghezza media del testo dato al modello: cresce con "
        "il numero di tool; *n* sono le richieste a cui il modello ha risposto, *failed* quelle fallite (escluse da tutte "
        "le altre colonne).\n"
    )
    return "\n".join(out)


def sort_key_set(row: dict) -> tuple:
    count = num(row.get("tools_count"))
    return (count if count is not None else 1e9, row.get("tool_set") or "")


def section_final(rows: list[dict]) -> str:
    out = ["## Tabella finale: tipo di query e tool set, per modello\n"]
    for model in sort_models(rows):
        out.append(f"### {model}\n")
        body = []
        for kind in TYPE_ORDER:
            items = [r for r in rows if r["model"] == model and query_type(r["query"]) == kind]
            groups: dict[tuple, list[dict]] = defaultdict(list)
            for r in items:
                groups[(r.get("tool_set") or "", r.get("tools_count") or "")].append(r)
            for key in sorted(groups, key=lambda k: sort_key_set({"tool_set": k[0], "tools_count": k[1]})):
                g = groups[key]
                ok = [r for r in g if r.get("error_class") != "request_failed"]
                decision = mean(decision_ms(r) for r in ok)
                tokens = mean(num(r.get("input_tokens")) for r in ok)
                body.append(
                    [
                        kind,
                        tool_set_label(g[0]),
                        fmt(100 * sum(passed(r) for r in ok) / len(ok)) if ok else "–",
                        fmt(decision, 0),
                        fmt(tokens, 0),
                        str(len(ok)),
                        str(len(g) - len(ok)),
                    ]
                )
        out.append(
            table(
                [
                    "Tipo di query",
                    "tool_set",
                    "pass_percentage (%)",
                    "decision_ms_mean (ms)",
                    "input_tokens_mean",
                    "n",
                    "failed",
                ],
                body,
            )
        )
    return "\n".join(out)


# --------------------------------------------------------------------------------------
# Report
# --------------------------------------------------------------------------------------


def drop_models(rows: list[dict], resources: list[dict], exclude: list[str]) -> None:
    """Toglie dal report i modelli indicati (i file dei risultati restano com'erano)."""
    known = sort_models(rows)
    unknown = [m for m in exclude if m not in known]
    if unknown:
        raise SystemExit(
            f"--exclude: modello non trovato: {', '.join(unknown)}. Presenti: {', '.join(known)}"
        )
    if not set(known) - set(exclude):
        raise SystemExit("--exclude toglierebbe tutti i modelli")
    rows[:] = [r for r in rows if r["model"] not in exclude]
    resources[:] = [r for r in resources if r["model"] not in exclude]


def build_report(
    rows: list[dict],
    resources: list[dict],
    merges: dict[str, str] | None = None,
    exclude: list[str] | None = None,
) -> str:
    merges = merges or {}
    merge_models(rows, merges)
    merge_models(resources, merges)
    if exclude:
        drop_models(rows, resources, exclude)
    models = sort_models(rows)
    out = ["# Report semplificato dei benchmark\n"]
    out.append(
        f"{len(rows)} richieste, {len(models)} modelli: {', '.join(models)}. "
        "Le definizioni di tool set e tipi di query sono prima della tabella finale.\n"
    )
    if merges:
        out.append("Nomi riuniti: " + ", ".join(f"{old} = {new}" for old, new in merges.items()) + ".\n")
    if exclude:
        out.append(
            "Modelli lasciati fuori da questo report (sono nei file dei risultati): "
            + ", ".join(exclude)
            + ".\n"
        )
    out += [
        section_choice(rows),
        section_tools(rows),
        section_board(resources),
        section_glossary(rows),
        section_final(rows),
    ]
    return "\n".join(out)


def parse_merges(items: list[str]) -> dict[str, str]:
    merges = {}
    for item in items:
        old, sep, new = item.partition("=")
        if not sep or not old or not new:
            raise SystemExit(f"--merge vuole VECCHIO=NUOVO, non '{item}'")
        merges[old] = new
    return merges


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Report semplificato dei risultati di bench_analyze.py")
    parser.add_argument(
        "--results",
        type=Path,
        default=BENCHMARK / "results",
        help="cartella dei risultati di bench_analyze.py",
    )
    parser.add_argument(
        "--runs", type=Path, help="se dato, analizza prima questi run e scrive i risultati in --results"
    )
    parser.add_argument(
        "--out", type=Path, help="file da scrivere (predefinito: <results>/report_semplice.md)"
    )
    parser.add_argument(
        "--merge",
        action="append",
        default=[],
        metavar="VECCHIO=NUOVO",
        help="riunisce due nomi dello stesso modello",
    )
    parser.add_argument(
        "--exclude",
        action="append",
        default=[],
        metavar="MODELLO",
        help="lascia fuori dal report questo modello (si può ripetere); i file dei risultati non cambiano",
    )
    args = parser.parse_args(argv)
    merges = parse_merges(args.merge)
    if args.runs is not None:
        sys.path.insert(0, str(HERE))
        import bench_analyze

        if not args.runs.is_dir():
            print(f"Cartella dei run non trovata: {args.runs}", file=sys.stderr)
            return 1
        result = bench_analyze.analyze(args.runs, args.results)
        if result["runs"] == 0:
            print(f"Nessun run con dati in {args.runs}", file=sys.stderr)
            return 1
    requests_csv = args.results / "requests.csv"
    if not requests_csv.is_file():
        print(f"Manca {requests_csv}: lancia prima bench_analyze.py (o usa --runs).", file=sys.stderr)
        return 1
    rows = read_rows(requests_csv)
    resources_csv = args.results / "resource_summary.csv"
    resources = read_rows(resources_csv) if resources_csv.is_file() else []
    out = args.out or args.results / "report_semplice.md"
    out.write_text(build_report(rows, resources, merges, args.exclude), encoding="utf-8")
    print(f"{len(rows)} richieste -> {out}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
