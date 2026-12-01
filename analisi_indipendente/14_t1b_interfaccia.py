"""T1-B: interfaccia del tool con le varianti mescolate nello stesso run (Benchmark/runs_t1b/, 26-27/11).

Piano fissato in REVISIONE.md §5 (T1-B) prima dei run:
- braccio nome: 8 frasi di percezione e 6 di controllo, ciascuna con `look_around` (nome nuovo) e con
  `get_zed_object_labels` (vecchio), stesso run, stesso ordine dei tool; System One -n 3, LLM -n 5; set L1 e all;
- braccio schema (solo LLM): 4 frasi go_to con lo schema del server e con l'enum;
- analisi: per modello, McNemar esatto sulle coppie (stessa frase, set e ripetizione) con correzione di Holm; poi il GLMM
  (in 15_t1_glmm.py). L'effetto del nome è quanto cambia sulle frasi di percezione rispetto ai controlli: qui, per
  modello, come differenza nelle differenze con IC bootstrap sulle frasi (unità = frase).
- due correttezze affiancate: solo il tool (`tool_ok`) e tool + argomento (`pass`);
- SLO per frase con IC esatti.
Holm: famiglia principale = i test del nome sulle frasi di percezione, uno per modello con dati; i controlli e lo schema
sono famiglie a parte (dichiarato in REPORT_T1.md). Le coppie con una richiesta fallita cadono e sono contate.

Uscite: out/t1b.md, out/t1b_nome_coppie.csv, out/t1b_schema_coppie.csv, out/t1b_slo_frase.csv
"""

from __future__ import annotations

import warnings

import numpy as np
import pandas as pd
from scipy import stats
from statsmodels.stats.multitest import multipletests

from ai_lib import OUT
from ai_stats import B, RNG_SEED, gmean, mcnemar_exact

warnings.filterwarnings("ignore")
lines: list[str] = []
ORDER = ["tev1:4b-q4_K_M", "d1:3b", "granite4:350m", "granite4:3b", "qwen3.5:0.8b-bf16", "lfm2.5-thinking:1.2b-bf16"]
NEW, OLD = "look_around", "get_zed_object_labels"
KEY = ["model", "query", "set", "index"]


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


def pairs(df: pd.DataFrame, a: str, b: str) -> pd.DataFrame:
    """Una riga per coppia (modello, frase, set, ripetizione) con le due varianti affiancate (_a, _b)."""
    cols = ["passed", "tool_only", "failed", "selected_tool", "error_class", "p_accepted", "target", "decision_s", "stype",
            "zed_on"]
    x = df[df.variant.eq(a)].set_index(KEY)[cols].add_suffix("_a")
    y = df[df.variant.eq(b)].set_index(KEY)[cols].add_suffix("_b")
    j = x.join(y, how="outer").reset_index()
    j["stype"] = j.stype_a.fillna(j.stype_b)
    j["both"] = (~j.failed_a.fillna(True).astype(bool)) & (~j.failed_b.fillna(True).astype(bool))
    return j


def mc(j: pd.DataFrame, col: str) -> dict:
    """b = giusto con a e sbagliato con b; c = sbagliato con a e giusto con b. Differenza = b% - a%."""
    j = j[j.both]
    xa = j[f"{col}_a"].astype(bool)
    xb = j[f"{col}_b"].astype(bool)
    n10 = int((xa & ~xb).sum())
    n01 = int((~xa & xb).sum())
    return {"coppie": len(j), "a_%": 100 * xa.mean() if len(j) else np.nan, "b_%": 100 * xb.mean() if len(j) else np.nan,
            "diff_punti": 100 * (xb.mean() - xa.mean()) if len(j) else np.nan, "a_giusto_b_sbagliato": n10,
            "a_sbagliato_b_giusto": n01, "McNemar_p": mcnemar_exact(n10, n01)}


def did(j: pd.DataFrame, col: str, b: int = B, seed: int = RNG_SEED) -> tuple[float, float, float, float, float]:
    """Differenza nelle differenze (percezione - controllo) con le frasi come unità: per ogni frase la differenza media
    b - a sulle sue coppie; IC bootstrap ricampionando le frasi dentro ciascun tipo."""
    j = j[j.both]
    d = (j[f"{col}_b"].astype(float) - j[f"{col}_a"].astype(float)).groupby([j.stype, j["query"]]).mean()
    p = d.xs("percezione").to_numpy() if "percezione" in d.index.get_level_values(0) else np.array([])
    c = d.xs("controllo").to_numpy() if "controllo" in d.index.get_level_values(0) else np.array([])
    if len(p) == 0 or len(c) == 0:
        return (np.nan,) * 5
    rng = np.random.default_rng(seed)
    bp = p[rng.integers(0, len(p), (b, len(p)))].mean(axis=1)
    bc = c[rng.integers(0, len(c), (b, len(c)))].mean(axis=1)
    est = bp - bc
    return (100 * p.mean(), 100 * c.mean(), 100 * (p.mean() - c.mean()), 100 * np.percentile(est, 2.5),
            100 * np.percentile(est, 97.5))


def holm(df: pd.DataFrame, col: str = "McNemar_p", name: str = "Holm") -> pd.DataFrame:
    ok = df[col].notna()
    df[name] = np.nan
    if ok.any():
        df.loc[ok, name] = multipletests(df.loc[ok, col], method="holm")[1]
    return df


def name_arm(b: pd.DataFrame) -> None:
    d = b[b.arm.eq("name")]
    j = pairs(d, OLD, NEW)  # a = nome vecchio, b = nome nuovo
    j.to_csv(OUT / "t1b_nome_coppie.csv", index=False)
    out("## Braccio nome: get_zed_object_labels (a, vecchio) contro look_around (b, nuovo)")
    out()
    out("Coppie = stessa frase, set e ripetizione, quindi stesso ordine dei tool (verificato in out/t1_integrita.md). "
        "Una coppia con una richiesta fallita cade.")
    out()
    cnt = j.groupby("model").agg(coppie=("both", "size"), con_risposta=("both", "sum"),
                                 fallita_vecchio=("failed_a", lambda s: int(s.fillna(True).sum())),
                                 fallita_nuovo=("failed_b", lambda s: int(s.fillna(True).sum())))
    tbl(cnt.loc[mo(cnt.index)])
    out()
    for col, lab in (("passed", "tool + argomento (pass)"), ("tool_only", "solo il tool")):
        out(f"### McNemar per modello, {lab}")
        rows = []
        for st in ("percezione", "controllo"):
            for model in mo(j.model.unique()):
                r = mc(j[(j.model == model) & (j.stype == st)], col)
                if r["coppie"] == 0:
                    continue
                rows.append({"tipo": st, "model": model, **r})
        t = pd.DataFrame(rows)
        t = pd.concat([holm(t[t.tipo.eq(st)].copy()) for st in ("percezione", "controllo")])
        tbl(t.set_index(["tipo", "model"]).round(3))
        out()
    out("### Differenza nelle differenze per modello (nuovo - vecchio, percezione - controllo), frasi come unità")
    rows = []
    for model in mo(j.model.unique()):
        for col in ("passed", "tool_only"):
            dp, dc, dd, lo, hi = did(j[j.model == model], col)
            rows.append({"model": model, "misura": col, "delta_percezione": dp, "delta_controllo": dc, "DiD": dd,
                         "IC95_frasi": f"[{lo:.0f}, {hi:.0f}]" if np.isfinite(lo) else ""})
    llm = j[~j.model.isin(["tev1:4b-q4_K_M", "d1:3b"])]
    for col in ("passed", "tool_only"):
        dp, dc, dd, lo, hi = did(llm, col)
        rows.append({"model": "LLM insieme (4)", "misura": col, "delta_percezione": dp, "delta_controllo": dc, "DiD": dd,
                     "IC95_frasi": f"[{lo:.0f}, {hi:.0f}]"})
    tbl(pd.DataFrame(rows).set_index(["model", "misura"]).round(1))
    out()
    out("### Sensibilità: solo le coppie con la ZED accesa in tutte e due le richieste (il protocollo vuole la ZED accesa)")
    out("Per gli LLM (`selection_only`) la ZED non entra nell'input; qui si controlla che l'effetto non dipenda dalle "
        "richieste fatte dopo che la ZED si è fermata.")
    zon = j[j.both & j.zed_on_a.eq(1) & j.zed_on_b.eq(1)]
    rows = []
    for model in mo(zon.model.unique()):
        jm = zon[zon.model == model]
        dp, dc, dd, lo, hi = did(jm, "passed")
        r = mc(jm[jm.stype == "percezione"], "passed")
        rows.append({"model": model, "coppie_ZED_accesa": len(jm), "percezione_vecchio_%": r["a_%"], "percezione_nuovo_%": r["b_%"],
                     "discordanti": f"{r['a_giusto_b_sbagliato']} / {r['a_sbagliato_b_giusto']}", "McNemar_p": r["McNemar_p"],
                     "DiD": dd, "IC95_frasi": f"[{lo:.0f}, {hi:.0f}]" if np.isfinite(lo) else ""})
    zl = zon[~zon.model.isin(["tev1:4b-q4_K_M", "d1:3b"])]
    dp, dc, dd, lo, hi = did(zl, "passed")
    rows.append({"model": "LLM insieme", "coppie_ZED_accesa": len(zl), "DiD": dd, "IC95_frasi": f"[{lo:.0f}, {hi:.0f}]"})
    tbl(pd.DataFrame(rows).set_index("model").round(3))
    out()
    out("### Pass per frase e variante (%; risposte)")
    t = d[~d.failed].groupby(["model", "stype", "query", "variant"]).passed.mean().unstack("variant") * 100
    t["diff"] = t[NEW] - t[OLD]
    t = t.reset_index()
    t["model"] = pd.Categorical(t["model"], mo(t["model"].unique()))
    tbl(t.sort_values(["model", "stype", "query"]).set_index(["model", "stype", "query"]).round(0))
    out()
    out("### Cosa scelgono sulle frasi di percezione (% delle risposte)")
    p = d[~d.failed & d.stype.eq("percezione")].copy()
    p["scelta"] = p.selected_tool.where(p.selected_tool.isin([NEW, "no_tool", "get_nodes", "get_topics", "get_node_details"]),
                                        "altro")
    p.loc[p.selected_tool.isna() | p.selected_tool.eq(""), "scelta"] = "nessun tool"
    t = p.groupby(["model", "variant", "scelta"]).size().unstack(fill_value=0)
    t = (t.div(t.sum(axis=1), axis=0) * 100).round(0)
    tbl(t)
    out("(La scelta è riportata al nome del server: `look_around` vuol dire il tool di percezione, in qualunque variante.)")
    out()
    out("Classi d'errore per variante (risposte)")
    e = d[~d.failed].groupby(["model", "variant", "error_class"]).size().unstack(fill_value=0)
    tbl(e)
    out()
    s1 = j[(j.model == "tev1:4b-q4_K_M") & j.both]
    if len(s1):
        dp = (s1.p_accepted_b - s1.p_accepted_a).groupby(s1.stype).agg(["mean", "size"])
        out("### System One (tev1:4b), probabilità del tool giusto (p_accepted), nuovo - vecchio, sulle coppie con risposta")
        tbl(dp.round(3))
        same = (s1.selected_tool_a == s1.selected_tool_b).mean()
        out(f"Stessa scelta con i due nomi nel {100 * same:.0f}% delle {len(s1)} coppie. System One è deterministico: "
            "ogni differenza in una coppia viene dal nome.")
        out()


def schema_arm(b: pd.DataFrame) -> None:
    d = b[b.arm.eq("schema")]
    j = pairs(d, "server", "enum")
    j.to_csv(OUT / "t1b_schema_coppie.csv", index=False)
    out("## Braccio schema: go_to_detected_object con lo schema del server (a) contro l'enum (b); solo LLM")
    out()
    for col, lab in (("passed", "tool + argomento (pass)"), ("tool_only", "solo il tool")):
        out(f"### McNemar per modello, {lab}")
        rows = [{"model": m, **mc(j[j.model == m], col)} for m in mo(j.model.unique())]
        t = holm(pd.DataFrame(rows))
        tbl(t.set_index("model").round(3))
        out()
    out("### Pass per frase e variante (%; risposte)")
    t = d[~d.failed].groupby(["model", "query", "variant"]).passed.mean().unstack("variant") * 100
    t["diff"] = t["enum"] - t["server"]
    tbl(t.round(0))
    out()
    out("### Argomento scritto quando il tool scelto è go_to_detected_object (conteggi)")
    g = d[~d.failed & d.selected_tool.eq("go_to_detected_object")].copy()
    g["target"] = g.target.replace("", "(vuoto)")
    t = g.groupby(["model", "query", "variant", "target"]).size().unstack(fill_value=0)
    keep = t.sum().sort_values(ascending=False).index[:10]
    tbl(t[keep])
    out()
    out("Scelte diverse da go_to_detected_object (conteggi per variante)")
    o = d[~d.failed & ~d.selected_tool.eq("go_to_detected_object")]
    tbl(o.groupby(["model", "variant"]).selected_tool.agg(lambda s: dict(s.fillna("(nessuno)").value_counts().head(4))).unstack())
    out()


def slo(b: pd.DataFrame) -> None:
    out("## SLO di NCA per frase (correttezza >= 95% contando le fallite, tempo di decisione medio <= 10 s)")
    out("n per frase e variante = 6 (System One) o 10 (LLM): 10/10 ha limite inferiore esatto 69%. Lo SLO di correttezza si "
        "può solo stimare; le righe per tipo di frase hanno n più grandi.")
    rows = []
    for (model, arm, variant, st, q), d in b.groupby(["model", "arm", "variant", "stype", "query"]):
        n, k = len(d), int((d.passed & ~d.failed).sum())
        lo, hi = cp(k, n)
        rows.append({"model": model, "braccio": arm, "variante": variant, "tipo": st, "frase": q, "n": n, "giusti": k,
                     "corr_%": 100 * k / n, "CP_low": 100 * lo, "CP_high": 100 * hi,
                     "solo_tool_%": 100 * int((d.tool_only & ~d.failed).sum()) / n,
                     "decisione_media_s": d.decision_s.mean(), "fallite": int(d.failed.sum())})
    pq = pd.DataFrame(rows)
    pq.to_csv(OUT / "t1b_slo_frase.csv", index=False)
    rows = []
    for (model, arm, variant, st), d in b.groupby(["model", "arm", "variant", "stype"]):
        n, k = len(d), int((d.passed & ~d.failed).sum())
        lo, hi = cp(k, n)
        q = pq[(pq.model == model) & (pq.braccio == arm) & (pq.variante == variant) & (pq.tipo == st)]
        mean_t = d.decision_s.mean()
        rows.append({"model": model, "braccio": arm, "variante": variant, "tipo": st, "n": n, "corr_%": round(100 * k / n, 1),
                     "IC_esatto": f"[{100*lo:.0f}, {100*hi:.0f}]",
                     "solo_tool_%": round(100 * int((d.tool_only & ~d.failed).sum()) / n, 1),
                     "decisione_media_s": round(mean_t, 1), "decisione_mediana_s": round(d.decision_s.median(), 1),
                     "frasi_SLO_stima": f"{int(((q['corr_%'] >= 95) & (q.decisione_media_s <= 10)).sum())}/{len(q)}"})
    t = pd.DataFrame(rows)
    t["model"] = pd.Categorical(t["model"], mo(t["model"].unique()))
    tbl(t.sort_values(["braccio", "model", "tipo", "variante"]).set_index(["braccio", "model", "tipo", "variante"]))
    out()


def s1_across_sessions(b: pd.DataFrame) -> None:
    """System One in T1-B contro gli stessi stimoli misurati in giorni precedenti.

    Il seme dell'ordine dipende solo da (seme, set senza variante, frase, ripetizione): le celle `all` (36 tool) di T1-B
    hanno lo stesso ordine dei run di ottobre (nome vecchio, runs/) e di novembre (nome nuovo, runs_look_around2/).
    Si confrontano solo le celle con stessa posizione del tool giusto e stesso primo tool. La scelta è riportata al nome
    del server prima del confronto (get_zed_object_labels -> look_around).
    """
    s = pd.read_pickle(OUT / "single.pkl")
    z = pd.read_csv(OUT / "zed_pause.csv")
    zed = dict(zip(z["run"], z["ZED"]))
    out("## System One tra sessioni diverse: stessi stimoli, stessa scelta?")
    out()
    out("Celle di T1-B con set da 36 tool confrontate con le stesse celle (frase, ripetizione, stesso ordine dei tool) dei "
        "run precedenti dello stesso modello. Il testo dei tool è lo stesso (stessa impronta `tools_fingerprint`).")
    rows = []
    for model in b[b.is_s1].model.unique():
        t = b[(b.model == model) & ~b.failed & b.set.eq("all")]
        for src, var, lab in (("S_old", OLD, "ottobre, nome vecchio"), ("S_la2", NEW, "novembre, nome nuovo")):
            o = s[(s.src == src) & (s.model == model) & ~s.failed & s.tools_count.eq(36)].copy()
            if not len(o) or not len(t):
                continue
            o["zed_prima"] = o.run_path.str.split("/").str[-1].str[:42].map(zed).fillna("?")
            o["scelta"] = o.selected_tool.replace({OLD: NEW})
            n = t[t.variant.eq(var)].assign(scelta=lambda d: d.selected_tool.replace({OLD: NEW}))
            j = n.merge(o, on=["query", "index"], suffixes=("_t1b", "_prima"))
            j = j[(j.expected_position_t1b == j.expected_position_prima) & (j.first_option_t1b == j.first_option_prima)]
            if not len(j):
                continue
            same_fp = (j.tools_fingerprint_t1b == j.tools_fingerprint_prima).mean()
            dp = (j.p_accepted_t1b - j.p_accepted_prima).abs()
            rows.append({"model": model, "confronto": lab, "celle": len(j), "stessa_scelta": int((j.scelta_t1b == j.scelta_prima).sum()),
                         "stessa_impronta_tool_%": round(100 * same_fp), "ZED_prima": ", ".join(sorted(j.zed_prima.unique())),
                         "ZED_T1B": "spenta" if (j["zed_on"] == 0).all() else "mista/accesa",
                         "diff_p_accepted_mediana": round(float(dp.median()), 4), "diff_p_accepted_max": round(float(dp.max()), 4)})
    if rows:
        tbl(pd.DataFrame(rows).set_index(["model", "confronto"]))
        out("Le scelte si ripetono; le probabilità no, del tutto: possono spostarsi di qualche centesimo anche tra due "
            "sessioni con la ZED spenta, quindi non per la ZED. Una scelta vicina alla soglia potrebbe cambiare.")
    out()


def main() -> None:
    b = pd.read_pickle(OUT / "t1b.pkl")
    out("# T1-B: interfaccia del tool, varianti mescolate nello stesso run (generato da 14_t1b_interfaccia.py)")
    out()
    out("## Stato dei dati")
    st = b.groupby(["arm", "model"]).agg(richieste=("failed", "size"), fallite=("failed", "sum"),
                                         ZED_accesa_pct=("zed_on", lambda s: round(100 * s.mean()))).reset_index()
    tbl(st.set_index(["arm", "model"]))
    out("d1:3b: nessuna risposta (168/168 fallite, `llama-server process has terminated`, ZED accesa per tutto il run). "
        "tev1:4b: le prime 102 richieste fallite allo stesso modo, le ultime 66 riuscite dopo che la ZED si è fermata "
        "(out/t1_integrita.md). Il braccio System One poggia quindi su 66 risposte di un solo modello, a ZED spenta.")
    out()
    name_arm(b)
    s1_across_sessions(b)
    schema_arm(b)
    slo(b)
    out("## Tempi di decisione per variante (mediana sulle frasi delle mediane, s; risposte)")
    ok = b[~b.failed]
    t = ok.groupby(["arm", "model", "variant", "query"]).decision_s.median().groupby(["arm", "model", "variant"]).apply(gmean)
    tbl(t.unstack("variant").round(2))
    out()
    out("Richieste fallite per variante")
    tbl(b.groupby(["arm", "model", "variant"]).failed.sum().unstack())
    (OUT / "t1b.md").write_text("\n".join(lines))
    print("\n".join(lines))


if __name__ == "__main__":
    main()
