"""Quali righe entrano in ogni analisi (le scelte sono spiegate in REPORT.md, Metodi)."""

from __future__ import annotations

import pandas as pd

from ai_lib import OUT

S1_MODELS = ["tev1:0.8b-bf16", "tev1:4b-q4_K_M", "d1:3b", "d1-omni:600m-bf16", "d1-omni:latest", "tev1:0.8b"]
LLM_MODELS = ["granite4:350m", "granite4:3b", "qwen3.5:0.8b-bf16", "qwen3.5:2b-q8_0", "qwen3.5:4b-q4_K_M",
              "nemotron-3-nano:4b-q4_K_M", "lfm2.5-thinking:1.2b-bf16"]
LEGACY = ["simple", "medium", "hard"]
DUP_RUN = "20261022-103201_s1_d1-omni-latest"  # simple di d1-omni:latest misurata due volte: si tiene la seconda


def n_bin(n: float) -> str:
    return "5-6" if n in (5, 6) else str(int(n))


N_ORDER = ["5-6", "10", "18", "25", "36"]


def single_main(with_res: bool = True) -> pd.DataFrame:
    """Benchmark a scelta singola, nome vecchio (runs/): una riga per richiesta, modelli normalizzati per digest."""
    s = pd.read_pickle(OUT / ("single_res.pkl" if with_res else "single.pkl"))
    s = s[s.src.eq("S_old")].copy()
    s = s[s.run_id.ne(DUP_RUN)]
    s["model"] = s["model"].replace({"d1:latest": "d1:3b"})  # stesso digest 8c2d9ddae441
    s["family"] = s["model"].str.split(":").str[0]
    s["nbin"] = s["tools_count"].map(n_bin)
    s["log2N"] = __import__("numpy").log2(s["tools_count"])
    s["suite"] = s["query"].map(lambda q: "legacy" if q in LEGACY else "ext")
    return s


def multi_old(with_res: bool = True) -> pd.DataFrame:
    m = pd.read_pickle(OUT / ("multi_res.pkl" if with_res else "multi.pkl"))
    m = m[m.src.eq("M_old")].copy()
    m["nbin"] = m["tools_count"].map(lambda n: "7" if n == 7 else str(int(n)))
    return m
