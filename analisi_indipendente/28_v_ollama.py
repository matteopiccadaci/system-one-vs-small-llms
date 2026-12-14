"""Verifica dell'aggiornamento di Ollama (0.40.9 -> 0.40.21): stessi stimoli della campagna R, cella per cella.

Dati nuovi: Benchmark/runs_verificaOllama/ (piano MCP/ollama-mcp-client/deploy/verifica_ollama.plan: ancora tev1:0.8b,
granite4:350m su tutti i blocchi LLM, d3:2b su tutti i blocchi S1, ancora). Dati vecchi: la campagna R (tentativo
finale di ogni passo). Una cella = stesso blocco, frase, set (con la variante) e ripetizione; si confrontano solo le
celle con lo stesso stimolo (stessa posizione del tool giusto e stesso primo tool; in R3 stesso order_hash).

Criteri fissati l'11/12, prima dei dati:
- System One (deterministico): scelta uguale in almeno il 99% delle celle = nessuna differenza; ogni cella cambiata è
  elencata. Più del 5% di celle cambiate = differenza grande.
- LLM: (a) prompt: il numero di token contati da Ollama (selection_input_tokens in scelta singola, input_tokens in R3)
  è identico in tutte le celle = il modello vede lo stesso testo; altrimenti il testo dei tool è cambiato e lo si
  dichiara. (b) pass per blocco, McNemar esatto sulle celle con risposta in entrambe: p < 0,05 o differenza > 10 punti
  = differenza grande in quel blocco. (c) fallite e tempo di decisione: descrittivi.
Opzione --nuovo DIR per puntare a un'altra cartella (con la campagna R stessa il risultato deve essere tutto uguale).

Uscita: out/r/v_ollama.md
"""

from __future__ import annotations

import argparse
import importlib.util
import warnings
from pathlib import Path

import numpy as np
import pandas as pd

import ai_r
from ai_lib import BENCH
from ai_stats import gmean, mcnemar_exact

warnings.filterwarnings("ignore")
HERE = Path(__file__).resolve().parent
lines: list[str] = []
NEW_DEFAULT = BENCH / "runs_verificaOllama"


def _mod(name: str):
    spec = importlib.util.spec_from_file_location(name.split("_", 1)[1], HERE / f"{name}.py")
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


rc = _mod("20_r_carica")


def out(t: str = "") -> None:
    lines.append(t)


def tbl(df: pd.DataFrame) -> None:
    out("```")
    out(df.to_string())
    out("```")


def load(camp: Path) -> tuple[pd.DataFrame, pd.DataFrame]:
    """Tentativo finale di ogni passo della cartella `camp` (stessa struttura della campagna R)."""
    old_camp, old_dati = ai_r.CAMP, ai_r.DATI
    ai_r.CAMP, ai_r.DATI = camp, camp / "dati"
    try:
        singles, multis = [], []
        for s in ai_r.final_steps():
            df = rc.load_step(s, "multi" if s.block == "R3" else "single")
            if df is not None:
                (multis if s.block == "R3" else singles).append(df)
    finally:
        ai_r.CAMP, ai_r.DATI = old_camp, old_dati
    a = pd.concat(singles, ignore_index=True) if singles else pd.DataFrame()
    m = pd.concat(multis, ignore_index=True) if multis else pd.DataFrame()
    if len(a):
        a["choice"] = a.selected_tool.fillna("") + "|" + a.arguments.fillna("").astype(str)
        a["tokens"] = a.selection_input_tokens
        a["after_failure"] = rc.t1.after_failure(a)
        lat = a.latency_ms / 1000
        a["decision_s"] = np.where(a.is_s1, (lat - a.tool_s.fillna(0.0)).where(~a.after_failure),
                                   a.selection_s - a.load_s.fillna(0.0))
        a.loc[a.failed, "decision_s"] = np.nan
    if len(m):
        m["choice"] = m.steps_json.fillna("").astype(str)
        m["tokens"] = m.input_tokens
        m["expected_position"] = 0
        m["first_option"] = m.order_hash
    return a, m


def compare(old: pd.DataFrame, new: pd.DataFrame, key: list[str]) -> pd.DataFrame:
    cols = ["passed", "failed", "choice", "tokens", "decision_s", "expected_position", "first_option", "is_s1", "item"]
    j = old.set_index(["model"] + key)[cols].join(new.set_index(["model"] + key)[cols], lsuffix="_v", rsuffix="_n",
                                                    how="inner").reset_index()
    # celle senza tool giusto (expected_position vuoto) e richieste fallite (first_option vuoto): vuoto = vuoto
    j["same_stim"] = (j.expected_position_v.fillna(-1) == j.expected_position_n.fillna(-1)) & \
        (j.first_option_v.fillna("").astype(str) == j.first_option_n.fillna("").astype(str))
    # le ancore nuove (inizio e fine) restano separate
    j["block"] = np.where(j.block.eq("anchor"), "anchor " + j.item_n.str[:2], j.block)
    j["both"] = ~j.failed_v.astype(bool) & ~j.failed_n.astype(bool)
    return j


def summary(j: pd.DataFrame) -> pd.DataFrame:
    rows = []
    for (model, block), d in j.groupby(["model", "block"]):
        s = d[d.same_stim]
        b = s[s.both]
        n10 = int((b.passed_v & ~b.passed_n).sum())
        n01 = int((~b.passed_v & b.passed_n).sum())
        tok = b[b.tokens_v.notna() & b.tokens_n.notna()]
        ratio = (b.decision_s_n / b.decision_s_v).replace([np.inf, -np.inf], np.nan).dropna()
        rows.append({
            "model": model, "blocco": block, "celle": len(d), "stesso_stimolo": len(s), "con_risposta_entrambe": len(b),
            "stessa_scelta_%": round(100 * (b.choice_v == b.choice_n).mean(), 1) if len(b) else np.nan,
            "pass_vecchio_%": round(100 * b.passed_v.mean(), 1) if len(b) else np.nan,
            "pass_nuovo_%": round(100 * b.passed_n.mean(), 1) if len(b) else np.nan,
            "discordanti_v/n": f"{n10}/{n01}", "McNemar_p": round(mcnemar_exact(n10, n01), 4),
            "token_uguali_%": round(100 * (tok.tokens_v == tok.tokens_n).mean(), 1) if len(tok) else np.nan,
            "token_diff_mediana": float((tok.tokens_n - tok.tokens_v).median()) if len(tok) else np.nan,
            "fallite_vecchio_%": round(100 * d.failed_v.mean(), 1), "fallite_nuovo_%": round(100 * d.failed_n.mean(), 1),
            "tempo_nuovo/vecchio": round(gmean(ratio), 2) if len(ratio) else np.nan,
        })
    return pd.DataFrame(rows).set_index(["model", "blocco"])


def verdict(t: pd.DataFrame, j: pd.DataFrame) -> None:
    out("## Giudizio secondo i criteri fissati prima")
    for (model, block), r in t.iterrows():
        s1 = bool(j[(j.model == model) & (j.block == block)].is_s1_v.iloc[0])
        if not r["con_risposta_entrambe"]:
            out(f"- {model} {block}: nessuna cella con risposta in entrambe le versioni, nessun dato confrontabile")
            continue
        if s1:
            ch = 100 - r["stessa_scelta_%"]
            lab = "nessuna differenza" if ch <= 1 else ("differenza grande" if ch > 5 else "differenza piccola")
            out(f"- {model} {block} (System One): {ch:.1f}% di celle con scelta diversa -> {lab}")
        else:
            prompt = "prompt identico" if r["token_uguali_%"] == 100 else \
                f"PROMPT CAMBIATO ({r['token_uguali_%']}% di celle con gli stessi token, +{r['token_diff_mediana']:.0f} token di mediana)"
            d = r["pass_nuovo_%"] - r["pass_vecchio_%"]
            big = r["McNemar_p"] < 0.05 or abs(d) > 10
            out(f"- {model} {block} (LLM): {prompt}; pass {r['pass_vecchio_%']} -> {r['pass_nuovo_%']} ({d:+.1f} punti, "
                f"McNemar p = {r['McNemar_p']}) -> {'differenza grande' if big else 'nessuna differenza grande'}")
    out()


def main(argv: list[str] | None = None) -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--nuovo", type=Path, default=NEW_DEFAULT)
    args = ap.parse_args(argv)
    a_old, m_old = load(ai_r.CAMP)
    a_new, m_new = load(args.nuovo)
    out("# Verifica dell'aggiornamento di Ollama: stessi stimoli, campagna R contro dati nuovi (generato da 28_v_ollama.py)")
    out()
    out(f"Dati nuovi: `{args.nuovo}`. Modelli: {', '.join(sorted(set(a_new.model) | set(m_new.model)))}.")
    vers = sorted({str(rc.t1.run_info(p.parent)["ollama"]) for p in (args.nuovo / "dati").rglob("run.json")})
    out(f"Versione di Ollama nei run nuovi (run.json): {', '.join(vers) or 'nessun run'}.")
    out()
    parts = []
    if len(a_new):
        # l'ancora vecchia: tutte e 5 le ancore sono identiche (r_validita.md), si usa la prima
        ao = a_old[(a_old.block != "anchor") | a_old.item.str.startswith("01_")]
        an = a_new.copy()
        parts.append(compare(ao, an, ["block", "query", "tool_set", "index"]))
    if len(m_new):
        parts.append(compare(m_old, m_new, ["block", "query", "tool_set", "index"]))
    j = pd.concat(parts, ignore_index=True)
    t = summary(j)
    tbl(t)
    out()
    verdict(t, j)
    out("## System One: celle con scelta diversa (al massimo 30)")
    s = j[j.is_s1_v.astype(bool) & j.same_stim & j.both & (j.choice_v != j.choice_n)]
    if len(s):
        tbl(s[["model", "block", "query", "tool_set", "index", "choice_v", "choice_n"]].head(30).set_index("model"))
    else:
        out("Nessuna.")
    out()
    out("## LLM: token del prompt per blocco e set (mediana, vecchio -> nuovo)")
    llm = j[~j.is_s1_v.astype(bool) & j.both]
    if len(llm):
        llm = llm.assign(set=llm.tool_set.str.split("~").str[0])
        tbl(llm.groupby(["block", "set"]).agg(vecchio=("tokens_v", "median"), nuovo=("tokens_n", "median")))
    (ai_r.OUT_R / "v_ollama.md").write_text("\n".join(lines))
    print("\n".join(lines))


if __name__ == "__main__":
    main()
