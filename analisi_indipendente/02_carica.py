"""Carica tutte le righe (scelta singola e MultiStep) con i metadati del loro run.

Tempo di decisione (ricavato dal codice, vedi REPORT.md, Metodi):
  scelta singola, System One: latency_ms/1000 - tool_s
      (agent.py: latency = scelta del tool + liste del planner + scelta degli argomenti + esecuzione del tool
       di sola lettura; con dry-run i tool che muovono il robot non girano e tool_s è vuoto)
  scelta singola, LLM:        selection_s
      (llm_agent.py: una sola chiamata a /api/chat sceglie tool e argomenti; tool_s e answer_s sono dopo)
  MultiStep, entrambi:        latency_ms/1000 - load_s   (piano intero, senza il ricaricamento del modello)
Le richieste fallite (error_class = request_failed) restano nelle tabelle ma con failed = True.

Uscite: out/single.pkl, out/multi.pkl
"""

from __future__ import annotations

import json
from pathlib import Path

import pandas as pd

from ai_lib import MULTI_DIRS, OUT, SINGLE_DIRS, fnum, load_json, read_bytes_report, run_folders

CLIENT = Path(__file__).resolve().parent.parent / "MCP" / "ollama-mcp-client"  # .../System One ROS2/MCP/...

COARSE = {
    "topics": "lettura ROS",
    "nodes": "lettura ROS",
    "services": "lettura ROS",
    "actions": "lettura ROS",
    "version": "lettura ROS",
    "battery": "stato/percezione",
    "perception": "stato/percezione",
    "go_to": "movimento con argomento",
    "move": "movimento con argomento",
    "stop": "stop",
    "no_tool": "nessun tool",
}


def query_tags() -> dict[str, str]:
    data = json.loads((CLIENT / "bench_data" / "queries.json").read_text())
    out = {}
    for q in data["queries"]:
        tags = [t for t in q.get("tags", []) if t not in ("legacy", "ext")]
        out[q["id"]] = tags[0] if tags else ""
    return out


def run_meta(folder: Path) -> dict:
    meta = load_json(folder / "run.json") if (folder / "run.json").exists() else {}
    opts = meta.get("ollama_options") or {}
    return {
        "run_id": meta.get("run_id") or folder.name,
        "run_model": meta.get("model"),
        "digest": (meta.get("model_digest") or "")[:12],
        "size_mb": round((meta.get("model_size_bytes") or 0) / 1e6),
        "backend_run": meta.get("backend"),
        "completed": meta.get("completed"),
        "selection_only": meta.get("selection_only"),
        "request_timeout_s": meta.get("request_timeout_s"),
        "num_ctx": opts.get("num_ctx"),
        "tool_order": meta.get("tool_order"),
        "order": meta.get("order"),
        "seed": meta.get("seed"),
        "n_rep": meta.get("n"),
        "schema_variant": meta.get("schema_variant", ""),
        "run_note": meta.get("note", ""),
        "run_started": meta.get("started_at"),
        "has_run_json": bool(meta),
    }


def load(dirs: dict[str, Path], kind: str) -> pd.DataFrame:
    frames = []
    for label, base in dirs.items():
        if not base.exists():
            continue
        for folder in run_folders(base):
            csvs = [p for p in folder.glob("*.csv") if not p.name.endswith("models.csv") and p.name != "manifest.csv"]
            if not csvs:
                continue
            meta = run_meta(folder)
            for p in csvs:
                rep = read_bytes_report(p)
                if not rep["rows"]:
                    continue
                df = pd.DataFrame(rep["rows"])
                df["src"] = label
                df["run_path"] = str(folder.relative_to(base))
                df["file"] = p.name
                for k, v in meta.items():
                    df[k] = v
                frames.append(df)
    df = pd.concat(frames, ignore_index=True)
    num_cols = [
        "latency_ms", "selection_s", "arguments_s", "tool_s", "answer_s", "tools_count", "index",
        "expected_position", "p_accepted", "margin", "confidence", "input_tokens", "output_tokens",
        "selection_input_tokens", "ctx_fill", "model_s", "load_s", "first_step_s", "stop_s", "model_calls",
        "steps_made", "steps_expected", "steps_matched", "steps_extra", "steps_missing", "steps_repeated",
        "tools_chars", "rank_accepted",
    ]
    for c in num_cols:
        if c in df:
            df[c] = df[c].map(fnum)
    df["passed"] = df["pass"].eq("T")
    df["failed"] = df["error_class"].eq("request_failed")
    df["started_at"] = pd.to_datetime(df["started_at"], errors="coerce")
    df["ended_at"] = pd.to_datetime(df["ended_at"], errors="coerce")
    df["is_s1"] = df["backend"].eq("s1")
    if kind == "single":
        tags = query_tags()
        df["qgroup"] = df["query"].map(tags).fillna("")
        df["qtype"] = df["qgroup"].map(COARSE).fillna("?")
        lat = df["latency_ms"] / 1000
        tool = df["tool_s"].fillna(0.0)
        df["decision_s"] = (lat - tool).where(df["is_s1"], df["selection_s"])
        # controllo: per l'LLM con selection_only la latenza deve essere ~ selection_s
        df["llm_overhead_s"] = (lat - df["selection_s"]).where(~df["is_s1"])
    else:
        df["first_ok_b"] = df["first_ok"].eq("T")
        df["decision_s"] = df["latency_ms"] / 1000 - df["load_s"].fillna(0.0)
        df["n_steps_expected"] = df["steps_expected"]
    df.loc[df["failed"], "decision_s"] = float("nan")
    return df


def main() -> None:
    OUT.mkdir(exist_ok=True)
    single = load(SINGLE_DIRS, "single")
    multi = load(MULTI_DIRS, "multi")
    single.to_pickle(OUT / "single.pkl")
    multi.to_pickle(OUT / "multi.pkl")
    print("single", single.shape, single.groupby("src").size().to_dict())
    print("multi", multi.shape, multi.groupby("src").size().to_dict())


if __name__ == "__main__":
    main()
