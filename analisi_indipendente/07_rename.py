"""Domanda 4: il rename get_zed_object_labels -> look_around ha cambiato le scelte?

Scelta singola: vecchio = runs/ (S_old), nuovo = runs_look_around2/ (S_la2). Query medium ("What do you see?") e
see_en ("Which objects are in front of you?"). Coppie = stesso modello (digest), query, set (etichetta) e ripetizione:
stesso seed dell'ordine, quindi stesso ordine dei tool (verificato con expected_position e first_option).
Nessuna query di controllo è stata rifatta nella scelta singola.

MultiStep: vecchio = MultiStepPlanning/runs/, nuovo = runs_look_around/. Query con il tool (look_then_person,
battery_and_look, look_backpack_left) e di controllo (go_then_right, person_then_stop). Coppie su L2-all
(L1 ha 7 tool prima e 5 dopo: composizione diversa, escluso dall'appaiamento).

Le richieste fallite sono escluse (la coppia cade) e contate a parte.
Uscite: out/q4.md, out/q4_*.csv
"""

from __future__ import annotations

import json
import warnings

import numpy as np
import pandas as pd

from ai_lib import NEW_NAME, OLD_NAME, OUT
from ai_stats import B, RNG_SEED, boot_ci, mcnemar_exact

warnings.filterwarnings("ignore")
lines: list[str] = []
TARGET_MS = ["look_then_person", "battery_and_look", "look_backpack_left"]
CONTROL_MS = ["go_then_right", "person_then_stop"]
ORDER = ["tev1:0.8b-bf16", "tev1:4b-q4_K_M", "granite4:350m", "granite4:3b", "qwen3.5:0.8b-bf16", "qwen3.5:2b-q8_0",
         "qwen3.5:4b-q4_K_M", "nemotron-3-nano:4b-q4_K_M", "lfm2.5-thinking:1.2b-bf16"]


def out(t: str = "") -> None:
    lines.append(t)


def tbl(df: pd.DataFrame) -> None:
    out("```")
    out(df.to_string())
    out("```")


def rn(x: str) -> str:
    return NEW_NAME if x == OLD_NAME else x


def pair_stats(j: pd.DataFrame, a: str = "passed_old", b: str = "passed_new") -> dict:
    o = j[a].astype(bool)
    n = j[b].astype(bool)
    b_ = int((o & ~n).sum())  # giusto prima, sbagliato dopo
    c_ = int((~o & n).sum())  # sbagliato prima, giusto dopo
    d = (n.astype(int) - o.astype(int)).to_numpy()
    lo, hi = boot_ci(d) if len(d) > 1 else (np.nan, np.nan)
    return {"coppie": len(j), "prima_%": 100 * o.mean(), "dopo_%": 100 * n.mean(), "diff_punti": 100 * d.mean(),
            "IC95_coppie": f"[{100*lo:.0f}, {100*hi:.0f}]", "giusto->sbagliato": b_, "sbagliato->giusto": c_,
            "McNemar_p": mcnemar_exact(b_, c_)}


# ------------------------------------------------------------------------------------------------ scelta singola
def single() -> pd.DataFrame:
    s = pd.read_pickle(OUT / "single.pkl")
    old = s[s.src.eq("S_old") & s["query"].isin(["medium", "see_en"])].copy()
    new = s[s.src.eq("S_la2") & s["query"].isin(["medium", "see_en"])].copy()
    old = old[old.run_id.ne("20261022-103201_s1_d1-omni-latest")]
    models = sorted(set(old.model) & set(new.model), key=ORDER.index)
    old = old[old.model.isin(models)]
    new = new[new.model.isin(models)]
    for d in (old, new):
        d["sel"] = d.selected_tool.map(rn)
        d["first"] = d.first_option.map(rn)
    key = ["model", "query", "tool_set", "index"]
    j = old.set_index(key).join(new.set_index(key), lsuffix="_old", rsuffix="_new", how="inner").reset_index()
    # verifica dell'appaiamento degli ordini
    j["same_pos"] = j.expected_position_old == j.expected_position_new
    j["same_first"] = j.first_old == j.first_new
    j["same_count"] = j.tools_count_old == j.tools_count_new
    j["chars_diff"] = j.tools_chars_old - j.tools_chars_new
    return old, new, j, models


def single_report() -> None:
    old, new, j, models = single()
    out("## Scelta singola")
    out(f"Modelli con run prima e dopo (stesso digest): {', '.join(models)}")
    out("qwen3.5:4b-q4_K_M non ha coppie: medium dopo il rename è fallita 50/50 (run scartato) e see_en non ha un run vecchio.")
    out()
    out("### Verifica dell'appaiamento (coppie con la stessa etichetta di set)")
    out("Solo coppie in cui entrambe le richieste hanno avuto risposta (una richiesta fallita non registra l'ordine).")
    v = j[~j.failed_old & ~j.failed_new].groupby(["query", "tool_set"]).agg(coppie=("same_pos", "size"), stessa_posizione=("same_pos", "mean"),
                                            stesso_primo=("same_first", "mean"), stessa_N=("same_count", "mean"),
                                            diff_chars=("chars_diff", "mean"))
    tbl(v.round(3))
    out("see_en, set da 10 tool: prima etichetta L1 (run ext), dopo L2 -> seed d'ordine diversi, nessuna coppia; "
        "set da 5 tool solo dopo. Le coppie di see_en sono quindi su 18, 25 e 36 tool.")
    # condizioni dei run confrontati
    out()
    out("### Condizioni dei run confrontati")
    cond = []
    for model in models:
        for q in ("medium", "see_en"):
            for lab, d in (("prima", old), ("dopo", new)):
                x = d[(d.model == model) & (d["query"] == q)]
                if x.empty:
                    continue
                cond.append({"model": model, "query": q, "run": lab, "run_id": x.run_id.iloc[0][:15],
                             "digest": x.digest.iloc[0], "n_rep": int(x.n_rep.iloc[0]), "order": x.order.iloc[0],
                             "tool_order": x.tool_order.iloc[0], "seed": x.seed.iloc[0], "num_ctx": x.num_ctx.iloc[0],
                             "timeout": x.request_timeout_s.iloc[0], "sel_only": x.selection_only.iloc[0],
                             "set": " ".join(sorted(x.tool_set.unique())), "righe": len(x), "fallite": int(x.failed.sum())})
    tbl(pd.DataFrame(cond).set_index(["model", "query", "run"]))
    out()
    # ------------------------------------------------ esiti appaiati
    # see_en L1: 10 tool prima, 5 dopo (stessa etichetta, set diversi): non sono coppie
    j = j[j.same_count]
    ok = j[~j.failed_old & ~j.failed_new]
    out(f"Coppie totali {len(j)}, con una delle due richieste fallita {len(j) - len(ok)} (escluse).")
    rows = []
    for (model, q), d in ok.groupby(["model", "query"]):
        r = {"model": model, "query": q, **pair_stats(d)}
        if d.is_s1_old.iloc[0]:
            dp = (d.p_accepted_new - d.p_accepted_old).to_numpy()
            lo, hi = boot_ci(dp)
            r["S1_delta_p_accepted"] = f"{dp.mean():+.3f} [{lo:+.3f}, {hi:+.3f}]"
        rows.append(r)
    res = pd.DataFrame(rows).set_index(["model", "query"])
    res = res.loc[[i for m in ORDER for i in res.index if i[0] == m]]
    from statsmodels.stats.multitest import multipletests
    res["p_Holm"] = multipletests(res.McNemar_p, method="holm")[1]
    res["p_BH"] = multipletests(res.McNemar_p, method="fdr_bh")[1]
    out("### Esito appaiato (pass = sceglie il tool di percezione), richieste con risposta")
    out(f"Correzione per {len(res)} confronti (modello x query): Holm e Benjamini-Hochberg.")
    tbl(res.round(2))
    res.to_csv(OUT / "q4_single_coppie.csv")
    # confronto non appaiato per riga intera (tutti i set e tutte le ripetizioni)
    out()
    out("### Confronto non appaiato (tutte le richieste con risposta, ogni run per intero)")
    un = []
    for model in models:
        for q in ("medium", "see_en"):
            o = old[(old.model == model) & (old["query"] == q) & ~old.failed]
            n = new[(new.model == model) & (new["query"] == q) & ~new.failed]
            if o.empty or n.empty:
                continue
            # stessi N: per see_en il vecchio non ha 5 tool
            n2 = n[n.tools_count.isin(o.tools_count.unique())]
            un.append({"model": model, "query": q, "prima_n": len(o), "prima_%": 100 * o.passed.mean(),
                       "dopo_n(stessi N)": len(n2), "dopo_%": 100 * n2.passed.mean(),
                       "diff_punti": 100 * (n2.passed.mean() - o.passed.mean())})
    tbl(pd.DataFrame(un).set_index(["model", "query"]).round(1))
    # scelte prima e dopo
    out()
    out("### Cosa scelgono (richieste con risposta, coppie): prima -> dopo, conteggi")
    for (model, q), d in ok.groupby(["model", "query"]):
        o = d.sel_old.replace("", "(nessuno)").value_counts()
        n = d.sel_new.replace("", "(nessuno)").value_counts()
        both = pd.concat([o.rename("prima"), n.rename("dopo")], axis=1).fillna(0).astype(int)
        out(f"{model} / {q}: " + "; ".join(f"{k} {r.prima}->{r.dopo}" for k, r in both.iterrows()))
    # aggregato per backend
    out()
    out("### Aggregato per backend (coppie, richieste con risposta)")
    agg = []
    for be, d in ok.groupby("is_s1_old"):
        agg.append({"backend": "S1" if be else "LLM", **pair_stats(d)})
    tbl(pd.DataFrame(agg).set_index("backend").round(2))
    # sensibilità: timeout 120 s -> 300 s
    out()
    out("### Sensibilità al timeout (prima 120 s per qwen3.5, nemotron, lfm2.5; dopo 300 s)")
    sens = []
    for model in models:
        o_to = old[old.model == model].request_timeout_s.iloc[0]
        n_to = new[new.model == model].request_timeout_s.iloc[0]
        x = new[(new.model == model) & ~new.failed]
        slow = int((x.decision_s > 120).sum())
        sens.append({"model": model, "timeout_prima": o_to, "timeout_dopo": n_to,
                     "risposte_dopo_oltre_120s": slow, "su": len(x)})
    tbl(pd.DataFrame(sens).set_index("model"))
    return ok


# ------------------------------------------------------------------------------------------------ MultiStep
def plan_sig(text: str) -> str:
    return json.dumps([(rn(st["tool"]), st.get("arguments")) for st in json.loads(text or "[]")], sort_keys=True)


def multi_report() -> None:
    m = pd.read_pickle(OUT / "multi.pkl")
    old = m[m.src.eq("M_old") & m["query"].isin(TARGET_MS + CONTROL_MS)].copy()
    new = m[m.src.eq("M_la") & m["query"].isin(TARGET_MS + CONTROL_MS)].copy()
    models = sorted(set(old.model) & set(new.model), key=ORDER.index)
    out()
    out("## MultiStep")
    out(f"Modelli con run prima e dopo (stesso digest): {', '.join(models)}. nemotron e lfm2.5 hanno solo il run dopo.")
    for d in (old, new):
        d["first"] = d.first_option.map(rn)
        d["sig"] = d.steps_json.map(plan_sig)
        d["role"] = np.where(d["query"].isin(TARGET_MS), "con il tool", "controllo")
    key = ["model", "query", "tool_set", "index"]
    j = old.set_index(key).join(new.set_index(key), lsuffix="_old", rsuffix="_new", how="inner").reset_index()
    j = j[j.model.isin(models)]
    j["same_first"] = j.first_old == j.first_new
    j["same_count"] = j.tools_count_old == j.tools_count_new
    out("### Verifica dell'appaiamento (coppie con risposta da entrambe le parti)")
    tbl(j[~j.failed_old & ~j.failed_new].groupby("tool_set").agg(coppie=("same_first", "size"), stesso_primo=("same_first", "mean"),
                                  stessa_N=("same_count", "mean")).round(3))
    jp = j[j.tool_set.ne("L1")]
    ok = jp[~jp.failed_old & ~jp.failed_new]
    out(f"Coppie L2-all: {len(jp)}, con una richiesta fallita {len(jp) - len(ok)} (escluse). L1 escluso: 7 tool prima, 5 dopo.")
    out()
    # condizioni
    cond = []
    for model in models:
        for lab, d in (("prima", old), ("dopo", new)):
            x = d[d.model == model]
            cond.append({"model": model, "run": lab, "run_id": x.run_id.iloc[0][:15], "digest": x.digest.iloc[0],
                         "n_rep": int(x.n_rep.iloc[0]), "timeout": x.request_timeout_s.iloc[0], "num_ctx": x.num_ctx.iloc[0],
                         "set": " ".join(f"{a}:{int(b)}" for a, b in sorted(set(zip(x.tool_set, x.tools_count)))),
                         "righe(5 query)": len(x), "fallite": int(x.failed.sum())})
    out("### Condizioni dei run confrontati")
    tbl(pd.DataFrame(cond).set_index(["model", "run"]))
    rows = []
    for (model, role), d in ok.groupby(["model", "role_old"]):
        ps = pair_stats(d)
        pf = pair_stats(d, "first_ok_b_old", "first_ok_b_new")
        rows.append({"model": model, "query": role, "coppie": ps["coppie"],
                     "piano_prima_%": ps["prima_%"], "piano_dopo_%": ps["dopo_%"], "piano_diff": ps["diff_punti"],
                     "IC_piano": ps["IC95_coppie"], "McNemar_piano": ps["McNemar_p"],
                     "primo_prima_%": pf["prima_%"], "primo_dopo_%": pf["dopo_%"], "primo_diff": pf["diff_punti"],
                     "McNemar_primo": pf["McNemar_p"], "stesso_piano_%": 100 * (d.sig_old == d.sig_new).mean()})
    res = pd.DataFrame(rows).set_index(["model", "query"])
    res = res.loc[[i for mm in ORDER for i in res.index if i[0] == mm]]
    out("### Esito appaiato per modello e tipo di query")
    tbl(res.round(2))
    res.to_csv(OUT / "q4_multi_coppie.csv")
    # differenza nelle differenze, con bootstrap stratificato per query
    out()
    out("### Differenza nelle differenze (con il tool - controllo), punti percentuali, IC bootstrap sulle coppie "
        "stratificato per query (condizionato a queste 5 query)")
    rng = np.random.default_rng(RNG_SEED)
    dd = []
    for model, d in ok.groupby("model"):
        d = d.assign(dp=d.passed_new.astype(int) - d.passed_old.astype(int),
                     df=d.first_ok_b_new.astype(int) - d.first_ok_b_old.astype(int))
        groups = {q: g for q, g in d.groupby("query")}

        def did(frame, col):
            t = frame[frame.role_old.eq("con il tool")].groupby("query")[col].mean().mean()
            c = frame[frame.role_old.eq("controllo")].groupby("query")[col].mean().mean()
            return t - c, t, c

        est, t_, c_ = did(d, "dp")
        estf, tf, cf = did(d, "df")
        boots, bootsf = [], []
        for _ in range(B):
            sample = pd.concat([g.iloc[rng.integers(0, len(g), len(g))] for g in groups.values()])
            boots.append(did(sample, "dp")[0])
            bootsf.append(did(sample, "df")[0])
        dd.append({"model": model, "delta_con_tool": 100 * t_, "delta_controllo": 100 * c_, "DiD_piano": 100 * est,
                   "IC_DiD_piano": f"[{100*np.percentile(boots, 2.5):.0f}, {100*np.percentile(boots, 97.5):.0f}]",
                   "delta_primo_con_tool": 100 * tf, "delta_primo_controllo": 100 * cf, "DiD_primo": 100 * estf,
                   "IC_DiD_primo": f"[{100*np.percentile(bootsf, 2.5):.0f}, {100*np.percentile(bootsf, 97.5):.0f}]"})
    did_t = pd.DataFrame(dd).set_index("model")
    tbl(did_t.loc[[x for x in ORDER if x in did_t.index]].round(1))
    did_t.to_csv(OUT / "q4_multi_did.csv")
    # per query
    out()
    out("### Per query (coppie, piano giusto %)")
    pq = ok.groupby(["model", "query"]).agg(prima=("passed_old", "mean"), dopo=("passed_new", "mean"),
                                           coppie=("passed_old", "size"))
    pq[["prima", "dopo"]] *= 100
    tbl(pq.loc[[i for mm in ORDER for i in pq.index if i[0] == mm]].round(0))
    # DiD per backend: media sui modelli, bootstrap delle coppie dentro ogni strato modello x query
    out()
    out("### Differenza nelle differenze per backend (media sui modelli), IC bootstrap stratificato modello x query")
    for be, d in ok.groupby("is_s1_old"):
        d = d.assign(dp=d.passed_new.astype(int) - d.passed_old.astype(int))
        strata = [g for _, g in d.groupby(["model", "query"])]

        def did_all(frame):
            vals = []
            for _, g in frame.groupby("model"):
                tt = g[g.role_old.eq("con il tool")].groupby("query").dp.mean().mean()
                cc = g[g.role_old.eq("controllo")].groupby("query").dp.mean().mean()
                vals.append((tt - cc, tt, cc))
            return np.mean([v[0] for v in vals]), np.mean([v[1] for v in vals]), np.mean([v[2] for v in vals])

        est, tt, cc = did_all(d)
        boots = [did_all(pd.concat([g.iloc[rng.integers(0, len(g), len(g))] for g in strata]))[0] for _ in range(B)]
        out(f"{'S1' if be else 'LLM'} (k={d.model.nunique()} modelli, {len(d)} coppie): delta con il tool {100*tt:+.1f} punti, "
            f"delta controllo {100*cc:+.1f}, DiD {100*est:+.1f} [{100*np.percentile(boots, 2.5):.0f}, "
            f"{100*np.percentile(boots, 97.5):.0f}]")
    # L1, non appaiato
    out()
    out("### L1 (non appaiabile: 7 tool prima, 5 dopo), piano giusto % sulle risposte")
    l1o = old[old.tool_set.eq("L1") & ~old.failed].groupby(["model", "role"]).passed.mean() * 100
    l1n = new[new.tool_set.eq("L1") & ~new.failed].groupby(["model", "role"]).passed.mean() * 100
    tbl(pd.concat([l1o.rename("prima(7 tool)"), l1n.rename("dopo(5 tool)")], axis=1).round(0))
    # come cambiano i piani sulle query con il tool
    out()
    out("### Piani più frequenti sulle query con il tool, prima -> dopo (coppie)")
    for (model, q), d in ok[ok.role_old.eq("con il tool")].groupby(["model", "query"]):
        po = d.selected_tool_old.map(rn).value_counts().head(3)
        pn = d.selected_tool_new.value_counts().head(3)
        out(f"{model} / {q}: prima {dict(po)} | dopo {dict(pn)}")


def main() -> None:
    out("# Domanda 4: rename get_zed_object_labels -> look_around (generato da 07_rename.py)")
    out()
    single_report()
    multi_report()
    (OUT / "q4.md").write_text("\n".join(lines))
    print("\n".join(lines))


if __name__ == "__main__":
    main()
