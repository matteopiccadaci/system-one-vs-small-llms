"""Domanda 5: prova sulle varianti dello schema di go_to_detected_object (runs_bag/), query hard "Go towards the bag.".

Varianti: server (descrizione del server, invariata), neutral (esempio 'backpack' sostituito da 'laptop'),
enum (target_object con l'elenco dei valori di System One). Due LLM: granite4:3b, qwen3.5:2b-q8_0.
Stessi seed: le tre varianti e il run di ottobre (runs/, hard) hanno gli stessi ordini dei tool -> coppie.
Il run di ottobre e la variante server hanno lo stesso input (stessa impronta dei tool): la loro differenza
misura la variabilità tra giornate di un LLM, senza alcun cambiamento.

Uscite: out/q5.md, out/q5_*.csv
"""

from __future__ import annotations

import json
import warnings

import numpy as np
import pandas as pd

from ai_lib import OUT
from ai_stats import boot_ci, mcnemar_exact, wilson

warnings.filterwarnings("ignore")
lines: list[str] = []


def out(t: str = "") -> None:
    lines.append(t)


def tbl(df: pd.DataFrame) -> None:
    out("```")
    out(df.to_string())
    out("```")


def target(a: str) -> str:
    try:
        v = json.loads(a or "{}").get("target_object")
    except Exception:  # noqa: BLE001
        v = None
    if v is None:
        return "(assente)"
    return str(v).strip().lower() or "(vuoto)"


def main() -> None:
    s = pd.read_pickle(OUT / "single.pkl")
    models = ["granite4:3b", "qwen3.5:2b-q8_0"]
    bag = s[s.src.eq("S_bag")].copy()
    octo = s[s.src.eq("S_old") & s["query"].eq("hard") & s.model.isin(models)].copy()
    octo["schema_variant"] = "ottobre (server)"
    d = pd.concat([octo, bag])
    d["target"] = np.where(d.selected_tool.eq("go_to_detected_object"), d.arguments.map(target), "(altro tool)")
    d.loc[d.failed, "target"] = "(fallita)"
    order = ["ottobre (server)", "server", "neutral", "enum"]
    out("# Domanda 5: varianti dello schema, query hard (generato da 08_bag.py)")
    out()
    rows = []
    for (m, v), g in d.groupby(["model", "schema_variant"]):
        ok = g[~g.failed]
        k = int(ok.passed.sum())
        lo, hi = wilson(k, len(ok))
        rows.append({"model": m, "variante": v, "data": str(g.run_started.iloc[0])[:10], "richieste": len(g),
                     "fallite": int(g.failed.sum()), "risposte": len(ok), "pass_%": 100 * k / len(ok),
                     "Wilson_IC": f"[{100*lo:.0f}, {100*hi:.0f}]",
                     "go_to_%": 100 * ok.selected_tool.eq("go_to_detected_object").mean(),
                     "bag": int((ok.target.isin(["bag", "bags"])).sum()),
                     "backpack": int(ok.target.eq("backpack").sum()),
                     "altro_target": int((~ok.target.isin(["bag", "bags", "backpack", "(altro tool)"])).sum()),
                     "altro_tool": int(ok.target.eq("(altro tool)").sum())})
    r = pd.DataFrame(rows)
    r["o"] = r.variante.map(order.index)
    r = r.sort_values(["model", "o"]).drop(columns="o").set_index(["model", "variante"])
    out("## Esito per variante (pass = go_to_detected_object con target 'bag')")
    tbl(r.round(1))
    r.to_csv(OUT / "q5_varianti.csv")
    out()
    out("## Target scritti (richieste con risposta)")
    t = d[~d.failed].groupby(["model", "schema_variant", "target"]).size().unstack(fill_value=0)
    tbl(t)
    out()
    out("## Confronti appaiati (stessa query, set e ripetizione -> stesso ordine dei tool)")
    key = ["tool_set", "index"]
    rows = []
    for m in models:
        g = d[d.model.eq(m)]
        for a, b in (("ottobre (server)", "server"), ("server", "neutral"), ("server", "enum"), ("neutral", "enum")):
            x = g[g.schema_variant.eq(a)].set_index(key)
            y = g[g.schema_variant.eq(b)].set_index(key)
            j = x.join(y, lsuffix="_a", rsuffix="_b", how="inner")
            same_order = (j.first_option_a == j.first_option_b)[(~j.failed_a) & (~j.failed_b)].mean()
            j = j[~j.failed_a & ~j.failed_b]
            bb = int((j.passed_a & ~j.passed_b).sum())
            cc = int((~j.passed_a & j.passed_b).sum())
            dd = (j.passed_b.astype(int) - j.passed_a.astype(int)).to_numpy()
            lo, hi = boot_ci(dd)
            rows.append({"model": m, "confronto": f"{a} -> {b}", "coppie": len(j), "stesso_primo_tool": same_order,
                         "prima_%": 100 * j.passed_a.mean(), "dopo_%": 100 * j.passed_b.mean(),
                         "diff_punti": 100 * dd.mean(), "IC_coppie": f"[{100*lo:.0f}, {100*hi:.0f}]",
                         "giusto->sbagliato": bb, "sbagliato->giusto": cc, "McNemar_p": mcnemar_exact(bb, cc)})
    c = pd.DataFrame(rows).set_index(["model", "confronto"])
    tbl(c.round(3))
    c.to_csv(OUT / "q5_coppie.csv")
    out()
    out("## Pass per numero di tool e variante (%, richieste con risposta)")
    tt = d[~d.failed].groupby(["model", "schema_variant", "tools_count"]).passed.mean().unstack() * 100
    tbl(tt.round(0))
    out()
    out("## Altri modelli sulla stessa query (ottobre, runs/): target scritti")
    allm = s[s.src.eq("S_old") & s["query"].eq("hard") & ~s.failed].copy()
    allm["target"] = np.where(allm.selected_tool.eq("go_to_detected_object"), allm.arguments.map(target), "(altro tool)")
    tbl(allm.groupby(["model", "target"]).size().unstack(fill_value=0))
    (OUT / "q5.md").write_text("\n".join(lines))
    print("\n".join(lines))


if __name__ == "__main__":
    main()
