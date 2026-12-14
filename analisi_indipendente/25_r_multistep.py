"""Campagna R, A6: blocco R3, MultiStep T1-A+ (8 frasi, set da 7, 10, 18, 25, 36 tool, 3 ripetizioni = 120 piani).

Stesse misure di 13_t1a_multistep.py (piano giusto, solo i tool, primo passo; tempo del piano e fino all'ultimo tool;
SLO per frase con IC esatti), sui modelli della campagna. S1 contro LLM solo tra gli inclusi (R3 con status=ok).
Nota: R3 di qwen3.5:0.8b e qwen3.5:2b è chiuso come `zed` dalla campagna (2-5 controlli "silent" su 130-170) ma ha tutte
le 120 richieste e status=ok: entra, con la nota. Confronto con T1-A+ (26/11) per i modelli in comune: descrittivo.

Uscite: out/r/r_multistep.md, out/r/r_multistep_permodello.csv, out/r/r_multistep_slo.csv
"""

from __future__ import annotations

import importlib.util
import math
import warnings
from pathlib import Path

import numpy as np
import pandas as pd

import ai_r
from ai_lib import OUT
from ai_stats import gmean, perm_test_groups

warnings.filterwarnings("ignore")
HERE = Path(__file__).resolve().parent
lines: list[str] = []


def _mod(name: str):
    spec = importlib.util.spec_from_file_location(name.split("_", 1)[1], HERE / f"{name}.py")
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


t1a = _mod("13_t1a_multistep")
t1a.ORDER = ai_r.ORDER


def out(t: str = "") -> None:
    lines.append(t)


def tbl(df: pd.DataFrame) -> None:
    out("```")
    out(df.to_string())
    out("```")


def s1_vs_llm(pm: pd.DataFrame) -> None:
    pm = pm[pm.incluso]
    x, y = pm[pm.backend.eq("S1")], pm[pm.backend.eq("LLM")]
    k, n = len(x), len(pm)
    out(f"Modelli inclusi: {k} System One ({', '.join(x.index)}) contro {len(y)} LLM ({', '.join(y.index)}); "
        f"p minimo {1 / math.comb(n, k):.4f}. Valore di un modello = media sulle 8 frasi.")
    out()
    out("| misura | S1 | LLM | differenza | p (permutazione esatta) |")
    out("| --- | --- | --- | --- | --- |")
    for col, lab in (("piano_ok_%", "piano giusto, risposte (primario)"), ("solo_tool_%", "solo tool, risposte"),
                     ("primo_ok_%", "primo passo giusto"), ("piano_ok_fallite_errore_%", "piano giusto, fallite = errore"),
                     ("solo_tool_fallite_errore_%", "solo tool, fallite = errore"), ("fallite_%", "richieste fallite")):
        p = perm_test_groups(x[col].to_numpy(float), y[col].to_numpy(float))
        out(f"| {lab} | {x[col].mean():.1f}% | {y[col].mean():.1f}% | {x[col].mean() - y[col].mean():+.1f} punti | {p:.4f} |")
    for col, lab in (("t_piano_s", "tempo del piano"), ("t_ultimo_tool_s", "tempo fino all'ultimo tool")):
        p = perm_test_groups(np.log(x[col].to_numpy(float)), np.log(y[col].to_numpy(float)))
        out(f"| {lab} (media geometrica) | {gmean(x[col]):.2f} s | {gmean(y[col]):.2f} s | "
            f"LLM {gmean(y[col]) / gmean(x[col]):.1f} volte | {p:.4f} |")
    out()


def main() -> None:
    a = pd.read_pickle(ai_r.OUT_R / "r_multi.pkl")
    a["qtype"] = a["query"].map(t1a.QTYPE)
    out("# Campagna R, A6: MultiStep (generato da 25_r_multistep.py)")
    out()
    out("8 frasi x 5 set x 3 ripetizioni = 120 piani per modello. Percentuali = media sulle 8 frasi, IC 95% bootstrap "
        "sulle frasi. Tutti i modelli in tabella; nei confronti solo gli inclusi.")
    out()
    out("## Per modello")
    pm = t1a.per_model(a)
    inc = a.groupby("model").included.first()
    pm.insert(1, "incluso", inc.reindex(pm.index).astype(bool))
    pm.to_csv(ai_r.OUT_R / "r_multistep_permodello.csv")
    tbl(pm)
    out()
    out("## System One contro LLM (modelli inclusi)")
    s1_vs_llm(pm)
    ai = a[a.included]
    out("## Per frase (modelli inclusi)")
    for value, lab in (("passed", "Piano giusto (%)"), ("tools_ok_b", "Solo tool (%)"), ("time", "Tempo del piano, mediana (s)")):
        out(lab)
        tbl(t1a.by(ai, "query", value).round(1))
    out("Piano giusto (%) per tipo di frase")
    tbl(t1a.by(ai, "qtype", "passed").round(1))
    out()
    out("## Per numero di tool (modelli inclusi)")
    for value, lab in (("passed", "Piano giusto (%)"), ("first_ok_b", "Primo passo giusto (%)"),
                       ("time", "Tempo del piano (s)"), ("fail", "Richieste fallite (%)")):
        out(lab)
        tbl(t1a.by(ai, "tools_count", value).round(1))
    out()
    ok = ai[~ai.failed]
    out("## Come sbagliano (% delle risposte)")
    e = ok.groupby(["model", "error_class"]).size().unstack(fill_value=0)
    tbl((e.div(e.sum(axis=1), axis=0) * 100).round(1).loc[ai_r.mo(e.index)])
    out()
    out("## SLO di NCA (correttezza >= 95% contando le fallite, latenza media del piano <= 10 s)")
    per_q, per_m = t1a.slo(ai)
    tbl(per_m)
    per_q.to_csv(ai_r.OUT_R / "r_multistep_slo.csv", index=False)
    out()
    out("## Confronto con T1-A+ (26/11, stesso banco, ZED non sempre accesa)")
    out("Descrittivo: piano giusto sulle risposte, media sulle frasi; fallite in %.")
    try:
        t = pd.read_pickle(OUT / "t1a.pkl")
        rows = []
        for m in ai_r.mo(set(a.model) & set(t.model)):
            o, n = t[t.model == m], a[a.model == m]
            rows.append({"model": m, "T1A_piano_%": round(100 * o[~o.failed].groupby("query").passed.mean().mean(), 1),
                         "R_piano_%": round(100 * n[~n.failed].groupby("query").passed.mean().mean(), 1),
                         "T1A_fallite_%": round(100 * o.failed.mean(), 1), "R_fallite_%": round(100 * n.failed.mean(), 1),
                         "T1A_ZED_accesa_%": round(100 * o.zed_on.mean()), "R_ZED_accesa_%": round(100 * n.zed_on.mean()),
                         "T1A_t_piano_s": round(gmean(o[~o.failed].groupby("query").plan_s.median()), 2),
                         "R_t_piano_s": round(gmean(n[~n.failed].groupby("query").plan_s.median()), 2)})
        tbl(pd.DataFrame(rows).set_index("model"))
    except FileNotFoundError:
        out("(out/t1a.pkl mancante: lanciare prima 12_t1_carica.py)")
    out()
    out("## Carico della scheda (risposte, modelli inclusi)")
    r = ok.groupby("model").agg(ram_mb=("ram_mb", "mean"), gpu_pct=("gpu_pct", "mean"),
                                vdd_in_w=("vdd_in_mw", lambda v: v.mean() / 1000), energia_j_mediana=("energy_j", "median"))
    tbl(r.round(1).loc[ai_r.mo(r.index)])
    (ai_r.OUT_R / "r_multistep.md").write_text("\n".join(lines))
    print("\n".join(lines))


if __name__ == "__main__":
    main()
