"""Carico della scheda per richiesta, da tegrastats.log (orologio del robot, 1 campione al secondo).

Per ogni richiesta: media dei campioni in [inizio arrotondato per difetto, fine arrotondata per eccesso]
(se non ce ne sono, il campione più vicino): RAM usata, GPU (GR3D_FREQ), potenza VDD_IN, temperatura tj.
Tutti gli orari (CSV, tegrastats, run.json) sono senza fuso e dello stesso orologio: si leggono tutti come UTC
(pd.Timestamp.timestamp() fa così), altrimenti si sfasano dell'offset locale.
Baseline: media dei campioni tra baseline.start e baseline.end di run.json (ZED accesa, nessuna richiesta).
Energia di decisione = potenza media x tempo di decisione (tutta la scheda, non solo Ollama).

Uscite: out/single_res.pkl, out/multi_res.pkl (le righe di 02 con le colonne di risorse), out/baseline.csv
"""

from __future__ import annotations

import re
from datetime import datetime, timezone

import numpy as np
import pandas as pd

from ai_lib import MULTI_DIRS, OUT, SINGLE_DIRS, load_json

RX = re.compile(
    r"^(\d\d-\d\d-\d{4} \d\d:\d\d:\d\d) RAM (\d+)/(\d+)MB.*?GR3D_FREQ (\d+)%.*?tj@([\d.]+)C.*?VDD_IN (\d+)mW"
)


def parse_tegra(path):
    t, ram, tot, gpu, tj, vin = [], [], [], [], [], []
    with open(path, errors="replace") as f:
        for line in f:
            m = RX.search(line.replace("\x00", ""))
            if not m:
                continue
            t.append(datetime.strptime(m.group(1), "%m-%d-%Y %H:%M:%S").replace(tzinfo=timezone.utc).timestamp())
            ram.append(int(m.group(2)))
            tot.append(int(m.group(3)))
            gpu.append(int(m.group(4)))
            tj.append(float(m.group(5)))
            vin.append(int(m.group(6)))
    return {k: np.array(v) for k, v in dict(t=t, ram=ram, tot=tot, gpu=gpu, tj=tj, vin=vin).items()}


def window_stats(ts, start, end):
    a = np.floor(start)
    b = np.ceil(end)
    lo = np.searchsorted(ts["t"], a, side="left")
    hi = np.searchsorted(ts["t"], b, side="right")
    if hi <= lo:  # nessun campione: il più vicino
        i = int(np.clip(np.searchsorted(ts["t"], (start + end) / 2), 0, len(ts["t"]) - 1))
        lo, hi = i, i + 1
    sl = slice(lo, hi)
    return (ts["ram"][sl].mean(), ts["ram"][sl].max(), ts["gpu"][sl].mean(), ts["vin"][sl].mean(),
            ts["tj"][sl].mean(), hi - lo)


def enrich(df: pd.DataFrame, dirs: dict) -> tuple[pd.DataFrame, list[dict]]:
    cols = ["ram_mb", "ram_max_mb", "gpu_pct", "vdd_in_mw", "tj_c", "n_samples"]
    res = np.full((len(df), len(cols)), np.nan)
    base_rows = []
    for (src, run_path), idx in df.groupby(["src", "run_path"]).groups.items():
        folder = dirs[src] / run_path
        tf = folder / "tegrastats.log"
        if not tf.exists():
            continue
        ts = parse_tegra(tf)
        if len(ts["t"]) == 0:
            continue
        meta = load_json(folder / "run.json")
        bl = meta.get("baseline") or {}
        if bl.get("start") and bl.get("end"):
            b0 = datetime.fromisoformat(bl["start"]).replace(tzinfo=timezone.utc).timestamp()
            b1 = datetime.fromisoformat(bl["end"]).replace(tzinfo=timezone.utc).timestamp()
            msk = (ts["t"] >= b0) & (ts["t"] <= b1)
            if msk.any():
                base_rows.append({
                    "src": src, "run_path": run_path, "model": meta.get("model"), "backend": meta.get("backend"),
                    "base_ram_mb": ts["ram"][msk].mean(), "base_vdd_in_mw": ts["vin"][msk].mean(),
                    "base_gpu_pct": ts["gpu"][msk].mean(), "base_tj_c": ts["tj"][msk].mean(),
                    "ram_total_mb": ts["tot"][0], "base_samples": int(msk.sum()),
                })
        sub = df.loc[idx]
        st = sub["started_at"].map(lambda x: x.timestamp() if pd.notna(x) else np.nan).to_numpy()
        en = sub["ended_at"].map(lambda x: x.timestamp() if pd.notna(x) else np.nan).to_numpy()
        for k, (i, a, b) in enumerate(zip(idx, st, en)):
            if np.isnan(a) or np.isnan(b):
                continue
            res[df.index.get_loc(i)] = window_stats(ts, a, b)
    for j, c in enumerate(cols):
        df[c] = res[:, j]
    df["energy_j"] = df["vdd_in_mw"] / 1000 * df["decision_s"]
    return df, base_rows


def main() -> None:
    s = pd.read_pickle(OUT / "single.pkl")
    m = pd.read_pickle(OUT / "multi.pkl")
    s = s[s.src.isin(["S_old", "S_la2", "S_bag"])].copy()
    m = m[m.src.isin(["M_old", "M_la"])].copy()
    s, b1 = enrich(s, SINGLE_DIRS)
    m, b2 = enrich(m, MULTI_DIRS)
    s.to_pickle(OUT / "single_res.pkl")
    m.to_pickle(OUT / "multi_res.pkl")
    pd.DataFrame(b1 + b2).to_csv(OUT / "baseline.csv", index=False)
    print("ok", s.n_samples.notna().mean(), m.n_samples.notna().mean())


if __name__ == "__main__":
    main()
