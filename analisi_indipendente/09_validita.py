"""Domanda 6: quanto valgono le ripetizioni, effetto della posizione, condizioni delle giornate.

- Celle (modello, query, N) in cui le 10 ripetizioni (10 ordini dei tool) non danno tutte lo stesso esito: misura
  quanta informazione aggiungono le ripetizioni. Per System One l'unica fonte di variazione è l'ordine.
- Pass per terzile della posizione del tool giusto.
- ICC sulla scala latente dal GLMM di 05 (sd query, sd query x modello).
- Stato probabile della ZED dalla baseline (GPU > 5% o VDD_IN > 5 W a riposo).

Uscita: out/q6.md
"""

from __future__ import annotations

import warnings
from pathlib import Path

import numpy as np
import pandas as pd

from ai_lib import OUT
from ai_sets import single_main

warnings.filterwarnings("ignore")
lines: list[str] = []


def out(t: str = "") -> None:
    lines.append(t)


def tbl(df: pd.DataFrame) -> None:
    out("```")
    out(df.to_string())
    out("```")


def zed_in_pauses() -> pd.DataFrame:
    import importlib.util

    from ai_lib import MULTI_DIRS, SINGLE_DIRS

    spec = importlib.util.spec_from_file_location("ris", Path(__file__).with_name("04_risorse.py"))
    ris = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(ris)
    rows = []
    for name, dirs, srcs in (("single.pkl", SINGLE_DIRS, ["S_old", "S_la2", "S_bag"]), ("multi.pkl", MULTI_DIRS, ["M_old", "M_la"])):
        df = pd.read_pickle(OUT / name)
        df = df[df.src.isin(srcs)]
        for (src, rp), d in df.groupby(["src", "run_path"]):
            tf = dirs[src] / rp / "tegrastats.log"
            if not tf.exists():
                continue
            ts = ris.parse_tegra(tf)
            busy = np.zeros(len(ts["t"]), bool)
            for a, b in zip(d.started_at, d.ended_at):
                busy |= (ts["t"] >= np.floor(a.timestamp()) - 1) & (ts["t"] <= np.ceil(b.timestamp()) + 1)
            st, en = d.started_at.min().timestamp(), d.ended_at.max().timestamp()
            gap = ~busy & (ts["t"] > st) & (ts["t"] < en)
            if gap.sum() == 0:
                continue
            w = ts["vin"][gap].mean() / 1000
            g = ts["gpu"][gap].mean()
            rows.append({"src": src, "run": rp.split("/")[-1][:42], "model": d.model.iloc[0], "query": " ".join(sorted(d["query"].unique()))[:30],
                         "campioni_pausa": int(gap.sum()), "W_pausa": round(w, 1), "GPU_pausa_%": round(g, 0),
                         "ZED": "accesa" if (w > 5 or g > 5) else "spenta"})
    return pd.DataFrame(rows).set_index(["src", "run"])


def main() -> None:
    s = single_main()
    ok = s[~s.failed]
    out("# Domanda 6: validità (generato da 09_validita.py)")
    out()
    cell = ok.groupby(["model", "query", "nbin"]).passed.agg(["mean", "size"])
    cell = cell[cell["size"] >= 5]
    cell["misto"] = (cell["mean"] > 0) & (cell["mean"] < 1)
    t = cell.groupby("model").misto.agg(["mean", "size"])
    t["backend"] = [("S1" if m.startswith(("tev1", "d1")) else "LLM") for m in t.index]
    t = t.rename(columns={"mean": "quota_celle_miste", "size": "celle"})
    out("## Celle (modello, query, N) con almeno 5 ripetizioni: quota in cui l'esito non è sempre lo stesso")
    tbl(t.round(2))
    out(f"Media S1 {t[t.backend.eq('S1')].quota_celle_miste.mean():.2f}, LLM {t[t.backend.eq('LLM')].quota_celle_miste.mean():.2f}")
    out()
    # varianza spiegata da query: quota della varianza di pass tra celle dovuta alla query
    out("## Posizione del tool giusto (terzile della lista vista), pass %")
    p = ok[ok.expected_position.notna()].copy()
    p["terzile"] = pd.cut(p.expected_position / p.tools_count, [0, 1 / 3, 2 / 3, 1.0001], labels=["primo", "medio", "ultimo"])
    tt = p.groupby(["is_s1", "terzile"]).passed.agg(["mean", "size"])
    tt["mean"] *= 100
    tbl(tt.round(1))
    tm = p.groupby(["model", "terzile"]).passed.mean().unstack() * 100
    tbl(tm.round(0))
    out()
    out("## Quote della varianza latente (GLMM di 05: sd query 1.29, sd modello 0.78, sd query x modello 1.95)")
    sds = {"query": 1.29, "modello": 0.78, "query x modello": 1.95}
    total = sum(v**2 for v in sds.values()) + np.pi**2 / 3  # pi^2/3: varianza della logistica (residuo)
    for name, sd in sds.items():
        out(f"{name}: quota {sd**2 / total:.1%}")
    out(f"Quota della varianza latente tra cluster (query + modello + query x modello) = "
        f"{sum(v**2 for v in sds.values()) / total:.2f}")
    out()
    out("## Stato probabile della ZED (baseline: GPU > 5% o VDD_IN > 5 W)")
    b = pd.read_csv(OUT / "baseline.csv")
    b["zed"] = (b.base_gpu_pct > 5) | (b.base_vdd_in_mw > 5000)
    tbl(b.groupby("src").zed.agg(["sum", "size"]))
    tbl(b[~b.zed][["src", "model", "run_path", "base_gpu_pct", "base_vdd_in_mw"]].assign(
        run_path=lambda d: d.run_path.str.replace(r"^.*/", "", regex=True)).round(1))
    out()
    out("## Stato della ZED durante il run: potenza e GPU nelle pause tra le richieste (campioni a più di 1 s da ogni richiesta)")
    out("ZED accesa se nelle pause VDD_IN > 5 W o GPU > 5% (a riposo senza ZED: ~4 W, GPU 0%).")
    z = zed_in_pauses()
    z.to_csv(OUT / "zed_pause.csv")  # letto da 11 e 14
    tbl(z)
    (OUT / "q6.md").write_text("\n".join(lines))
    print("\n".join(lines))


if __name__ == "__main__":
    main()
