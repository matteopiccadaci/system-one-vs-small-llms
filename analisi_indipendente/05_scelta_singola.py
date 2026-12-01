"""Domanda 2: scelta singola, System One contro LLM (nome vecchio del tool, runs/).

Due insiemi di query, analizzati separatamente perché non tutti i modelli li hanno:
  legacy: simple, medium, hard; set di 5-6, 10, 18, 25, 36 tool; 10 ripetizioni (ordini diversi) per cella.
  ext:    18 query inglesi; set di 10, 18, 25, 36 tool; 10 ripetizioni per S1 e granite, 2 per gli altri LLM,
          nessun run per qwen3.5:4b. L'analisi principale usa le ripetizioni 1-2 per tutti: stessi ordini dei tool
          per tutti i modelli (verificato in 03), quindi stimoli identici.
Unità di inferenza: la query (bootstrap sulle query) e, per S1 contro LLM, il modello (permutazioni esatte).

Uscite: out/q2_*.csv e out/q2.md
"""

from __future__ import annotations

import warnings

import numpy as np
import pandas as pd

from ai_sets import LLM_MODELS, N_ORDER, S1_MODELS, single_main
from ai_stats import boot_ci, fmt_ci, gmean, perm_test_groups, wilson

warnings.filterwarnings("ignore")
OUTD = __import__("ai_lib").OUT
lines: list[str] = []


def out(t: str = "") -> None:
    lines.append(t)


def tbl(df: pd.DataFrame) -> None:
    out("```")
    out(df.to_string())
    out("```")


def model_order(models) -> list[str]:
    return [m for m in S1_MODELS + LLM_MODELS if m in set(models)]


def per_model(df: pd.DataFrame) -> pd.DataFrame:
    rows = []
    for model, d in df.groupby("model"):
        ok = d[~d.failed]
        acc, r = (ok.groupby("query").passed.mean().mean(), ok.groupby("query").passed.mean().to_numpy())
        lo, hi = boot_ci(r)
        # tempo: mediana per query, poi media geometrica sulle query
        qmed = ok.groupby("query").decision_s.median().to_numpy()
        t = gmean(qmed)
        tlo, thi = boot_ci(np.log(qmed[qmed > 0]))
        fl = int(d.failed.sum())
        flo, fhi = wilson(fl, len(d))
        rows.append({
            "model": model, "backend": "S1" if d.is_s1.iloc[0] else "LLM", "query": d["query"].nunique(),
            "richieste": len(d), "fallite": fl, "fallite_%": 100 * fl / len(d), "fallite_IC": f"[{100*flo:.1f}, {100*fhi:.1f}]",
            "risposte": len(ok), "acc_macro_%": 100 * acc, "acc_IC_query": f"[{100*lo:.0f}, {100*hi:.0f}]",
            "acc_micro_%": 100 * ok.passed.mean(),
            "t_dec_s_gmean": t, "t_IC": f"[{np.exp(tlo):.2f}, {np.exp(thi):.2f}]",
            "t_dec_p90_s": ok.decision_s.quantile(0.9),
        })
    res = pd.DataFrame(rows).set_index("model")
    return res.loc[model_order(res.index)]


def by_n(df: pd.DataFrame, value: str) -> pd.DataFrame:
    ok = df[~df.failed]
    if value == "acc":
        t = ok.groupby(["model", "nbin", "query"]).passed.mean().groupby(["model", "nbin"]).mean() * 100
    elif value == "time":
        t = ok.groupby(["model", "nbin", "query"]).decision_s.median().groupby(["model", "nbin"]).apply(gmean)
    else:  # fail
        t = df.groupby(["model", "nbin"]).failed.mean() * 100
    t = t.unstack("nbin")
    return t.loc[model_order(t.index), [c for c in N_ORDER if c in t.columns]]


def backend_test(pm: pd.DataFrame, col: str, log: bool = False) -> str:
    x = pm.loc[pm.backend.eq("S1"), col].to_numpy(float)
    y = pm.loc[pm.backend.eq("LLM"), col].to_numpy(float)
    if log:
        x, y = np.log(x), np.log(y)
    p = perm_test_groups(x, y)
    if log:
        return (f"S1 media geometrica {np.exp(x.mean()):.2f} s (k={len(x)} modelli), LLM {np.exp(y.mean()):.2f} s "
                f"(k={len(y)}), rapporto LLM/S1 {np.exp(y.mean() - x.mean()):.1f}x, permutazione esatta p = {p:.4f}")
    return (f"S1 {x.mean():.1f}% (k={len(x)} modelli, da {x.min():.0f} a {x.max():.0f}), LLM {y.mean():.1f}% "
            f"(k={len(y)}, da {y.min():.0f} a {y.max():.0f}), differenza {x.mean() - y.mean():+.1f} punti, "
            f"permutazione esatta tra modelli p = {p:.4f}")


def slope_n(df: pd.DataFrame) -> pd.DataFrame:
    """Per modello: differenza di accuratezza tra il set più grande e il più piccolo (stesse query), IC sulle query."""
    rows = []
    ok = df[~df.failed]
    for model, d in ok.groupby("model"):
        q = d.groupby(["query", "nbin"]).passed.mean().unstack("nbin")
        cols = [c for c in N_ORDER if c in q.columns]
        lo_n, hi_n = cols[0], cols[-1]
        diff = (q[hi_n] - q[lo_n]).dropna().to_numpy()
        ci = boot_ci(diff)
        # tempo: rapporto tra mediana a N max e N min, per query, media geometrica
        tq = d.groupby(["query", "nbin"]).decision_s.median().unstack("nbin")
        ratio = np.log((tq[hi_n] / tq[lo_n]).dropna().to_numpy())
        rci = boot_ci(ratio)
        rows.append({"model": model, "da": lo_n, "a": hi_n, "delta_acc_punti": 100 * diff.mean(),
                     "IC": f"[{100*ci[0]:.0f}, {100*ci[1]:.0f}]", "query": len(diff),
                     "rapporto_tempo": float(np.exp(ratio.mean())), "IC_tempo": f"[{np.exp(rci[0]):.2f}, {np.exp(rci[1]):.2f}]"})
    r = pd.DataFrame(rows).set_index("model")
    return r.loc[model_order(r.index)]


def glmm(df: pd.DataFrame) -> str:
    """Regressione logistica a effetti misti (variational Bayes): pass ~ S1 * log2 N, effetti casuali per query,
    modello e query x modello."""
    from statsmodels.genmod.bayes_mixed_glm import BinomialBayesMixedGLM

    ok = df[~df.failed].copy()
    ok["y"] = ok.passed.astype(int)
    ok["s1"] = ok.is_s1.astype(int)
    ok["lN"] = np.log2(ok.tools_count) - np.log2(ok.tools_count).mean()
    ok["qm"] = ok["query"] + "|" + ok["model"]
    md = BinomialBayesMixedGLM.from_formula(
        "y ~ s1 * lN", {"query": "0 + C(query)", "model": "0 + C(model)", "qm": "0 + C(qm)"}, ok)
    fit = md.fit_vb()
    names = md.exog_names
    txt = []
    for i, n in enumerate(names):
        txt.append(f"{n}: {fit.fe_mean[i]:+.2f} (sd {fit.fe_sd[i]:.2f})")
    for i, n in enumerate(md.vcp_names):
        txt.append(f"sd {n}: {np.exp(fit.vcp_mean[i]):.2f}")
    return "; ".join(txt)


def errors_table(df: pd.DataFrame) -> pd.DataFrame:
    ok = df[~df.failed]
    t = ok.groupby(["model", "error_class"]).size().unstack(fill_value=0)
    t = (t.div(t.sum(axis=1), axis=0) * 100).round(1)
    return t.loc[model_order(t.index)]


def main() -> None:
    s = single_main()
    out("# Domanda 2: scelta singola (generato da 05_scelta_singola.py)")
    out()
    for suite, reps in (("ext", 2), ("ext", 10), ("legacy", 10)):
        d = s[s.suite.eq(suite) & (s["index"] <= reps)]
        if suite == "ext" and reps == 10:
            # solo i modelli con 10 ripetizioni sulle query ext
            keep = d.groupby("model")["index"].max()
            d = d[d.model.isin(keep[keep >= 10].index)]
        title = f"{suite}, ripetizioni 1-{reps}"
        out(f"## {title}")
        pm = per_model(d)
        tbl(pm.round(2))
        pm.to_csv(OUTD / f"q2_{suite}_r{reps}_permodello.csv")
        out()
        if pm.backend.nunique() == 2:
            # d1-omni:latest e tev1:0.8b fanno quasi sempre la stessa scelta di d1-omni:600m-bf16 e tev1:0.8b-bf16
            # (03_integrita.py): contarli come modelli indipendenti gonfierebbe k. Restano fuori dal test.
            usable = pm[(pm["risposte"] >= 30) & ~pm.index.isin(["d1-omni:latest", "tev1:0.8b"])]
            out("S1 contro LLM, accuratezza (unità = modello; modelli con almeno 30 risposte, senza i doppioni "
                "d1-omni:latest e tev1:0.8b): " + backend_test(usable, "acc_macro_%"))
            out("S1 contro LLM, tempo di decisione: " + backend_test(usable, "t_dec_s_gmean", log=True))
            out("S1 contro LLM, richieste fallite: " + backend_test(pm[~pm.index.isin(["d1-omni:latest", "tev1:0.8b"])], "fallite_%"))
        out()
        out("Accuratezza (%, media sulle query) per numero di tool")
        tbl(by_n(d, "acc").round(0))
        out("Tempo di decisione (s, media geometrica delle mediane per query) per numero di tool")
        tbl(by_n(d, "time").round(2))
        out("Richieste fallite (%) per numero di tool")
        tbl(by_n(d, "fail").round(0))
        out("Dal set più piccolo al più grande, per modello (IC bootstrap sulle query)")
        sl = slope_n(d)
        tbl(sl.round(2))
        out()
        ok = d[~d.failed]
        acc_q = ok.groupby(["model", "qtype" if suite == "ext" else "query"]).passed.mean().unstack() * 100
        out("Accuratezza (%) per tipo di query")
        tbl(acc_q.loc[model_order(acc_q.index)].round(0))
        if suite == "ext":
            acc_g = ok.groupby(["model", "qgroup"]).passed.mean().unstack() * 100
            out("Accuratezza (%) per gruppo di query (tool atteso)")
            tbl(acc_g.loc[model_order(acc_g.index)].round(0))
            tq = ok.groupby(["model", "qtype"]).decision_s.median().unstack()
            out("Tempo di decisione mediano (s) per tipo di query")
            tbl(tq.loc[model_order(tq.index)].round(2))
        out("Come sbagliano (% delle risposte)")
        tbl(errors_table(d))
        if suite == "ext" and reps == 2:
            try:
                out("GLMM logistico (variational Bayes) pass ~ S1 * log2N centrato + (1|query) + (1|modello) + (1|query:modello):")
                out(glmm(d[d.model.isin(usable.index)]))
            except Exception as e:  # noqa: BLE001
                out(f"GLMM non stimato: {e}")
        out()

    # ------------------------------------------------------------------ carico della scheda
    out("## Carico della scheda (tutte le query, richieste con risposta)")
    base = pd.read_csv(OUTD / "baseline.csv")
    base = base[base.src.eq("S_old")]
    base["model"] = base["model"].replace({"d1:latest": "d1:3b"})
    bm = base.groupby("model")[["base_ram_mb", "base_vdd_in_mw", "base_gpu_pct"]].mean()
    ok = s[~s.failed]
    r = ok.groupby("model").agg(ram_mb=("ram_mb", "mean"), ram_max_mb=("ram_max_mb", "max"),
                                gpu_pct=("gpu_pct", "mean"), vdd_in_w=("vdd_in_mw", lambda x: x.mean() / 1000),
                                tj_c=("tj_c", "mean"), energia_j_mediana=("energy_j", "median"),
                                campioni_mediani=("n_samples", "median"))
    r = r.join(bm)
    r["ram_sopra_base_mb"] = r.ram_mb - r.base_ram_mb
    r["potenza_sopra_base_w"] = r.vdd_in_w - r.base_vdd_in_mw / 1000
    allr = s.groupby("model").agg(ram_max_tutte=("ram_max_mb", "max"))
    r = r.join(allr)
    r = r.loc[model_order(r.index)]
    tbl(r.round(1))
    r.to_csv(OUTD / "q2_risorse.csv")
    # fallimenti e memoria: RAM nei 5 s prima di una richiesta fallita vs riuscita (stesso modello)
    out()
    out("RAM media durante la richiesta: fallite vs con risposta (LLM)")
    llm = s[~s.is_s1]
    tbl(llm.groupby(["model", "failed"]).ram_mb.mean().unstack().round(0).loc[
        [m for m in LLM_MODELS if m in set(llm.model)]])
    (OUTD / "q2.md").write_text("\n".join(lines))
    print("\n".join(lines))


if __name__ == "__main__":
    main()
