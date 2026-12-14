"""Campagna R, A7: validità delle condizioni.

(i)   ancore: le 5 ancore tev1:0.8b (03/12-10/12) tra loro e contro il 16/11 (runs_look_around2), cella per cella
      (stessa frase, set, ripetizione, stessa posizione del tool giusto e stesso primo tool);
(ii)  riavvio pulito: gli item 07-14 sono ripartiti nel secondo giro senza riavvio (limite di riavvii). Memoria libera
      all'inizio dei run e quota di fallite, con e senza riavvio pulito (descrittivo: il riavvio è confuso col modello);
(iii) ZED viva per run: quota di richieste con la ZED accesa (pause), stato a inizio/fine run (run.json), zed.csv in R3;
(iv)  disposizione del modello: layer in GPU a ogni caricamento (journal di Ollama, "offloaded X/Y layers to GPU") e
      numero di caricamenti per item (ogni uccisione di earlyoom costa un ricaricamento).

Uscita: out/r/r_validita.md
"""

from __future__ import annotations

import hashlib
import importlib.util
import re
import warnings
from pathlib import Path

import numpy as np
import pandas as pd

import ai_r
from ai_lib import OUT

warnings.filterwarnings("ignore")
HERE = Path(__file__).resolve().parent
lines: list[str] = []
OFF_RX = re.compile(r"offloaded (\d+)/(\d+) layers to GPU")


def _mod(name: str):
    spec = importlib.util.spec_from_file_location(name.split("_", 1)[1], HERE / f"{name}.py")
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def out(t: str = "") -> None:
    lines.append(t)


def tbl(df: pd.DataFrame) -> None:
    out("```")
    out(df.to_string())
    out("```")


def anchors(a: pd.DataFrame) -> None:
    out("## (i) Ancore")
    an = a[a.block.eq("anchor")]
    rows = []
    for item, d in an.groupby("item"):
        sig = sorted(zip(d["query"], d.tool_set, d["index"], d.selected_tool.fillna("")))
        rows.append({"item": item, "data": d.started_at.min().strftime("%d/%m %H:%M"), "richieste": len(d),
                     "fallite": int(d.failed.sum()), "pass": int(d.passed.sum()),
                     "firma_scelte": hashlib.md5(str(sig).encode()).hexdigest()[:10],
                     "t_decisione_mediana_s": round(d.decision_s.median(), 2),
                     "ZED_accesa_%": round(100 * d.zed_on.mean())})
    tbl(pd.DataFrame(rows).set_index("item"))
    out("Stessa firma = stessa scelta in ogni cella (frase, set, ripetizione).")
    out()
    try:
        s = pd.read_pickle(OUT / "single.pkl")
    except FileNotFoundError:
        out("(out/single.pkl mancante)")
        return
    o = s[s.src.eq("S_la2") & s.model.eq("tev1:0.8b-bf16") & s["query"].isin(["medium", "see_en"])]
    key = ["query", "tool_set", "index"]
    rows = []
    for item, d in an.groupby("item"):
        j = d.merge(o, on=key, suffixes=("_R", "_16"))
        same_stim = (j.expected_position_R == j.expected_position_16) & (j.first_option_R == j.first_option_16)
        j = j[same_stim]
        dp = (j.p_accepted_R - j.p_accepted_16).abs()
        rows.append({"item": item, "celle_stessi_stimoli": len(j),
                     "stessa_scelta": int((j.selected_tool_R.fillna("") == j.selected_tool_16.fillna("")).sum()),
                     "pass_R": int(j.passed_R.sum()), "pass_16/11": int(j.passed_16.sum()),
                     "diff_p_accepted_mediana": round(float(dp.median()), 4) if len(dp) else None,
                     "diff_p_accepted_max": round(float(dp.max()), 4) if len(dp) else None})
    out("Contro il 16/11 (Benchmark/runs_look_around2, medium e see_en, nome look_around):")
    tbl(pd.DataFrame(rows).set_index("item"))
    out()


def clean_boot(a: pd.DataFrame, m: pd.DataFrame) -> None:
    out("## (ii) Riavvio pulito")
    out("Per ogni passo: memoria disponibile all'inizio del primo run (run.json) e quota di fallite. Gli item 07-14 "
        "(secondo giro) non hanno avuto il riavvio prima del modello. Il confronto è descrittivo: con o senza riavvio "
        "cambiano anche i modelli.")
    cols = ["item", "block", "model", "is_s1", "failed", "clean_boot", "included", "run_path"]
    d = pd.concat([a[cols], m[cols]])
    d = d[d.block.ne("anchor")]
    runs = []
    for s in ai_r.final_steps():
        for f in sorted(s.path.rglob("run.json")):
            meta = pd.read_json(f, typ="series")
            runs.append({"item": s.item, "block": s.block, "started": meta.get("started_at"),
                         "mem_mb_start": meta.get("memory_available_mb_at_start")})
    r = pd.DataFrame(runs).sort_values("started").groupby(["item", "block"]).first()
    g = d.groupby(["item", "block"]).agg(model=("model", "first"), S1=("is_s1", "first"), riavvio=("clean_boot", "first"),
                                         incluso=("included", "first"), fallite_pct=("failed", lambda x: round(100 * x.mean(), 1)))
    g = g.join(r[["mem_mb_start"]])
    t = g.reset_index().pivot_table(index=["item", "model", "riavvio"], columns="block",
                                    values=["mem_mb_start", "fallite_pct"], aggfunc="first")
    tbl(t)
    out()
    llm = g[~g.S1.astype(bool) & g.incluso.astype(bool)]
    s = llm.groupby("riavvio").agg(passi=("fallite_pct", "size"), fallite_media_pct=("fallite_pct", "mean"),
                                   mem_media_mb=("mem_mb_start", "mean"))
    out("LLM, blocchi inclusi, per riavvio pulito:")
    tbl(s.round(1))
    out("Memoria all'inizio del blocco R2 (il primo dopo la preparazione) contro i blocchi successivi:")
    tbl(g.assign(primo=g.index.get_level_values("block") == "R2").groupby(["riavvio", "primo"]).mem_mb_start.agg(["mean", "min", "max", "size"]).round(0))
    out()


def zed(a: pd.DataFrame, m: pd.DataFrame) -> None:
    out("## (iii) ZED per run")
    cols = ["item", "block", "model", "run_path", "zed_on", "started_at"]
    d = pd.concat([a[cols], m[cols]])
    t = d.groupby(["item", "block"]).agg(richieste=("zed_on", "size"), con_pausa_misurata=("zed_on", lambda s: int(s.notna().sum())),
                                         ZED_accesa_pct=("zed_on", lambda s: round(100 * s.mean(), 1)))
    out("Run con meno del 100% di richieste a ZED accesa (pause misurate):")
    tbl(t[t.ZED_accesa_pct < 100])
    out()
    p = pd.read_csv(ai_r.OUT_R / "r_passi.csv")
    z = p[p.zed_csv_ok.gt(0)][["passo", "zed_csv_ok", "zed_csv_silent", "status", "evento_finale"]]
    runs = {}
    for s in ai_r.final_steps():
        f = s.path / "zed.csv"
        if f.exists():
            st = pd.read_csv(f, header=None, names=["t", "s"]).s.ne("publishing").to_numpy()
            best = cur = 0
            for x in st:
                cur = cur + 1 if x else 0
                best = max(best, cur)
            runs[s.key] = best
    z["max_silent_di_fila"] = z.passo.map(runs)
    out("R3, zed.csv (un controllo ogni 30 s circa); `max_silent_di_fila` = controlli 'silent' consecutivi più lunghi:")
    tbl(z.set_index("passo"))
    out("Le richieste in R3 non usano la ZED (tool simulati): la ZED conta per memoria e carico.")
    out()


def layout() -> None:
    out("## (iv) Disposizione del modello (journal di Ollama)")
    out("`caricamenti` = righe 'offloaded' nel journal copiato per l'item (un caricamento per avvio del runner; ogni "
        "uccisione di earlyoom ne costa uno). `layer GPU` = min / mediana / max dei layer in GPU sui caricamenti.")
    rows = []
    for d in sorted(ai_r.DATI.iterdir()):
        if not d.is_dir() or d.name in ai_r.SKIP_ITEMS:
            continue
        xs = []
        for f in d.glob("journal_earlyoom*.log"):
            xs += [(int(x), int(y)) for x, y in OFF_RX.findall(f.read_text(errors="replace"))]
        if not xs:
            rows.append({"item": d.name, "caricamenti": 0})
            continue
        g = np.array([x for x, _ in xs])
        tot = xs[0][1]
        rows.append({"item": d.name, "caricamenti": len(xs), "layer_totali": tot,
                     "layer_GPU": f"{g.min()} / {int(np.median(g))} / {g.max()}",
                     "tutti_in_GPU_%": round(100 * float((g == tot).mean()))})
    tbl(pd.DataFrame(rows).set_index("item"))
    out()


def main() -> None:
    a = pd.read_pickle(ai_r.OUT_R / "r_single.pkl")
    m = pd.read_pickle(ai_r.OUT_R / "r_multi.pkl")
    out("# Campagna R, A7: validità delle condizioni (generato da 26_r_validita.py)")
    out()
    anchors(a)
    clean_boot(a, m)
    zed(a, m)
    layout()
    (ai_r.OUT_R / "r_validita.md").write_text("\n".join(lines))
    print("\n".join(lines))


if __name__ == "__main__":
    main()
