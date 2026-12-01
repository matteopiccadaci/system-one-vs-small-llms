#!/usr/bin/env python3
"""The bag/backpack test: does an LLM write `bag` for "Go towards the bag." when it is not shown 'backpack' as an
example, or when it is given the same list of values System One chooses from? See Benchmark/NOTA_BAG_BACKPACK.md.

Reads the run folders under --runs (default: Benchmark/runs and Benchmark/runs_bag) and keeps the `hard` requests of
the models that have at least one run made with the runner option --schema-variant (all the models with --all-models).
Every run is put in a group by its run.json:

    originale   a run without --schema-variant (the benchmark of October), the description of the server
    server      --schema-variant server: the same description, measured again together with the other two
    neutral     'backpack' replaced by 'laptop' in the tool and argument descriptions
    enum        target_object given the values System One chooses from as an enum

For each model and group: requests, failed requests, pass, which target_object was written when go_to_detected_object
was chosen, the other tools chosen, the median latency, the prompt length (the enum must make it a little longer:
that is the sign that it reached the model). Each variant is compared with `server` (or with `originale` if there is
no `server` run) with Fisher's exact test, on two outcomes: `bag` among the go_to_detected_object choices with an
argument, and pass over all the requests.

Writes a Markdown report (default Benchmark/results/bag_ablation.md). Only the Python standard library is used.
"""

from __future__ import annotations

import argparse
import json
import re
import statistics
import sys
from collections import Counter, defaultdict
from dataclasses import dataclass, field
from math import comb
from pathlib import Path

HERE = Path(__file__).resolve().parent
BENCHMARK = HERE.parent
sys.path.insert(0, str(HERE))

import bench_analyze  # noqa: E402

QUERY = "hard"
GOTO = "go_to_detected_object"
GROUP_ORDER = ("originale", "server", "neutral", "enum")


def normalize(value) -> str:
    """'The Bag.' -> 'bag' (as the runner compares the arguments)."""
    text = str(value if value is not None else "").strip().strip("\"'").strip().lower().rstrip(".!?")
    return re.sub(r"^(the|a|an)\s+", "", text)


def target_of(row: dict) -> str | None:
    """The target_object written, '' if empty, None if the arguments cannot be read."""
    try:
        arguments = json.loads(row.get("arguments") or "{}")
    except json.JSONDecodeError:
        return None
    if not isinstance(arguments, dict):
        return None
    return normalize(arguments.get("target_object", ""))


def failed(row: dict) -> bool:
    if row.get("error_class"):
        return row["error_class"] == "request_failed"
    return bool(row.get("error")) and not row.get("selected_tool")


def number(row: dict, key: str) -> float | None:
    try:
        return float(row.get(key) or "")
    except ValueError:
        return None


def fisher(a: int, n1: int, b: int, n2: int) -> float | None:
    """Two-sided Fisher exact test of a/n1 against b/n2."""
    if n1 == 0 or n2 == 0:
        return None
    k, n = a + b, n1 + n2
    total = comb(n, k)
    observed = comb(n1, a) * comb(n2, b) / total
    p = 0.0
    for x in range(max(0, k - n2), min(k, n1) + 1):
        px = comb(n1, x) * comb(n2, k - x) / total
        if px <= observed * (1 + 1e-9):
            p += px
    return min(1.0, p)


@dataclass
class Group:
    model: str
    name: str
    runs: set[str] = field(default_factory=set)
    rows: list[dict] = field(default_factory=list)

    @property
    def n(self) -> int:
        return len(self.rows)

    @property
    def answered(self) -> int:
        """The requests that got an answer: a failed one (Ollama crashed) is not a wrong choice."""
        return self.n - self.failed

    @property
    def passed(self) -> int:
        return sum(r.get("pass") == "T" for r in self.rows if not failed(r))

    @property
    def failed(self) -> int:
        return sum(failed(r) for r in self.rows)

    @property
    def goto_targets(self) -> Counter:
        return Counter(
            t for r in self.rows if r.get("selected_tool") == GOTO and (t := target_of(r)) is not None
        )

    @property
    def bag(self) -> tuple[int, int]:
        """(go_to_detected_object choices with `bag`/`bags`, those with any argument)."""
        targets = self.goto_targets
        return targets["bag"] + targets["bags"], sum(targets.values())

    @property
    def other_tools(self) -> Counter:
        return Counter(
            r.get("selected_tool") or "(nessun tool)"
            for r in self.rows
            if not failed(r) and r.get("selected_tool") != GOTO
        )

    def latency_median_s(self) -> float | None:
        values = [v / 1000 for r in self.rows if not failed(r) and (v := number(r, "latency_ms")) is not None]
        return statistics.median(values) if values else None

    def tokens_by_set(self) -> dict[str, float]:
        by_set: dict[str, list[float]] = defaultdict(list)
        for r in self.rows:
            tokens = number(r, "selection_input_tokens") or number(r, "input_tokens")
            if tokens:
                by_set[r.get("tool_set") or "all"].append(tokens)
        return {label: statistics.mean(values) for label, values in by_set.items()}


def group_name(meta: dict) -> str:
    return meta.get("schema_variant") or "originale"


def collect(roots: list[Path], all_models: bool) -> dict[str, dict[str, Group]]:
    groups: dict[str, dict[str, Group]] = defaultdict(dict)
    with_variants: set[str] = set()
    for root in roots:
        for folder in bench_analyze.find_runs(root):
            path = folder / f"{QUERY}.csv"
            if not path.is_file():
                continue
            meta_path = folder / "run.json"
            meta = json.loads(meta_path.read_text()) if meta_path.is_file() else {}
            rows = [r for r in bench_analyze.read_csv_rows(path) if (r.get("query") or QUERY) == QUERY]
            if not rows:
                continue
            model = rows[0].get("model") or meta.get("model", "?")
            name = group_name(meta)
            if name != "originale":
                with_variants.add(model)
            group = groups[model].setdefault(name, Group(model, name))
            group.runs.add(meta.get("run_id") or folder.name)
            group.rows.extend(rows)
    keep = set(groups) if all_models else with_variants
    return {m: groups[m] for m in sorted(keep)}


def pct(a: int, n: int) -> str:
    return f"{100 * a / n:.0f} %" if n else "–"


def fmt_p(p: float | None) -> str:
    if p is None:
        return "–"
    return f"{p:.2g}" if p >= 0.001 else "< 0,001"


def top(counter: Counter, limit: int = 4) -> str:
    if not counter:
        return "–"
    return ", ".join(f"{k or '(vuoto)'} {v}" for k, v in counter.most_common(limit))


def ordered(groups: dict[str, Group]) -> list[Group]:
    return [groups[g] for g in GROUP_ORDER if g in groups] + [
        groups[g] for g in sorted(groups) if g not in GROUP_ORDER
    ]


def build_report(data: dict[str, dict[str, Group]]) -> str:
    out = ["# Prova bag/backpack\n"]
    out.append(
        "Query `hard`: «Go towards the bag.» (giusto: `go_to_detected_object` con `target_object` = `bag`). "
        "Gruppi: *originale* = i run di ottobre; *server* = la stessa descrizione del server, misurata di nuovo "
        "insieme alle varianti; *neutral* = «backpack» sostituito da «laptop» nelle due descrizioni; *enum* = "
        "`target_object` con l'elenco dei valori tra cui sceglie il System One. Vedi `Benchmark/NOTA_BAG_BACKPACK.md`.\n"
    )
    if not data:
        out.append("Nessun run della prova trovato (nessun run.json con `schema_variant`).\n")
        return "\n".join(out)
    out.append("## Cosa scrive il modello\n")
    out.append(
        "| Modello | Gruppo | Run | Richieste | Fallite | Pass | `bag` tra le scelte di go_to | "
        "Valori scritti | Altri tool | Latenza mediana (s) |"
    )
    out.append("| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |")
    for model, groups in data.items():
        for g in ordered(groups):
            bag, with_arg = g.bag
            latency = g.latency_median_s()
            out.append(
                f"| {model} | {g.name} | {len(g.runs)} | {g.n} | {g.failed} | {g.passed}/{g.answered} ({pct(g.passed, g.answered)}) "
                f"| {bag}/{with_arg} ({pct(bag, with_arg)}) | {top(g.goto_targets)} | {top(g.other_tools, 3)} "
                f"| {'–' if latency is None else f'{latency:.1f}'.replace('.', ',')} |"
            )
    out.append("\n## Confronto con il controllo (test esatto di Fisher, due code)\n")
    out.append(
        "Il controllo è `server` se c'è, altrimenti `originale`. *bag* = `bag` tra le scelte di "
        "`go_to_detected_object` con un argomento; *pass* = sulle richieste a cui il modello ha risposto (le fallite, crash di Ollama, sono escluse).\n"
    )
    out.append(
        "| Modello | Variante | Controllo | bag: variante vs controllo | p | pass: variante vs controllo | p |"
    )
    out.append("| --- | --- | --- | --- | --- | --- | --- |")
    for model, groups in data.items():
        control = groups.get("server") or groups.get("originale")
        if control is None:
            continue
        for g in ordered(groups):
            if g is control or g.name == "originale":
                continue
            (bv, nv), (bc, nc) = g.bag, control.bag
            out.append(
                f"| {model} | {g.name} | {control.name} | {bv}/{nv} vs {bc}/{nc} | {fmt_p(fisher(bv, nv, bc, nc))} "
                f"| {g.passed}/{g.answered} vs {control.passed}/{control.answered} "
                f"| {fmt_p(fisher(g.passed, g.answered, control.passed, control.answered))} |"
            )
    out.append("\n## Lunghezza del prompt (token di input medi per tool set)\n")
    out.append(
        "Con `enum` il prompt deve essere un po' più lungo che con `server` a parità di tool set: se è uguale, "
        "Ollama non ha passato l'elenco al modello e la variante `enum` non è stata davvero provata.\n"
    )
    sets = sorted(
        {label for groups in data.values() for g in groups.values() for label in g.tokens_by_set()},
        key=lambda s: (s == "all", s),
    )
    out.append("| Modello | Gruppo | " + " | ".join(sets) + " |")
    out.append("| --- | --- | " + " | ".join("---" for _ in sets) + " |")
    for model, groups in data.items():
        for g in ordered(groups):
            tokens = g.tokens_by_set()
            cells = [f"{tokens[s]:.0f}" if s in tokens else "–" for s in sets]
            out.append(f"| {model} | {g.name} | " + " | ".join(cells) + " |")
    return "\n".join(out) + "\n"


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Prova bag/backpack: analisi dei run con --schema-variant")
    parser.add_argument(
        "--runs",
        type=Path,
        nargs="+",
        default=[BENCHMARK / "runs", BENCHMARK / "runs_bag"],
        help="cartelle dei run (predefinito: Benchmark/runs e Benchmark/runs_bag)",
    )
    parser.add_argument(
        "--out", type=Path, default=BENCHMARK / "results" / "bag_ablation.md", help="file da scrivere"
    )
    parser.add_argument(
        "--all-models",
        action="store_true",
        help="anche i modelli senza run della prova (solo il gruppo originale)",
    )
    args = parser.parse_args(argv)
    roots = [r for r in args.runs if r.is_dir()]
    for missing in sorted(set(args.runs) - set(roots)):
        print(f"cartella non trovata, saltata: {missing}", file=sys.stderr)
    data = collect(roots, args.all_models)
    report = build_report(data)
    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(report, encoding="utf-8")
    print(report)
    print(f"-> {args.out}", file=sys.stderr)
    return 0


if __name__ == "__main__":
    sys.exit(main())
