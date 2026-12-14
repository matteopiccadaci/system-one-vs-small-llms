#!/usr/bin/env python3
"""The outcome of one block of the campaign (Benchmark/PIANO_RIVALUTAZIONE.md, section 6), read from its runs.

    python3 campagna_esito.py BLOCK_FOLDER

prints one `key=value` per line, for campagna.sh:
    runs           run.json files found (bench_matrix: one per query set; bench_plan: one)
    incomplete     runs whose run.json does not say completed (interrupted)
    stopped_early  runs stopped by the circuit breaker (--max-consecutive-failures)
    zed_lost       runs whose ZED did not publish at the start or at the end (bench.py records it; bench_plan.py
                   does not, so for the multi-step campagna.sh watches the ZED itself)
    requests       rows measured
    failed         rows of failed requests (error_class request_failed: no answer from the model)
    fail_share     failed / requests (0 when there are no rows)
    status         ok | breaker | zed | incomplete | empty, in this order of precedence: empty (no run at all),
                   incomplete, zed, breaker, ok
Only the standard library: it runs with the robot's python3 too.
"""

from __future__ import annotations

import csv
import json
import sys
from pathlib import Path

csv.field_size_limit(sys.maxsize)


def zed_published(state: object) -> bool | None:
    """run.json keeps zed_at_start as a list of checks and zed_at_end as one check; None when not recorded."""
    if isinstance(state, list):
        state = state[-1] if state else None
    if isinstance(state, dict) and "publishing" in state:
        return bool(state["publishing"])
    return None


def outcome(folder: Path) -> dict[str, object]:
    runs = incomplete = stopped = zed_lost = requests = failed = 0
    for meta_path in sorted(folder.rglob("run.json")):
        try:
            meta = json.loads(meta_path.read_text(encoding="utf-8"))
        except (OSError, ValueError):
            meta = {}
        runs += 1
        if not meta.get("completed"):
            incomplete += 1
        if meta.get("stopped_early"):
            stopped += 1
        if zed_published(meta.get("zed_at_start")) is False or zed_published(meta.get("zed_at_end")) is False:
            zed_lost += 1
        for table in meta_path.parent.glob("*.csv"):
            try:
                with open(table, newline="", encoding="utf-8") as handle:
                    for row in csv.DictReader(handle):
                        requests += 1
                        failed += row.get("error_class") == "request_failed"
            except OSError:
                continue
    if runs == 0:
        status = "empty"
    elif incomplete:
        status = "incomplete"
    elif zed_lost:
        status = "zed"
    elif stopped:
        status = "breaker"
    else:
        status = "ok"
    return {
        "runs": runs,
        "incomplete": incomplete,
        "stopped_early": stopped,
        "zed_lost": zed_lost,
        "requests": requests,
        "failed": failed,
        "fail_share": round(failed / requests, 4) if requests else 0,
        "status": status,
    }


def main(argv: list[str]) -> int:
    if len(argv) != 2:
        print(__doc__.strip(), file=sys.stderr)
        return 2
    for key, value in outcome(Path(argv[1])).items():
        print(f"{key}={value}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
