#!/usr/bin/env python3
"""Confronto prima/dopo il rename di un tool (predefinito: get_zed_object_labels -> look_around).

Legge i run vecchi e nuovi dei due esperimenti (scelta singola e MultiStep), controlla che siano davvero
confrontabili e scrive <out>/confronto_rename.md più tre CSV (celle, query, coppie). Solo libreria standard.

Regole, perché il confronto sia equo:
- stesso modello: stesso digest di Ollama. I run vecchi con un altro digest sono scartati;
- stesse condizioni: ordine dei tool, seed, ordine delle richieste, prompt, selection_only (scelta singola),
  max_steps (MultiStep), num_ctx (LLM). I run vecchi con condizioni diverse da quelle dei nuovi sono scartati
  e il report dice perché;
- stessi tool: i set si abbinano per contenuto (dopo il rename), non per etichetta. Un L1 con altri distrattori
  (cambia con le query lanciate insieme) non si confronta;
- le richieste fallite (request_failed: timeout, crash di Ollama) non sono scelte sbagliate: sono escluse dai
  pass e contate a parte;
- se più run danno la stessa cella (modello, query, set), vale il più recente.
Richiesta per richiesta: stesso set, query e ripetizione vogliono dire stesso ordine dei tool (il seed dell'ordine
non dipende dai nomi dei tool). Le coppie che non hanno visto lo stesso ordine (primo tool o posizione del tool
giusto diversi) sono scartate e contate.

Uso:
    python3 analysis/confronto_rename.py                      # percorsi predefiniti, scrive results_rename/
    python3 analysis/confronto_rename.py --single-new "../System One ROS2/Benchmark/runs_look_around2"
"""

from __future__ import annotations

import argparse
import csv
import json
import math
import statistics
import sys
from collections import Counter, defaultdict
from dataclasses import dataclass, field
from pathlib import Path

HERE = Path(__file__).resolve().parent
PROJECT = HERE.parent
RICERCA = PROJECT.parent
BENCH = RICERCA / "System One ROS2" / "Benchmark"
FAILED = "request_failed"
TITLES = {"single": "Scelta singola (System One vs LLM)", "plan": "MultiStep (pianificazione)"}


# --------------------------------------------------------------------------------------------- statistica


def wilson(k: int, n: int, z: float = 1.959964) -> tuple[float, float] | None:
    """Intervallo di Wilson al 95% per k successi su n."""
    if n == 0:
        return None
    p = k / n
    d = 1 + z * z / n
    c = p + z * z / (2 * n)
    h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n))
    return max(0.0, (c - h) / d), min(1.0, (c + h) / d)


def fisher(a: int, b: int, c: int, d: int) -> float | None:
    """Test esatto di Fisher a due code sulla tabella [[a, b], [c, d]] (righe: vecchio, nuovo)."""
    n1, n2 = a + b, c + d
    if n1 == 0 or n2 == 0:
        return None
    k, n = a + c, n1 + n2

    def prob(x: int) -> float:
        return math.comb(n1, x) * math.comb(n2, k - x) / math.comb(n, k)

    observed = prob(a)
    lo, hi = max(0, k - n2), min(k, n1)
    return min(1.0, sum(p for p in (prob(x) for x in range(lo, hi + 1)) if p <= observed * (1 + 1e-7)))


def mcnemar(b: int, c: int) -> float | None:
    """McNemar esatto (binomiale) sulle coppie discordanti b e c."""
    n = b + c
    if n == 0:
        return None
    return min(1.0, 2 * sum(math.comb(n, i) for i in range(min(b, c) + 1)) / 2**n)


def holm(pvalues: list[float | None]) -> list[float | None]:
    """Correzione di Holm per confronti multipli (i None restano None)."""
    order = sorted((i for i, p in enumerate(pvalues) if p is not None), key=lambda i: pvalues[i])
    out: list[float | None] = [None] * len(pvalues)
    running = 0.0
    for rank, i in enumerate(order):
        running = max(running, min(1.0, (len(order) - rank) * pvalues[i]))
        out[i] = running
    return out


# --------------------------------------------------------------------------------------------- dati


class Renamer:
    def __init__(self, old: str, new: str):
        self.old, self.new = old, new

    def text(self, value: str) -> str:
        return value.replace(self.old, self.new) if value else value

    def tool(self, name: str) -> str:
        return self.new if name == self.old else name


@dataclass(eq=False)
class Run:
    path: Path
    meta: dict
    kind: str  # single | plan
    model: str
    sets: dict[str, tuple[str, ...]]
    specs: dict[str, dict]
    rows: list[dict] = field(default_factory=list)

    @property
    def run_id(self) -> str:
        return self.meta.get("run_id") or self.path.name

    @property
    def started(self) -> str:
        return self.meta.get("started_at") or ""

    @property
    def digest(self) -> str:
        return (self.meta.get("model_digest") or "")[:12]

    @property
    def backend(self) -> str:
        return self.meta.get("backend") or ""


def num(value) -> float | None:
    try:
        return float(value)
    except (TypeError, ValueError):
        return None


def conditions(run: Run) -> dict:
    """Le impostazioni che devono coincidere perché un run vecchio e uno nuovo siano confrontabili."""
    meta = run.meta
    cond = {
        "ordine dei tool": meta.get("tool_order"),
        "seed": meta.get("seed"),
        "ordine delle richieste": meta.get("order"),
        "prompt": meta.get("prompts_fingerprint"),
    }
    if run.kind == "single":
        cond["selection_only"] = bool(meta.get("selection_only"))
    else:
        cond["max_steps"] = meta.get("max_steps")
    if run.backend == "llm":
        cond["num_ctx"] = (meta.get("ollama_options") or {}).get("num_ctx")
    return cond


def frozen(cond: dict) -> tuple:
    return tuple(sorted((k, json.dumps(v, sort_keys=True)) for k, v in cond.items()))


def decision_s(raw: dict, kind: str) -> float | None:
    """Tempo di decisione, come nei report dei due esperimenti (bench_analyze.decision_ms).

    Scelta singola: scelta del tool + argomenti, senza eseguire il tool né scrivere la risposta (System One sceglie gli
    argomenti in un passo suo, un LLM nella stessa chiamata). MultiStep: il piano intero meno il caricamento del modello
    (i tool sono simulati, il resto è pianificazione).
    """
    latency = num(raw.get("latency_ms"))
    if kind == "plan":
        return None if latency is None else max(0.0, latency / 1000 - (num(raw.get("load_s")) or 0.0))
    selection = num(raw.get("selection_s"))
    if selection is None:
        return None if latency is None else latency / 1000
    return selection + (num(raw.get("arguments_s")) or 0.0)


def parse_row(raw: dict, run: Run, ren: Renamer) -> dict:
    label = raw.get("tool_set") or ""
    error_class = raw.get("error_class") or ""
    failed = error_class == FAILED or (not error_class and not raw.get("selected_tool") and bool(raw.get("error")))
    decision = decision_s(raw, run.kind)
    return {
        "model": run.model,
        "query": raw.get("query") or "",
        "label": label,
        "set": run.sets.get(label),
        "index": int(num(raw.get("index")) or 0),
        "passed": raw.get("pass") == "T",
        "failed": failed,
        "selected": ren.text(raw.get("selected_tool") or ""),
        "first": ren.text(raw.get("first_option") or ""),
        "position": raw.get("expected_position") or "",
        "decision": decision,
        "tokens": num(raw.get("output_tokens")),
        "run": run,
    }


def load_runs(
    root: Path, ren: Renamer, model_map: dict[str, str], excludes: list[str], only_queries: set[str] | None = None
) -> tuple[list[Run], list[str]]:
    """Legge i run sotto root. Con only_queries legge solo i CSV (e le righe) di quelle query: i run vecchi
    sono molti e su iCloud leggerli tutti è lento."""
    runs: list[Run] = []
    notes: list[str] = []
    if not root.is_dir():
        return runs, [f"cartella non trovata: {root}"]
    for meta_path in sorted(root.rglob("run.json")):
        folder = meta_path.parent
        if any(pattern in str(folder) for pattern in excludes):
            notes.append(f"escluso a mano: {folder.name}")
            continue
        try:
            meta = json.loads(meta_path.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError) as e:
            notes.append(f"run.json illeggibile ({folder.name}): {e}")
            continue
        if meta.get("schema_variant") is not None:  # test bag/backpack: descrizione di un tool cambiata
            continue
        kind = "plan" if meta.get("kind") == "planning" else "single"
        model = model_map.get(meta.get("model") or "", meta.get("model") or folder.name)
        sets = {
            s["label"]: tuple(sorted(ren.tool(t) for t in s.get("tools") or []))
            for s in meta.get("tool_sets") or []
            if s.get("label")
        }
        specs = {q["id"]: json.loads(ren.text(json.dumps(q))) for q in meta.get("queries_spec") or [] if q.get("id")}
        run = Run(folder, meta, kind, model, sets, specs)
        if kind == "plan":
            files = [folder / "plans.csv"]
        elif specs:
            files = [folder / f"{q}.csv" for q in specs if only_queries is None or q in only_queries]
        else:
            files = sorted(folder.glob("*.csv"))
        for path in files:
            if not path.is_file():
                continue
            with path.open(newline="", encoding="utf-8") as f:
                run.rows.extend(
                    parse_row(raw, run, ren)
                    for raw in csv.DictReader(f)
                    if only_queries is None or raw.get("query") in only_queries
                )
        if run.rows:
            runs.append(run)
    return runs, notes


def uses_tool(spec: dict | None, kind: str, tool: str) -> bool:
    if spec is None:
        return kind == "single"
    if kind == "single":
        return tool in (spec.get("accepted_tools") or [])
    return any(tool in (step.get("tools") or []) for step in spec.get("steps") or [])


# --------------------------------------------------------------------------------------------- confronto


@dataclass
class Result:
    kind: str
    skipped: str = ""
    models: list[str] = field(default_factory=list)
    queries: list[str] = field(default_factory=list)
    checks: list[dict] = field(default_factory=list)
    duplicates: list[str] = field(default_factory=list)
    unmatched: Counter = field(default_factory=Counter)  # set con altri tool: (nome, lato) -> celle
    missing: Counter = field(default_factory=Counter)  # celle che mancano da un lato: (modello, lato) -> celle
    failed: list[dict] = field(default_factory=list)
    cells: list[dict] = field(default_factory=list)
    pooled: list[dict] = field(default_factory=list)
    groups: list[dict] = field(default_factory=list)
    pairs: list[dict] = field(default_factory=list)
    order_mismatch: Counter = field(default_factory=Counter)
    latency: list[dict] = field(default_factory=list)


def latest_only(rows: list[dict], side: str, notes: list[str]) -> list[dict]:
    """Per ogni cella (modello, query, set) tiene le righe del run più recente."""
    cells: dict[tuple, dict[Run, list[dict]]] = defaultdict(lambda: defaultdict(list))
    for row in rows:
        cells[(row["model"], row["query"], row["set"])][row["run"]].append(row)
    ignored: dict[tuple[str, str, str], int] = defaultdict(int)  # (side, model, run ignorato) -> celle
    out: list[dict] = []
    for (model, _query, _set), by_run in cells.items():
        best = max(by_run, key=lambda r: r.started)
        out.extend(by_run[best])
        for run in by_run:
            if run is not best:
                ignored[(side, model, run.run_id)] += 1
    for (s, model, run_id), n in sorted(ignored.items()):
        notes.append(f"{s}, {model}: {run_id} ignorato in {n} celle (modello, query, set), dove c'è un run più recente")
    return out


def set_name(key: tuple[str, ...] | None, old_labels: set[str], new_labels: set[str]) -> str:
    size = f"{len(key)} tool" if key else "set sconosciuto"
    labels_old, labels_new = "/".join(sorted(old_labels)), "/".join(sorted(new_labels))
    if not labels_old or not labels_new or labels_old == labels_new:
        return f"{labels_old or labels_new} ({size})"
    return f"{labels_old} vecchio = {labels_new} nuovo ({size})"


def rate(rows: list[dict]) -> tuple[int, int]:
    valid = [r for r in rows if not r["failed"]]
    return sum(r["passed"] for r in valid), len(valid)


def median(values) -> float | None:
    values = [v for v in values if v is not None]
    return statistics.median(values) if values else None


def compare(kind: str, old_runs: list[Run], new_runs: list[Run], ren: Renamer, args) -> Result:
    res = Result(kind)
    old_runs = [r for r in old_runs if r.kind == kind]
    new_runs = [r for r in new_runs if r.kind == kind]
    if not new_runs:
        res.skipped = "nessun run nuovo trovato"
        return res
    backend = {r.model: r.backend for r in new_runs}
    res.models = sorted(backend, key=lambda m: (backend[m] != "s1", m))
    seen_q: list[str] = []
    for run in sorted(new_runs, key=lambda r: r.started):
        for q in list(run.specs) + [row["query"] for row in run.rows]:
            if q not in seen_q and any(row["query"] == q for row in run.rows):
                seen_q.append(q)
    res.queries = seen_q
    spec = {q: next((r.specs[q] for r in new_runs if q in r.specs), None) for q in seen_q}

    old_rows: list[dict] = []
    new_rows: list[dict] = []
    for model in res.models:
        news = [r for r in new_runs if r.model == model]
        olds = [r for r in old_runs if r.model == model and any(row["query"] in seen_q for row in r.rows)]
        new_digests = {r.digest for r in news}
        new_conds = {frozen(conditions(r)): conditions(r) for r in news}
        reasons: Counter = Counter()
        kept: list[Run] = []
        for run in olds:
            if run.digest not in new_digests and not args.allow_digest_mismatch:
                reasons[f"altro digest ({run.digest or '?'})"] += 1
                continue
            cond = conditions(run)
            if frozen(cond) not in new_conds and not args.allow_condition_mismatch:
                ref = next(iter(new_conds.values()))
                diff = [f"{k}: {cond.get(k)} invece di {ref.get(k)}" for k in ref if cond.get(k) != ref.get(k)]
                reasons["; ".join(diff) or "condizioni diverse"] += 1
                continue
            kept.append(run)
        old_digests = {r.digest for r in olds}
        ref = next(iter(new_conds.values()))
        res.checks.append(
            {
                "model": model,
                "backend": backend[model],
                "digest_new": ", ".join(sorted(new_digests)),
                "digest_old": ", ".join(sorted(old_digests)) or "—",
                "same_digest": bool(new_digests & old_digests),
                "conditions": ", ".join(f"{k} {v}" for k, v in ref.items() if k != "prompt"),
                "new_conditions_differ": len(new_conds) > 1,
                "old_total": len(olds),
                "old_kept": len(kept),
                "reasons": reasons,
                "incomplete": sorted(r.run_id for r in kept + news if r.meta.get("completed") is False),
            }
        )
        old_rows += [row for r in kept for row in r.rows if row["query"] in seen_q]
        new_rows += [row for r in news for row in r.rows if row["query"] in seen_q]

    old_rows = latest_only(old_rows, "vecchi", res.duplicates)
    new_rows = latest_only(new_rows, "nuovi", res.duplicates)

    by_cell: dict[tuple, dict[str, list[dict]]] = defaultdict(lambda: {"old": [], "new": []})
    for side, rows in (("old", old_rows), ("new", new_rows)):
        for row in rows:
            by_cell[(row["model"], row["query"], row["set"])][side].append(row)

    # richieste fallite, su tutte le righe tenute
    for model in res.models:
        for q in seen_q:
            o = [r for r in old_rows if r["model"] == model and r["query"] == q]
            n = [r for r in new_rows if r["model"] == model and r["query"] == q]
            fo, fn = sum(r["failed"] for r in o), sum(r["failed"] for r in n)
            if fo or fn:
                res.failed.append({"model": model, "query": q, "old": (fo, len(o)), "new": (fn, len(n))})

    # per ogni modello e lato: etichetta del set -> contenuti visti (su tutte le query). Un set è "con altri tool"
    # solo se dall'altra parte la stessa etichetta ha un altro contenuto; altrimenti mancano solo i dati.
    label_keys: dict[tuple[str, str], dict[str, set]] = defaultdict(lambda: defaultdict(set))
    for (model, _q, key), cell in by_cell.items():
        for side in ("old", "new"):
            for r in cell[side]:
                label_keys[(model, side)][r["label"]].add(key)

    # celle abbinate per contenuto
    for model in res.models:
        for q in seen_q:
            keys = {k[2] for k in by_cell if k[0] == model and k[1] == q}
            for key in sorted(keys, key=lambda k: (k is None, len(k or ()), k or ())):
                cell = by_cell[(model, q, key)]
                labels_old = {r["label"] for r in cell["old"]}
                labels_new = {r["label"] for r in cell["new"]}
                name = set_name(key, labels_old, labels_new)
                if key is None or not cell["old"] or not cell["new"]:
                    have, other = ("old", "new") if cell["old"] else ("new", "old")
                    other_keys = label_keys[(model, other)]
                    labels = {r["label"] for r in cell[have]}
                    if key is None:
                        res.unmatched[(name, "set non descritto nel run.json")] += 1
                    elif any(other_keys.get(lab) and key not in other_keys[lab] for lab in labels):
                        side = "solo nei vecchi" if have == "old" else "solo nei nuovi"
                        res.unmatched[(name, side)] += 1
                    else:  # il set esiste anche dall'altra parte (o l'altra parte non c'è): mancano i dati
                        res.missing[(model, "mancano nei nuovi" if have == "old" else "mancano nei vecchi")] += 1
                    continue
                ko, no = rate(cell["old"])
                kn, nn = rate(cell["new"])
                res.cells.append(
                    {
                        "model": model, "query": q, "set": name, "size": len(key),
                        "old_k": ko, "old_n": no, "new_k": kn, "new_n": nn,
                        "old_failed": sum(r["failed"] for r in cell["old"]),
                        "new_failed": sum(r["failed"] for r in cell["new"]),
                        "p": fisher(ko, no - ko, kn, nn - kn),
                    }
                )

    # aggregato per (modello, query) sui set abbinati, con Holm
    for model in res.models:
        for q in seen_q:
            cells = [c for c in res.cells if c["model"] == model and c["query"] == q]
            if not cells:
                continue
            ko, no = sum(c["old_k"] for c in cells), sum(c["old_n"] for c in cells)
            kn, nn = sum(c["new_k"] for c in cells), sum(c["new_n"] for c in cells)
            res.pooled.append(
                {
                    "model": model, "query": q, "uses_tool": uses_tool(spec.get(q), kind, ren.new),
                    "sets": len(cells), "old_k": ko, "old_n": no, "new_k": kn, "new_n": nn,
                    "p": fisher(ko, no - ko, kn, nn - kn),
                }
            )
    for row, adjusted in zip(res.pooled, holm([r["p"] for r in res.pooled])):
        row["p_holm"] = adjusted

    # per modello: query che usano il tool e query di controllo
    for model in res.models:
        for flag in (True, False):
            rows = [r for r in res.pooled if r["model"] == model and r["uses_tool"] == flag]
            if not rows:
                continue
            ko, no = sum(r["old_k"] for r in rows), sum(r["old_n"] for r in rows)
            kn, nn = sum(r["new_k"] for r in rows), sum(r["new_n"] for r in rows)
            res.groups.append(
                {"model": model, "uses_tool": flag, "queries": len(rows), "old_k": ko, "old_n": no,
                 "new_k": kn, "new_n": nn, "p": fisher(ko, no - ko, kn, nn - kn)}
            )

    # richiesta per richiesta: stesso set (contenuto ed etichetta), query e ripetizione
    def pair_key(r: dict) -> tuple:
        return (r["model"], r["query"], r["set"], r["label"], r["index"])

    olds_by = {pair_key(r): r for r in old_rows if r["set"] is not None and not r["failed"]}
    pair_counts: dict[tuple[str, str], Counter] = defaultdict(Counter)
    for r in new_rows:
        if r["set"] is None or r["failed"]:
            continue
        o = olds_by.get(pair_key(r))
        if o is None:
            continue
        same_order = o["first"] == r["first"] and (kind == "plan" or o["position"] == r["position"])
        if not same_order:
            res.order_mismatch[r["model"]] += 1
            continue
        c = pair_counts[(r["model"], r["query"])]
        c[(o["passed"], r["passed"])] += 1
    for model in res.models:
        for q in seen_q:
            c = pair_counts.get((model, q))
            if not c:
                continue
            b, cc = c[(True, False)], c[(False, True)]
            res.pairs.append(
                {"model": model, "query": q, "pairs": sum(c.values()), "both": c[(True, True)],
                 "neither": c[(False, False)], "only_old": b, "only_new": cc, "p": mcnemar(b, cc)}
            )

    # tempo di decisione e token, solo righe non fallite delle celle abbinate
    matched = {(c["model"], c["query"]) for c in res.cells}
    for model in res.models:
        for q in seen_q:
            if (model, q) not in matched:
                continue
            keys = [k for k in by_cell if k[0] == model and k[1] == q and by_cell[k]["old"] and by_cell[k]["new"] and k[2]]
            o = [r for k in keys for r in by_cell[k]["old"] if not r["failed"]]
            n = [r for k in keys for r in by_cell[k]["new"] if not r["failed"]]
            res.latency.append(
                {"model": model, "query": q,
                 "old_decision": median(r["decision"] for r in o), "new_decision": median(r["decision"] for r in n),
                 "old_tokens": median(r["tokens"] for r in o), "new_tokens": median(r["tokens"] for r in n)}
            )
    return res


# --------------------------------------------------------------------------------------------- report


def pct(k: int, n: int, ci: bool = True) -> str:
    if n == 0:
        return "—"
    text = f"{k}/{n} ({100 * k / n:.0f}%)"
    if ci:
        lo, hi = wilson(k, n)
        text += f" [{100 * lo:.0f}–{100 * hi:.0f}]"
    return text


def pfmt(p: float | None) -> str:
    if p is None:
        return "—"
    return "<0,001" if p < 0.001 else f"{p:.3f}".replace(".", ",")


def diff(ko: int, no: int, kn: int, nn: int) -> str:
    if not no or not nn:
        return "—"
    d = 100 * (kn / nn - ko / no)
    return f"{d:+.0f} punti"


def verdict(row: dict, alpha: float, key: str = "p_holm") -> str:
    p = row.get(key)
    if p is None or not row["old_n"] or not row["new_n"]:
        return "non confrontabile"
    if p >= alpha:
        return "nessuna differenza dimostrata"
    return "migliora" if row["new_k"] / row["new_n"] > row["old_k"] / row["old_n"] else "peggiora"


def sec(value: float | None) -> str:
    return "—" if value is None else f"{value:.1f} s".replace(".", ",")


def table(header: list[str], body: list[list[str]]) -> str:
    lines = ["| " + " | ".join(header) + " |", "|" + "|".join("---" for _ in header) + "|"]
    lines += ["| " + " | ".join(str(c) for c in row) + " |" for row in body]
    return "\n".join(lines)


def section(res: Result, ren: Renamer, alpha: float) -> str:
    out = [f"## {TITLES[res.kind]}", ""]
    if res.skipped:
        return "\n".join(out + [f"Non confrontato: {res.skipped}.", ""])

    out += ["### Controlli di coerenza", ""]
    body = []
    for c in res.checks:
        reasons = "; ".join(f"{n}× {r}" for r, n in c["reasons"].most_common(3)) or "—"
        if not c["old_total"]:
            status = "**nessun run vecchio con questo nome** (il tag di Ollama era un altro?)"
        elif not c["same_digest"]:
            status = "**modello diverso** (altro digest)"
        elif not c["old_kept"]:
            status = "**nessun run vecchio comparabile**"
        else:
            status = "ok"
        if c["new_conditions_differ"]:
            status += ", run nuovi con condizioni diverse fra loro"
        body.append([c["model"], status, f"{c['digest_old']} → {c['digest_new']}", f"{c['old_kept']}/{c['old_total']}", reasons])
    out += [table(["modello", "stato", "digest vecchio → nuovo", "run vecchi usati", "run vecchi scartati: perché"], body), ""]
    cond_line = {c["model"]: c["conditions"] for c in res.checks}
    if cond_line:
        out += ["Condizioni dei run nuovi (quelle che i vecchi devono avere): "
                + "; ".join(f"{m}: {v}" for m, v in cond_line.items()) + ".", ""]
    incomplete = sorted({i for c in res.checks for i in c["incomplete"]})
    if incomplete:
        out += [f"Run incompleti (usati per le righe che hanno): {', '.join(incomplete)}.", ""]
    if res.unmatched:
        out += ["Set di tool che dall'altra parte hanno altri tool, quindi non si confrontano "
                "(numero di celle modello×query):", ""]
        out += [f"- {name}: {side}, {n}" for (name, side), n in sorted(res.unmatched.items())]
        out += [""]
    if res.missing:
        out += ["Celle senza dati da una parte (run mancante o incompleto; numero di celle query×set):", ""]
        out += [f"- {model}: {side}, {n}" for (model, side), n in sorted(res.missing.items())]
        out += [""]
    if res.duplicates:
        out += ["Run doppi:", ""] + [f"- {d}" for d in res.duplicates] + [""]
    if res.failed:
        out += ["Richieste fallite (timeout, crash di Ollama: escluse dai pass):", ""]
        out += [table(["modello", "query", "vecchio", "nuovo"],
                      [[f["model"], f["query"], f"{f['old'][0]}/{f['old'][1]}", f"{f['new'][0]}/{f['new'][1]}"] for f in res.failed]), ""]
    if res.order_mismatch:
        out += ["Coppie scartate perché l'ordine dei tool non era lo stesso: "
                + ", ".join(f"{m} {n}" for m, n in sorted(res.order_mismatch.items())) + ".", ""]

    if not res.pooled:
        return "\n".join(out + ["Nessuna cella confrontabile.", ""])

    out += ["### Risultato per query (set abbinati, richieste fallite escluse)", ""]
    body = [[r["model"], r["query"] + ("" if r["uses_tool"] else " (controllo)"), r["sets"],
             pct(r["old_k"], r["old_n"]), pct(r["new_k"], r["new_n"]), diff(r["old_k"], r["old_n"], r["new_k"], r["new_n"]),
             pfmt(r["p"]), pfmt(r["p_holm"]), verdict(r, alpha)] for r in res.pooled]
    out += [table(["modello", "query", "set", "vecchio", "nuovo", "differenza", "p (Fisher)", "p (Holm)", "esito"], body), ""]

    if any(not g["uses_tool"] for g in res.groups):
        out += ["### Per modello: query che usano il tool e query di controllo", ""]
        body = [[g["model"], "usano il tool" if g["uses_tool"] else "controllo", g["queries"], pct(g["old_k"], g["old_n"]),
                 pct(g["new_k"], g["new_n"]), diff(g["old_k"], g["old_n"], g["new_k"], g["new_n"]), pfmt(g["p"])] for g in res.groups]
        out += [table(["modello", "query", "n. query", "vecchio", "nuovo", "differenza", "p (Fisher)"], body), ""]

    if res.pairs:
        out += ["### Richiesta per richiesta (stesso set, query, ripetizione e ordine dei tool)", ""]
        body = [[p["model"], p["query"], p["pairs"], p["both"], p["neither"], p["only_old"], p["only_new"], pfmt(p["p"])]
                for p in res.pairs]
        out += [table(["modello", "query", "coppie", "giuste entrambe", "sbagliate entrambe", "giusta solo la vecchia",
                       "giusta solo la nuova", "p (McNemar)"], body), ""]

    out += ["### Dettaglio per set", ""]
    body = [[c["model"], c["query"], c["set"], pct(c["old_k"], c["old_n"], False), pct(c["new_k"], c["new_n"], False),
             f"{c['old_failed']}/{c['new_failed']}", pfmt(c["p"])] for c in res.cells]
    out += [table(["modello", "query", "set", "vecchio", "nuovo", "fallite v/n", "p (Fisher)"], body), ""]

    what = ("scelta del tool e degli argomenti, senza eseguire il tool" if res.kind == "single"
            else "il piano intero, senza il caricamento del modello")
    out += [f"### Tempo di decisione e token (mediane, set abbinati; decisione = {what})", ""]
    body = [[r["model"], r["query"], sec(r["old_decision"]), sec(r["new_decision"]),
             "—" if r["old_tokens"] is None else f"{r['old_tokens']:.0f}", "—" if r["new_tokens"] is None else f"{r['new_tokens']:.0f}"]
            for r in res.latency]
    out += [table(["modello", "query", "decisione vecchio", "decisione nuovo", "token in uscita vecchio", "nuovo"], body), ""]
    return "\n".join(out)


def summary(results: list[Result], alpha: float) -> list[str]:
    lines = []
    for res in results:
        if res.skipped:
            lines.append(f"- {TITLES[res.kind]}: non confrontato ({res.skipped}).")
            continue
        compared = sorted({r["model"] for r in res.pooled})
        excluded = [c["model"] for c in res.checks if c["model"] not in compared]
        changed = [f"{r['model']} su {r['query']} ({verdict(r, alpha)}, {diff(r['old_k'], r['old_n'], r['new_k'], r['new_n'])})"
                   for r in res.pooled if verdict(r, alpha) in ("migliora", "peggiora")]
        lines.append(
            f"- {TITLES[res.kind]}: {len(compared)} modelli confrontati"
            + (f", esclusi {', '.join(excluded)} (vedi i controlli)" if excluded else "")
            + ". Differenze significative dopo Holm: " + ("; ".join(changed) if changed else "nessuna") + "."
        )
    return lines


def write_csv(path: Path, rows: list[dict], fields: list[str]) -> None:
    with path.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fields, extrasaction="ignore")
        writer.writeheader()
        for row in rows:
            writer.writerow({k: ("" if row.get(k) is None else row.get(k)) for k in fields})


def rel(path: Path) -> str:
    try:
        return str(path.resolve().relative_to(RICERCA))
    except ValueError:
        return str(path)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Confronto prima/dopo il rename di un tool, nei due esperimenti")
    parser.add_argument("--single-old", type=Path, default=BENCH / "runs", help="run vecchi della scelta singola")
    parser.add_argument("--single-new", type=Path, default=BENCH / "runs_look_around2", help="run nuovi della scelta singola")
    parser.add_argument("--plan-old", type=Path, default=PROJECT / "runs", help="run vecchi del MultiStep")
    parser.add_argument("--plan-new", type=Path, default=PROJECT / "runs_look_around", help="run nuovi del MultiStep")
    parser.add_argument("--out", type=Path, default=PROJECT / "results_rename", help="cartella dei risultati")
    parser.add_argument("--old-name", default="get_zed_object_labels")
    parser.add_argument("--new-name", default="look_around")
    parser.add_argument("--exclude-run", action="append", default=[], metavar="TESTO",
                        help="ignora i run il cui percorso contiene questo testo (ripetibile)")
    parser.add_argument("--model-map", action="append", default=[], metavar="VECCHIO=NUOVO",
                        help="tratta due nomi di modello come uno solo (il digest deve comunque coincidere)")
    parser.add_argument("--allow-condition-mismatch", action="store_true",
                        help="usa anche i run vecchi con condizioni diverse (sconsigliato: solo per esplorare)")
    parser.add_argument("--allow-digest-mismatch", action="store_true",
                        help="usa anche i run vecchi di un'altra build del modello (sconsigliato)")
    parser.add_argument("--alpha", type=float, default=0.05)
    args = parser.parse_args(argv)

    ren = Renamer(args.old_name, args.new_name)
    model_map = dict(m.split("=", 1) for m in args.model_map if "=" in m)
    results: list[Result] = []
    load_notes: list[str] = []
    for kind, old_dir, new_dir in (("single", args.single_old, args.single_new), ("plan", args.plan_old, args.plan_new)):
        new_runs, n2 = load_runs(new_dir, ren, model_map, args.exclude_run)
        wanted = {row["query"] for run in new_runs for row in run.rows}
        old_runs, n1 = load_runs(old_dir, ren, model_map, args.exclude_run, wanted) if wanted else ([], [])
        load_notes += [f"{TITLES[kind]}: {n}" for n in n1 + n2 if not n.startswith("escluso")]
        res = compare(kind, old_runs, new_runs, ren, args)
        if not new_dir.is_dir():
            res.skipped = f"cartella dei run nuovi non trovata ({rel(new_dir)})"
        results.append(res)

    args.out.mkdir(parents=True, exist_ok=True)
    text = [
        f"# Confronto prima/dopo il rename: `{args.old_name}` → `{args.new_name}`",
        "",
        "Run letti: " + "; ".join(
            f"{TITLES[k]}: vecchi {rel(o)}, nuovi {rel(n)}"
            for k, o, n in (("single", args.single_old, args.single_new), ("plan", args.plan_old, args.plan_new))
        ) + ".",
        "",
        "## In sintesi",
        "",
        *summary(results, args.alpha),
        "",
        "## Come è fatto il confronto",
        "",
        "- Si confrontano solo run dello stesso modello (stesso digest) e con le stesse condizioni (ordine dei tool, seed, "
        "ordine delle richieste, prompt, `selection_only`, `max_steps`, `num_ctx`). I run vecchi diversi sono scartati: "
        "la tabella dei controlli dice quali e perché.",
        "- I set di tool si abbinano per contenuto, dopo il rename. Un set con altri distrattori (ad esempio un L1 "
        "costruito con altre query) non si confronta.",
        "- Le richieste fallite (timeout, crash di Ollama) non sono scelte sbagliate: sono escluse e contate a parte.",
        "- Tra parentesi quadre l'intervallo di confidenza al 95% (Wilson). *p (Fisher)*: test esatto vecchio contro nuovo. "
        f"*p (Holm)*: lo stesso, corretto per il numero di confronti; l'esito usa questo, con soglia {args.alpha}.",
        "- *Richiesta per richiesta*: stesso set, query e ripetizione vogliono dire che il modello ha visto i tool nello "
        "stesso ordine, prima e dopo; cambia solo il nome. Per System One, che è deterministico, è il confronto più "
        "diretto. *p (McNemar)* guarda solo le coppie in cui l'esito è cambiato.",
        "",
    ]
    if load_notes:
        text += ["Note di lettura: " + "; ".join(load_notes) + ".", ""]
    for res in results:
        text.append(section(res, ren, args.alpha))
    report = args.out / "confronto_rename.md"
    report.write_text("\n".join(text), encoding="utf-8")

    cells = [dict(c, experiment=r.kind) for r in results for c in r.cells]
    pooled = [dict(p, experiment=r.kind) for r in results for p in r.pooled]
    pairs = [dict(p, experiment=r.kind) for r in results for p in r.pairs]
    write_csv(args.out / "confronto_celle.csv", cells,
              ["experiment", "model", "query", "set", "size", "old_k", "old_n", "new_k", "new_n", "old_failed", "new_failed", "p"])
    write_csv(args.out / "confronto_query.csv", pooled,
              ["experiment", "model", "query", "uses_tool", "sets", "old_k", "old_n", "new_k", "new_n", "p", "p_holm"])
    write_csv(args.out / "confronto_coppie.csv", pairs,
              ["experiment", "model", "query", "pairs", "both", "neither", "only_old", "only_new", "p"])
    print(f"Scritto {rel(report)} (+ 3 CSV)")
    for line in summary(results, args.alpha):
        print(line)
    return 0


if __name__ == "__main__":
    sys.exit(main())
