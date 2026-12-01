"""Domanda 1: integrità dei dati. Scrive out/integrita.md e alcune tabelle CSV.

Controlli:
  - completezza dei run (righe attese da run.json vs righe nei CSV), run vuoti, run duplicati;
  - righe doppie o rotte (da 01_inventario.py);
  - stesse condizioni tra i run confrontati (digest, n, seed, ordine, num_ctx, selection_only, timeout, prompt, set);
  - il rename come unica differenza (composizione dei set, lunghezza delle descrizioni, ordini dei tool appaiati);
  - riproducibilità di System One tra run identici;
  - motivi dei fallimenti.
"""

from __future__ import annotations

import json
from collections import Counter

import pandas as pd

from ai_lib import BENCH, MSP, NEW_NAME, OLD_NAME, OUT, load_json

pd.set_option("display.width", 250)
pd.set_option("display.max_columns", 50)
pd.set_option("display.max_colwidth", 80)

lines: list[str] = []


def out(text: str = "") -> None:
    lines.append(text)


def table(df: pd.DataFrame) -> None:
    out("```")
    out(df.to_string())
    out("```")


def fail_reason(err: str) -> str:
    err = err or ""
    if "timed out" in err:
        return "timeout"
    if "XML syntax" in err:
        return "xml_tool_call"
    if "unexpectedly stopped" in err:
        return "runner_stopped"
    if "process has terminated" in err:
        return "server_terminated"
    if "error was encountered" in err:
        return "runner_error_eof"
    if "not found" in err:
        return "model_not_found"
    return "altro"


def main() -> None:
    s = pd.read_pickle(OUT / "single.pkl")
    m = pd.read_pickle(OUT / "multi.pkl")
    inv = pd.read_csv(OUT / "inventario_run.csv")
    files = pd.read_csv(OUT / "inventario_file.csv")

    out("# Integrità dei dati (generato da 03_integrita.py)")
    out()
    # ---------------------------------------------------------------- completezza
    out("## Completezza dei run")
    inv = inv[inv.backend.notna()].copy()
    inv["short"] = inv["run"].str.replace(r"^.*/", "", regex=True)
    inv["mancano"] = inv["schedule_req"] - inv["rows_in_csv"]
    bad = inv[(inv["completed"] != True) | (inv["mancano"] != 0)]  # noqa: E712
    table(bad[["dir", "short", "model", "completed", "schedule_req", "rows_in_csv", "requests", "mancano"]])
    out()
    out("## File con righe rotte, NUL, header ripetuti o chiavi doppie")
    f = files[~files.file.str.endswith("models.csv")]
    badf = f[(f.bad_rows > 0) | (f.nul_bytes > 0) | (~f.ends_with_newline) | (f.dup_keys > 0) | (f.repeated_headers > 0)]
    badf = badf.assign(run=badf.run.str.replace(r"^.*/", "", regex=True))
    table(badf[["dir", "run", "file", "rows", "bad_rows", "nul_bytes", "ends_with_newline", "dup_keys"]])
    out()

    # ---------------------------------------------------------------- run doppi
    out("## Run con lo stesso modello (digest), le stesse query e gli stessi set nella stessa cartella")
    inv["qkey"] = inv["queries"].astype(str)
    inv["setkey"] = inv["sets"].astype(str)
    g = inv[inv.rows_in_csv > 0].groupby(["dir", "digest", "qkey", "setkey", "schema_variant"], dropna=False)
    dups = g.filter(lambda d: len(d) > 1)
    table(dups[["dir", "short", "model", "digest", "rows_in_csv", "completed"]].assign(
        qkey=dups.qkey.str[:30]))
    out()

    # ---------------------------------------------------------------- tag diversi stesso digest / stesso tag digest diversi
    out("## Tag e digest")
    tg = inv[inv.rows_in_csv > 0].groupby(["model", "digest"]).agg(
        run=("short", "count"), dir=("dir", lambda x: " ".join(sorted(set(x)))), size=("size_bytes", "first"))
    table(tg)
    out()

    # ---------------------------------------------------------------- ordini condivisi tra modelli
    out("## Gli ordini dei tool sono gli stessi tra modelli? (stessa query, set e indice -> stesso order_hash)")
    main_s = s[s.src.isin(["S_old"])]
    oh = main_s[main_s.order_hash.ne("")].groupby(["query", "tool_set", "index"]).order_hash.nunique()
    out(f"S_old: celle (query, set, indice) = {len(oh)}, con più di un order_hash = {(oh > 1).sum()}")
    oh2 = m[m.src.eq("M_old") & m.order_hash.ne("")].groupby(["query", "tool_set", "index"]).order_hash.nunique()
    out(f"M_old: celle = {len(oh2)}, con più di un order_hash = {(oh2 > 1).sum()}")
    out()

    # ---------------------------------------------------------------- determinismo di System One
    out("## Determinismo e riproducibilità di System One")
    det = inv[inv.determinism.notna() & inv.determinism.ne("")][["dir", "short", "model", "determinism"]]
    table(det)
    # d1-omni:latest simple due volte
    om = s[(s.src == "S_old") & (s.model == "d1-omni:latest") & (s["query"] == "simple")]
    runs = sorted(om.run_id.unique())
    if len(runs) == 2:
        a = om[om.run_id == runs[0]].set_index(["tool_set", "index"])
        b = om[om.run_id == runs[1]].set_index(["tool_set", "index"])
        j = a.join(b, lsuffix="_a", rsuffix="_b", how="inner")
        same_order = (j.order_hash_a == j.order_hash_b).mean()
        same_choice = (j.selected_tool_a == j.selected_tool_b).mean()
        dconf = (j.confidence_a - j.confidence_b).abs().max()
        out(f"d1-omni:latest, query simple, run {runs[0]} vs {runs[1]}: coppie {len(j)}, stesso ordine {same_order:.0%}, "
            f"stessa scelta {same_choice:.0%}, differenza massima di confidenza {dconf:.4f}")
    # MultiStep tev1:0.8b doppione
    sc = m[(m.model == "tev1:0.8b-bf16") & m.src.isin(["M_la", "M_la_scart"])]
    runs = sorted(sc.run_id.unique())
    if len(runs) == 2:
        a = sc[sc.run_id == runs[0]].set_index(["query", "tool_set", "index"])
        b = sc[sc.run_id == runs[1]].set_index(["query", "tool_set", "index"])
        j = a.join(b, lsuffix="_a", rsuffix="_b", how="inner")

        def plan_sig(text: str) -> str:  # tool e argomenti, senza tempi e confidenze
            return json.dumps([(st["tool"], st.get("arguments")) for st in json.loads(text or "[]")], sort_keys=True)

        same_plan = (j.steps_json_a.map(plan_sig) == j.steps_json_b.map(plan_sig)).mean()
        out(f"MultiStep tev1:0.8b-bf16, {runs[0]} vs {runs[1]}: coppie {len(j)}, stesso ordine "
            f"{(j.order_hash_a == j.order_hash_b).mean():.0%}, stesso piano (tool e argomenti) {same_plan:.0%}, "
            f"stesso esito {(j.passed_a == j.passed_b).mean():.0%}")
    out()

    # ---------------------------------------------------------------- fallimenti
    out("## Richieste fallite per run e motivo")
    for name, df in (("scelta singola", s), ("MultiStep", m)):
        fl = df[df.failed].copy()
        fl["motivo"] = fl.error.map(fail_reason)
        t = fl.groupby(["src", "model", "motivo"]).size().unstack(fill_value=0)
        tot = df.groupby(["src", "model"]).size().rename("righe")
        t = t.join(tot, how="left")
        out(f"### {name}")
        table(t)
    out()
    (OUT / "integrita.md").write_text("\n".join(lines))
    print("\n".join(lines))


if __name__ == "__main__":
    main()
