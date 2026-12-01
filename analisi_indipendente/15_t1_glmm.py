"""GLMM dei test T1 (REVISIONE.md §5): regressione logistica a effetti misti, bayesiana con MCMC (NUTS).

Il piano diceva `glmer` o `brms`. R non è installato su questo Mac: uso bambi (PyMC), l'equivalente Python di brms
(stessa sintassi delle formule, stesso tipo di stima). Differenza dichiarata: i prior sono quelli predefiniti di bambi
(debolmente informativi, scalati sui dati), non quelli di brms. Unità = la frase, modello come effetto casuale con
pendenza casuale per modello, come fissato in §5.

Modelli:
  A. T1-A+ (piano giusto e solo tool): y ~ s1 * l2n + (1 + l2n | model) + (1 | query) + (1 | query:model)
     s1 = 1 per System One; l2n = log2(numero di tool), centrato.
  B. T1-B, braccio nome (pass): y ~ new * perc + (1 | query) + (1 + new | model)
     new = 1 per look_around, perc = 1 per le frasi di percezione. L'effetto del nome è l'interazione new:perc.
     B0 = la formula scritta in §5 T1-B, senza pendenza casuale: y ~ new * perc + (1 | query) + (1 | model).
     Sensibilità: solo i 4 LLM; senza see_look_en ("Look around and tell me what's there", che contiene il nome nuovo).
  C. T1-B, braccio schema (pass e solo tool): y ~ enum + (1 | query) + (1 + enum | model), 4 LLM.
Righe: le richieste con risposta. 4 catene x 2000 campioni (2000 di riscaldamento), target_accept 0.95, seme fisso.

Uscita: out/t1_glmm.md
"""

from __future__ import annotations

import os

os.environ.setdefault("PYTENSOR_FLAGS", "mode=NUMBA,cxx=")  # il linker di Xcode recente rifiuta il flag -ld64 di PyTensor

import warnings  # noqa: E402

import arviz as az  # noqa: E402
import bambi as bmb  # noqa: E402
import numpy as np  # noqa: E402
import pandas as pd  # noqa: E402

from ai_lib import OUT  # noqa: E402

warnings.filterwarnings("ignore")
lines: list[str] = []
SEED = 20261130
DRAWS = dict(draws=2000, tune=2000, chains=4, cores=4, target_accept=0.95, random_seed=SEED, progressbar=False)


def out(t: str = "") -> None:
    lines.append(t)


def fit(name: str, formula: str, data: pd.DataFrame, terms: list[str]) -> None:
    model = bmb.Model(formula, data, family="bernoulli")
    idata = model.fit(**DRAWS)
    s = az.summary(idata, var_names=terms, hdi_prob=0.95)
    post = az.extract(idata)
    div = int(idata.sample_stats["diverging"].sum())
    out(f"### {name}")
    out()
    out(f"`{formula}`, {len(data)} righe, {data['model'].nunique()} modelli, {data['query'].nunique()} frasi; "
        f"divergenze {div}; R-hat massimo {s['r_hat'].max():.3f}; ESS bulk minimo {int(s['ess_bulk'].min())}.")
    out()
    out("| termine | media a posteriori | sd | HDI 95% | P(> 0) | R-hat | ESS |")
    out("| --- | --- | --- | --- | --- | --- | --- |")
    for t in terms:
        r = s.loc[t]
        pgt = float((post[t].values > 0).mean()) if t in post and not t.endswith("sigma") else float("nan")
        pg = f"{pgt:.3f}" if np.isfinite(pgt) else ""
        out(f"| {t} | {r['mean']:+.2f} | {r['sd']:.2f} | [{r['hdi_2.5%']:+.2f}, {r['hdi_97.5%']:+.2f}] | {pg} | "
            f"{r['r_hat']:.3f} | {int(r['ess_bulk'])} |")
    out()
    print(name, "fatto", flush=True)


def main() -> None:
    out("# GLMM dei test T1 (generato da 15_t1_glmm.py)")
    out()
    out("Bayesiano, bambi " + bmb.__version__ + " (PyMC), famiglia Bernoulli con logit; prior predefiniti di bambi. Coefficienti "
        "sulla scala logit. HDI = intervallo di massima densità a posteriori. Il piano (REVISIONE §5) chiedeva `glmer` o "
        "`brms`: R non c'è su questo Mac, bambi è l'equivalente Python di brms.")
    out()

    # ------------------------------------------------------------------ A. T1-A+
    a = pd.read_pickle(OUT / "t1a.pkl")
    a = a[~a.failed].copy()
    a["s1"] = a.is_s1.astype(int)
    l2 = np.log2(a.tools_count)
    a["l2n"] = l2 - l2.mean()
    out("## A. T1-A+, MultiStep (4 System One, 7 LLM)")
    out()
    for col, lab in (("passed", "piano giusto (tool + argomenti)"), ("tools_ok_b", "solo i tool")):
        d = a.assign(y=a[col].astype(int))
        fit(f"A, {lab}", "y ~ s1 * l2n + (1 + l2n | model) + (1 | query) + (1 | query:model)", d,
            ["Intercept", "s1", "l2n", "s1:l2n", "1|model_sigma", "l2n|model_sigma", "1|query_sigma", "1|query:model_sigma"])

    # ------------------------------------------------------------------ B. T1-B nome
    b = pd.read_pickle(OUT / "t1b.pkl")
    n = b[b.arm.eq("name") & ~b.failed].copy()
    n["y"] = n.passed.astype(int)
    n["new"] = n.variant.eq("look_around").astype(int)
    n["perc"] = n.stype.eq("percezione").astype(int)
    diff = int((n.passed != n.tool_only).sum())
    out("## B. T1-B, braccio nome")
    out()
    out(f"Solo tool e pass differiscono in {diff} risposte su {len(n)} (l'unico argomento è la direzione di move_forward_en): "
        "il modello è stimato solo sul pass.")
    out()
    terms = ["Intercept", "new", "perc", "new:perc", "1|query_sigma", "1|model_sigma"]
    fit("B, principale: pendenza casuale del nome per modello (tev1:4b + 4 LLM)",
        "y ~ new * perc + (1 | query) + (1 + new | model)", n, terms + ["new|model_sigma"])
    fit("B0, formula scritta in §5 T1-B (senza pendenza casuale)", "y ~ new * perc + (1 | query) + (1 | model)", n, terms)
    fit("B, sensibilità: solo i 4 LLM", "y ~ new * perc + (1 | query) + (1 + new | model)",
        n[~n.is_s1], terms + ["new|model_sigma"])
    fit("B, sensibilità: senza see_look_en (la frase che contiene 'look around')",
        "y ~ new * perc + (1 | query) + (1 + new | model)", n[n["query"].ne("see_look_en")], terms + ["new|model_sigma"])

    # ------------------------------------------------------------------ C. T1-B schema
    s = b[b.arm.eq("schema") & ~b.failed].copy()
    s["enum"] = s.variant.eq("enum").astype(int)
    out("## C. T1-B, braccio schema (4 LLM, 4 frasi go_to)")
    out()
    for col, lab in (("passed", "tool + argomento"), ("tool_only", "solo il tool")):
        d = s.assign(y=s[col].astype(int))
        fit(f"C, {lab}", "y ~ enum + (1 | query) + (1 + enum | model)", d,
            ["Intercept", "enum", "1|query_sigma", "1|model_sigma", "enum|model_sigma"])

    (OUT / "t1_glmm.md").write_text("\n".join(lines))
    print("\n".join(lines))


if __name__ == "__main__":
    main()
