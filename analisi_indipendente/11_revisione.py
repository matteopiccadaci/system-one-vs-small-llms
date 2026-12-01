"""Verifiche per la revisione critica (REVISIONE.md). Non modifica gli script 01-10 né i dati.

A. Sensibilità del GLMM di 05 (interazione S1 x log2 N): senza tev1:0.8b-bf16, senza 36 tool, con pendenza casuale per
   modello, sulle ripetizioni 1-10, e jackknife sui modelli.
B. Quote della varianza latente (corregge la formula dell'"ICC parziale" di 09).
C. SLO del paper NCA 2026 (latenza media <= 10 s, correttezza >= 95%) per modello, in scelta singola e MultiStep, più una
   stima end-to-end per gli LLM dalla chiamata di risposta misurata nel primo tentativo look_around.
D. Confidence di System One come innesco di fallback: AUROC, calibrazione, accuratezza selettiva, e cascata simulata
   S1 -> granite4:3b sugli stessi stimoli (stessa query, set, ripetizione = stesso ordine dei tool), con soglia scelta
   lasciando fuori una query alla volta.
E. Richieste fallite di granite4:3b e stato della ZED.

Uscita: out/rev.md
"""

from __future__ import annotations

import importlib.util
import warnings
from pathlib import Path

import numpy as np
import pandas as pd
from scipy.stats import rankdata

from ai_lib import OUT, fnum
from ai_sets import single_main
from ai_stats import B, RNG_SEED, gmean, perm_test_groups

warnings.filterwarnings("ignore")
lines: list[str] = []
HERE = Path(__file__).resolve().parent
S1_MAIN = ["tev1:0.8b-bf16", "tev1:4b-q4_K_M", "d1:3b", "d1-omni:600m-bf16"]
LLM_MAIN = ["granite4:350m", "granite4:3b", "qwen3.5:0.8b-bf16", "qwen3.5:2b-q8_0", "nemotron-3-nano:4b-q4_K_M",
            "lfm2.5-thinking:1.2b-bf16"]


def out(t: str = "") -> None:
    lines.append(t)


def tbl(df: pd.DataFrame) -> None:
    out("```")
    out(df.to_string())
    out("```")


# --------------------------------------------------------------------------------------------- A, B
def fit_glmm(d: pd.DataFrame, slope: bool = False):
    from statsmodels.genmod.bayes_mixed_glm import BinomialBayesMixedGLM

    ok = d[~d.failed].copy()
    ok["y"] = ok.passed.astype(int)
    ok["s1"] = ok.is_s1.astype(int)
    ok["lN"] = np.log2(ok.tools_count) - np.log2(ok.tools_count).mean()
    ok["qm"] = ok["query"] + "|" + ok["model"]
    vc = {"query": "0 + C(query)", "model": "0 + C(model)", "qm": "0 + C(qm)"}
    if slope:
        vc["model_slope"] = "0 + C(model):lN"
    md = BinomialBayesMixedGLM.from_formula("y ~ s1 * lN", vc, ok)
    fit = md.fit_vb()
    fe = dict(zip(md.exog_names, zip(fit.fe_mean, fit.fe_sd)))
    sds = dict(zip(md.vcp_names, np.exp(fit.vcp_mean)))
    return fe, sds


def section_a(s: pd.DataFrame) -> dict:
    out("## A. Sensibilità del GLMM (interazione S1 x log2 N)")
    ext = s[s.suite.eq("ext")]
    base = ext[(ext["index"] <= 2) & ext.model.isin(S1_MAIN + LLM_MAIN)]
    variants = {
        "V0 come in 05 (ext rip. 1-2, 4 S1 + 6 LLM)": (base, False),
        "V1 senza tev1:0.8b-bf16": (base[base.model.ne("tev1:0.8b-bf16")], False),
        "V2 senza il livello da 36 tool": (base[base.tools_count.ne(36)], False),
        "V3 V0 + pendenza casuale per modello": (base, True),
        "V4 V1 + pendenza casuale per modello": (base[base.model.ne("tev1:0.8b-bf16")], True),
        "V5 ext rip. 1-10 (4 S1 + 2 granite) + pendenza casuale": (
            ext[ext.model.isin(S1_MAIN + ["granite4:350m", "granite4:3b"])], True),
        "V6 V5 senza tev1:0.8b-bf16": (
            ext[ext.model.isin(S1_MAIN[1:] + ["granite4:350m", "granite4:3b"])], True),
    }
    rows = []
    sds0 = None
    for name, (d, slope) in variants.items():
        fe, sds = fit_glmm(d, slope)
        if name.startswith("V0"):
            sds0 = sds
        rows.append({"variante": name, "righe": int((~d.failed).sum()),
                     "s1": f"{fe['s1'][0]:+.2f} ({fe['s1'][1]:.2f})", "lN": f"{fe['lN'][0]:+.2f} ({fe['lN'][1]:.2f})",
                     "s1:lN": f"{fe['s1:lN'][0]:+.2f} ({fe['s1:lN'][1]:.2f})",
                     "sd": " ".join(f"{k}={v:.2f}" for k, v in sds.items())})
    tbl(pd.DataFrame(rows).set_index("variante"))
    out("Media a posteriori (sd) dei coefficienti sulla scala logit; lN = log2 N centrato.")
    # jackknife sui modelli
    jk = []
    for m in S1_MAIN + LLM_MAIN:
        fe, _ = fit_glmm(base[base.model.ne(m)], False)
        jk.append({"tolto": m, "s1:lN": round(fe["s1:lN"][0], 2), "sd": round(fe["s1:lN"][1], 2)})
    out("Jackknife (V0 togliendo un modello alla volta):")
    tbl(pd.DataFrame(jk).set_index("tolto"))
    # due stadi: differenza 36 - 10 tool per modello, media sulle query
    ok = base[~base.failed]
    q = ok.groupby(["model", "query", "tools_count"]).passed.mean().unstack("tools_count")
    delta = (q[36] - q[10]).groupby("model").mean() * 100
    s1v = delta[delta.index.isin(S1_MAIN)]
    llv = delta[delta.index.isin(LLM_MAIN)]
    p_all = perm_test_groups(s1v.to_numpy(), llv.to_numpy())
    s1b = s1v.drop("tev1:0.8b-bf16")
    p_no = perm_test_groups(s1b.to_numpy(), llv.to_numpy())
    out("Due stadi: variazione dell'accuratezza da 10 a 36 tool per modello (punti, media sulle query, rip. 1-2):")
    tbl(delta.round(1).to_frame("delta_36_10"))
    out(f"S1 media {s1v.mean():+.1f} contro LLM {llv.mean():+.1f}, permutazione p = {p_all:.3f}; "
        f"senza tev1:0.8b-bf16: S1 {s1b.mean():+.1f}, p = {p_no:.3f}")
    out()
    return sds0


def section_b(sds: dict) -> None:
    out("## B. Quote della varianza latente (dal GLMM V0)")
    tot = sum(v**2 for v in sds.values()) + np.pi**2 / 3
    for k, v in sds.items():
        out(f"{k}: sd {v:.2f}, quota {v**2 / tot:.1%}")
    out(f"totale tra cluster: {sum(v**2 for v in sds.values()) / tot:.1%}; residuo logistico (pi^2/3): {np.pi**2 / 3 / tot:.1%}")
    out()


# --------------------------------------------------------------------------------------------- C
def section_c(s: pd.DataFrame) -> None:
    out("## C. SLO del paper NCA 2026: latenza media <= 10 s e correttezza >= 95%")
    out("Latenza = tempo di decisione (non end-to-end: per gli LLM è un limite inferiore). Correttezza sulle risposte e "
        "sulle richieste totali (fallite contate come non corrette).")
    rows = []
    for suite, reps in (("ext", 2), ("legacy", 10)):
        d = s[s.suite.eq(suite) & (s["index"] <= reps) & s.model.isin(S1_MAIN + LLM_MAIN + ["qwen3.5:4b-q4_K_M"])]
        for m, g in d.groupby("model"):
            ok = g[~g.failed]
            t = ok.decision_s.dropna()
            acc = ok.passed.mean() * 100 if len(ok) else np.nan
            acc_all = g.passed.sum() / len(g) * 100
            rows.append({"query": suite, "model": m, "risposte": len(ok), "fallite_%": round(100 * g.failed.mean(), 1),
                         "corr_risposte_%": round(acc, 1), "corr_tutte_%": round(acc_all, 1),
                         "t_medio_s": round(t.mean(), 2), "t_p90_s": round(t.quantile(0.9), 2),
                         "quota_>10s_%": round(100 * (t > 10).mean(), 1),
                         "SLO_tempo": t.mean() <= 10, "SLO_corr(tutte)": acc_all >= 95})
    tbl(pd.DataFrame(rows).set_index(["query", "model"]))
    # per intento, stile NCA (tool giusto e pass)
    out("Le tre query del paper NCA (legacy, 50 richieste per modello): tool giusto (come in NCA) e pass (tool + argomento)")
    d = s[s.suite.eq("legacy") & s.model.isin(S1_MAIN + LLM_MAIN)]
    ok = d[~d.failed]
    t = ok.groupby(["model", "query"]).agg(tool_ok=("tool_ok", lambda v: round(100 * v.eq("T").mean())),
                                          pass_=("passed", lambda v: round(100 * v.mean())),
                                          t_medio=("decision_s", lambda v: round(v.mean(), 1))).unstack("query")
    tbl(t)
    # MultiStep
    m = pd.read_pickle(OUT / "multi.pkl")
    m = m[m.src.eq("M_old")]
    rows = []
    for mod, g in m.groupby("model"):
        ok = g[~g.failed]
        rows.append({"model": mod, "piano_risposte_%": round(100 * ok.passed.mean(), 1),
                     "piano_tutte_%": round(100 * g.passed.sum() / len(g), 1),
                     "t_medio_s": round(ok.decision_s.mean(), 2), "t_p90_s": round(ok.decision_s.quantile(0.9), 2),
                     "SLO_tempo": ok.decision_s.mean() <= 10, "SLO_corr(tutte)": 100 * g.passed.sum() / len(g) >= 95})
    out("MultiStep (runs/, 8 query, piano intero)")
    tbl(pd.DataFrame(rows).set_index("model"))
    # stima end-to-end LLM: chiamata di risposta e tool nel primo tentativo (selection_only False)
    la1 = pd.read_pickle(OUT / "single.pkl")
    la1 = la1[la1.src.eq("S_la1") & ~la1.is_s1 & ~la1.failed]
    e = la1.groupby("model").agg(answer_s_mediana=("answer_s", "median"), tool_s_mediana=("tool_s", "median"),
                                 latenza_tot_mediana=("latency_ms", lambda v: v.median() / 1000), n=("answer_s", "size"))
    out("Costo della risposta finale degli LLM (primo tentativo runs_look_around: selection_only False, prompt di selezione "
        "troncato, quindi solo indicativo per la chiamata di risposta, il cui prompt non contiene i tool)")
    tbl(e.round(2))
    out()


# --------------------------------------------------------------------------------------------- D
def auroc(score: np.ndarray, y: np.ndarray) -> float:
    y = y.astype(bool)
    npos, nneg = y.sum(), (~y).sum()
    if npos == 0 or nneg == 0:
        return np.nan
    r = rankdata(score)
    return (r[y].sum() - npos * (npos + 1) / 2) / (npos * nneg)


def boot_auroc(d: pd.DataFrame, col: str, sign: float = 1.0) -> tuple[float, float, float]:
    est = auroc(sign * d[col].to_numpy(float), d.passed.to_numpy())
    rng = np.random.default_rng(RNG_SEED)
    qs = d["query"].unique()
    groups = {q: g for q, g in d.groupby("query")}
    vals = []
    for _ in range(1000):
        pick = rng.choice(qs, len(qs))
        b = pd.concat([groups[q] for q in pick])
        vals.append(auroc(sign * b[col].to_numpy(float), b.passed.to_numpy()))
    vals = np.array(vals)
    return est, np.nanpercentile(vals, 2.5), np.nanpercentile(vals, 97.5)


def ece(conf: np.ndarray, y: np.ndarray, bins: int = 10) -> float:
    edges = np.linspace(0, 1, bins + 1)
    idx = np.clip(np.digitize(conf, edges) - 1, 0, bins - 1)
    e = 0.0
    for b in range(bins):
        msk = idx == b
        if msk.any():
            e += msk.mean() * abs(y[msk].mean() - conf[msk].mean())
    return e


def section_d(s: pd.DataFrame) -> None:
    out("## D. La confidence di System One come innesco di fallback")
    out("Disponibili al momento della decisione: `confidence` (probabilità della scelta, la minima tra tool e argomenti) e "
        "`entropy_bits`. `p_accepted` e `margin` usano la risposta giusta: non si possono usare a runtime (riportati solo come "
        "riferimento). Dati: ext, ripetizioni 1-10, richieste con risposta. IC 95% bootstrap sulle query (18 cluster).")
    d = s[s.suite.eq("ext") & s.model.isin(S1_MAIN) & ~s.failed].copy()
    d["entropy_bits"] = d["entropy_bits"].map(fnum)
    rows = []
    for m, g in list(d.groupby("model")) + [("tutti i S1", d)]:
        a_c = boot_auroc(g, "confidence")
        a_e = boot_auroc(g.dropna(subset=["entropy_bits"]), "entropy_bits", -1.0)
        a_p = auroc(g.p_accepted.to_numpy(float), g.passed.to_numpy())
        rows.append({"model": m, "n": len(g), "errori": int((~g.passed).sum()),
                     "AUROC_confidence": f"{a_c[0]:.2f} [{a_c[1]:.2f}, {a_c[2]:.2f}]",
                     "AUROC_entropia": f"{a_e[0]:.2f} [{a_e[1]:.2f}, {a_e[2]:.2f}]",
                     "AUROC_p_accepted(oracolo)": round(a_p, 2),
                     "ECE_confidence": round(ece(g.confidence.to_numpy(float), g.passed.to_numpy(float)), 3),
                     "conf_media_giuste": round(g[g.passed].confidence.mean(), 3),
                     "conf_media_sbagliate": round(g[~g.passed].confidence.mean(), 3)})
    tbl(pd.DataFrame(rows).set_index("model"))
    out("Accuratezza selettiva: tenendo su S1 solo le richieste con confidence >= soglia (per modello)")
    sel = []
    for m, g in d.groupby("model"):
        for thr in (0.0, 0.3, 0.5, 0.7, 0.9):
            k = g[g.confidence >= thr]
            sel.append({"model": m, "soglia": thr, "copertura_%": round(100 * len(k) / len(g), 1),
                        "accuratezza_%": round(100 * k.passed.mean(), 1) if len(k) else np.nan})
    tbl(pd.DataFrame(sel).pivot(index="model", columns="soglia", values=["copertura_%", "accuratezza_%"]))
    # cascata S1 -> granite4:3b sugli stessi stimoli, soglia lasciando fuori una query
    all_s = s[s.suite.eq("ext")]
    gr = all_s[all_s.model.eq("granite4:3b")].set_index(["query", "tool_set", "index"])
    out()
    out("Cascata simulata S1 -> granite4:3b (stessi stimoli; granite sul robot, cioè On-CPS: per un nodo Off-CPS cambierebbero "
        "tempi e crash). Una richiesta fallita di granite conta come non corretta. Soglia scelta su 17 query per avere "
        "accuratezza >= 95% instradando il meno possibile, applicata alla 18a (leave-one-query-out).")
    res, fixed = [], []
    for m in S1_MAIN:
        a = all_s[all_s.model.eq(m)].set_index(["query", "tool_set", "index"])
        j = a.join(gr, lsuffix="_s1", rsuffix="_gr", how="inner")
        j["gr_ok"] = j.passed_gr & ~j.failed_gr
        j["gr_t"] = j.decision_s_gr.fillna(j.decision_s_gr.median())
        j = j.reset_index()
        thresholds = np.unique(np.r_[0.0, j.confidence_s1.dropna().to_numpy(), 1.01])

        def score(frame, thr):
            route = frame.confidence_s1 < thr
            corr = np.where(route, frame.gr_ok, frame.passed_s1)
            return corr.mean(), route.mean()

        picks = []
        for q in j["query"].unique():
            train = j[j["query"].ne(q)]
            best = 1.01
            for thr in thresholds:
                acc, _ = score(train, thr)
                if acc >= 0.95:
                    best = thr
                    break
            picks.append((q, best))
        thr_map = dict(picks)
        j["thr"] = j["query"].map(thr_map)
        j["route"] = j.confidence_s1 < j.thr
        j["corr"] = np.where(j.route, j.gr_ok, j.passed_s1)
        j["t"] = j.decision_s_s1 + np.where(j.route, j.gr_t, 0.0)
        res.append({"S1": m, "coppie": len(j), "S1_solo_%": round(100 * j.passed_s1.mean(), 1),
                    "granite_solo_%(fallite=errore)": round(100 * j.gr_ok.mean(), 1),
                    "cascata_%": round(100 * j["corr"].mean(), 1), "instradate_%": round(100 * j.route.mean(), 1),
                    "soglia_mediana": round(float(np.median(list(thr_map.values()))), 3),
                    "t_S1_s": round(j.decision_s_s1.mean(), 2), "t_cascata_s": round(j.t.mean(), 2),
                    "t_granite_solo_s": round(j.gr_t.mean(), 2),
                    "query_sotto_95%": int((j.groupby("query")["corr"].mean() < 0.95).sum())})
        for thr in (0.5, 0.7, 0.9):  # soglie fissate a priori, nessuna scelta sui dati
            route = j.confidence_s1 < thr
            corr = np.where(route, j.gr_ok, j.passed_s1)
            fixed.append({"S1": m, "soglia": thr, "instradate_%": round(100 * route.mean(), 1),
                          "cascata_%": round(100 * corr.mean(), 1),
                          "t_cascata_s": round((j.decision_s_s1 + np.where(route, j.gr_t, 0.0)).mean(), 2),
                          "errori_S1_intercettati_%": round(100 * (route & ~j.passed_s1).sum() / max(1, (~j.passed_s1).sum()), 1),
                          "giuste_S1_mandate_via_%": round(100 * (route & j.passed_s1).sum() / max(1, j.passed_s1.sum()), 1)})
    tbl(pd.DataFrame(res).set_index("S1"))
    out("Soglie fissate a priori (0.5, 0.7, 0.9):")
    tbl(pd.DataFrame(fixed).set_index(["S1", "soglia"]))
    # le tre query del paper NCA (legacy), soglia 0.7, per query
    leg = s[s.suite.eq("legacy")]
    grl = leg[leg.model.eq("granite4:3b")].set_index(["query", "tool_set", "index"])
    rows = []
    for m in S1_MAIN:
        a = leg[leg.model.eq(m)].set_index(["query", "tool_set", "index"])
        j = a.join(grl, lsuffix="_s1", rsuffix="_gr", how="inner").reset_index()
        j["gr_ok"] = j.passed_gr & ~j.failed_gr
        j["gr_t"] = j.decision_s_gr.fillna(j.decision_s_gr.median())
        route = j.confidence_s1 < 0.7
        j["corr"] = np.where(route, j.gr_ok, j.passed_s1)
        j["t"] = j.decision_s_s1 + np.where(route, j.gr_t, 0.0)
        j["route"] = route
        for q, g in j.groupby("query"):
            rows.append({"S1": m, "query": q, "S1_solo_%": round(100 * g.passed_s1.mean()),
                         "granite_solo_%": round(100 * g.gr_ok.mean()), "instradate_%": round(100 * g.route.mean()),
                         "cascata_%": round(100 * g["corr"].mean()), "t_cascata_s": round(g.t.mean(), 1)})
    out("Le tre query del paper NCA (legacy, 50 coppie per query), soglia 0.7:")
    tbl(pd.DataFrame(rows).set_index(["S1", "query"]))
    out()


# --------------------------------------------------------------------------------------------- E
def section_e() -> None:
    out("## E. Richieste fallite di granite4:3b e stato della ZED (misurato nelle pause)")
    z = pd.read_csv(OUT / "zed_pause.csv")
    s = pd.read_pickle(OUT / "single.pkl")
    g = s[s.model.eq("granite4:3b") & s.src.isin(["S_old", "S_la2", "S_bag"])]
    t = g.groupby(["src", "run_id"]).agg(richieste=("failed", "size"), fallite=("failed", "sum"),
                                        query=("query", lambda v: " ".join(sorted(v.unique()))[:20]))
    t["fallite_%"] = (100 * t.fallite / t.richieste).round(1)
    t = t.reset_index()
    t["ZED"] = t.run_id.str[:42].map(z.set_index("run").ZED)
    tbl(t.set_index(["src", "run_id"]))
    out()


def main() -> None:
    s = single_main(with_res=False)
    out("# Verifiche per la revisione (generato da 11_revisione.py)")
    out()
    sds = section_a(s)
    section_b(sds)
    section_c(s)
    section_d(s)
    section_e()
    (OUT / "rev.md").write_text("\n".join(lines))
    print("\n".join(lines))


if __name__ == "__main__":
    main()
