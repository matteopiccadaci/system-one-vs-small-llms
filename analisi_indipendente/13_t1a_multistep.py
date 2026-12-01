"""T1-A+: MultiStep in condizioni omogenee, 4 System One e 7 LLM (MultiStepPlanning/runs_t1a/, 26/11).

Piano fissato in REVISIONE.md §5 prima dei run:
- unità = la frase (8), il modello come unità del confronto S1 contro LLM (permutazione esatta, 4 contro 7: p minimo 1/330);
- due correttezze affiancate: solo i tool (`tools_ok`: tool giusti, nell'ordine, senza guardare gli argomenti) e tool +
  argomenti (`pass`, il piano esatto);
- due latenze affiancate: tempo del piano (latency - load_s: per l'LLM contiene la chiamata che chiude e scrive il
  testo; i tool sono simulati, quindi è l'end-to-end di questo banco) e tempo fino all'ultimo tool (- stop_s);
- SLO di NCA per intento (frase): correttezza >= 95% contando le fallite come errori, latenza media <= 10 s, con IC
  esatti (Clopper-Pearson);
- il GLMM è in 15_t1_glmm.py.
Le richieste fallite sono escluse dalle percentuali "sulle risposte" e contate a parte (come in REPORT.md).

Uscite: out/t1a.md, out/t1a_permodello.csv, out/t1a_slo_intento.csv
"""

from __future__ import annotations

import math
import warnings

import numpy as np
import pandas as pd
from scipy import stats

from ai_lib import OUT
from ai_stats import boot_ci, gmean, perm_test_groups, wilson

warnings.filterwarnings("ignore")
lines: list[str] = []
S1 = ["tev1:0.8b-bf16", "tev1:4b-q4_K_M", "d1:3b", "d1-omni:600m-bf16"]
LLM = ["granite4:350m", "granite4:3b", "qwen3.5:0.8b-bf16", "qwen3.5:2b-q8_0", "qwen3.5:4b-q4_K_M",
       "nemotron-3-nano:4b-q4_K_M", "lfm2.5-thinking:1.2b-bf16"]
ORDER = S1 + LLM
N_ORDER = [7, 10, 18, 25, 36]
WITH_LOOK = ["look_then_person", "battery_and_look", "look_backpack_left"]
QTYPE = {
    "go_then_right": "2 tool", "battery_then_forward": "2 tool", "look_then_person": "2 tool",
    "person_then_stop": "2 tool", "left_then_right": "2 tool", "battery_and_look": "2 tool, senza ordine",
    "look_backpack_left": "3 tool", "topics_nodes_battery": "3 tool",
}
OLD_MODEL = {"tev1:0.8b-bf16": "tev1:0.8b-bf16", "tev1:4b-q4_K_M": "tev1:4b-q4_K_M", "granite4:350m": "granite4:350m",
             "granite4:3b": "granite4:3b", "qwen3.5:0.8b-bf16": "qwen3.5:0.8b-bf16", "qwen3.5:2b-q8_0": "qwen3.5:2b-q8_0",
             "qwen3.5:4b-q4_K_M": "qwen3.5:4b-q4_K_M"}


def out(t: str = "") -> None:
    lines.append(t)


def tbl(df: pd.DataFrame) -> None:
    out("```")
    out(df.to_string())
    out("```")


def mo(idx) -> list[str]:
    return [m for m in ORDER if m in set(idx)]


def cp(k: int, n: int) -> tuple[float, float]:
    if n == 0:
        return (float("nan"), float("nan"))
    ci = stats.binomtest(int(k), int(n)).proportion_ci(method="exact")
    return (ci.low, ci.high)


def macro(d: pd.DataFrame, col: str) -> tuple[float, float, float]:
    r = d.groupby("query")[col].mean().to_numpy(float)
    lo, hi = boot_ci(r)
    return float(r.mean()), lo, hi


def per_model(a: pd.DataFrame) -> pd.DataFrame:
    rows = []
    for model, d in a.groupby("model"):
        ok = d[~d.failed]
        allr = d.assign(pass_all=d.passed & ~d.failed, tools_all=d.tools_ok_b & ~d.failed)
        p, pl, ph = macro(ok, "passed")
        t, tl, th = macro(ok, "tools_ok_b")
        f, fl, fh = macro(ok, "first_ok_b")
        pa, _, _ = macro(allr, "pass_all")
        ta, _, _ = macro(allr, "tools_all")
        qmed = ok.groupby("query").plan_s.median().to_numpy()
        qlast = ok.groupby("query").to_last_tool_s.median().to_numpy()
        ll, lh = boot_ci(np.log(qmed))
        nf = int(d.failed.sum())
        rows.append({
            "model": model, "backend": "S1" if d.is_s1.iloc[0] else "LLM", "richieste": len(d), "fallite": nf,
            "fallite_%": round(100 * nf / len(d), 1), "ZED_accesa_%": round(100 * d.zed_on.mean()),
            "piano_ok_%": round(100 * p, 1), "IC_piano": f"[{100*pl:.0f}, {100*ph:.0f}]",
            "solo_tool_%": round(100 * t, 1), "IC_tool": f"[{100*tl:.0f}, {100*th:.0f}]",
            "primo_ok_%": round(100 * f, 1), "IC_primo": f"[{100*fl:.0f}, {100*fh:.0f}]",
            "piano_ok_fallite_errore_%": round(100 * pa, 1), "solo_tool_fallite_errore_%": round(100 * ta, 1),
            "t_piano_s": round(gmean(qmed), 2), "IC_t": f"[{math.exp(ll):.2f}, {math.exp(lh):.2f}]",
            "t_ultimo_tool_s": round(gmean(qlast), 2), "t_piano_medio_s": round(ok.plan_s.mean(), 2),
            "passi_medi": round(ok.steps_made.mean(), 2), "piani_con_ripetizioni_%": round(100 * (ok.steps_repeated > 0).mean(), 1),
        })
    r = pd.DataFrame(rows).set_index("model")
    return r.loc[mo(r.index)]


def s1_vs_llm(pm: pd.DataFrame) -> None:
    x = pm[pm.backend.eq("S1")]
    y = pm[pm.backend.eq("LLM")]
    k, n = len(x), len(x) + len(y)
    out(f"Permutazione esatta tra modelli: {k} System One contro {len(y)} LLM, {math.comb(n, k)} assegnazioni, p minimo "
        f"{1 / math.comb(n, k):.4f}. Ogni modello pesa uguale; il valore di un modello è la media sulle 8 frasi.")
    out()
    out("| misura | S1 | LLM | differenza | p |")
    out("| --- | --- | --- | --- | --- |")
    for col, lab in (("piano_ok_%", "piano giusto (risposte)"), ("solo_tool_%", "solo tool (risposte)"),
                     ("primo_ok_%", "primo passo giusto"), ("piano_ok_fallite_errore_%", "piano giusto, fallite = errore"),
                     ("solo_tool_fallite_errore_%", "solo tool, fallite = errore"), ("fallite_%", "richieste fallite")):
        p = perm_test_groups(x[col].to_numpy(float), y[col].to_numpy(float))
        out(f"| {lab} | {x[col].mean():.1f}% | {y[col].mean():.1f}% | {x[col].mean() - y[col].mean():+.1f} punti | {p:.4f} |")
    for col, lab in (("t_piano_s", "tempo del piano"), ("t_ultimo_tool_s", "tempo fino all'ultimo tool")):
        p = perm_test_groups(np.log(x[col].to_numpy(float)), np.log(y[col].to_numpy(float)))
        out(f"| {lab} (media geometrica) | {gmean(x[col]):.2f} s | {gmean(y[col]):.2f} s | LLM {gmean(y[col]) / gmean(x[col]):.1f} volte | {p:.4f} |")
    out()
    # rango: dove stanno i System One nella classifica
    rk = pm["piano_ok_%"].rank(ascending=False)
    out("Classifica per piano giusto (1 = migliore): " + ", ".join(f"{m} {int(rk[m])}" for m in pm.sort_values("piano_ok_%", ascending=False).index))


def by(a: pd.DataFrame, col: str, value: str) -> pd.DataFrame:
    ok = a[~a.failed]
    if value in ("passed", "tools_ok_b", "first_ok_b"):
        t = ok.groupby(["model", col, "query"])[value].mean().groupby(["model", col]).mean() * 100 if col != "query" \
            else ok.groupby(["model", col])[value].mean() * 100
    elif value == "time":
        t = ok.groupby(["model", col, "query"]).plan_s.median().groupby(["model", col]).apply(gmean) if col != "query" \
            else ok.groupby(["model", col]).plan_s.median()
    else:
        t = a.groupby(["model", col]).failed.mean() * 100
    t = t.unstack(col)
    return t.loc[mo(t.index)]


def slo(a: pd.DataFrame) -> tuple[pd.DataFrame, pd.DataFrame]:
    rows = []
    for (model, q), d in a.groupby(["model", "query"]):
        n = len(d)
        k = int((d.passed & ~d.failed).sum())
        kt = int((d.tools_ok_b & ~d.failed).sum())
        lo, hi = cp(k, n)
        mean_t = d.loc[~d.failed, "plan_s"].mean()
        rows.append({"model": model, "query": q, "n": n, "giusti": k, "corr_%": 100 * k / n, "CP_low": 100 * lo,
                     "CP_high": 100 * hi, "solo_tool_%": 100 * kt / n, "lat_media_s": mean_t,
                     "SLO_stima": (k / n >= 0.95) and (mean_t <= 10), "SLO_dimostrato": (lo >= 0.95) and (mean_t <= 10)})
    per_q = pd.DataFrame(rows)
    rows = []
    for model, d in a.groupby("model"):
        n = len(d)
        k = int((d.passed & ~d.failed).sum())
        kt = int((d.tools_ok_b & ~d.failed).sum())
        lo, hi = cp(k, n)
        q = per_q[per_q.model.eq(model)]
        rows.append({"model": model, "n": n, "corr_%": round(100 * k / n, 1), "IC_esatto": f"[{100*lo:.0f}, {100*hi:.0f}]",
                     "solo_tool_%": round(100 * kt / n, 1), "lat_media_s": round(d.loc[~d.failed, "plan_s"].mean(), 1),
                     "lat_ultimo_tool_s": round(d.loc[~d.failed, "to_last_tool_s"].mean(), 1),
                     "SLO_entrambi": (k / n >= 0.95) and (d.loc[~d.failed, "plan_s"].mean() <= 10),
                     "frasi_con_SLO_(stima)": f"{int(q.SLO_stima.sum())}/8",
                     "frasi_corr>=95%": f"{int((q['corr_%'] >= 95).sum())}/8",
                     "frasi_lat<=10s": f"{int((q.lat_media_s <= 10).sum())}/8"})
    per_m = pd.DataFrame(rows).set_index("model")
    return per_q, per_m.loc[mo(per_m.index)]


def main() -> None:
    a = pd.read_pickle(OUT / "t1a.pkl")
    a["qtype"] = a["query"].map(QTYPE)
    a["look"] = np.where(a["query"].isin(WITH_LOOK), "con look_around", "senza")
    out("# T1-A+: MultiStep omogeneo (generato da 13_t1a_multistep.py)")
    out()
    out("8 frasi x 5 set (7, 10, 18, 25, 36 tool) x 3 ripetizioni = 120 piani per modello; stessi ordini dei tool per tutti i "
        "modelli. Percentuali = media sulle 8 frasi (ogni frase pesa uguale), IC 95% bootstrap sulle frasi.")
    out()
    out("## Per modello")
    pm = per_model(a)
    tbl(pm)
    pm.to_csv(OUT / "t1a_permodello.csv")
    out()
    out("## System One contro LLM")
    s1_vs_llm(pm)
    out()
    out("Senza d1-omni:600m (0% di piani giusti, il peggiore) la differenza resta? Permutazione 3 contro 7:")
    pm2 = pm.drop(index="d1-omni:600m-bf16")
    for col in ("piano_ok_%", "solo_tool_%", "primo_ok_%"):
        x, y = pm2[pm2.backend.eq("S1")][col], pm2[pm2.backend.eq("LLM")][col]
        out(f"- {col}: S1 {x.mean():.1f}, LLM {y.mean():.1f}, p = {perm_test_groups(x.to_numpy(float), y.to_numpy(float)):.4f} "
            f"(p minimo {1 / math.comb(10, 3):.4f})")
    out()
    out("## Per frase")
    for value, lab in (("passed", "Piano giusto (%)"), ("tools_ok_b", "Solo tool (%)"), ("first_ok_b", "Primo passo giusto (%)"),
                       ("time", "Tempo del piano, mediana (s)")):
        out(lab)
        tbl(by(a, "query", value).round(1))
    out("Piano giusto (%) per tipo di frase")
    tbl(by(a, "qtype", "passed").round(1))
    out()
    out("## Per numero di tool")
    for value, lab in (("passed", "Piano giusto (%)"), ("first_ok_b", "Primo passo giusto (%)"), ("time", "Tempo del piano (s)"),
                       ("fail", "Richieste fallite (%)")):
        out(lab)
        tbl(by(a, "tools_count", value).round(1))
    ok = a[~a.failed]
    out("Variazione 7 -> 36 tool per modello (punti, piano giusto; media sulle frasi) e rapporto dei tempi")
    t = by(a, "tools_count", "passed")
    tt = by(a, "tools_count", "time")
    tbl(pd.DataFrame({"7": t[7].round(0), "36": t[36].round(0), "diff_punti": (t[36] - t[7]).round(0),
                      "tempo_36/7": (tt[36] / tt[7]).round(1)}))
    out()
    out("## Come sbagliano (% delle risposte)")
    e = ok.groupby(["model", "error_class"]).size().unstack(fill_value=0)
    tbl((e.div(e.sum(axis=1), axis=0) * 100).round(1).loc[mo(e.index)])
    out("Motivo di fine del piano (stop_reason), conteggi")
    tbl(ok.groupby(["model", "stop_reason"]).size().unstack(fill_value=0).loc[mo(ok.model.unique())])
    out()
    out("## Latenze affiancate (risposte; media aritmetica e mediana)")
    lt = ok.groupby("model").agg(piano_medio=("plan_s", "mean"), piano_mediano=("plan_s", "median"),
                                 ultimo_tool_medio=("to_last_tool_s", "mean"), primo_passo_mediano=("first_step_s", "median"),
                                 chiusura_mediana=("stop_s", "median"), chiamate_medie=("model_calls", "mean"))
    tbl(lt.round(2).loc[mo(lt.index)])
    out()
    out("## SLO di NCA (correttezza >= 95% contando le fallite, latenza media del piano <= 10 s)")
    out("IC esatti (Clopper-Pearson). Per frase n = 15 (5 set x 3): anche 15/15 ha limite inferiore 78%, quindi per frase "
        "lo SLO di correttezza non si può dimostrare, solo stimare. Per modello n = 120.")
    per_q, per_m = slo(a)
    tbl(per_m)
    per_q.to_csv(OUT / "t1a_slo_intento.csv", index=False)
    out("Correttezza per frase (tool + argomenti, fallite = errore, %)")
    tbl(per_q.pivot(index="model", columns="query", values="corr_%").round(0).loc[mo(per_q.model.unique())])
    out("Latenza media del piano per frase (s)")
    tbl(per_q.pivot(index="model", columns="query", values="lat_media_s").round(1).loc[mo(per_q.model.unique())])
    out()
    out("## Condizioni: ZED e richieste fallite")
    out("Il protocollo voleva la ZED accesa per tutti; misurata nelle pause, si è spenta durante il run per diversi modelli "
        "(vedi out/t1_integrita.md). La ZED non entra nella scelta (tool simulati), ma cambia memoria libera e tempi.")
    z = ok[ok.zed_on.notna()].groupby(["model", "zed_on"]).plan_s.agg(["median", "size"]).unstack()
    z.columns = [f"{a_}_{'accesa' if b_ == 1 else 'spenta'}" for a_, b_ in z.columns]
    tbl(z.round(2).loc[mo(z.index)])
    out("Richieste fallite per set (LLM, tutte insieme) e per stato della ZED")
    llm = a[~a.is_s1]
    tbl((llm.groupby("tools_count").failed.agg(["mean", "sum", "size"]).assign(mean=lambda d: (100 * d["mean"]).round(1))))
    tbl((llm[llm.zed_on.notna()].groupby("zed_on").failed.agg(["mean", "sum", "size"]).assign(mean=lambda d: (100 * d["mean"]).round(1))))
    out()
    out("## Confronto con i run MultiStep di prima (9/11: nome vecchio, ZED spenta, timeout 120 s per qwen3.5)")
    out("Descrittivo: condizioni diverse, ed era proprio lo scopo di T1-A+ uniformarle. Stesse 8 frasi e stessi set.")
    try:
        m = pd.read_pickle(OUT / "multi.pkl")
        m = m[m.src.eq("M_old") & ~m.failed]
        rows = []
        for model in mo(OLD_MODEL):
            o = m[m.model.eq(OLD_MODEL[model])]
            n = ok[ok.model.eq(model)]
            if not len(o):
                continue
            row = {"model": model}
            for lab, q in (("tutte", None), ("con look_around", WITH_LOOK)):
                oo = o if q is None else o[o["query"].isin(q)]
                nn = n if q is None else n[n["query"].isin(q)]
                row[f"prima_{lab}_%"] = round(100 * oo.groupby("query").passed.mean().mean(), 1)
                row[f"T1A_{lab}_%"] = round(100 * nn.groupby("query").passed.mean().mean(), 1)
            row["t_prima_s"] = round(gmean(o.groupby("query").decision_s.median()), 2)
            row["t_T1A_s"] = round(gmean(n.groupby("query").plan_s.median()), 2)
            rows.append(row)
        tbl(pd.DataFrame(rows).set_index("model"))
    except FileNotFoundError:
        out("(out/multi.pkl mancante: lanciare prima 02_carica.py)")
    out()
    out("## Carico della scheda (risposte)")
    r = ok.groupby("model").agg(ram_mb=("ram_mb", "mean"), ram_max_mb=("ram_max_mb", "max"), gpu_pct=("gpu_pct", "mean"),
                                vdd_in_w=("vdd_in_mw", lambda v: v.mean() / 1000), energia_j_mediana=("energy_j", "median"),
                                tj_c=("tj_c", "mean"))
    tbl(r.round(1).loc[mo(r.index)])
    (OUT / "t1a.md").write_text("\n".join(lines))
    print("\n".join(lines))


if __name__ == "__main__":
    main()
