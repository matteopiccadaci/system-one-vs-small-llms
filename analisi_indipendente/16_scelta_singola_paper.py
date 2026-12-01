"""Scelta singola (runs/, ottobre): le due analisi che REVISIONE.md chiede per il paper e che 05 e 11 non fanno.

1. GLMM con MCMC al posto del Bayes variazionale (REVISIONE §1.1 e §5: "glmer o brms, con pendenza casuale per
   modello, non variazionale"). Stessi dati e stesse varianti di 11_revisione.py, sezione A:
     G1 = V3: ext, ripetizioni 1-2, 4 System One + 6 LLM, pendenza casuale di log2 N per modello
     G2 = V4: G1 senza tev1:0.8b-bf16
     G3 = V5: ext, ripetizioni 1-10, 4 System One + 2 granite, pendenza casuale
   y ~ s1 * l2n + (1 + l2n | model) + (1 | query) + (1 | query:model), bambi (PyMC), prior predefiniti, 4 catene x 2000.
2. SLO di NCA con IC esatti (Clopper-Pearson): correttezza >= 95% contando le fallite come errori, tempo di decisione
   medio <= 10 s; per modello sulle query ext (ripetizioni 1-2) e per intento sulle 3 query legacy di NCA.

Uscita: out/q2_paper.md
"""

from __future__ import annotations

import os

os.environ.setdefault("PYTENSOR_FLAGS", "mode=NUMBA,cxx=")  # il linker di Xcode recente rifiuta il flag -ld64 di PyTensor

import warnings  # noqa: E402

import arviz as az  # noqa: E402
import bambi as bmb  # noqa: E402
import numpy as np  # noqa: E402
import pandas as pd  # noqa: E402
from scipy import stats  # noqa: E402

from ai_lib import OUT  # noqa: E402
from ai_sets import single_main  # noqa: E402

warnings.filterwarnings("ignore")
lines: list[str] = []
SEED = 20261130
# cores=1: le catene una dopo l'altra nello stesso processo, così numba compila una volta sola
DRAWS = dict(draws=2000, tune=2000, chains=4, cores=1, target_accept=0.95, random_seed=SEED, progressbar=False)
S1_MAIN = ["tev1:0.8b-bf16", "tev1:4b-q4_K_M", "d1:3b", "d1-omni:600m-bf16"]
LLM_MAIN = ["granite4:350m", "granite4:3b", "qwen3.5:0.8b-bf16", "qwen3.5:2b-q8_0", "nemotron-3-nano:4b-q4_K_M",
            "lfm2.5-thinking:1.2b-bf16"]
TERMS = ["Intercept", "s1", "l2n", "s1:l2n", "1|model_sigma", "l2n|model_sigma", "1|query_sigma", "1|query:model_sigma"]


def out(t: str = "") -> None:
    lines.append(t)


def tbl(df: pd.DataFrame) -> None:
    out("```")
    out(df.to_string())
    out("```")


def cp(k: int, n: int) -> tuple[float, float]:
    ci = stats.binomtest(int(k), int(n)).proportion_ci(method="exact")
    return ci.low, ci.high


def fit(name: str, d: pd.DataFrame) -> None:
    ok = d[~d.failed].copy()
    ok["y"] = ok.passed.astype(int)
    ok["s1"] = ok.is_s1.astype(int)
    l2 = np.log2(ok.tools_count)
    ok["l2n"] = l2 - l2.mean()
    formula = "y ~ s1 * l2n + (1 + l2n | model) + (1 | query) + (1 | query:model)"
    idata = bmb.Model(formula, ok, family="bernoulli").fit(**DRAWS)
    s = az.summary(idata, var_names=TERMS, hdi_prob=0.95)
    post = az.extract(idata)
    div = int(idata.sample_stats["diverging"].sum())
    out(f"### {name}")
    out()
    out(f"{len(ok)} risposte, {ok.model.nunique()} modelli ({int(ok.is_s1.groupby(ok.model).first().sum())} System One), "
        f"{ok['query'].nunique()} query; divergenze {div}; R-hat massimo {s['r_hat'].max():.3f}; "
        f"ESS bulk minimo {int(s['ess_bulk'].min())}.")
    out()
    out("| termine | media a posteriori | sd | HDI 95% | P(> 0) | R-hat | ESS |")
    out("| --- | --- | --- | --- | --- | --- | --- |")
    for t in TERMS:
        r = s.loc[t]
        pg = "" if t.endswith("sigma") else f"{float((post[t].values > 0).mean()):.3f}"
        out(f"| {t} | {r['mean']:+.2f} | {r['sd']:.2f} | [{r['hdi_2.5%']:+.2f}, {r['hdi_97.5%']:+.2f}] | {pg} | "
            f"{r['r_hat']:.3f} | {int(r['ess_bulk'])} |")
    out()
    print(name, "fatto", flush=True)


def slo(s: pd.DataFrame) -> None:
    out("## SLO di NCA con IC esatti (correttezza >= 95% contando le fallite, tempo di decisione medio <= 10 s)")
    out()
    out("Il tempo è quello di decisione: per gli LLM è un limite inferiore della latenza end-to-end di NCA (REVISIONE §2.1).")
    out()
    rows = []
    d = s[s.suite.eq("ext") & (s["index"] <= 2) & s.model.isin(S1_MAIN + LLM_MAIN)]
    for m, g in d.groupby("model"):
        k, n = int((g.passed & ~g.failed).sum()), len(g)
        lo, hi = cp(k, n)
        t = g.loc[~g.failed, "decision_s"].dropna()
        rows.append({"model": m, "backend": "S1" if m in S1_MAIN else "LLM", "n": n, "corr_%": round(100 * k / n, 1),
                     "IC_esatto": f"[{100*lo:.1f}, {100*hi:.1f}]", "t_medio_s": round(t.mean(), 2),
                     "SLO_corr_stima": k / n >= 0.95, "SLO_corr_dimostrato": lo >= 0.95, "SLO_tempo": t.mean() <= 10})
    t = pd.DataFrame(rows).set_index("model")
    out("### Query ext (18 frasi, ripetizioni 1-2: stessi stimoli per tutti)")
    tbl(t.loc[[m for m in S1_MAIN + LLM_MAIN if m in t.index]])
    out()
    out("### I tre intenti di NCA (legacy, 50 richieste per modello e query): tool + argomento, fallite = errore")
    rows = []
    d = s[s.suite.eq("legacy") & s.model.isin(S1_MAIN + LLM_MAIN)]
    for (m, q), g in d.groupby(["model", "query"]):
        k, n = int((g.passed & ~g.failed).sum()), len(g)
        kt = int((g.tool_ok.eq("T") & ~g.failed).sum())
        lo, hi = cp(k, n)
        rows.append({"model": m, "query": q, "n": n, "tool_%": round(100 * kt / n), "corr_%": round(100 * k / n),
                     "IC_esatto": f"[{100*lo:.0f}, {100*hi:.0f}]",
                     "t_medio_s": round(g.loc[~g.failed, "decision_s"].mean(), 1)})
    t = pd.DataFrame(rows)
    piv = t.pivot(index="model", columns="query", values=["corr_%", "IC_esatto", "t_medio_s"])
    tbl(piv.loc[[m for m in S1_MAIN + LLM_MAIN if m in piv.index]])
    out()


def main() -> None:
    s = single_main()
    out("# Scelta singola: GLMM con MCMC e SLO con IC esatti (generato da 16_scelta_singola_paper.py)")
    out()
    slo(s)
    out("## GLMM con MCMC (sostituisce le stime variazionali di 05 e 11)")
    out()
    out("bambi " + bmb.__version__ + " (PyMC), Bernoulli con logit, prior predefiniti; scala logit; l2n = log2 N centrato.")
    out()
    ext = s[s.suite.eq("ext")]
    base = ext[(ext["index"] <= 2) & ext.model.isin(S1_MAIN + LLM_MAIN)]
    fit("G1 (= V3): ext, ripetizioni 1-2, 4 System One + 6 LLM", base)
    fit("G2 (= V4): G1 senza tev1:0.8b-bf16", base[base.model.ne("tev1:0.8b-bf16")])
    fit("G3 (= V5): ext, ripetizioni 1-10, 4 System One + 2 granite", ext[ext.model.isin(S1_MAIN + ["granite4:350m", "granite4:3b"])])
    (OUT / "q2_paper.md").write_text("\n".join(lines))
    print("\n".join(lines))


if __name__ == "__main__":
    main()
