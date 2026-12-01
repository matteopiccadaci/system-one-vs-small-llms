#!/usr/bin/env python3
"""Report semplificato dei test di pianificazione, per chi non conosce il progetto.

È il report semplificato del benchmark a scelta singola (System One ROS2), applicato ai piani: `bench_analyze.py` scrive
in `results/` (o dove dici con `--out`) un `report.md` molto dettagliato; questo script legge gli stessi risultati
(`requests.csv` e `resource_summary.csv`) e ne scrive uno ridotto, `report_semplice.md`:

1. Tool choice and decision time: per modello e frase, quanto spesso fa il piano giusto e quanto ci mette a farlo
   (senza il caricamento del modello in memoria);
2. Tools chosen: gli errori più frequenti (il piano che doveva fare e quello che ha fatto);
3. Board load: carico della scheda rispetto al riposo;
4. il significato di L1, L2... e delle frasi, e una tabella finale per modello (tipo di query x tool set), dove il
   tipo di query è il numero di tool che la frase richiede (2 o 3).

    python3 analysis/bench_report_simple.py                         # legge results/
    python3 analysis/bench_report_simple.py --runs runs             # analizza i run e poi semplifica
    python3 analysis/bench_report_simple.py --merge d1:latest=d1:3b # due nomi dello stesso modello
"""

from __future__ import annotations

import argparse
import csv
import json
import sys
from collections import Counter, defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
PROJECT = HERE.parent
TOOLSETS_FILE = PROJECT / "bench_data" / "toolsets.json"
QUERIES_FILE = PROJECT / "bench_data" / "plan_queries.json"

if str(HERE) not in sys.path:
    sys.path.insert(0, str(HERE))
from bench_analyze import decision_ms  # noqa: E402  (la stessa definizione del report completo)

NO_TOOL = "(nessun tool)"
TOP_ERRORS = 5

TIER_TEXT = {
    "L1": "i tool del robot (vedere con la ZED, andare verso un oggetto, fermarsi, muoversi, leggere la batteria) e quelli che le frasi richiedono",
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


def steps_of(row: dict) -> int | None:
    value = num(row.get("steps_expected"))
    return int(value) if value is not None else None


def query_type(row: dict) -> str:
    """Il tipo di query è il numero di tool che la frase richiede: «2 tool», «3 tool»."""
    steps = steps_of(row)
    return f"{steps} tool" if steps is not None else "?"


def type_order(rows: list[dict]) -> list[str]:
    kinds = {query_type(r) for r in rows}
    return sorted(kinds, key=lambda k: (num(k.split()[0]) or 1e9, k))


def plan_text(plan: str) -> str:
    """`a>b` -> `a → b`; un piano vuoto -> «(nessun tool)»."""
    return " → ".join(plan.split(">")) if plan else NO_TOOL


def passed(row: dict) -> bool:
    return row.get("pass") == "T"


def first_ok(row: dict) -> bool:
    return row.get("first_ok") == "T"


def tool_set_label(row: dict) -> str:
    name = row.get("tool_set") or "tutti"
    count = row.get("tools_count")
    return f"{name} ({count} tool)" if count else name


def sort_models(rows: list[dict]) -> list[str]:
    backend = {}
    for row in rows:
        backend.setdefault(row["model"], row.get("backend", ""))
    return sorted(backend, key=lambda m: (backend[m] != "s1", m))


def load_queries() -> list[dict]:
    """Le frasi del file delle query (vuoto se non si trova)."""
    try:
        return list(json.loads(QUERIES_FILE.read_text(encoding="utf-8")).get("queries") or [])
    except (OSError, ValueError):
        return []


def query_order(rows: list[dict]) -> list[str]:
    """Le frasi nell'ordine del file delle query (se si trova), poi le altre per nome."""
    known = [q["id"] for q in load_queries()]
    present = {r["query"] for r in rows}
    return [q for q in known if q in present] + sorted(present - set(known))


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
        for query in query_order(rows):
            items = [r for r in rows if r["model"] == model and r["query"] == query]
            if not items:
                continue
            answered = [r for r in items if r.get("error_class") != "request_failed"]
            failed = len(items) - len(answered)
            decision = mean(decision_ms(r) for r in answered)
            body.append(
                [
                    model,
                    query,
                    query_type(items[0]),
                    str(len(items)),
                    fmt(100 * sum(passed(r) for r in answered) / len(answered)) + " %" if answered else "–",
                    fmt(100 * sum(first_ok(r) for r in answered) / len(answered)) + " %" if answered else "–",
                    fmt(decision / 1000, 2) if decision is not None else "–",
                    str(failed),
                ]
            )
    out = ["## Tool choice and decision time (piano giusto e tempo di decisione)\n"]
    out.append(
        "Ogni *richiesta* è una frase data al modello, che deve scegliere **la sequenza** di tool giusta (2 o 3, uno dopo "
        "l'altro) tra un elenco. Nulla viene eseguito sul robot. La tabella riunisce tutte le richieste di una frase, "
        "qualunque fosse la lunghezza dell'elenco (il dettaglio per elenco è nella tabella finale). *Primo passo giusto* "
        "separa chi sbaglia già la prima azione da chi la indovina ma poi non completa il piano. Il *tempo di decisione* è "
        "il tempo per fare il piano intero, senza il caricamento del modello in memoria (che Ollama rifà dopo un crash). "
        "Percentuali e tempo sono calcolati sulle richieste a cui il modello ha risposto: una richiesta *fallita* (Ollama "
        "si è bloccato o non ha risposto in tempo) non è un piano sbagliato ed è contata a parte.\n"
    )
    out.append(
        table(
            [
                "Modello",
                "Query",
                "Tipo di query",
                "Richieste",
                "Piano giusto",
                "Primo passo giusto",
                "Tempo di decisione medio (s)",
                "Richieste fallite",
            ],
            body,
        )
    )
    return "\n".join(out)


ERROR_TEXT = {
    "too_short": "si ferma prima",
    "too_long": "passi in più",
    "wrong_order": "ordine sbagliato",
    "wrong_args": "argomenti sbagliati",
    "not_in_set": "tool non nell'elenco",
    "unknown_tool": "tool inesistente",
}


def mistake_label(row: dict) -> tuple[str, str]:
    expected = plan_text(row.get("expected_tool") or "")
    chosen = plan_text(row.get("selected_tool") or "")
    if row.get("error_class") in ERROR_TEXT:
        chosen = f"{chosen} ({ERROR_TEXT[row['error_class']]})"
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
        f"Per ogni modello, gli errori che si ripetono (al massimo {TOP_ERRORS}, almeno 2 volte): il piano che *doveva* fare, "
        "quello che ha fatto, quante volte, la quota sulle richieste del modello e le frasi in cui capita più spesso. Gli "
        "errori isolati sono sommati in «altri errori». Tra parentesi il tipo di errore quando non si vede dal piano "
        "(si ferma prima, passi in più, ordine sbagliato, argomenti sbagliati); «(nessun tool)» vuol dire che il modello ha "
        "deciso che nessun tool serve.\n"
    )
    out.append(table(["Modello", "Doveva fare", "Ha fatto", "Volte", "Quota", "Query più colpite"], body))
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
        "tra modelli sono indicativi. Una *richiesta* è un piano intero (tutte le chiamate al modello). L'energia è la potenza "
        "media dell'intera scheda × il tempo di decisione (il piano senza il caricamento del modello), non solo quella del "
        "modello; le richieste fallite non hanno energia. Sulle richieste più brevi di ~2 s si hanno 1-2 campioni e il valore "
        "è poco affidabile.\n"
    )
    return "\n".join(out)


def tier_sizes() -> dict[str, int]:
    """Quanti tool aggiunge ogni livello (0 per `*`), letto da toolsets.json se si trova."""
    try:
        config = json.loads(TOOLSETS_FILE.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return {}
    return {
        tier["name"]: (0 if "*" in tier.get("add", []) else len(tier.get("add", [])))
        for tier in config.get("tiers", [])
    }


def expected_text(query: dict) -> str:
    """Il piano atteso con gli argomenti: `go_to_detected_object(backpack) → move_robot(right)`."""
    steps = []
    for step in query.get("steps") or []:
        tool = " o ".join(step.get("tools") or [])
        args = ", ".join("/".join(values) for values in (step.get("args") or {}).values())
        steps.append(f"{tool}({args})" if args else tool)
    return " → ".join(steps)


def section_glossary(rows: list[dict]) -> str:
    sizes = tier_sizes()
    counts: dict[str, str] = {}
    for row in rows:
        counts.setdefault(row.get("tool_set") or "", row.get("tools_count") or "")
    out = ["## Come leggere le tabelle\n"]
    out.append(
        "Il robot offre al modello un elenco di *tool* (strumenti), fino a 36. Per vedere se un elenco lungo confonde il modello, "
        "ogni frase viene provata con elenchi via via più lunghi, ciascuno contenuto nel successivo. Il **tool set** dice quale:\n"
    )
    for name in ("L1", "L2", "L3", "L4"):
        extra = f" ({counts[name]} tool)" if counts.get(name) else ""
        out.append(f"- **{name}**{extra}: {TIER_TEXT[name]}.")
    out.append("- **all** (L5): tutti i tool del server, 36 in tutto.")
    l1 = num(counts.get("L1"))
    if l1 is not None and sizes.get("L1") and l1 > sizes["L1"]:
        out.append(
            f"\nL1 ha {l1:.0f} tool e non {sizes['L1']} perché in ogni elenco devono esserci i tool che le frasi richiedono "
            "(alcune chiedono di elencare topic e nodi)."
        )
    out.append("\n**Frasi provate** (il *tipo di query* è il numero di tool che la frase richiede)\n")
    queries = {q["id"]: q for q in load_queries()}
    for query_id in query_order(rows):
        sample = next(r for r in rows if r["query"] == query_id)
        query = queries.get(query_id)
        text = (query or {}).get("text") or sample.get("query_text") or ""
        plan = expected_text(query) if query else plan_text(sample.get("expected_tool") or "")
        order = " (in qualsiasi ordine)" if query and query.get("ordered") is False else ""
        out.append(f"- **{query_id}** ({query_type(sample)}): «{text}» → giusto: `{plan}`{order}.")
    out.append(
        "\n**Colonne**: *piano giusto* (`pass_percentage`) è la quota di richieste in cui il modello ha fatto esattamente la "
        "sequenza attesa: i tool giusti, nell'ordine giusto (salvo le frasi senza ordine), con gli argomenti attesi tra parentesi, "
        "senza passi in più o in meno; *tempo di decisione* (`decision_ms_mean`) è il tempo medio di un piano intero in "
        "millisecondi, senza il caricamento del modello e senza le richieste fallite; "
        "*token di input* (`input_tokens_mean`) è la lunghezza del testo dato al modello, sommata su tutte le sue chiamate "
        "del piano: cresce con il numero di tool e con i passi; *n* sono le richieste a cui il modello ha risposto, "
        "*failed* quelle fallite (escluse da tutte le altre colonne).\n"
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
        for kind in type_order(rows):
            items = [r for r in rows if r["model"] == model and query_type(r) == kind]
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
    out = ["# Report semplificato dei test di pianificazione\n"]
    out.append(
        f"{len(rows)} richieste, {len(models)} {'modello' if len(models) == 1 else 'modelli'}: {', '.join(models)}. "
        "Le definizioni di tool set e delle frasi sono prima della tabella finale.\n"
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
        default=PROJECT / "results",
        help="cartella dei risultati di bench_analyze.py (predefinita: results/)",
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
