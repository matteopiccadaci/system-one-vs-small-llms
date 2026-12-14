"""Campagna R, A1: fattibilità (quota di richieste con risposta) per modello, blocco e numero di tool.

Esito primario n. 1 del PIANO_ANALISI_R §3. Una richiesta fallita = nessuna risposta (error_class request_failed); la
causa è in 20_r_carica.py (earlyoom, timeout). Qui tutte le righe del tentativo finale, anche dei blocchi parziali.
Nei blocchi fermati dall'interruttore le richieste non fatte non ci sono: la quota è su quelle fatte, e il blocco è
marcato.

Uscite: out/r/r_fattibilita.md, out/r/r_fattibilita.csv
"""

from __future__ import annotations

import math
import warnings

import numpy as np
import pandas as pd
from scipy import stats

import ai_r
from ai_lib import wilson

warnings.filterwarnings("ignore")
lines: list[str] = []
BLOCKS = ["R2", "R1", "R4", "R5", "R3"]


def out(t: str = "") -> None:
    lines.append(t)


def tbl(df: pd.DataFrame) -> None:
    out("```")
    out(df.to_string())
    out("```")


def load() -> pd.DataFrame:
    a = pd.read_pickle(ai_r.OUT_R / "r_single.pkl")
    m = pd.read_pickle(ai_r.OUT_R / "r_multi.pkl")
    cols = ["item", "block", "model", "is_s1", "failed", "causa", "tools_count", "tool_set", "status", "included",
            "clean_boot", "started_at", "query"]
    d = pd.concat([a[cols], m[cols]], ignore_index=True)
    return d[d.block.ne("anchor")]


def main() -> None:
    d = load()
    out("# Campagna R, A1: fattibilità (generato da 21_r_fattibilita.py)")
    out()
    out("Quota di richieste **con risposta** (%), tentativo finale. `*` = blocco fermato dall'interruttore o incompleto "
        "(quota sulle richieste fatte; il modello non entra nei confronti di quel blocco, regola del §3).")
    out()
    g = d.groupby(["model", "block"]).agg(n=("failed", "size"), fallite=("failed", "sum"), status=("status", "first"))
    g["risposta_%"] = 100 * (1 - g.fallite / g.n)
    cell = g.apply(lambda r: f"{r['risposta_%']:.0f}{'' if r.status == 'ok' else '*'} ({r.n})", axis=1).unstack()
    cell = cell[[b for b in BLOCKS if b in cell.columns]].fillna("—")
    tot = d.groupby("model").agg(richieste=("failed", "size"), fallite=("failed", "sum"))
    cell["tutte_%"] = (100 * (1 - tot.fallite / tot.richieste)).round(1)
    cell["blocchi_ok"] = g.status.eq("ok").groupby("model").sum().astype(int).astype(str) + "/" + \
        g.status.groupby("model").size().astype(str)
    cell["backend"] = d.groupby("model").is_s1.first().map({True: "S1", False: "LLM"})
    tbl(cell.loc[ai_r.mo(cell.index)])
    g.reset_index().to_csv(ai_r.OUT_R / "r_fattibilita.csv", index=False)
    out()
    out("## Chi entra nei confronti (regola del §3: blocco con status=ok)")
    inc = d.groupby(["block", "model"]).included.first().unstack("block")[BLOCKS]
    for b in BLOCKS:
        ms = [m for m in ai_r.mo(inc.index) if inc.loc[m, b] is True]
        s1 = [m for m in ms if m in ai_r.S1]
        out(f"- {b}: {len(s1)} System One ({', '.join(s1)}); {len(ms) - len(s1)} LLM "
            f"({', '.join(m for m in ms if m not in ai_r.S1)}). Permutazione: p minimo "
            f"{1 / math.comb(len(ms), len(s1)):.4f}" if s1 else f"- {b}: nessun System One")
    out()
    out("## Le fallite crescono con il prompt?")
    out("Quota di richieste fallite (%) per numero di tool nel prompt; solo i blocchi inclusi (dove la quota non è "
        "troncata dall'interruttore). R5 ha solo L1 (7 tool) e all (36).")
    di = d[d.included & ~d.is_s1]
    for b in BLOCKS:
        x = di[di.block.eq(b)]
        if not len(x):
            continue
        t = (100 * x.groupby(["model", "tools_count"]).failed.mean()).unstack().round(0)
        out(f"### {b}")
        tbl(t.loc[ai_r.mo(t.index)])
    out()
    out("Tutti i blocchi inclusi degli LLM insieme: fallite per numero di tool, con IC di Wilson; tendenza con la "
        "regressione logistica fallita ~ log2(tool) + modello (effetti fissi per modello).")
    t = di.groupby("tools_count").failed.agg(["sum", "size"])
    t["%"] = 100 * t["sum"] / t["size"]
    t["IC95"] = [f"[{100 * wilson(int(k), int(n))[0]:.1f}, {100 * wilson(int(k), int(n))[1]:.1f}]" for k, n in zip(t["sum"], t["size"])]
    tbl(t.round(1))
    try:
        import statsmodels.formula.api as smf
        x = di.assign(y=di.failed.astype(int), l2n=np.log2(di.tools_count))
        fit = smf.logit("y ~ l2n + C(model)", x).fit(disp=0)
        b, se = fit.params["l2n"], fit.bse["l2n"]
        out(f"Coefficiente di log2(tool): {b:+.3f} (SE {se:.3f}, p = {fit.pvalues['l2n']:.2g}): ogni raddoppio dei tool "
            f"moltiplica l'odds di fallire per {math.exp(b):.2f} [{math.exp(b - 1.96 * se):.2f}, {math.exp(b + 1.96 * se):.2f}].")
    except Exception as e:  # noqa: BLE001
        out(f"(regressione non stimata: {e})")
    out()
    out("## Le fallite si raggruppano nel tempo?")
    out("Per gli LLM inclusi: probabilità di fallire dopo una fallita contro dopo una risposta (stesso run, in ordine). "
        "Se earlyoom colpisce a ondate (memoria che resta piena), la prima è molto più alta.")
    rows = []
    for model, x in di.groupby("model"):
        x = x.sort_values("started_at")
        prev = x.failed.shift(1)
        k1, n1 = int((x.failed & prev.eq(True)).sum()), int(prev.eq(True).sum())
        k0, n0 = int((x.failed & prev.eq(False)).sum()), int(prev.eq(False).sum())
        p = stats.fisher_exact([[k1, n1 - k1], [k0, n0 - k0]])[1] if n1 and n0 else np.nan
        rows.append({"model": model, "dopo_fallita_%": round(100 * k1 / n1, 1) if n1 else None, "n1": n1,
                     "dopo_risposta_%": round(100 * k0 / n0, 1) if n0 else None, "n0": n0, "Fisher_p": p})
    t = pd.DataFrame(rows).set_index("model")
    tbl(t.loc[ai_r.mo(t.index)])
    out()
    out("## Cause (da 20_r_carica.py)")
    t = d[d.failed].groupby(["model", "causa"]).size().unstack(fill_value=0)
    tbl(t.loc[ai_r.mo(t.index)])
    (ai_r.OUT_R / "r_fattibilita.md").write_text("\n".join(lines))
    print("\n".join(lines))


if __name__ == "__main__":
    main()
