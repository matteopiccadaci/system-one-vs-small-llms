"""Campagna R, A2: blocco R2, i tre intenti di NCA (simple, medium, hard) su 5 livelli, 10 ripetizioni.

Due esiti affiancati (PIANO_ANALISI_R §3): pass sulle risposte (primario) e pass con le fallite come errori
(sensibilità); in più la fattibilità. Confronto S1 contro LLM solo tra i modelli inclusi (R2 con status=ok), modello
come unità, permutazione esatta. SLO di NCA con IC esatti come in 16_scelta_singola_paper.py. Coerenza: le 10
ripetizioni di una cella hanno ordini dei tool diversi (--tool-order shuffle), quindi misurano la stabilità della scelta
al variare dell'ordine, non la ripetibilità di richieste identiche (le 10 richieste identiche del piano, ex R6, non sono
state eseguite: R2 ha 150 righe per modello).
Confronto con ottobre (runs/, nome vecchio, ZED non controllata): descrittivo, solo per i modelli in comune.

Uscite: out/r/r_nca.md, out/r/r_nca_permodello.csv
"""

from __future__ import annotations

import math
import warnings

import numpy as np
import pandas as pd
from scipy import stats

import ai_r
from ai_lib import wilson
from ai_sets import single_main
from ai_stats import gmean, perm_test_groups

warnings.filterwarnings("ignore")
lines: list[str] = []
INTENTS = ["simple", "medium", "hard"]


def out(t: str = "") -> None:
    lines.append(t)


def tbl(df: pd.DataFrame) -> None:
    out("```")
    out(df.to_string())
    out("```")


def cp(k: int, n: int) -> tuple[float, float]:
    if n == 0:
        return (float("nan"), float("nan"))
    ci = stats.binomtest(int(k), int(n)).proportion_ci(method="exact")
    return ci.low, ci.high


def nbin(n: float) -> str:
    return "5-6" if n in (5, 6) else str(int(n))


def per_model(r: pd.DataFrame) -> pd.DataFrame:
    rows = []
    for model, d in r.groupby("model"):
        ok = d[~d.failed]
        row = {"model": model, "backend": "S1" if d.is_s1.iloc[0] else "LLM", "incluso": bool(d.included.iloc[0]),
               "richieste": len(d), "risposta_%": round(100 * (1 - d.failed.mean()), 1)}
        for q in INTENTS:
            x = ok[ok["query"].eq(q)]
            row[f"{q}_%"] = round(100 * x.passed.mean(), 1) if len(x) else np.nan
        # media sui 3 intenti (ogni intento pesa uguale), sulle risposte e con fallite = errore
        row["pass_%"] = round(100 * ok.groupby("query").passed.mean().mean(), 1) if len(ok) else np.nan
        row["pass_ITT_%"] = round(100 * (d.passed & ~d.failed).groupby(d["query"]).mean().mean(), 1)
        row["solo_tool_%"] = round(100 * ok.groupby("query").tool_only.mean().mean(), 1) if len(ok) else np.nan
        t = ok.groupby("query").decision_s.median()
        row["t_decisione_s"] = round(gmean(t), 2) if len(t) else np.nan
        rows.append(row)
    p = pd.DataFrame(rows).set_index("model")
    return p.loc[ai_r.mo(p.index)]


def s1_vs_llm(pm: pd.DataFrame) -> None:
    pm = pm[pm.incluso]
    x, y = pm[pm.backend.eq("S1")], pm[pm.backend.eq("LLM")]
    k, n = len(x), len(pm)
    out(f"Modelli inclusi: {k} System One ({', '.join(x.index)}) contro {len(y)} LLM ({', '.join(y.index)}); "
        f"{math.comb(n, k)} assegnazioni, p minimo {1 / math.comb(n, k):.4f}. Valore di un modello = media sui 3 intenti.")
    out()
    out("| misura | S1 | LLM | differenza | p (permutazione esatta) |")
    out("| --- | --- | --- | --- | --- |")
    for col, lab in (("pass_%", "pass sulle risposte (primario)"), ("pass_ITT_%", "pass, fallite = errore"),
                     ("solo_tool_%", "solo il tool, sulle risposte"), ("risposta_%", "richieste con risposta")):
        for q in ([None] + INTENTS) if col == "pass_%" else [None]:
            c = col if q is None else f"{q}_%"
            lab2 = lab if q is None else f"  {q}"
            p = perm_test_groups(x[c].to_numpy(float), y[c].to_numpy(float))
            out(f"| {lab2} | {x[c].mean():.1f}% | {y[c].mean():.1f}% | {x[c].mean() - y[c].mean():+.1f} punti | {p:.4f} |")
    p = perm_test_groups(np.log(x.t_decisione_s.to_numpy(float)), np.log(y.t_decisione_s.to_numpy(float)))
    out(f"| tempo di decisione (media geometrica) | {gmean(x.t_decisione_s):.2f} s | {gmean(y.t_decisione_s):.2f} s | "
        f"LLM {gmean(y.t_decisione_s) / gmean(x.t_decisione_s):.1f} volte | {p:.4f} |")
    out()


def slo(r: pd.DataFrame) -> None:
    out("## SLO di NCA per intento (correttezza >= 95% contando le fallite, tempo di decisione medio <= 10 s)")
    out("n = 50 per intento (5 livelli x 10): 50/50 ha limite inferiore esatto 92.9%, quindi lo SLO di correttezza si "
        "può solo stimare, non dimostrare. Il tempo è quello di decisione (per gli LLM un limite inferiore della "
        "latenza end-to-end).")
    rows = []
    for (m, q), g in r.groupby(["model", "query"]):
        k, n = int((g.passed & ~g.failed).sum()), len(g)
        lo, hi = cp(k, n)
        t = g.loc[~g.failed, "decision_s"].mean()
        rows.append({"model": m, "intento": q, "corr_%": round(100 * k / n), "IC": f"[{100 * lo:.0f}, {100 * hi:.0f}]",
                     "t_medio_s": round(t, 1), "SLO_stima": (k / n >= 0.95) and (t <= 10)})
    t = pd.DataFrame(rows)
    piv = t.pivot(index="model", columns="intento", values=["corr_%", "IC", "t_medio_s", "SLO_stima"])
    tbl(piv.loc[ai_r.mo(piv.index)])
    out()


def coherence(r: pd.DataFrame) -> None:
    out("## Coerenza tra le 10 ripetizioni (ordini dei tool diversi)")
    out("Per ogni cella (intento, livello) con almeno 2 risposte: quota delle risposte che coincidono con la scelta più "
        "frequente (tool + argomento come stringa), media sulle celle; e celle con la stessa scelta in tutte le risposte.")
    ok = r[~r.failed].copy()
    ok["choice"] = ok.selected_tool.fillna("") + "|" + ok.arguments.fillna("").astype(str)
    rows = []
    for (m, q, n), g in ok.groupby(["model", "query", "nbin"]):
        if len(g) < 2:
            continue
        vc = g.choice.value_counts()
        rows.append({"model": m, "modale": vc.iloc[0] / len(g), "unanime": len(vc) == 1})
    t = pd.DataFrame(rows).groupby("model").agg(celle=("modale", "size"), modale_medio_pct=("modale", lambda s: round(100 * s.mean(), 1)),
                                                celle_unanimi=("unanime", "sum"))
    tbl(t.loc[ai_r.mo(t.index)])
    out()


def october(r: pd.DataFrame) -> None:
    out("## Confronto con ottobre (runs/, 50 richieste per intento)")
    out("Descrittivo. Differenze di condizione: a ottobre il tool di percezione si chiamava get_zed_object_labels "
        "(riguarda medium) e la ZED non era controllata; ora look_around e ZED accesa. Pass sulle risposte.")
    try:
        s = single_main(with_res=False)
    except FileNotFoundError:
        out("(out/single.pkl mancante: lanciare prima 02_carica.py)")
        return
    s = s[s.suite.eq("legacy") & ~s.failed]
    ok = r[~r.failed]
    rows = []
    for m in ai_r.mo(set(ok.model) & set(s.model)):
        row = {"model": m}
        for q in INTENTS:
            o, n = s[(s.model == m) & (s["query"] == q)], ok[(ok.model == m) & (ok["query"] == q)]
            row[f"{q}_ott"] = round(100 * o.passed.mean()) if len(o) else None
            row[f"{q}_R"] = round(100 * n.passed.mean()) if len(n) else None
        rows.append(row)
    if rows:
        tbl(pd.DataFrame(rows).set_index("model"))
    out()


def main() -> None:
    a = pd.read_pickle(ai_r.OUT_R / "r_single.pkl")
    r = a[a.block.eq("R2")].copy()
    r["nbin"] = r.tools_count.map(nbin)
    out("# Campagna R, A2: i tre intenti di NCA (generato da 22_r_nca.py)")
    out()
    out("3 intenti x 5 livelli (5-6, 10, 18, 25, 36 tool) x 10 ripetizioni = 150 richieste per modello. Percentuali "
        "sulle risposte salvo dove scritto; `incluso` = R2 con status=ok.")
    out()
    out("## Per modello")
    pm = per_model(r)
    pm.to_csv(ai_r.OUT_R / "r_nca_permodello.csv")
    tbl(pm)
    out()
    out("## System One contro LLM (modelli inclusi)")
    s1_vs_llm(pm)
    out("## Per intento e livello (pass sulle risposte, %; tra parentesi le risposte su 10)")
    ok = r[~r.failed]
    for q in INTENTS:
        x = r[r["query"].eq(q)]
        p = (100 * x[~x.failed].groupby(["model", "nbin"]).passed.mean()).round(0)
        n = x[~x.failed].groupby(["model", "nbin"]).size()
        c = (p.astype("Int64").astype(str) + " (" + n.astype(str) + ")").unstack()
        c = c[[b for b in ["5-6", "10", "18", "25", "36"] if b in c.columns]]
        out(f"### {q}")
        tbl(c.loc[ai_r.mo(c.index)].fillna("— (0)"))
    out()
    out("## Come sbagliano (classi d'errore, % delle risposte)")
    e = ok.groupby(["model", "error_class"]).size().unstack(fill_value=0)
    tbl((e.div(e.sum(axis=1), axis=0) * 100).round(1).loc[ai_r.mo(e.index)])
    out()
    slo(r)
    coherence(r)
    october(r)
    (ai_r.OUT_R / "r_nca.md").write_text("\n".join(lines))
    print("\n".join(lines))


if __name__ == "__main__":
    main()
