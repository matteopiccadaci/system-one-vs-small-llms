"""Inventario: un rigo per run (metadati di run.json) e un rigo per file CSV (righe, doppioni, righe rotte).

Uscite: out/inventario_run.csv, out/inventario_file.csv, out/inventario.txt (testo leggibile).
"""

from __future__ import annotations

import csv
import json
from collections import Counter
from pathlib import Path

from ai_lib import MULTI_DIRS, OUT, SINGLE_DIRS, load_json, read_bytes_report, run_folders

OUT.mkdir(exist_ok=True)


def tool_names_of(meta: dict) -> list[str]:
    names = set()
    for ts in meta.get("tool_sets") or []:
        names.update(ts.get("tools") or [])
    return sorted(names)


def main() -> None:
    run_rows, file_rows = [], []
    lines = []
    for family, dirs in (("single", SINGLE_DIRS), ("multi", MULTI_DIRS)):
        for label, base in dirs.items():
            if not base.exists():
                continue
            for folder in run_folders(base):
                meta = load_json(folder / "run.json") if (folder / "run.json").exists() else {}
                rel = folder.relative_to(base)
                csvs = sorted(p for p in folder.glob("*.csv"))
                total_rows = 0
                for p in csvs:
                    rep = read_bytes_report(p)
                    rows = rep["rows"]
                    total_rows += len(rows)
                    if family == "single":
                        keys = [(r.get("query"), r.get("tool_set"), r.get("index")) for r in rows]
                    else:
                        keys = [(r.get("query"), r.get("tool_set"), r.get("index")) for r in rows]
                    dup = sum(c - 1 for c in Counter(keys).values() if c > 1)
                    full_dup = sum(c - 1 for c in Counter(tuple(sorted(r.items())) for r in rows).values() if c > 1)
                    ec = Counter(r.get("error_class", "") for r in rows)
                    errors = Counter((r.get("error") or "")[:60] for r in rows if r.get("error"))
                    file_rows.append(
                        {
                            "dir": label,
                            "run": str(rel),
                            "file": p.name,
                            "rows": len(rows),
                            "bad_rows": len(rep["bad_rows"]),
                            "repeated_headers": len(rep.get("repeated_headers", [])),
                            "nul_bytes": rep["nul_bytes"],
                            "ends_with_newline": rep["ends_with_newline"],
                            "dup_keys": dup,
                            "dup_full_rows": full_dup,
                            "request_failed": ec.get("request_failed", 0),
                            "error_classes": json.dumps(dict(ec)),
                            "errors": json.dumps(dict(errors.most_common(4))),
                            "header_cols": len(rep["header"]),
                        }
                    )
                ts = meta.get("tool_sets") or []
                names = tool_names_of(meta)
                runtime = meta.get("ollama_runtime") or {}
                run_rows.append(
                    {
                        "dir": label,
                        "run": str(rel),
                        "has_run_json": bool(meta),
                        "completed": meta.get("completed"),
                        "backend": meta.get("backend"),
                        "model": meta.get("model"),
                        "digest": (meta.get("model_digest") or "")[:12],
                        "size_bytes": meta.get("model_size_bytes"),
                        "ollama_version": meta.get("ollama_version"),
                        "ollama_options": json.dumps(meta.get("ollama_options")),
                        "request_timeout_s": meta.get("request_timeout_s"),
                        "runtime_params": (runtime.get("parameters") or "").replace("\n", " | ")[:120],
                        "queries": " ".join(sorted((meta.get("queries") or {}).keys())),
                        "queries_fp": meta.get("queries_fingerprint"),
                        "n": meta.get("n"),
                        "order": meta.get("order"),
                        "seed": meta.get("seed"),
                        "tool_order": meta.get("tool_order"),
                        "selection_only": meta.get("selection_only"),
                        "strict_args": meta.get("strict_args"),
                        "dry_run": meta.get("dry_run"),
                        "warmup": meta.get("warmup"),
                        "delay_s": meta.get("delay_s"),
                        "tools_count": (meta.get("tools") or {}).get("count"),
                        "tools_fp": (meta.get("tools") or {}).get("fingerprint"),
                        "prompts_fp": meta.get("prompts_fingerprint"),
                        "sets": " ".join(f"{s.get('label')}:{s.get('count')}" for s in ts),
                        "sets_fp": " ".join(str(s.get("fingerprint")) for s in ts),
                        "has_old_name": "get_zed_object_labels" in names,
                        "has_new_name": "look_around" in names,
                        "schedule_req": (meta.get("schedule") or {}).get("requests"),
                        "schedule_fp": (meta.get("schedule") or {}).get("fingerprint"),
                        "requests": meta.get("requests"),
                        "rows_in_csv": total_rows,
                        "determinism": json.dumps(
                            {
                                k: (meta.get("determinism") or {}).get(k)
                                for k in ("requests", "choices", "identical_choice", "max_probability_diff", "answered", "error")
                            }
                        )
                        if meta.get("determinism")
                        else "",
                        "schema_variant": meta.get("schema_variant", ""),
                        "repaired_files": json.dumps(meta.get("repaired_files", "")),
                        "battery_v": (meta.get("battery_at_start") or {}).get("voltage"),
                        "mem_mb": meta.get("memory_available_mb_at_start"),
                        "versions": json.dumps(meta.get("versions")),
                        "cache_policy": meta.get("cache_policy"),
                        "started_at": meta.get("started_at"),
                        "finished_at": meta.get("finished_at"),
                        "note": meta.get("note"),
                        "max_steps": meta.get("max_steps"),
                        "extra_keys": " ".join(sorted(set(meta) - {
                            "run_id", "started_at", "completed", "backend", "model", "model_digest",
                            "model_size_bytes", "ollama_version", "ollama_host", "ollama_options", "request_timeout_s",
                            "ollama_runtime", "hostname", "queries", "queries_spec", "queries_fingerprint",
                            "expected_tool", "expected_args", "required_tools", "n", "delay_s", "order", "seed",
                            "tool_order", "selection_only", "strict_args", "dry_run", "warmup", "tools",
                            "prompts_fingerprint", "nvpmodel", "battery_at_start", "memory_available_mb_at_start",
                            "note", "versions", "tool_sets", "cache_policy", "schedule", "clock", "tegrastats",
                            "requests", "baseline", "determinism", "measurement_start", "finished_at",
                            "tegrastats_lines"})),
                    }
                )
    with open(OUT / "inventario_run.csv", "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(run_rows[0]))
        w.writeheader()
        w.writerows(run_rows)
    with open(OUT / "inventario_file.csv", "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(file_rows[0]))
        w.writeheader()
        w.writerows(file_rows)
    print(f"{len(run_rows)} run, {len(file_rows)} file CSV")


if __name__ == "__main__":
    main()
