#!/usr/bin/env python3
"""Analysis of the benchmark runs made with rosbot-bench-s1 / rosbot-bench-llm.

Reads every run folder under --runs (each has one CSV per query, tegrastats.log and run.json),
joins every request with the tegrastats samples taken while it was running, and writes in --out:

    pass_summary.csv      per model/backend/query/tool set: pass %, 95% interval, decision time, latency, time per
                          stage, tokens (decision time = choosing the tool and its arguments: see decision_ms)
    tool_selection.csv    per model/backend/query/tool set: which tool was chosen, how many times
    resource_summary.csv  per model/backend/query/tool set: RAM, CPU, GPU, power, temperature, energy per request
    sweep_summary.csv     per model/backend/tool set (the number of tools): everything above, queries pooled
    error_classes.csv     per tool set: how the wrong requests went wrong (sibling tool, invented name...)
    position_summary.csv  per tool set: pass % by position of the right tool in the list the model saw
    requests.csv          every request with its resource columns (the data behind the summaries)
    report.md             the same in a readable form

Runs made before the tool sweep (no tool_set / tools_count columns) are read as before.

Failed requests (`error_class` request_failed: Ollama crashed or timed out) are not wrong choices: they are left
out of the pass rates, their intervals and the times, and counted in `failed`.

Only the Python standard library is used.
"""

from __future__ import annotations

import argparse
import csv
import json
import math
import re
import statistics
import sys
from collections import Counter, defaultdict
from dataclasses import dataclass, field
from datetime import datetime, timedelta
from pathlib import Path

QUERY_ORDER = ("simple", "medium", "hard")
TEGRA_TIME = "%m-%d-%Y %H:%M:%S"

LINE_RE = re.compile(r"^(?P<date>\d{2}-\d{2}-\d{4})\s+(?P<time>\d{2}:\d{2}:\d{2})\s+")
RAM_RE = re.compile(r"\bRAM\s+(?P<used>\d+)/(?P<total>\d+)MB")
CPU_RE = re.compile(r"\bCPU\s+\[(?P<cores>[^\]]+)\]")
CPU_CORE_RE = re.compile(r"(?P<load>\d+)%@(?P<freq>\d+)")
EMC_RE = re.compile(r"\bEMC_FREQ\s+(?P<load>\d+)%@(?P<freq>\d+)")
# The frequency is optional: older Jetsons write `GR3D_FREQ 0%@[305]`, the Orin of the robot writes `GR3D_FREQ 84%`.
GR3D_RE = re.compile(r"\bGR3D_FREQ\s+(?P<load>\d+)%(?:@\[?(?P<freq>\d+)[^\s]*)?")
TEMP_RE = re.compile(r"\b(?P<name>[A-Za-z][A-Za-z0-9_]*)@(?P<value>[0-9.]+)C\b")
POWER_RE = re.compile(r"\b(?P<name>[A-Z][A-Z0-9_]+)\s+(?P<instant>\d+)mW/(?P<average>\d+)mW\b")


# --------------------------------------------------------------------------------------
# tegrastats
# --------------------------------------------------------------------------------------


@dataclass
class Sample:
    t: datetime
    ram_used_mb: float | None = None
    ram_total_mb: float | None = None
    cpu_load_pct: float | None = None  # mean over the cores
    cpu_max_load_pct: float | None = None
    emc_load_pct: float | None = None
    gr3d_load_pct: float | None = None
    temps_c: dict[str, float] = field(default_factory=dict)
    power_mw: dict[str, float] = field(default_factory=dict)  # instantaneous, per rail


def parse_tegrastats_line(line: str) -> Sample | None:
    head = LINE_RE.match(line)
    if not head:
        return None
    sample = Sample(t=datetime.strptime(f"{head['date']} {head['time']}", TEGRA_TIME))
    if m := RAM_RE.search(line):
        sample.ram_used_mb, sample.ram_total_mb = float(m["used"]), float(m["total"])
    if m := CPU_RE.search(line):
        loads = [float(c["load"]) for c in CPU_CORE_RE.finditer(m["cores"])]
        if loads:
            sample.cpu_load_pct, sample.cpu_max_load_pct = (
                statistics.fmean(loads),
                max(loads),
            )
    if m := EMC_RE.search(line):
        sample.emc_load_pct = float(m["load"])
    if m := GR3D_RE.search(line):
        sample.gr3d_load_pct = float(m["load"])
    sample.temps_c = {m["name"]: float(m["value"]) for m in TEMP_RE.finditer(line)}
    sample.power_mw = {m["name"]: float(m["instant"]) for m in POWER_RE.finditer(line)}
    return sample


def read_tegrastats(path: Path) -> list[Sample]:
    if not path.exists():
        return []
    samples = []
    for line in path.read_text(errors="replace").splitlines():
        if "\x00" in line:  # the damaged end of a file written by a process that stopped abruptly
            continue
        sample = parse_tegrastats_line(line)
        if sample is not None:
            samples.append(sample)
    return samples


def window(samples: list[Sample], start: datetime, end: datetime) -> list[Sample]:
    """Samples taken while a request ran. tegrastats stamps whole seconds, so the window is widened to them;
    if no sample falls inside (a very short request), the nearest one is used."""
    if not samples:
        return []
    lo = start.replace(microsecond=0)
    hi = end.replace(microsecond=0) + (timedelta(seconds=1) if end.microsecond else timedelta(0))
    inside = [s for s in samples if lo <= s.t <= hi]
    if inside:
        return inside
    middle = start + (end - start) / 2
    return [min(samples, key=lambda s: abs((s.t - middle).total_seconds()))]


def mean_of(values: list[float]) -> float | None:
    values = [v for v in values if v is not None]
    return statistics.fmean(values) if values else None


def max_of(values: list[float]) -> float | None:
    values = [v for v in values if v is not None]
    return max(values) if values else None


def summarize_samples(samples: list[Sample]) -> dict[str, float | None]:
    return {
        "ram_used_mb_mean": mean_of([s.ram_used_mb for s in samples]),
        "ram_used_mb_max": max_of([s.ram_used_mb for s in samples]),
        "cpu_load_pct_mean": mean_of([s.cpu_load_pct for s in samples]),
        "gr3d_load_pct_mean": mean_of([s.gr3d_load_pct for s in samples]),
        "emc_load_pct_mean": mean_of([s.emc_load_pct for s in samples]),
        "power_vdd_in_mw_mean": mean_of([s.power_mw.get("VDD_IN") for s in samples]),
        "power_vdd_cpu_gpu_cv_mw_mean": mean_of([s.power_mw.get("VDD_CPU_GPU_CV") for s in samples]),
        "temp_tj_c_max": max_of([s.temps_c.get("tj") for s in samples]),
    }


# --------------------------------------------------------------------------------------
# Runs
# --------------------------------------------------------------------------------------


@dataclass
class Run:
    folder: Path
    meta: dict
    rows: list[dict]
    samples: list[Sample]

    @property
    def run_id(self) -> str:
        return self.meta.get("run_id") or self.folder.name


def read_csv_rows(path: Path) -> list[dict]:
    text = path.read_text(encoding="utf-8-sig", errors="replace")
    if "\x00" in text:
        # The robot stopped abruptly while it wrote this file (power cut, crash): the end is NUL bytes, and the
        # line before them may be cut. What comes before is good. (Python 3.10's csv module refuses NUL.)
        text = text[: text.index("\x00")]
        text = text[: text.rfind("\n") + 1]
        print(
            f"warning: {path}: the end of the file was damaged (NUL bytes) and was ignored",
            file=sys.stderr,
        )
    header = text.splitlines()[0] if text.strip() else ""
    delimiter = ";" if header.count(";") > header.count(",") else ","
    return list(csv.DictReader(text.splitlines(), delimiter=delimiter))


def parse_time(text: str) -> datetime | None:
    try:
        return datetime.fromisoformat(text.strip())
    except (ValueError, AttributeError):
        return None


def find_runs(root: Path) -> list[Path]:
    folders = {p.parent for p in root.rglob("run.json")}
    folders |= {p.parent for q in QUERY_ORDER for p in root.rglob(f"{q}.csv")}
    return sorted(folders)


def load_run(folder: Path) -> Run:
    meta_path = folder / "run.json"
    meta = json.loads(meta_path.read_text()) if meta_path.exists() else {}
    rows = []
    for path in query_files(folder):
        for row in read_csv_rows(path):
            if "pass" not in row:  # not a file of requests
                break
            row["query"] = row.get("query") or path.stem
            rows.append(row)
    mark_after_failure(rows)
    return Run(folder, meta, rows, read_tegrastats(folder / "tegrastats.log"))


def mark_after_failure(rows: list[dict]) -> None:
    """Set `after_failure` = T on every request that came right after a failed one in the same run.

    After a crash (or a timeout) Ollama loads the model again inside the next request, and this benchmark does not
    record the load time (`load_s`): that request's time is the reload plus the decision. Rows without a start time
    (very old runs) are left unmarked.
    """
    timed = [r for r in rows if parse_time(r.get("started_at", "")) is not None]
    timed.sort(key=lambda r: parse_time(r["started_at"]))
    previous_failed = False
    for r in timed:
        r["after_failure"] = "T" if previous_failed else "F"
        previous_failed = is_failed(r)


def query_files(folder: Path) -> list[Path]:
    """The CSV files of a run: simple, medium, hard first (if present), then the others by name."""
    files = {p.stem: p for p in folder.glob("*.csv")}
    first = [files.pop(q) for q in QUERY_ORDER if q in files]
    return first + [files[name] for name in sorted(files)]


def baseline_summary(run: Run) -> dict[str, float | None]:
    base = run.meta.get("baseline") or {}
    start, end = parse_time(base.get("start", "")), parse_time(base.get("end", ""))
    if start is None or end is None:
        return {}
    return summarize_samples([s for s in run.samples if start <= s.t <= end])


def number(row: dict, key: str) -> float | None:
    try:
        return float(row.get(key, ""))
    except (TypeError, ValueError):
        return None


def decision_ms(row: dict) -> float | None:
    """Decision time of a request, in ms: choosing the tool plus its arguments, without running the tool or writing
    the answer.

    The same measure for System One and the LLMs: System One chooses the arguments in a stage of its own
    (`arguments_s`), an LLM in the same call that chooses the tool (`arguments_s` is empty). A failed request has no
    decision. Rows without the time per stage (very old runs) fall back on the whole latency.

    The time Ollama spends loading the model (after a crash, inside the next request) is not a decision. The runs
    since 25/11 record it for the LLMs (`load_s`, 0 when there was no reload): it is taken out. In the older runs, and
    for System One (which does not report it), it cannot be taken out: there the request right after a failed one
    (see `mark_after_failure`) has no decision time.
    """
    if (row.get("error_class") or "") == "request_failed":
        return None
    load = number(row, "load_s")
    if load is None and str(row.get("after_failure", "")).strip().upper() == "T":
        return None
    selection = number(row, "selection_s")
    if selection is None:
        latency = number(row, "latency_ms")
        return None if latency is None else max(0.0, latency - 1000 * (load or 0.0))
    return max(0.0, 1000 * (selection + (number(row, "arguments_s") or 0.0) - (load or 0.0)))


def is_failed(record: dict) -> bool:
    """A request that got no answer (Ollama crashed or timed out): it is not a wrong choice. It is left out of the
    pass rates, their intervals and the times, and counted in `failed`."""
    return (record.get("error_class") or "") == "request_failed"


def answered_only(items: list[dict]) -> list[dict]:
    return [r for r in items if not is_failed(r)]


def resources_for_requests(run: Run) -> list[dict]:
    """Every request of the run with its own tegrastats metrics and an energy estimate."""
    baseline = baseline_summary(run)
    base_power = baseline.get("power_vdd_in_mw_mean")
    out = []
    for row in run.rows:
        start, end = (
            parse_time(row.get("started_at", "")),
            parse_time(row.get("ended_at", "")),
        )
        record = dict(row)
        record["run_id"] = run.run_id
        record["backend"] = row.get("backend") or run.meta.get("backend", "")
        record["model"] = row.get("model") or run.meta.get("model", "")
        record["tool_order"] = run.meta.get("tool_order", "")
        record["tools_fingerprint"] = row.get("tools_fingerprint") or (run.meta.get("tools") or {}).get(
            "fingerprint", ""
        )
        record["tool_set"] = row.get("tool_set") or ""
        record["tools_count"] = row.get("tools_count") or str((run.meta.get("tools") or {}).get("count", ""))
        samples = window(run.samples, start, end) if start and end else []
        metrics = summarize_samples(samples)
        # Energy of the decision: the board's power while the request ran x the decision time (not the whole latency,
        # which for System One also runs the read-only tool). No decision time (a failed request, or the one right
        # after it, which reloads the model): no energy.
        decision = decision_ms(record)
        decision_s = decision / 1000 if decision is not None else None
        power = metrics["power_vdd_in_mw_mean"]
        metrics["tegrastats_samples"] = len(samples)
        metrics["energy_mj_total"] = (
            power * decision_s if power is not None and decision_s is not None else None
        )  # mW * s = mJ
        metrics["energy_mj_above_baseline"] = (
            max(0.0, power - base_power) * decision_s
            if power is not None and base_power is not None and decision_s is not None
            else None
        )
        record.update(metrics)
        out.append(record)
    return out


# --------------------------------------------------------------------------------------
# Statistics
# --------------------------------------------------------------------------------------


def percentile(values: list[float], pct: float) -> float | None:
    if not values:
        return None
    ordered = sorted(values)
    return ordered[round((len(ordered) - 1) * pct / 100)]


def wilson(passed: int, n: int, z: float = 1.96) -> tuple[float, float]:
    """95% Wilson score interval of a proportion (in percent)."""
    if n == 0:
        return 0.0, 0.0
    p = passed / n
    denom = 1 + z * z / n
    centre = (p + z * z / (2 * n)) / denom
    half = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / denom
    return 100 * max(0.0, centre - half), 100 * min(1.0, centre + half)


def fmt(value, digits: int = 2) -> str:
    if value is None:
        return ""
    if isinstance(value, float) and math.isnan(value):
        return ""
    return f"{value:.{digits}f}" if isinstance(value, float) else str(value)


def group_key(record: dict, per_run: bool) -> tuple:
    """Runs are only merged when model, backend, tool order and tool set are the same."""
    key = (
        record["model"],
        record["backend"],
        record["query"],
        record["tool_order"],
        record["tools_fingerprint"],
        record["tool_set"],
        record["tools_count"],
    )
    return (*key, record["run_id"]) if per_run else key


def count_of(value) -> int:
    try:
        return int(value)
    except (TypeError, ValueError):
        return 0


def query_rank(query: str) -> tuple[int, str]:
    return (
        QUERY_ORDER.index(query) if query in QUERY_ORDER else len(QUERY_ORDER),
        query,
    )


def sort_key(key: tuple):
    model, backend, query, tool_order, fingerprint, tool_set, tools_count = key[:7]
    return (
        model,
        backend,
        tool_order,
        count_of(tools_count),
        tool_set,
        fingerprint,
        query_rank(query),
        key[7:],
    )


def key_columns(key: tuple, per_run: bool) -> dict:
    row = {
        "model": key[0],
        "backend": key[1],
        "query": key[2],
        "tool_order": key[3],
        "tools_fingerprint": key[4],
        "tool_set": key[5],
        "tools_count": key[6],
    }
    if per_run:
        row["run_id"] = key[7]
    return row


# --------------------------------------------------------------------------------------
# Summaries
# --------------------------------------------------------------------------------------


def pass_summary(records: list[dict], per_run: bool) -> list[dict]:
    groups = defaultdict(list)
    for r in records:
        groups[group_key(r, per_run)].append(r)
    rows = []
    for key in sorted(groups, key=sort_key):
        errors = sum(bool((r.get("error") or "").strip()) for r in groups[key])
        items = answered_only(groups[key])  # the failed requests are not choices: out of every column below
        n = len(items)
        failed = len(groups[key]) - n
        passed = sum(is_pass(r) for r in items)
        low, high = wilson(passed, n)
        lat = [v for r in items if (v := number(r, "latency_ms")) is not None]
        mean_lat = statistics.fmean(lat) if lat else None
        stdev = statistics.stdev(lat) if len(lat) > 1 else 0.0
        dec = [v for r in items if (v := decision_ms(r)) is not None]
        row = key_columns(key, per_run)
        row.update(
            {
                "n": n,
                "failed": failed,
                # answered right after a failed request: in the pass rate, out of the decision time (model reload)
                "after_failure": sum(str(r.get("after_failure", "")).upper() == "T" for r in items),
                "pass_count": passed,
                "pass_percentage": fmt(100 * passed / n if n else None),
                "pass_ci95_low": fmt(low if n else None),
                "pass_ci95_high": fmt(high if n else None),
                "pass@1": str(items[0].get("pass", "")).strip().upper() if items else "",
                "latency_ms_mean": fmt(mean_lat),
                "latency_ms_median": fmt(statistics.median(lat) if lat else None),
                "latency_ms_p90": fmt(percentile(lat, 90)),
                "latency_ms_p95": fmt(percentile(lat, 95)),
                "latency_ms_min": fmt(min(lat) if lat else None),
                "latency_ms_max": fmt(max(lat) if lat else None),
                "latency_stdev_percentage": fmt(100 * stdev / mean_lat if mean_lat else None),
                "decision_ms_mean": fmt(statistics.fmean(dec) if dec else None),
                "decision_ms_median": fmt(statistics.median(dec) if dec else None),
                "decision_ms_p90": fmt(percentile(dec, 90)),
                "decision_ms_p95": fmt(percentile(dec, 95)),
                "decision_ms_min": fmt(min(dec) if dec else None),
                "decision_ms_max": fmt(max(dec) if dec else None),
                "selection_s_mean": fmt(mean_of([number(r, "selection_s") for r in items]), 3),
                "arguments_s_mean": fmt(mean_of([number(r, "arguments_s") for r in items]), 3),
                "tool_s_mean": fmt(mean_of([number(r, "tool_s") for r in items]), 3),
                "answer_s_mean": fmt(mean_of([number(r, "answer_s") for r in items]), 3),
                "input_tokens_mean": fmt(mean_of([number(r, "input_tokens") for r in items]), 1),
                "output_tokens_mean": fmt(mean_of([number(r, "output_tokens") for r in items]), 1),
                "confidence_mean": fmt(mean_of([number(r, "confidence") for r in items]), 3),
                "p_accepted_mean": fmt(mean_of([number(r, "p_accepted") for r in items]), 3),
                "margin_mean": fmt(mean_of([number(r, "margin") for r in items]), 3),
                "selection_input_tokens_mean": fmt(
                    mean_of([number(r, "selection_input_tokens") for r in items]), 1
                ),
                "ctx_fill_max": fmt(max_of([number(r, "ctx_fill") for r in items]), 3),
                "args_via_alias": via_alias(items),
                "errors": errors,
            }
        )
        rows.append(row)
    return rows


def tool_selection(records: list[dict], per_run: bool) -> list[dict]:
    groups = defaultdict(list)
    for r in records:
        groups[group_key(r, per_run)].append(r)
    rows = []
    for key in sorted(groups, key=sort_key):
        items = groups[key]
        counts = Counter("(request failed)" if is_failed(r) else (r.get("selected_tool") or "(none)") for r in items)
        for tool, count in counts.most_common():
            row = key_columns(key, per_run)
            row.update(
                {
                    "expected_tool": items[0].get("expected_tool", ""),
                    "selected_tool": tool,
                    "count": count,
                    "percentage": fmt(100 * count / len(items)),
                }
            )
            rows.append(row)
    return rows


def resource_summary(records: list[dict], runs: dict[str, Run], per_run: bool) -> list[dict]:
    groups = defaultdict(list)
    for r in records:
        groups[group_key(r, per_run)].append(r)
    rows = []
    for key in sorted(groups, key=sort_key):
        items = groups[key]
        baselines = [baseline_summary(runs[run_id]) for run_id in {r["run_id"] for r in items}]

        def base(metric: str) -> float | None:
            return mean_of([b.get(metric) for b in baselines])

        def avg(metric: str) -> float | None:
            return mean_of([r.get(metric) for r in items])

        power, power_base = avg("power_vdd_in_mw_mean"), base("power_vdd_in_mw_mean")
        row = key_columns(key, per_run)
        row.update(
            {
                "n": len(items),
                "ram_used_mb_mean": fmt(avg("ram_used_mb_mean"), 1),
                "ram_used_mb_max": fmt(max_of([r.get("ram_used_mb_max") for r in items]), 1),
                "ram_used_mb_baseline": fmt(base("ram_used_mb_mean"), 1),
                "cpu_load_pct_mean": fmt(avg("cpu_load_pct_mean")),
                "cpu_load_pct_baseline": fmt(base("cpu_load_pct_mean")),
                "gr3d_load_pct_mean": fmt(avg("gr3d_load_pct_mean")),
                "gr3d_load_pct_baseline": fmt(base("gr3d_load_pct_mean")),
                "emc_load_pct_mean": fmt(avg("emc_load_pct_mean")),
                "power_vdd_in_mw_mean": fmt(power, 0),
                "power_vdd_in_mw_baseline": fmt(power_base, 0),
                "power_above_baseline_mw": fmt(
                    power - power_base if power is not None and power_base is not None else None,
                    0,
                ),
                "energy_mj_per_request": fmt(avg("energy_mj_total"), 0),
                "energy_mj_above_baseline_per_request": fmt(avg("energy_mj_above_baseline"), 0),
                "temp_tj_c_max": fmt(max_of([r.get("temp_tj_c_max") for r in items]), 1),
                "tegrastats_samples_per_request": fmt(avg("tegrastats_samples"), 1),
            }
        )
        rows.append(row)
    return rows


# --------------------------------------------------------------------------------------
# Sweep over the number of tools
# --------------------------------------------------------------------------------------

POSITION_BINS = ("first third", "middle third", "last third")


SEED_SUFFIX = re.compile(r"-s\d+$")


def set_label(record: dict) -> str:
    """The tool set of a request, without the seed of its distractors (`n20-s3` -> `n20`): the sets of the
    same size are pooled. Runs from before the sweep are told apart by their tool fingerprint."""
    if record["tool_set"]:
        return SEED_SUFFIX.sub("", record["tool_set"])
    return f"fp-{record['tools_fingerprint'][:8]}" if record["tools_fingerprint"] else ""


def sweep_key(record: dict) -> tuple:
    return (
        record["model"],
        record["backend"],
        record["tool_order"],
        set_label(record),
        record["tools_count"],
    )


def seed_spread(items: list[dict]) -> tuple[float | None, float | None, int]:
    """Lowest and highest pass rate (%) among the distractor seeds of a group, and how many seeds there are.

    A wide spread means that *which* distractors enter matters as much as how many.
    """
    by_seed: dict[str, list[dict]] = defaultdict(list)
    for r in items:
        if r.get("distractor_seed"):
            by_seed[r["distractor_seed"]].append(r)
    rates = [100 * sum(is_pass(r) for r in group) / len(group) for group in by_seed.values()]
    return (min(rates), max(rates), len(rates)) if rates else (None, None, 0)


def sweep_sort(key: tuple):
    model, backend, tool_order, label, count = key
    return (model, backend, tool_order, count_of(count), label)


def sweep_columns(key: tuple) -> dict:
    return dict(zip(("model", "backend", "tool_order", "tool_set", "tools_count"), key))


def position_bin(position: int, count: int) -> str | None:
    """Which third of the list the right tool was in (1 = first position)."""
    if position < 1 or count < 1 or position > count:
        return None
    return POSITION_BINS[min(2, (position - 1) * 3 // count)]


def is_pass(record: dict) -> bool:
    return str(record.get("pass", "")).strip().upper() == "T"


def via_alias(items: list[dict]) -> int:
    """Requests whose arguments were right only through a word the tool understands (`human` for `person`)."""
    return sum(str(r.get("args_via_alias", "")).strip().upper() == "T" for r in items)


def sweep_summary(records: list[dict]) -> list[dict]:
    """One row per (model, backend, tool order, tool set): all the queries and distractor seeds pooled.

    The sets of the same size drawn with different seeds are one row; `pass_seed_min/max` show how much the
    seeds differ.

    The interval treats the requests as independent. They are not when System One is deterministic, or when
    the same queries and distractor draws are repeated: `configurations` counts the distinct ones.
    """
    groups = defaultdict(list)
    for r in records:
        groups[sweep_key(r)].append(r)
    rows = []
    for key in sorted(groups, key=sweep_sort):
        errors = sum(bool((r.get("error") or "").strip()) for r in groups[key])
        items = answered_only(groups[key])  # the failed requests are not choices: out of every column below
        n = len(items)
        failed = len(groups[key]) - n
        passed = sum(is_pass(r) for r in items)
        low, high = wilson(passed, n)
        seed_low, seed_high, seeds = seed_spread(items)
        row = sweep_columns(key)
        row.update(
            {
                "n": n,
                "failed": failed,
                "queries": len({r["query"] for r in items}),
                "distractor_seeds": seeds,
                "configurations": len(
                    {(r["query"], r["tools_fingerprint"], r.get("order_hash", "")) for r in items}
                ),
                "pass_count": passed,
                "pass_percentage": fmt(100 * passed / n if n else None),
                "pass_ci95_low": fmt(low if n else None),
                "pass_ci95_high": fmt(high if n else None),
                "pass_seed_min": fmt(seed_low),
                "pass_seed_max": fmt(seed_high),
                "args_via_alias": via_alias(items),
                "p_accepted_mean": fmt(mean_of([number(r, "p_accepted") for r in items]), 3),
                "margin_mean": fmt(mean_of([number(r, "margin") for r in items]), 3),
                "rank_accepted_mean": fmt(mean_of([number(r, "rank_accepted") for r in items]), 2),
                "selection_s_mean": fmt(mean_of([number(r, "selection_s") for r in items]), 3),
                "latency_ms_mean": fmt(mean_of([number(r, "latency_ms") for r in items])),
                "decision_ms_mean": fmt(mean_of([decision_ms(r) for r in items])),
                "selection_input_tokens_mean": fmt(
                    mean_of([number(r, "selection_input_tokens") for r in items]), 1
                ),
                "tools_chars_mean": fmt(mean_of([number(r, "tools_chars") for r in items]), 0),
                "ctx_fill_max": fmt(max_of([number(r, "ctx_fill") for r in items]), 3),
                "power_vdd_in_mw_mean": fmt(mean_of([r.get("power_vdd_in_mw_mean") for r in items]), 0),
                "energy_mj_per_request": fmt(mean_of([r.get("energy_mj_total") for r in items]), 0),
                "energy_mj_above_baseline_per_request": fmt(
                    mean_of([r.get("energy_mj_above_baseline") for r in items]), 0
                ),
                "errors": errors,
            }
        )
        rows.append(row)
    return rows


def error_classes(records: list[dict]) -> list[dict]:
    """How the requests went: the `error_class` column, counted per tool set (empty for older runs)."""
    groups = defaultdict(list)
    for r in records:
        if r.get("error_class"):
            groups[sweep_key(r)].append(r)
    rows = []
    for key in sorted(groups, key=sweep_sort):
        items = groups[key]
        for name, count in Counter(r["error_class"] for r in items).most_common():
            row = sweep_columns(key)
            row.update(
                {
                    "error_class": name,
                    "count": count,
                    "percentage": fmt(100 * count / len(items)),
                }
            )
            rows.append(row)
    return rows


def position_summary(records: list[dict]) -> list[dict]:
    """Pass rate by where the right tool was in the list the model saw (thirds of the list)."""
    groups = defaultdict(list)
    for r in records:
        position = count_of(r.get("expected_position"))
        label = position_bin(position, count_of(r.get("tools_count")))
        if label is not None and not is_failed(r):
            groups[(*sweep_key(r), label)].append(r)
    rows = []
    for key in sorted(groups, key=lambda k: (*sweep_sort(k[:5]), POSITION_BINS.index(k[5]))):
        items = groups[key]
        passed = sum(is_pass(r) for r in items)
        low, high = wilson(passed, len(items))
        row = sweep_columns(key[:5])
        row.update(
            {
                "position": key[5],
                "n": len(items),
                "pass_percentage": fmt(100 * passed / len(items)),
                "pass_ci95_low": fmt(low),
                "pass_ci95_high": fmt(high),
                "p_accepted_mean": fmt(mean_of([number(r, "p_accepted") for r in items]), 3),
            }
        )
        rows.append(row)
    return rows


# --------------------------------------------------------------------------------------
# Output
# --------------------------------------------------------------------------------------


def write_csv(path: Path, rows: list[dict], fields: list[str] | None = None) -> None:
    if fields is None:
        fields = []
        for row in rows:
            for key in row:
                if key not in fields:
                    fields.append(key)
    with path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields, extrasaction="ignore")
        writer.writeheader()
        for row in rows:
            writer.writerow(
                {k: ("" if v is None else (fmt(v, 3) if isinstance(v, float) else v)) for k, v in row.items()}
            )


def markdown_table(rows: list[dict], columns: list[str]) -> str:
    if not rows:
        return "_no data_\n"
    lines = [
        "| " + " | ".join(columns) + " |",
        "| " + " | ".join("---" for _ in columns) + " |",
    ]
    for row in rows:
        lines.append("| " + " | ".join(str(row.get(c, "")) for c in columns) + " |")
    return "\n".join(lines) + "\n"


def write_report(
    path: Path,
    runs: list[Run],
    passes: list[dict],
    tools: list[dict],
    resources: list[dict],
    sweep: list[dict] | None = None,
    classes: list[dict] | None = None,
    positions: list[dict] | None = None,
) -> None:
    out = ["# Benchmark report", ""]
    out.append(f"{len(runs)} run(s).\n")
    out.append("## Runs\n")
    out.append(
        markdown_table(
            [
                {
                    "run": r.run_id,
                    "backend": r.meta.get("backend", ""),
                    "model": r.meta.get("model", ""),
                    "digest": str(r.meta.get("model_digest", ""))[:12],
                    "ollama": r.meta.get("ollama_version", ""),
                    "tools": (r.meta.get("tools") or {}).get("fingerprint", ""),
                    "order": r.meta.get("tool_order", ""),
                    "sets": len(r.meta.get("tool_sets") or []) or 1,
                    "selection only": r.meta.get("selection_only", ""),
                    "deterministic": (r.meta.get("determinism") or {}).get("identical_choice", ""),
                    "ollama options": json.dumps(r.meta.get("ollama_options") or {}),
                    "n": r.meta.get("n", ""),
                    "completed": r.meta.get("completed", ""),
                    "tegrastats": (r.meta.get("tegrastats") or {}).get("status", ""),
                    "note": r.meta.get("note", ""),
                }
                for r in runs
            ],
            [
                "run",
                "backend",
                "model",
                "digest",
                "ollama",
                "tools",
                "order",
                "sets",
                "selection only",
                "deterministic",
                "ollama options",
                "n",
                "completed",
                "tegrastats",
                "note",
            ],
        )
    )
    if sweep:
        out.append("## Sweep over the number of tools\n")
        out.append(
            markdown_table(
                sweep,
                [
                    "model",
                    "backend",
                    "tool_order",
                    "tool_set",
                    "tools_count",
                    "n",
                    "failed",
                    "configurations",
                    "distractor_seeds",
                    "pass_percentage",
                    "pass_ci95_low",
                    "pass_ci95_high",
                    "pass_seed_min",
                    "pass_seed_max",
                    "args_via_alias",
                    "p_accepted_mean",
                    "margin_mean",
                    "selection_s_mean",
                    "selection_input_tokens_mean",
                    "ctx_fill_max",
                    "energy_mj_per_request",
                ],
            )
        )
        out.append(
            "\nAll the queries and distractor draws of a tool set (the sets of one size, whatever the seed) are pooled; "
            "`pass_seed_min/max` are the lowest and highest pass rate among the seeds. The interval treats the requests as "
            "independent: `configurations` (distinct query x tool list x order) says how many independent "
            "observations there really are. `ctx_fill_max` close to 1 means the prompt may have been cut.\n"
        )
    if classes:
        out.append("## How the requests went wrong\n")
        out.append(
            markdown_table(
                classes,
                [
                    "model",
                    "backend",
                    "tool_order",
                    "tool_set",
                    "tools_count",
                    "error_class",
                    "count",
                    "percentage",
                ],
            )
        )
    if positions:
        out.append("\n## Position of the right tool in the list\n")
        out.append(
            markdown_table(
                positions,
                [
                    "model",
                    "backend",
                    "tool_order",
                    "tool_set",
                    "tools_count",
                    "position",
                    "n",
                    "pass_percentage",
                    "pass_ci95_low",
                    "pass_ci95_high",
                    "p_accepted_mean",
                ],
            )
        )
    out.append("\n## Tool choice and decision time\n")
    out.append(
        "Pass rates, their intervals and the times are over the requests that got an answer (`n`): a failed request "
        "(Ollama crashed or timed out) is not a wrong choice, and is counted in `failed`. "
        "Decision time is choosing the tool plus its arguments (System One: `selection_s + arguments_s`; an LLM: the "
        "call that chooses the tool, arguments included), without running the tool or writing the answer, and without "
        "the failed requests. The request right after a failed one is also left out of the time (`after_failure`): "
        "Ollama reloads the model inside it, and the load time is not recorded. The whole latency is still in "
        "pass_summary.csv (`latency_ms_*`).\n"
    )
    out.append(
        markdown_table(
            passes,
            [
                "model",
                "backend",
                "query",
                "tool_set",
                "tools_count",
                "n",
                "failed",
                "pass_percentage",
                "pass_ci95_low",
                "pass_ci95_high",
                "decision_ms_mean",
                "decision_ms_median",
                "decision_ms_p95",
                "input_tokens_mean",
                "errors",
            ],
        )
    )
    out.append("## Tools chosen\n")
    out.append(
        markdown_table(
            tools,
            [
                "model",
                "backend",
                "tool_order",
                "query",
                "expected_tool",
                "selected_tool",
                "count",
                "percentage",
            ],
        )
    )
    out.append("## Board load (per request, with the idle baseline)\n")
    out.append(
        markdown_table(
            resources,
            [
                "model",
                "backend",
                "query",
                "ram_used_mb_mean",
                "ram_used_mb_baseline",
                "cpu_load_pct_mean",
                "gr3d_load_pct_mean",
                "power_vdd_in_mw_mean",
                "power_above_baseline_mw",
                "energy_mj_per_request",
                "temp_tj_c_max",
                "tegrastats_samples_per_request",
            ],
        )
    )
    out.append(
        "\nEnergy is `mean VDD_IN power x decision time` (the requests without a decision time have no energy): an "
        "estimate for the whole board, not for Ollama alone. "
        "With the 1 s sampling, requests shorter than about 2 s are averaged over one or two samples.\n"
    )
    path.write_text("\n".join(out), encoding="utf-8")


def is_schema_variant_run(run: Run) -> bool:
    """A run of the bag/backpack test (runner option --schema-variant): the model saw a go_to_detected_object
    described differently from every other run, so it must not be pooled with them. bag_ablation.py reads it."""
    return run.meta.get("schema_variant") is not None


def analyze(runs_root: Path, out_dir: Path, per_run: bool = False) -> dict:
    folders = find_runs(runs_root)
    runs = [load_run(f) for f in folders]
    runs = [r for r in runs if r.rows]
    variants = [r for r in runs if is_schema_variant_run(r)]
    if variants:
        print(
            f"note: {len(variants)} run(s) of the bag/backpack test (--schema-variant) left out; "
            "analyze them with bag_ablation.py",
            file=sys.stderr,
        )
        runs = [r for r in runs if not is_schema_variant_run(r)]
    out_dir.mkdir(parents=True, exist_ok=True)
    records = [rec for run in runs for rec in resources_for_requests(run)]
    by_id = {run.run_id: run for run in runs}
    passes = pass_summary(records, per_run)
    tools = tool_selection(records, per_run)
    resources = resource_summary(records, by_id, per_run)
    sweep = sweep_summary(records)
    classes = error_classes(records)
    positions = position_summary(records)
    write_csv(out_dir / "pass_summary.csv", passes)
    write_csv(out_dir / "tool_selection.csv", tools)
    write_csv(out_dir / "resource_summary.csv", resources)
    write_csv(out_dir / "sweep_summary.csv", sweep)
    write_csv(out_dir / "error_classes.csv", classes)
    write_csv(out_dir / "position_summary.csv", positions)
    write_csv(out_dir / "requests.csv", records)
    write_report(out_dir / "report.md", runs, passes, tools, resources, sweep, classes, positions)
    return {"runs": len(runs), "requests": len(records), "out": out_dir}


def main(argv: list[str] | None = None) -> int:
    here = Path(__file__).resolve().parent
    parser = argparse.ArgumentParser(
        description="Analyze rosbot-bench runs (tool choice, latency, board load)"
    )
    parser.add_argument(
        "--runs",
        type=Path,
        default=here.parent / "runs",
        help="folder with the run folders",
    )
    parser.add_argument(
        "--out",
        type=Path,
        default=here.parent / "results",
        help="folder for the results",
    )
    parser.add_argument(
        "--per-run",
        action="store_true",
        help="one summary row per run instead of per model",
    )
    args = parser.parse_args(argv)
    if not args.runs.is_dir():
        print(f"Runs folder not found: {args.runs}", file=sys.stderr)
        return 1
    result = analyze(args.runs, args.out, args.per_run)
    if result["runs"] == 0:
        print(f"No run with data found in {args.runs}", file=sys.stderr)
        return 1
    print(f"{result['runs']} run(s), {result['requests']} request(s) -> {result['out']}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
