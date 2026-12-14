"""Campagna R, A4 e A5: interfaccia del tool, varianti mescolate nello stesso run (come T1-B, su tutti i modelli).

R4, nome: 8 frasi di percezione e 6 di controllo, ciascuna con `look_around` (nuovo, b) e `get_zed_object_labels`
(vecchio, a), set L1 e all, System One -n 3, LLM -n 5. R5, schema (solo LLM): 4 frasi go_to con lo schema del server (a)
e con l'enum (b), -n 5.
Analisi fissata per T1-B (REVISIONE §5) e ripresa dal PIANO_ANALISI_R §4: per modello McNemar esatto sulle coppie
(stessa frase, set e ripetizione = stesso ordine dei tool) con Holm; differenza nelle differenze (percezione -
controllo) con le frasi come unità; il GLMM è in 27_r_glmm.py. Solo i modelli inclusi nel blocco (status=ok); le
coppie con una richiesta fallita cadono e sono contate (la quota di fallite per variante dice se il nome o lo schema
cambiano la fattibilità).

Uscite: out/r/r_nome.md, out/r/r_nome_coppie.csv, out/r/r_schema_coppie.csv
"""

from __future__ import annotations

import importlib.util
import warnings
from pathlib import Path

import numpy as np
import pandas as pd

import ai_r
from ai_stats import gmean

warnings.filterwarnings("ignore")
HERE = Path(__file__).resolve().parent
lines: list[str] = []
NEW, OLD = "look_around", "get_zed_object_labels"


def _mod(name: str):
    spec = importlib.util.spec_from_file_location(name.split("_", 1)[1], HERE / f"{name}.py")
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


t1b = _mod("14_t1b_interfaccia")
t1b.ORDER = ai_r.ORDER


def out(t: str = "") -> None:
    lines.append(t)


def tbl(df: pd.DataFrame) -> None:
    out("```")
    out(df.to_string())
    out("```")


def feasibility(d: pd.DataFrame, title: str) -> None:
    out(f"Richieste fallite per variante ({title}; tutti i modelli, anche esclusi):")
    t = d.groupby(["model", "variant"]).failed.agg(lambda s: f"{int(s.sum())}/{len(s)}").unstack()
    tbl(t.loc[ai_r.mo(t.index)])
    out()


def name_arm(r4: pd.DataFrame) -> None:
    out("## R4: get_zed_object_labels (a, vecchio) contro look_around (b, nuovo)")
    out()
    feasibility(r4, "R4")
    d = r4[r4.included]
    j = t1b.pairs(d, OLD, NEW)
    j.to_csv(ai_r.OUT_R / "r_nome_coppie.csv", index=False)
    cnt = j.groupby("model").agg(coppie=("both", "size"), con_risposta=("both", "sum"))
    out("Coppie per modello incluso (con risposta = entrambe le richieste con risposta):")
    tbl(cnt.loc[ai_r.mo(cnt.index)])
    out()
    for col, lab in (("passed", "tool + argomento (pass)"), ("tool_only", "solo il tool")):
        out(f"### McNemar per modello, {lab} (Holm separato per percezione e controllo)")
        rows = []
        for st in ("percezione", "controllo"):
            for model in ai_r.mo(j.model.unique()):
                r = t1b.mc(j[(j.model == model) & (j.stype == st)], col)
                if r["coppie"]:
                    rows.append({"tipo": st, "model": model, **r})
        t = pd.DataFrame(rows)
        t = pd.concat([t1b.holm(t[t.tipo.eq(st)].copy()) for st in ("percezione", "controllo")])
        tbl(t.set_index(["tipo", "model"]).round(3))
        out()
    out("### Differenza nelle differenze (nuovo - vecchio, percezione - controllo, punti), frasi come unità")
    rows = []
    groups = [(m, j[j.model == m]) for m in ai_r.mo(j.model.unique())]
    groups += [("System One insieme", j[j.model.isin(ai_r.S1)]), ("LLM insieme", j[~j.model.isin(ai_r.S1)])]
    for name, jm in groups:
        for col in ("passed", "tool_only"):
            dp, dc, dd, lo, hi = t1b.did(jm, col)
            rows.append({"model": name, "misura": col, "delta_percezione": dp, "delta_controllo": dc, "DiD": dd,
                         "IC95_frasi": f"[{lo:.0f}, {hi:.0f}]" if np.isfinite(lo) else ""})
    tbl(pd.DataFrame(rows).set_index(["model", "misura"]).round(1))
    out()
    out("### Pass per frase e variante (%, risposte; modelli inclusi)")
    t = d[~d.failed].groupby(["model", "stype", "query", "variant"]).passed.mean().unstack("variant") * 100
    t["diff"] = t[NEW] - t[OLD]
    t = t.reset_index()
    t["model"] = pd.Categorical(t["model"], ai_r.mo(t["model"].unique()))
    tbl(t.sort_values(["model", "stype", "query"]).set_index(["model", "stype", "query"]).round(0))
    out()
    out("### Cosa scelgono sulle frasi di percezione (% delle risposte; scelta riportata al nome del server)")
    p = d[~d.failed & d.stype.eq("percezione")].copy()
    p["scelta"] = p.selected_tool.where(p.selected_tool.isin([NEW, "no_tool", "get_nodes", "get_topics"]), "altro")
    p.loc[p.selected_tool.isna() | p.selected_tool.eq(""), "scelta"] = "nessun tool"
    t = p.groupby(["model", "variant", "scelta"]).size().unstack(fill_value=0)
    tbl((t.div(t.sum(axis=1), axis=0) * 100).round(0))
    out()
    s1 = j[j.model.isin(ai_r.S1) & j.both]
    if len(s1):
        out("### System One: stessa scelta con i due nomi, e probabilità del tool giusto (p_accepted), nuovo - vecchio")
        rows = []
        for m, x in s1.groupby("model"):
            dp = (x.p_accepted_b - x.p_accepted_a).groupby(x.stype).mean()
            rows.append({"model": m, "coppie": len(x), "stessa_scelta_%": round(100 * (x.selected_tool_a == x.selected_tool_b).mean()),
                         **{f"dp_{k}": round(v, 3) for k, v in dp.items()}})
        tbl(pd.DataFrame(rows).set_index("model").loc[ai_r.mo([r["model"] for r in rows])])
        out("System One è deterministico: in una coppia l'unica differenza è il nome.")
        out()


def schema_arm(r5: pd.DataFrame) -> None:
    out("## R5: go_to_detected_object con lo schema del server (a) contro l'enum (b); solo LLM")
    out()
    feasibility(r5, "R5")
    d = r5[r5.included]
    j = t1b.pairs(d, "server", "enum")
    j.to_csv(ai_r.OUT_R / "r_schema_coppie.csv", index=False)
    for col, lab in (("passed", "tool + argomento (pass)"), ("tool_only", "solo il tool")):
        out(f"### McNemar per modello, {lab}")
        rows = [{"model": m, **t1b.mc(j[j.model == m], col)} for m in ai_r.mo(j.model.unique())]
        t = t1b.holm(pd.DataFrame(rows))  # Holm sui modelli; la riga d'insieme è a parte, senza correzione
        t = pd.concat([t, pd.DataFrame([{"model": "LLM insieme (coppie sommate)", **t1b.mc(j, col)}])])
        tbl(t.set_index("model").round(3))
        out()
    out("### Pass per frase e variante (%, risposte)")
    t = d[~d.failed].groupby(["model", "query", "variant"]).passed.mean().unstack("variant") * 100
    t["diff"] = t["enum"] - t["server"]
    tbl(t.round(0))
    out()
    out("### Argomento scritto quando il tool è go_to_detected_object (conteggi, 10 più frequenti)")
    g = d[~d.failed & d.selected_tool.eq("go_to_detected_object")].copy()
    g["target"] = g.target.replace("", "(vuoto)")
    t = g.groupby(["query", "variant", "target"]).size().unstack(fill_value=0)
    tbl(t[t.sum().sort_values(ascending=False).index[:10]])
    out()


def main() -> None:
    a = pd.read_pickle(ai_r.OUT_R / "r_single.pkl")
    r4 = a[a.block.eq("R4")].copy()
    r5 = a[a.block.eq("R5")].copy()
    out("# Campagna R, A4-A5: nome del tool e schema di go_to (generato da 24_r_nome.py)")
    out()
    name_arm(r4)
    schema_arm(r5)
    out("## Tempi di decisione per variante (media geometrica delle mediane per frase, s; risposte, modelli inclusi)")
    ok = pd.concat([r4[r4.included], r5[r5.included]])
    ok = ok[~ok.failed]
    t = ok.groupby(["block", "model", "variant", "query"]).decision_s.median().groupby(["block", "model", "variant"]).apply(gmean)
    tbl(t.unstack("variant").round(2))
    (ai_r.OUT_R / "r_nome.md").write_text("\n".join(lines))
    print("\n".join(lines))


if __name__ == "__main__":
    main()
