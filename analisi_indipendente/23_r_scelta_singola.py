"""Campagna R, A3: blocco R1, scelta singola sulle 18 query ext, set L1 (7 tool), L3 (18), L4 (25), all (36), 2 ripetizioni.

Stesse metriche di 05/16 (unità = la query, ogni query pesa uguale; IC bootstrap sulle query): pass (tool + argomento)
e solo il tool, sulle risposte (primario) e con le fallite come errori (sensibilità); tempo di decisione (media
geometrica delle mediane per query). S1 contro LLM: solo i modelli inclusi (R1 con status=ok), modello come unità,
permutazione esatta. Il GLMM con MCMC è in 27_r_glmm.py. Confronto con ottobre (ext, nome vecchio): descrittivo.

Uscite: out/r/r_scelta_singola.md, out/r/r_scelta_singola_permodello.csv
"""

from __future__ import annotations

import math
import warnings

import numpy as np
import pandas as pd
from scipy import stats

import ai_r
from ai_sets import single_main
from ai_stats import boot_ci, gmean, perm_test_groups

warnings.filterwarnings("ignore")
lines: list[str] = []
SETS = ["L1", "L3", "L4", "all"]


def out(t: str = "") -> None:
    lines.append(t)


def tbl(df: pd.DataFrame) -> None:
    out("```")
    out(df.to_string())
    out("```")


def cp(k: int, n: int) -> tuple[float, float]:
    ci = stats.binomtest(int(k), int(n)).proportion_ci(method="exact")
    return ci.low, ci.high


def macro(d: pd.DataFrame, col: str) -> tuple[float, float, float]:
    r = d.groupby("query")[col].mean().to_numpy(float)
    if not len(r):
        return (np.nan,) * 3
    lo, hi = boot_ci(r)
    return float(r.mean()), lo, hi


def per_model(r: pd.DataFrame) -> pd.DataFrame:
    rows = []
    for model, d in r.groupby("model"):
        ok = d[~d.failed]
        itt = d.assign(p_itt=d.passed & ~d.failed, t_itt=d.tool_only & ~d.failed)
        p, pl, ph = macro(ok, "passed")
        t, tl, th = macro(ok, "tool_only")
        qmed = ok.groupby("query").decision_s.median().dropna().to_numpy()
        ll, lh = boot_ci(np.log(qmed)) if len(qmed) > 1 else (np.nan, np.nan)
        k = int(itt.p_itt.sum())
        lo, hi = cp(k, len(d))
        tm = ok.decision_s.mean()
        rows.append({
            "model": model, "backend": "S1" if d.is_s1.iloc[0] else "LLM", "incluso": bool(d.included.iloc[0]),
            "richieste": len(d), "risposta_%": round(100 * (1 - d.failed.mean()), 1),
            "pass_%": round(100 * p, 1), "IC_pass": f"[{100 * pl:.0f}, {100 * ph:.0f}]",
            "solo_tool_%": round(100 * t, 1), "IC_tool": f"[{100 * tl:.0f}, {100 * th:.0f}]",
            "pass_ITT_%": round(100 * macro(itt, "p_itt")[0], 1), "solo_tool_ITT_%": round(100 * macro(itt, "t_itt")[0], 1),
            "t_decisione_s": round(gmean(qmed), 2) if len(qmed) else np.nan,
            "IC_t": f"[{math.exp(ll):.2f}, {math.exp(lh):.2f}]" if np.isfinite(ll) else "",
            "SLO_corr": f"{100 * k / len(d):.0f}% [{100 * lo:.0f}, {100 * hi:.0f}]", "t_medio_s": round(tm, 2),
            "SLO_stima": (k / len(d) >= 0.95) and (tm <= 10),
        })
    p = pd.DataFrame(rows).set_index("model")
    return p.loc[ai_r.mo(p.index)]


def s1_vs_llm(pm: pd.DataFrame) -> None:
    pm = pm[pm.incluso]
    x, y = pm[pm.backend.eq("S1")], pm[pm.backend.eq("LLM")]
    k, n = len(x), len(pm)
    out(f"Modelli inclusi: {k} System One ({', '.join(x.index)}) contro {len(y)} LLM ({', '.join(y.index)}); "
        f"p minimo {1 / math.comb(n, k):.4f}.")
    out()
    out("| misura | S1 | LLM | differenza | p (permutazione esatta) |")
    out("| --- | --- | --- | --- | --- |")
    for col, lab in (("pass_%", "pass sulle risposte (primario)"), ("solo_tool_%", "solo il tool, sulle risposte"),
                     ("pass_ITT_%", "pass, fallite = errore"), ("solo_tool_ITT_%", "solo il tool, fallite = errore"),
                     ("risposta_%", "richieste con risposta")):
        p = perm_test_groups(x[col].to_numpy(float), y[col].to_numpy(float))
        out(f"| {lab} | {x[col].mean():.1f}% | {y[col].mean():.1f}% | {x[col].mean() - y[col].mean():+.1f} punti | {p:.4f} |")
    p = perm_test_groups(np.log(x.t_decisione_s.to_numpy(float)), np.log(y.t_decisione_s.to_numpy(float)))
    out(f"| tempo di decisione (media geometrica) | {gmean(x.t_decisione_s):.2f} s | {gmean(y.t_decisione_s):.2f} s | "
        f"LLM {gmean(y.t_decisione_s) / gmean(x.t_decisione_s):.1f} volte | {p:.4f} |")
    out()


def by_set(r: pd.DataFrame, value: str) -> pd.DataFrame:
    ok = r[~r.failed]
    if value == "time":
        t = ok.groupby(["model", "set", "query"]).decision_s.median().groupby(["model", "set"]).apply(gmean)
    elif value == "fail":
        t = 100 * r.groupby(["model", "set"]).failed.mean()
    else:
        t = 100 * ok.groupby(["model", "set", "query"])[value].mean().groupby(["model", "set"]).mean()
    t = t.unstack("set")[SETS]
    return t.loc[ai_r.mo(t.index)]


def october(r: pd.DataFrame) -> None:
    out("## Confronto con ottobre (runs/, ext, ripetizioni 1-2)")
    out("Descrittivo: a ottobre il tool di percezione si chiamava get_zed_object_labels e la ZED non era controllata; "
        "set da 5-6, 10, 18, 25, 36 tool (qui L1 = 7, L3 = 18, L4 = 25, all = 36). Pass sulle risposte, media sulle query.")
    try:
        s = single_main(with_res=False)
    except FileNotFoundError:
        out("(out/single.pkl mancante)")
        return
    s = s[s.suite.eq("ext") & (s["index"] <= 2) & ~s.failed]
    ok = r[~r.failed]
    rows = []
    for m in ai_r.mo(set(ok.model) & set(s.model)):
        o, n = s[s.model == m], ok[ok.model == m]
        row = {"model": m, "ott_tutti_%": round(100 * o.groupby("query").passed.mean().mean(), 1),
               "R_tutti_%": round(100 * n.groupby("query").passed.mean().mean(), 1)}
        for k_, sk in ((18, "L3"), (25, "L4"), (36, "all")):
            oo, nn = o[o.tools_count.eq(k_)], n[n.set.eq(sk)]
            row[f"ott_{k_}"] = round(100 * oo.groupby("query").passed.mean().mean()) if len(oo) else None
            row[f"R_{k_}"] = round(100 * nn.groupby("query").passed.mean().mean()) if len(nn) else None
        rows.append(row)
    if rows:
        tbl(pd.DataFrame(rows).set_index("model"))
    out()


def main() -> None:
    a = pd.read_pickle(ai_r.OUT_R / "r_single.pkl")
    r = a[a.block.eq("R1")].copy()
    out("# Campagna R, A3: scelta singola, 18 query ext (generato da 23_r_scelta_singola.py)")
    out()
    out("18 query x 4 set x 2 ripetizioni = 144 richieste per modello. Percentuali = media sulle query, IC 95% bootstrap "
        "sulle query. `SLO_corr` = correttezza contando le fallite, IC esatto; SLO = corr >= 95% e tempo medio <= 10 s.")
    out()
    out("## Per modello")
    pm = per_model(r)
    pm.to_csv(ai_r.OUT_R / "r_scelta_singola_permodello.csv")
    tbl(pm)
    out()
    out("## System One contro LLM (modelli inclusi)")
    s1_vs_llm(pm)
    out("Senza ciascun System One a turno (sensibilità al singolo modello, pass sulle risposte):")
    inc = pm[pm.incluso]
    for m in inc[inc.backend.eq("S1")].index:
        q = inc.drop(index=m)
        x, y = q[q.backend.eq("S1")]["pass_%"], q[q.backend.eq("LLM")]["pass_%"]
        out(f"- senza {m}: S1 {x.mean():.1f}, LLM {y.mean():.1f}, p = {perm_test_groups(x.to_numpy(float), y.to_numpy(float)):.4f}")
    out()
    out("## Per set di tool")
    for value, lab in (("passed", "Pass sulle risposte (%)"), ("tool_only", "Solo il tool (%)"),
                       ("time", "Tempo di decisione (s, media geometrica delle mediane per query)"),
                       ("fail", "Richieste fallite (%)")):
        out(lab)
        tbl(by_set(r, value).round(1 if value != "time" else 2))
    t = by_set(r, "passed")
    tt = by_set(r, "time")
    out("Variazione L1 (7) -> all (36): punti di pass e rapporto dei tempi")
    tbl(pd.DataFrame({"diff_punti": (t["all"] - t["L1"]).round(0), "tempo_all/L1": (tt["all"] / tt["L1"]).round(1)}))
    out()
    out("## Per query (pass sulle risposte, %)")
    ok = r[~r.failed]
    q = (100 * ok.groupby(["model", "query"]).passed.mean()).unstack("model").round(0)
    tbl(q[ai_r.mo(q.columns)])
    out()
    out("## Come sbagliano (classi d'errore, % delle risposte)")
    e = ok.groupby(["model", "error_class"]).size().unstack(fill_value=0)
    tbl((e.div(e.sum(axis=1), axis=0) * 100).round(1).loc[ai_r.mo(e.index)])
    out()
    october(r)
    out("## Carico della scheda (risposte)")
    res = ok.groupby("model").agg(ram_mb=("ram_mb", "mean"), gpu_pct=("gpu_pct", "mean"),
                                  vdd_in_w=("vdd_in_mw", lambda v: v.mean() / 1000), energia_j_mediana=("energy_j", "median"),
                                  tj_c=("tj_c", "mean"))
    tbl(res.round(1).loc[ai_r.mo(res.index)])
    (ai_r.OUT_R / "r_scelta_singola.md").write_text("\n".join(lines))
    print("\n".join(lines))


if __name__ == "__main__":
    main()
