"""Domanda 3: MultiStep, System One contro LLM (nome vecchio, MultiStepPlanning/runs/).

8 query da 2-3 tool, set di 7, 10, 18, 25, 36 tool, 3 ripetizioni (ordini diversi, gli stessi per tutti i modelli).
Esito: piano intero giusto (`pass`) e primo passo giusto (`first_ok`); tempo = latency - load_s.
In coda: nemotron e lfm2.5 (solo con il nome nuovo, 5 query, runs_look_around/) come informazione aggiuntiva.

Uscite: out/q3.md, out/q3_*.csv
"""

from __future__ import annotations

import warnings

import numpy as np
import pandas as pd

from ai_lib import OUT
from ai_sets import multi_old
from ai_stats import boot_ci, gmean, perm_test_groups, wilson

warnings.filterwarnings("ignore")
lines: list[str] = []
ORDER = ["tev1:0.8b-bf16", "tev1:4b-q4_K_M", "granite4:350m", "granite4:3b", "qwen3.5:0.8b-bf16", "qwen3.5:2b-q8_0",
         "qwen3.5:4b-q4_K_M", "nemotron-3-nano:4b", "lfm2.5-thinking:1.2b"]
N_ORDER = ["5", "7", "10", "18", "25", "36"]
QTYPE = {
    "go_then_right": "2 tool, ordinato", "battery_then_forward": "2 tool, ordinato",
    "look_then_person": "2 tool, ordinato", "person_then_stop": "2 tool, ordinato",
    "left_then_right": "2 tool, ordinato", "battery_and_look": "2 tool, senza ordine",
    "look_backpack_left": "3 tool, ordinato", "topics_nodes_battery": "3 tool, ordinato",
}


def out(t: str = "") -> None:
    lines.append(t)


def tbl(df: pd.DataFrame) -> None:
    out("```")
    out(df.to_string())
    out("```")


def mo(idx) -> list[str]:
    return [m for m in ORDER if m in set(idx)]


def per_model(df: pd.DataFrame) -> pd.DataFrame:
    rows = []
    for model, d in df.groupby("model"):
        ok = d[~d.failed]
        rp = ok.groupby("query").passed.mean()
        rf = ok.groupby("query").first_ok_b.mean()
        gap = (rf - rp).to_numpy()
        qmed = ok.groupby("query").decision_s.median().to_numpy()
        fmed = ok.groupby("query").first_step_s.median().to_numpy()
        fl = int(d.failed.sum())
        flo, fhi = wilson(fl, len(d))
        lp, hp = boot_ci(rp.to_numpy())
        lf, hf = boot_ci(rf.to_numpy())
        lg, hg = boot_ci(gap)
        tl, th = boot_ci(np.log(qmed))
        rows.append({
            "model": model, "backend": "S1" if d.is_s1.iloc[0] else "LLM", "query": d["query"].nunique(),
            "richieste": len(d), "fallite": fl, "fallite_%": round(100 * fl / len(d), 1),
            "fallite_IC": f"[{100*flo:.1f}, {100*fhi:.1f}]", "risposte": len(ok),
            "piano_ok_%": round(100 * rp.mean(), 1), "IC_piano": f"[{100*lp:.0f}, {100*hp:.0f}]",
            "primo_ok_%": round(100 * rf.mean(), 1), "IC_primo": f"[{100*lf:.0f}, {100*hf:.0f}]",
            "primo-piano_punti": round(100 * gap.mean(), 1), "IC_diff": f"[{100*lg:.0f}, {100*hg:.0f}]",
            "t_piano_s": round(gmean(qmed), 2), "IC_t": f"[{np.exp(tl):.2f}, {np.exp(th):.2f}]",
            "t_primo_passo_s": round(gmean(fmed), 2),
            "passi_medi": round(ok.steps_made.mean(), 2), "load_s_tot": round(d.load_s.fillna(0).sum(), 1),
            "load_s_>0_righe": int((d.load_s.fillna(0) > 0.5).sum()),
        })
    r = pd.DataFrame(rows).set_index("model")
    return r.loc[mo(r.index)]


def by(df: pd.DataFrame, col: str, value: str) -> pd.DataFrame:
    ok = df[~df.failed]
    if value == "pass":
        t = ok.groupby(["model", col, "query"]).passed.mean().groupby(["model", col]).mean() * 100
    elif value == "first":
        t = ok.groupby(["model", col, "query"]).first_ok_b.mean().groupby(["model", col]).mean() * 100
    elif value == "time":
        t = ok.groupby(["model", col, "query"]).decision_s.median().groupby(["model", col]).apply(gmean)
    else:
        t = df.groupby(["model", col]).failed.mean() * 100
    t = t.unstack(col)
    if col == "nbin":
        t = t[[c for c in N_ORDER if c in t.columns]]
    return t.loc[mo(t.index)]


def main() -> None:
    m = multi_old()
    m["qtype"] = m["query"].map(QTYPE)
    out("# Domanda 3: MultiStep (generato da 06_multistep.py)")
    out()
    out("## Run vecchi (8 query, nome get_zed_object_labels)")
    pm = per_model(m)
    tbl(pm)
    pm.to_csv(OUT / "q3_permodello.csv")
    x = pm[pm.backend.eq("S1")]
    y = pm[pm.backend.eq("LLM") & (pm.risposte >= 30)]
    for col, lab in (("piano_ok_%", "piano giusto"), ("primo_ok_%", "primo passo giusto"), ("primo-piano_punti", "primo - piano")):
        p = perm_test_groups(x[col].to_numpy(float), y[col].to_numpy(float))
        out(f"S1 contro LLM, {lab}: S1 {x[col].mean():.1f} (k={len(x)}), LLM {y[col].mean():.1f} (k={len(y)}), "
            f"permutazione esatta tra modelli p = {p:.3f} (con {len(x)} modelli S1 su {len(x)+len(y)} il p minimo possibile è "
            f"1/{__import__('math').comb(len(x)+len(y), len(x))} = {1/__import__('math').comb(len(x)+len(y), len(x)):.3f})")
    p = perm_test_groups(np.log(x["t_piano_s"].to_numpy(float)), np.log(y["t_piano_s"].to_numpy(float)))
    out(f"S1 contro LLM, tempo del piano: S1 {gmean(x['t_piano_s']):.2f} s, LLM {gmean(y['t_piano_s']):.2f} s, p = {p:.3f}")
    out()
    for value, lab in (("pass", "Piano giusto (%)"), ("first", "Primo passo giusto (%)"), ("time", "Tempo del piano (s)"),
                       ("fail", "Richieste fallite (%)")):
        out(f"{lab} per numero di tool")
        tbl(by(m, "nbin", value).round(1))
    for value, lab in (("pass", "Piano giusto (%)"), ("first", "Primo passo giusto (%)"), ("time", "Tempo del piano (s)")):
        out(f"{lab} per query")
        tbl(by(m, "query", value).round(1))
    out("Piano giusto (%) per tipo di query")
    tbl(by(m, "qtype", "pass").round(1))
    ok = m[~m.failed]
    t = ok.groupby(["model", "error_class"]).size().unstack(fill_value=0)
    out("Come sbagliano (% delle risposte)")
    tbl((t.div(t.sum(axis=1), axis=0) * 100).round(1).loc[mo(t.index)])
    out("Passi fatti (media) e stop_reason")
    tbl(ok.groupby(["model", "stop_reason"]).size().unstack(fill_value=0).loc[mo(ok.model.unique())])
    # tempo: quota della chiamata di stop per gli LLM
    llm = ok[~ok.is_s1]
    out("LLM: quota del tempo del piano spesa nella chiamata che chiude (stop_s / tempo), mediana")
    tbl(llm.assign(q=llm.stop_s / llm.decision_s).groupby("model").q.median().round(2).to_frame())
    # risorse
    base = pd.read_csv(OUT / "baseline.csv")
    base = base[base.src.eq("M_old")].set_index("model")
    r = ok.groupby("model").agg(ram_mb=("ram_mb", "mean"), ram_max_mb=("ram_max_mb", "max"), gpu_pct=("gpu_pct", "mean"),
                                vdd_in_w=("vdd_in_mw", lambda v: v.mean() / 1000), energia_j_mediana=("energy_j", "median"))
    r = r.join(base[["base_ram_mb", "base_vdd_in_mw"]])
    out("Carico della scheda (richieste con risposta)")
    tbl(r.loc[mo(r.index)].round(1))

    # ---------------------------------------------------------------- nemotron e lfm2.5, solo nome nuovo
    la = pd.read_pickle(OUT / "multi_res.pkl")
    la = la[la.src.eq("M_la")]
    out()
    out("## Run con il nome nuovo (runs_look_around/, 5 query: 3 con look_around + 2 di controllo)")
    out("Tutti i modelli, per confronto con nemotron e lfm2.5 che non hanno un run vecchio.")
    tbl(per_model(la))
    (OUT / "q3.md").write_text("\n".join(lines))
    print("\n".join(lines))


if __name__ == "__main__":
    main()
