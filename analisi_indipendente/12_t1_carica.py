"""Test T1 (26-27/11): righe, tempi, carico della scheda e stato della ZED richiesta per richiesta, più i controlli.

T1-A+ = MultiStepPlanning/runs_t1a/ (M_t1a), T1-B = Benchmark/runs_t1b/ (S_t1b). Piano: REVISIONE.md §5.

Tempo di decisione:
  T1-B, System One: latency_ms/1000 - tool_s (come 02). Il caricamento del modello non è registrato: la richiesta subito
      dopo una fallita resta nei pass ma esce dai tempi.
  T1-B, LLM: selection_s - load_s (dalla patch T1-0 load_s è registrato, e selection_s lo contiene).
  T1-A+, entrambi: tempo del piano = latency_ms/1000 - load_s (come 02: per l'LLM contiene la chiamata che chiude e
      scrive il testo). In più: tempo fino all'ultimo tool = tempo del piano - stop_s. Per System One load_s non c'è:
      anche qui la richiesta dopo una fallita esce dai tempi.
Stato della ZED, per richiesta: media di VDD_IN e GPU nei campioni di tegrastats della pausa che precede la richiesta
(a più di 1 s da ogni richiesta). Accesa se VDD_IN > 5 W o GPU > 5%, la soglia di 09_validita.py.

Uscite: out/t1a.pkl, out/t1b.pkl, out/t1_integrita.md
"""

from __future__ import annotations

import importlib.util
import json
import warnings
from collections import Counter
from pathlib import Path

import numpy as np
import pandas as pd

from ai_lib import OUT, T1_DIRS, load_json, read_bytes_report, run_folders

warnings.filterwarnings("ignore")
HERE = Path(__file__).resolve().parent
lines: list[str] = []

PERCEPTION = ["medium", "see_en", "see_look_en", "see_anybody_en", "see_scene_en", "see_detect_en", "see_backpack_en",
              "see_around_en"]
CONTROL = ["topics_en", "nodes_en1", "battery_en1", "battery_en2", "stop_en1", "move_forward_en"]
GOTO = ["hard", "goto_backpack_en", "goto_person_en", "goto_suitcase_en"]
EXPECTED_ROWS = {("S_t1b", "name", "s1"): 168, ("S_t1b", "name", "llm"): 280, ("S_t1b", "schema", "llm"): 80,
                 ("M_t1a", "", "s1"): 120, ("M_t1a", "", "llm"): 120}


def _mod(name: str):
    spec = importlib.util.spec_from_file_location(name.split("_", 1)[1], HERE / f"{name}.py")
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


car = _mod("02_carica")
ris = _mod("04_risorse")


def out(t: str = "") -> None:
    lines.append(t)


def tbl(df: pd.DataFrame) -> None:
    out("```")
    out(df.to_string())
    out("```")


def run_info(folder: Path) -> dict:
    meta = load_json(folder / "run.json")
    opts = meta.get("ollama_options") or {}
    zs = meta.get("zed_at_start")
    zs = zs[0] if isinstance(zs, list) and zs else (zs or {})
    ze = meta.get("zed_at_end") or {}
    bat = meta.get("battery_at_start") or {}
    return {
        "model": meta.get("model"), "backend": meta.get("backend"), "digest": (meta.get("model_digest") or "")[:12],
        "completed": meta.get("completed"), "n_rep": meta.get("n"), "timeout_s": meta.get("request_timeout_s"),
        "num_ctx": opts.get("num_ctx"), "selection_only": meta.get("selection_only"),
        "ollama": meta.get("ollama_version"), "mem_mb_start": meta.get("memory_available_mb_at_start"),
        "battery_v": bat.get("voltage") if isinstance(bat, dict) else None,
        "zed_start": None if not zs else bool(zs.get("publishing")),
        "zed_end": None if not ze else bool(ze.get("publishing")),
        "started": meta.get("started_at"), "finished": meta.get("finished_at"),
    }


def zed_per_request(df: pd.DataFrame, dirs: dict) -> pd.DataFrame:
    """Potenza e GPU nella pausa prima di ogni richiesta; zed_on per richiesta."""
    w = np.full(len(df), np.nan)
    g = np.full(len(df), np.nan)
    for (src, rp), idx in df.groupby(["src", "run_path"]).groups.items():
        tf = dirs[src] / rp / "tegrastats.log"
        if not tf.exists():
            continue
        ts = ris.parse_tegra(tf)
        if len(ts["t"]) == 0:
            continue
        sub = df.loc[idx].sort_values("started_at")
        st = np.array([x.timestamp() for x in sub.started_at])
        en = np.array([x.timestamp() for x in sub.ended_at])
        busy = np.zeros(len(ts["t"]), bool)
        for a, b in zip(st, en):
            busy |= (ts["t"] >= np.floor(a) - 1) & (ts["t"] <= np.ceil(b) + 1)
        prev_end = np.concatenate([[st[0] - 30], en[:-1]])
        for i, a, pe in zip(sub.index, st, prev_end):
            msk = (~busy) & (ts["t"] > pe) & (ts["t"] < a)
            if msk.any():
                pos = df.index.get_loc(i)
                w[pos] = ts["vin"][msk].mean() / 1000
                g[pos] = ts["gpu"][msk].mean()
    df["pause_w"] = w
    df["pause_gpu"] = g
    df["zed_on"] = np.where(np.isnan(w), np.nan, ((w > 5) | (g > 5)).astype(float))
    return df


def after_failure(df: pd.DataFrame) -> pd.Series:
    flag = pd.Series(False, index=df.index)
    for _, d in df.groupby(["src", "run_path"]):
        d = d.sort_values("started_at")
        flag.loc[d.index] = d["failed"].shift(1, fill_value=False).to_numpy()
    return flag


def target_written(args: str) -> str:
    try:
        a = json.loads(args) if isinstance(args, str) and args.strip() else {}
    except json.JSONDecodeError:
        return "?"
    if not isinstance(a, dict):
        return "?"
    v = a.get("target_object")
    return "" if v is None else str(v).strip().lower()


def load_t1b() -> pd.DataFrame:
    df = car.load({"S_t1b": T1_DIRS["S_t1b"]}, "single")
    for c in ("entropy_bits", "p_top_other"):
        if c in df:
            df[c] = pd.to_numeric(df[c], errors="coerce")
    df["arm"] = np.where(df.run_path.str.contains("t1b_schema"), "schema", "name")
    df["variant"] = df.tool_set.str.split("~").str[1]
    df["set"] = df.tool_set.str.split("~").str[0]
    df["stype"] = np.select([df["query"].isin(PERCEPTION), df["query"].isin(CONTROL), df["query"].isin(GOTO)],
                            ["percezione", "controllo", "go_to"], "?")
    df["tool_only"] = df["tool_ok"].eq("T")
    df["after_failure"] = after_failure(df)
    lat = df.latency_ms / 1000
    s1_dec = (lat - df.tool_s.fillna(0.0)).where(~df.after_failure)
    llm_dec = df.selection_s - df.load_s.fillna(0.0)
    df["decision_s"] = np.where(df.is_s1, s1_dec, llm_dec)
    df.loc[df.failed, "decision_s"] = np.nan
    df["target"] = df["arguments"].map(target_written) if "arguments" in df else ""
    return df


def load_t1a() -> pd.DataFrame:
    df = car.load({"M_t1a": T1_DIRS["M_t1a"]}, "multi")
    df["tools_ok_b"] = df["tools_ok"].eq("T")
    df["after_failure"] = after_failure(df)
    df["plan_s"] = df["decision_s"]
    df.loc[df.is_s1 & df.after_failure, "plan_s"] = np.nan
    df["to_last_tool_s"] = df["plan_s"] - df["stop_s"].fillna(0.0)
    df["decision_s"] = df["plan_s"]  # per 04_risorse: energia = potenza x tempo del piano
    return df


def fail_pattern(d: pd.DataFrame) -> str:
    s = "".join("X" if f else "." for f in d.sort_values("started_at").failed)
    runs, prev, k = [], None, 0
    for ch in s:
        if ch == prev:
            k += 1
        else:
            if prev is not None:
                runs.append(f"{k}{prev}")
            prev, k = ch, 1
    if prev is not None:
        runs.append(f"{k}{prev}")
    return " ".join(runs)


def integrity(df: pd.DataFrame, src: str, old_digests: dict) -> None:
    base = T1_DIRS[src]
    rows = []
    for folder in run_folders(base):
        if not (folder / "run.json").exists():
            continue
        rp = str(folder.relative_to(base))
        info = run_info(folder)
        d = df[df.run_path.eq(rp)]
        arm = ("schema" if "t1b_schema" in rp else "name") if src == "S_t1b" else ""
        files = [read_bytes_report(p) for p in folder.glob("*.csv") if p.name != "manifest.csv"]
        keys = Counter(zip(d["query"], d["tool_set"], d["index"]))
        z = d["zed_on"].dropna()
        rows.append({
            "run": rp.split("/")[-1][:44], "braccio": arm, "modello": info["model"],
            "digest": info["digest"],
            "digest_come_prima": ("sì" if info["digest"] in old_digests.get(info["model"], set())
                                  else ("nuovo modello" if info["model"] not in old_digests else "NO")),
            "completo": info["completed"], "righe": len(d),
            "attese": EXPECTED_ROWS.get((src, arm, info["backend"])), "fallite": int(d.failed.sum()),
            "righe_rotte": sum(len(r["bad_rows"]) for r in files), "NUL": sum(r["nul_bytes"] for r in files),
            "chiavi_doppie": sum(c - 1 for c in keys.values() if c > 1),
            "timeout_s": info["timeout_s"], "num_ctx": info["num_ctx"], "sel_only": info["selection_only"],
            "ollama": info["ollama"], "MiB_liberi": info["mem_mb_start"],
            "ZED_inizio": info["zed_start"], "ZED_fine": info["zed_end"],
            "ZED_accesa_%pause": round(100 * z.mean()) if len(z) else None,
        })
    t = pd.DataFrame(rows).set_index("run")
    tbl(t)


def zed_timeline(df: pd.DataFrame) -> pd.DataFrame:
    rows = []
    for (rp, model), d in df.groupby(["run_path", "model"]):
        d = d.sort_values("started_at")
        z = d.zed_on.to_numpy()
        valid = ~np.isnan(z)
        on = d[valid & (z == 1)]
        off = d[valid & (z == 0)]
        switch = None
        zz = z[valid]
        if len(zz) and zz[0] == 1 and (zz == 0).any():
            k = int(np.argmax(zz == 0))
            switch = f"{k + 1}/{len(zz)} ({d[valid].started_at.iloc[k]:%d/%m %H:%M})"
        rows.append({"run": rp.split("/")[-1][:44], "modello": model, "richieste": len(d),
                     "ZED accesa": len(on), "ZED spenta": len(off), "senza pausa misurata": int((~valid).sum()),
                     "prima richiesta a ZED spenta": switch or "-",
                     "W pausa accesa": round(d.pause_w[valid & (z == 1)].mean(), 1) if len(on) else None,
                     "W pausa spenta": round(d.pause_w[valid & (z == 0)].mean(), 1) if len(off) else None})
    return pd.DataFrame(rows).set_index("run")


def main() -> None:
    inv = pd.read_csv(OUT / "inventario_run.csv")
    old_digests = inv.dropna(subset=["model", "digest"]).groupby("model").digest.agg(lambda s: {str(x)[:12] for x in s})
    old_digests = old_digests.to_dict()
    old_digests.setdefault("d1:3b", set()).update(old_digests.get("d1:latest", set()))

    b = load_t1b()
    a = load_t1a()
    b, base_b = ris.enrich(b, T1_DIRS)
    a, base_a = ris.enrich(a, T1_DIRS)
    b = zed_per_request(b, T1_DIRS)
    a = zed_per_request(a, T1_DIRS)
    b.to_pickle(OUT / "t1b.pkl")
    a.to_pickle(OUT / "t1a.pkl")

    out("# Test T1: integrità dei dati e condizioni (generato da 12_t1_carica.py)")
    out()
    out("## Run")
    out("Righe attese: T1-B 14 frasi x 2 set x 2 varianti x 3 (System One) o x 5 (LLM) = 168 / 280; schema 4 x 2 x 2 x 5 = 80; "
        "T1-A+ 8 frasi x 5 set x 3 = 120. `digest_come_prima`: il digest è uno di quelli dei run del 25/11 e prima.")
    out()
    out("### T1-B (Benchmark/runs_t1b)")
    integrity(b, "S_t1b", old_digests)
    out()
    out("### T1-A+ (MultiStepPlanning/runs_t1a)")
    integrity(a, "M_t1a", old_digests)
    out()
    out("## Richieste fallite in ordine di tempo (X = fallita, . = con risposta; 102X = 102 fallite di fila)")
    for name, df in (("T1-B", b), ("T1-A+", a)):
        for (rp, model), d in df.groupby(["run_path", "model"]):
            if d.failed.any():
                errs = d.loc[d.failed, "error"].fillna("").str.replace(r"\d{3,}", "N", regex=True).str[:80].value_counts()
                out(f"- {name} {model} ({rp.split('/')[-1][:44]}): {fail_pattern(d)}")
                for e, n in errs.items():
                    out(f"    - {n} x {e}")
    out()
    out("## ZED durante i run (potenza e GPU nelle pause prima di ogni richiesta)")
    out("Accesa se VDD_IN > 5 W o GPU > 5% nella pausa. 'prima richiesta a ZED spenta' = quando smette di esserlo.")
    out()
    out("### T1-B")
    tbl(zed_timeline(b))
    out()
    out("T1-B: richieste a ZED accesa per variante (le due varianti sono mescolate nello stesso run: la ZED che si spegne a "
        "metà colpisce entrambe allo stesso modo)")
    zv = b[b.zed_on.notna()].groupby(["arm", "model", "variant"]).zed_on.mean().unstack() * 100
    tbl(zv.round(0))
    out()
    out("T1-B, System One: messaggi dello strumento eseguito (look_around) quando la ZED non c'è")
    s1 = b[b.is_s1 & ~b.failed]
    if len(s1):
        note = s1["error"].fillna("").str.contains("does not exist") | s1.get("response_preview", pd.Series("", index=s1.index)).fillna("").str.contains("does not exist")
        out(f"{int(note.sum())} risposte su {len(s1)} con 'Topic ... does not exist'; ZED accesa (pause) in "
            f"{int((s1.zed_on == 1).sum())} risposte su {int(s1.zed_on.notna().sum())}.")
    out()
    out("### T1-A+")
    tbl(zed_timeline(a))
    out()
    out("## Stimoli")
    llm = b[~b.is_s1 & ~b.failed]
    for arm, (v1, v2) in (("name", ("look_around", "get_zed_object_labels")), ("schema", ("server", "enum"))):
        d = b[(b.arm == arm) & ~b.failed]
        p = d.pivot_table(index=["model", "query", "set", "index"], columns="variant",
                          values=["expected_position", "first_option", "tools_chars"], aggfunc="first").dropna()
        same = ((p[("expected_position", v1)] == p[("expected_position", v2)]) &
                (p[("first_option", v1)] == p[("first_option", v2)])).mean()
        dch = (p[("tools_chars", v1)] - p[("tools_chars", v2)]).value_counts().to_dict()
        out(f"- {arm}: {len(p)} coppie con risposta da entrambe le varianti; stessa posizione del tool giusto e stesso "
            f"primo tool in {100 * same:.0f}%; differenza di caratteri del blocco dei tool ({v1} - {v2}): {dch}")
        dl = llm[llm.arm == arm]
        tok = dl.groupby(["variant", "set"]).selection_input_tokens.median().unstack()
        out(f"  token di prompt (mediana, LLM) per variante e set: {tok.round(0).to_dict()}")
    g = b[~b.failed].groupby(["arm", "query", "tool_set", "index"]).expected_position.nunique()
    out(f"- Stessa cella (frase, set, variante, ripetizione) tra modelli diversi: stessa posizione in {100 * (g == 1).mean():.0f}% "
        f"di {len(g)} celle.")
    g = a[~a.failed].groupby(["query", "tool_set", "index"]).order_hash.nunique()
    out(f"- T1-A+: stesso ordine dei tool (order_hash) tra modelli nella stessa cella in {100 * (g == 1).mean():.0f}% di {len(g)} celle.")
    out()
    out("## Contesto degli LLM (num_ctx 8192)")
    for name, df, col in (("T1-B", b, "selection_input_tokens"), ("T1-A+", a, "input_tokens")):
        d = df[~df.is_s1 & ~df.failed]
        t = d.groupby("model").agg(prompt_min=(col, "min"), prompt_max=(col, "max"), ctx_fill_max=("ctx_fill", "max"))
        out(f"{name}:")
        tbl(t.round(2))
    out()
    out("## Baseline (30 s a riposo, prima della prima richiesta)")
    bl = pd.DataFrame(base_b + base_a)
    if len(bl):
        bl["run"] = bl.run_path.str.split("/").str[-1].str[:44]
        tbl(bl.set_index("run")[["model", "base_ram_mb", "base_vdd_in_mw", "base_gpu_pct", "base_tj_c"]].round(0))
    (OUT / "t1_integrita.md").write_text("\n".join(lines))
    print("\n".join(lines))


if __name__ == "__main__":
    main()
