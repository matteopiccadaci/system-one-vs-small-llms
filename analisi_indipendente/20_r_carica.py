"""Campagna R: una riga per richiesta, solo il tentativo finale di ogni passo, con condizioni e cause dei fallimenti.

Blocchi (PIANO_RIVALUTAZIONE §4): R2 = i tre intenti di NCA, R1 = scelta singola ext, R4 = nome del tool, R5 = schema
di go_to (solo LLM), R3 = MultiStep; `anchor` = tev1:0.8b, medium e see_en, 5 volte.

Tempo di decisione come in 12_t1_carica.py: scelta singola, System One = latency - tool_s (la richiesta dopo una fallita
esce dai tempi: contiene il ricaricamento); LLM = selection_s - load_s. MultiStep = latency - load_s.
ZED per richiesta: potenza e GPU nella pausa prima della richiesta (12_t1_carica.zed_per_request); in più lo stato
registrato dal client all'inizio e alla fine di ogni run (run.json) e, per R3, zed.csv della campagna.
Causa di ogni richiesta fallita: `earlyoom` se il journal ha un SIGTERM di earlyoom tra l'inizio e la fine della
richiesta (± 2 s); `timeout` se il client ha chiuso per timeout; altrimenti `altro`.

Uscite: out/r/r_single.pkl, out/r/r_multi.pkl, out/r/r_passi.csv, out/r/r_integrita.md
"""

from __future__ import annotations

import importlib.util
import re
import warnings
from datetime import datetime
from pathlib import Path

import numpy as np
import pandas as pd

import ai_r
from ai_lib import load_json, read_bytes_report, run_folders

warnings.filterwarnings("ignore")
HERE = Path(__file__).resolve().parent
lines: list[str] = []


def _mod(name: str):
    spec = importlib.util.spec_from_file_location(name.split("_", 1)[1], HERE / f"{name}.py")
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


car = _mod("02_carica")
ris = _mod("04_risorse")
t1 = _mod("12_t1_carica")

KILL_RX = re.compile(r"^(\w{3} \d+ \d\d:\d\d:\d\d) \S+ earlyoom\[\d+\]: sending SIG(?:TERM|KILL) to process \d+ uid \d+ \"([^\"]+)\"")


def out(t: str = "") -> None:
    lines.append(t)


def tbl(df: pd.DataFrame) -> None:
    out("```")
    out(df.to_string())
    out("```")


def kills(item: str) -> pd.DataFrame:
    """SIGTERM/SIGKILL di earlyoom nel journal dell'item (anno dalla campagna: 2026)."""
    rows = []
    for f in (ai_r.DATI / item).glob("journal_earlyoom*.log"):
        for line in f.read_text(errors="replace").splitlines():
            m = KILL_RX.match(line)
            if m:
                t = datetime.strptime("2026 " + m.group(1), "%Y %b %d %H:%M:%S")
                rows.append({"t": pd.Timestamp(t), "proc": m.group(2)})
    return pd.DataFrame(rows, columns=["t", "proc"])


def journal_start(item: str) -> pd.Timestamp | None:
    """Prima riga datata del journal di earlyoom/Ollama copiato per l'item."""
    for f in (ai_r.DATI / item).glob("journal_earlyoom*.log"):
        for line in f.read_text(errors="replace").splitlines():
            try:
                return pd.Timestamp(datetime.strptime("2026 " + line[:15], "%Y %b %d %H:%M:%S"))
            except ValueError:
                continue
    return None


def cause(df: pd.DataFrame) -> pd.Series:
    c = pd.Series("", index=df.index)
    for item, d in df[df.failed].groupby("item"):
        k = kills(item)
        kt = k.loc[k.proc.eq("llama-server"), "t"].sort_values().to_numpy() if len(k) else np.array([], "datetime64[ns]")
        j0 = journal_start(item)
        for i, r in d.iterrows():
            a = np.datetime64(r.started_at - pd.Timedelta(seconds=2))
            b = np.datetime64(r.ended_at + pd.Timedelta(seconds=2))
            hit = len(kt) and ((kt >= a) & (kt <= b)).any()
            err = str(r.get("error") or "")
            if hit:
                c[i] = "earlyoom"
            elif "timed out" in err:
                c[i] = "timeout"
            elif j0 is None or r.started_at < j0:
                c[i] = "journal mancante"  # tentativo di un giro precedente: il journal copiato copre solo l'ultimo
            else:
                c[i] = "altro"
    return c


def load_step(step: ai_r.Step, kind: str) -> pd.DataFrame | None:
    if not step.path.exists():
        return None
    df = car.load({step.key: step.path}, kind)
    if df is None or not len(df):
        return None
    df = df[df.file.ne("zed.csv")].reset_index(drop=True)  # controllo della ZED della campagna (R3), non richieste
    df["item"] = step.item
    df["num"] = step.num
    df["block"] = step.block
    df["attempt"] = step.attempt
    df["clean_boot"] = step.clean_boot
    df["status"] = step.esito.get("status", "")
    df["included"] = ai_r.included(step)
    return df


def run_rows(step: ai_r.Step) -> list[dict]:
    rows = []
    for folder in run_folders(step.path):
        if not (folder / "run.json").exists():
            continue
        info = t1.run_info(folder)
        info.update(step=step.key, run=folder.name[:44], tag=str(folder.parent.relative_to(step.path)))
        rows.append(info)
    return rows


def zed_csv(step: ai_r.Step) -> tuple[int, int]:
    f = step.path / "zed.csv"
    if not f.exists():
        return (0, 0)
    z = pd.read_csv(f, header=None, names=["t", "s"])
    return int(z.s.eq("publishing").sum()), int(z.s.ne("publishing").sum())


def main() -> None:
    ai_r.OUT_R.mkdir(parents=True, exist_ok=True)
    steps = ai_r.final_steps()
    singles, multis, runs, passi = [], [], [], []
    for s in steps:
        kind = "multi" if s.block == "R3" else "single"
        df = load_step(s, kind)
        if df is not None:
            (multis if kind == "multi" else singles).append(df)
        runs += run_rows(s)
        pub, silent = zed_csv(s)
        backend = ("s1" if s.item.split("_", 1)[1].split("-")[0] in ("tev1", "d1", "d3", "kev") else "llm")
        passi.append({"passo": s.key, "tentativo": s.attempt, "riavvio_pulito": s.clean_boot, "evento_finale": s.end_event,
                      "status": s.esito.get("status"), "incluso": ai_r.included(s), "righe": 0 if df is None else len(df),
                      "attese": ai_r.EXPECTED.get((s.block, backend)),
                      "fallite": 0 if df is None else int(df.failed.sum()),
                      "fallite_esito": s.esito.get("failed"), "richieste_esito": s.esito.get("requests"),
                      "zed_csv_ok": pub, "zed_csv_silent": silent})
    dirs = {s.key: s.path for s in steps}
    a = pd.concat(singles, ignore_index=True)
    m = pd.concat(multis, ignore_index=True)

    # ---- scelta singola: colonne come load_t1b
    for c in ("entropy_bits", "p_top_other"):
        if c in a:
            a[c] = pd.to_numeric(a[c], errors="coerce")
    a["variant"] = a.tool_set.str.split("~").str[1].fillna("")
    a["set"] = a.tool_set.str.split("~").str[0]
    a["stype"] = np.select([a["query"].isin(t1.PERCEPTION), a["query"].isin(t1.CONTROL), a["query"].isin(t1.GOTO)],
                           ["percezione", "controllo", "go_to"], "?")
    a["tool_only"] = a["tool_ok"].eq("T")
    a["after_failure"] = t1.after_failure(a)
    lat = a.latency_ms / 1000
    s1_dec = (lat - a.tool_s.fillna(0.0)).where(~a.after_failure)
    llm_dec = a.selection_s - a.load_s.fillna(0.0)
    a["decision_s"] = np.where(a.is_s1, s1_dec, llm_dec)
    a.loc[a.failed, "decision_s"] = np.nan
    a["target"] = a["arguments"].map(t1.target_written) if "arguments" in a else ""
    # ---- MultiStep: colonne come load_t1a
    m["tools_ok_b"] = m["tools_ok"].eq("T")
    m["after_failure"] = t1.after_failure(m)
    m["plan_s"] = m["decision_s"]
    m.loc[m.is_s1 & m.after_failure, "plan_s"] = np.nan
    m["to_last_tool_s"] = m["plan_s"] - m["stop_s"].fillna(0.0)
    m["decision_s"] = m["plan_s"]

    a, base_a = ris.enrich(a, dirs)
    m, base_m = ris.enrich(m, dirs)
    a = t1.zed_per_request(a, dirs)
    m = t1.zed_per_request(m, dirs)
    a["causa"] = cause(a)
    m["causa"] = cause(m)
    a.to_pickle(ai_r.OUT_R / "r_single.pkl")
    m.to_pickle(ai_r.OUT_R / "r_multi.pkl")
    pz = pd.DataFrame(passi)
    pz.to_csv(ai_r.OUT_R / "r_passi.csv", index=False)

    out("# Campagna R: integrità dei dati e condizioni (generato da 20_r_carica.py)")
    out()
    out("Tentativo finale di ogni passo (PIANO_ANALISI_R §1). `incluso` = status=ok in esito.txt, la regola del §3. "
        "`riavvio_pulito` = il tentativo è partito in un boot nato da un riavvio per quell'item (falso per gli item 07-14, "
        "ripresi nel secondo giro dopo il limite di riavvii).")
    out()
    tbl(pz.set_index("passo"))
    diff = pz[(pz.righe.astype(str) != pz.richieste_esito.astype(str)) | (pz.fallite.astype(str) != pz.fallite_esito.astype(str))]
    out()
    out(f"Righe e fallite contate qui contro esito.txt: {len(pz) - len(diff)} passi su {len(pz)} uguali.")
    if len(diff):
        tbl(diff.set_index("passo")[["righe", "richieste_esito", "fallite", "fallite_esito"]])
    out()
    out("## Run (run.json)")
    rt = pd.DataFrame(runs)
    tbl(rt.set_index(["step", "tag"])[["model", "digest", "completed", "timeout_s", "num_ctx", "selection_only", "ollama",
                                       "mem_mb_start", "zed_start", "zed_end", "battery_v"]])
    out()
    out("Digest per modello (uno solo per modello = stessi pesi in tutti i blocchi):")
    tbl(rt.groupby("model").digest.agg(lambda s: ", ".join(sorted(set(s)))).to_frame())
    out()
    out("## Cause delle richieste fallite")
    allf = pd.concat([a.assign(tipo="scelta singola")[["item", "block", "model", "failed", "causa", "error"]],
                      m.assign(tipo="multistep")[["item", "block", "model", "failed", "causa", "error"]]])
    t = allf[allf.failed].groupby(["model", "causa"]).size().unstack(fill_value=0)
    t["totale"] = t.sum(axis=1)
    tbl(t.loc[ai_r.mo(t.index)])
    out()
    out("Messaggi d'errore delle fallite che non coincidono con un SIGTERM di earlyoom (prime 3 per modello)")
    o = allf[allf.failed & allf.causa.eq("altro")]
    for model, d in o.groupby("model"):
        e = d.error.fillna("").str.replace(r"\d{2,}", "N", regex=True).str[:90].value_counts().head(3)
        out(f"- {model}: " + "; ".join(f"{n} x {k}" for k, n in e.items()))
    out()
    out("Processi colpiti da earlyoom per item (tutto il periodo dell'item)")
    rows = []
    for s in sorted({st.item for st in steps}):
        k = kills(s)
        rows.append({"item": s, **(k.proc.value_counts().to_dict() if len(k) else {})})
    kt = pd.DataFrame(rows).set_index("item").sort_index().fillna(0).astype(int)
    # ordine fisso delle colonne: senza, dipende dall'hash delle stringhe e cambia a ogni esecuzione
    tbl(kt[sorted(kt.columns, key=lambda c: (c != "llama-server", c))])
    out()
    out("## ZED")
    out("Accesa per richiesta = VDD_IN > 5 W o GPU > 5% nella pausa prima della richiesta (soglia di 09_validita.py).")
    z = pd.concat([a[["block", "model", "zed_on"]], m[["block", "model", "zed_on"]]])
    zt = z.groupby(["model", "block"]).zed_on.agg(lambda s: round(100 * s.mean()) if s.notna().any() else None).unstack()
    tbl(zt.loc[ai_r.mo(zt.index)])
    out("Run con la ZED che non pubblica all'inizio o alla fine (run.json):")
    zz = rt[(rt.zed_start.eq(False)) | (rt.zed_end.eq(False))]
    tbl(zz.set_index(["step", "tag"])[["model", "zed_start", "zed_end"]] if len(zz) else pd.DataFrame({"nessuno": []}))
    (ai_r.OUT_R / "r_integrita.md").write_text("\n".join(lines))
    print("\n".join(lines))


if __name__ == "__main__":
    main()
