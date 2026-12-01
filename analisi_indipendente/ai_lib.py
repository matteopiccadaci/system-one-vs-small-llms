"""Funzioni comuni dell'analisi indipendente: dove sono i dati, lettura dei run, statistiche di base.

Solo lettura: nessun file sotto runs*, results* o analysis/ viene modificato.
"""

from __future__ import annotations

import csv
import io
import json
import math
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent  # .../System One ROS2 (dal 30/11 contiene anche MultiStepPlanning)
BENCH = ROOT / "Benchmark"
MSP = ROOT / "MultiStepPlanning"
OUT = Path(__file__).resolve().parent / "out"

# cartelle di run, con un'etichetta breve
SINGLE_DIRS = {
    "S_old": BENCH / "runs",
    "S_la1": BENCH / "runs_look_around",
    "S_la2": BENCH / "runs_look_around2",
    "S_bag": BENCH / "runs_bag",
    "S_scart": BENCH / "runs_scartati",
    "S_la2_scart": BENCH / "runs_look_around2_scartati",
}
MULTI_DIRS = {
    "M_old": MSP / "runs",
    "M_la": MSP / "runs_look_around",
    "M_la_scart": MSP / "runs_look_around_scartati",
}

# test T1 (26-27/11, piano in REVISIONE.md §5): tenuti a parte, gli script 01-11 non li leggono
T1_DIRS = {
    "S_t1b": BENCH / "runs_t1b",
    "M_t1a": MSP / "runs_t1a",
}

OLD_NAME = "get_zed_object_labels"
NEW_NAME = "look_around"


def run_folders(base: Path) -> list[Path]:
    """Ogni cartella che contiene run.json, più le cartelle con CSV ma senza run.json (run orfani)."""
    found = {p.parent for p in base.rglob("run.json")}
    for p in base.rglob("*.csv"):
        # manifest.csv, <batch>.models.csv e t1.status.csv (stato dei batch di bench_models.sh / t1_run.sh) non sono run
        if p.parent not in found and p.name != "manifest.csv" and not p.name.endswith((".models.csv", ".status.csv")):
            found.add(p.parent)
    return sorted(found)


def read_bytes_report(path: Path) -> dict:
    """Legge un CSV in modo tollerante: NUL, righe tagliate, righe con numero di campi sbagliato."""
    data = path.read_bytes()
    report = {"nul_bytes": data.count(b"\x00"), "ends_with_newline": data.endswith(b"\n")}
    text = data.replace(b"\x00", b"").decode("utf-8", errors="replace")
    reader = csv.reader(io.StringIO(text, newline=""))
    rows = list(reader)
    if not rows:
        report.update(header=[], rows=[], bad_rows=[])
        return report
    header = rows[0]
    good, bad = [], []
    for i, r in enumerate(rows[1:], start=2):
        if len(r) == len(header):
            good.append(dict(zip(header, r)))
        else:
            bad.append((i, len(r)))
    # righe con header ripetuto (due scrittori sullo stesso file)
    dup_headers = [i for i, r in enumerate(rows[1:], start=2) if r == header]
    report.update(header=header, rows=good, bad_rows=bad, repeated_headers=dup_headers)
    return report


def load_json(path: Path) -> dict:
    try:
        return json.loads(path.read_text())
    except Exception as e:  # noqa: BLE001
        return {"_error": f"{type(e).__name__}: {e}"}


def fnum(x) -> float | None:
    try:
        if x is None or x == "":
            return None
        v = float(x)
        return v if math.isfinite(v) else None
    except (TypeError, ValueError):
        return None


def wilson(k: int, n: int, z: float = 1.959964) -> tuple[float, float]:
    if n == 0:
        return (float("nan"), float("nan"))
    p = k / n
    den = 1 + z * z / n
    centre = (p + z * z / (2 * n)) / den
    half = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / den
    return (max(0.0, centre - half), min(1.0, centre + half))


def model_key(model: str) -> str:
    return model.strip()
