"""Campagna R: GLMM bayesiani (MCMC, bambi/PyMC), stesse formule di 15_t1_glmm.py e 16_scelta_singola_paper.py.

Righe = le risposte dei modelli inclusi nel blocco (status=ok, PIANO_ANALISI_R §3). Sensibilità ITT: le fallite come
errori (solo per R1, dove il confronto S1 contro LLM cambia di segno di significatività tra i due esiti).
  R1: y ~ s1 * l2n + (1 + l2n | model) + (1 | query) + (1 | query:model)       (pass)
  R3: stessa formula, piano giusto e solo i tool
  R4: y ~ new * perc + (1 | query) + (1 + new | model)                          (pass); sensibilità: solo LLM, solo S1,
      senza see_look_en
  R5: y ~ enum + (1 | query) + (1 + enum | model)                                (pass e solo il tool), solo LLM
4 catene x 2000 (2000 di riscaldamento), target_accept 0.95 (0.99 per R4 solo S1), seme fisso, prior predefiniti di bambi.

Uscita: out/r/r_glmm.md
"""

from __future__ import annotations

import os

os.environ.setdefault("PYTENSOR_FLAGS", "mode=NUMBA,cxx=")  # il linker di Xcode recente rifiuta il flag -ld64 di PyTensor

import warnings  # noqa: E402

import arviz as az  # noqa: E402
import bambi as bmb  # noqa: E402
import numpy as np  # noqa: E402
import pandas as pd  # noqa: E402

import ai_r  # noqa: E402

warnings.filterwarnings("ignore")
lines: list[str] = []
SEED = 20261211
DRAWS = dict(draws=2000, tune=2000, chains=4, cores=1, target_accept=0.95, random_seed=SEED, progressbar=False)
T_N = ["Intercept", "s1", "l2n", "s1:l2n", "1|model_sigma", "l2n|model_sigma", "1|query_sigma", "1|query:model_sigma"]
T_NAME = ["Intercept", "new", "perc", "new:perc", "1|query_sigma", "1|model_sigma", "new|model_sigma"]
T_ENUM = ["Intercept", "enum", "1|query_sigma", "1|model_sigma", "enum|model_sigma"]


def out(t: str = "") -> None:
    lines.append(t)


def save() -> None:
    (ai_r.OUT_R / "r_glmm.md").write_text("\n".join(lines))


def fit(name: str, formula: str, data: pd.DataFrame, terms: list[str], target_accept: float = 0.95) -> None:
    idata = bmb.Model(formula, data, family="bernoulli").fit(**{**DRAWS, "target_accept": target_accept})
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
        pg = "" if t.endswith("sigma") else f"{float((post[t].values > 0).mean()):.3f}"
        out(f"| {t} | {r['mean']:+.2f} | {r['sd']:.2f} | [{r['hdi_2.5%']:+.2f}, {r['hdi_97.5%']:+.2f}] | {pg} | "
            f"{r['r_hat']:.3f} | {int(r['ess_bulk'])} |")
    out()
    save()
    print(name, "fatto", flush=True)


def with_n(d: pd.DataFrame) -> pd.DataFrame:
    d = d.copy()
    d["s1"] = d.is_s1.astype(int)
    l2 = np.log2(d.tools_count)
    d["l2n"] = l2 - l2.mean()
    return d


def main() -> None:
    a = pd.read_pickle(ai_r.OUT_R / "r_single.pkl")
    m = pd.read_pickle(ai_r.OUT_R / "r_multi.pkl")
    out("# Campagna R: GLMM con MCMC (generato da 27_r_glmm.py)")
    out()
    out("bambi " + bmb.__version__ + " (PyMC), Bernoulli con logit, prior predefiniti; scala logit; l2n = log2 N centrato. "
        "Modelli inclusi per blocco secondo la regola del §3.")
    out()
    out("## R1, scelta singola")
    r1 = with_n(a[a.block.eq("R1") & a.included])
    ok = r1[~r1.failed]
    fit("R1, pass sulle risposte (primario)", "y ~ s1 * l2n + (1 + l2n | model) + (1 | query) + (1 | query:model)",
        ok.assign(y=ok.passed.astype(int)), T_N)
    fit("R1, pass con le fallite come errori (sensibilità)",
        "y ~ s1 * l2n + (1 + l2n | model) + (1 | query) + (1 | query:model)",
        r1.assign(y=(r1.passed & ~r1.failed).astype(int)), T_N)
    out("## R3, MultiStep")
    r3 = with_n(m[m.included])
    ok = r3[~r3.failed]
    for col, lab in (("passed", "piano giusto"), ("tools_ok_b", "solo i tool")):
        fit(f"R3, {lab} (risposte)", "y ~ s1 * l2n + (1 + l2n | model) + (1 | query) + (1 | query:model)",
            ok.assign(y=ok[col].astype(int)), T_N)
    out("## R4, nome del tool")
    n = a[a.block.eq("R4") & a.included & ~a.failed].copy()
    n["y"] = n.passed.astype(int)
    n["new"] = n.variant.eq("look_around").astype(int)
    n["perc"] = n.stype.eq("percezione").astype(int)
    f = "y ~ new * perc + (1 | query) + (1 + new | model)"
    fit("R4, tutti i modelli inclusi", f, n, T_NAME)
    fit("R4, solo LLM", f, n[~n.is_s1], T_NAME)
    # 3 modelli soli: a 0.95 c'erano 12 divergenze su 8000 (run dell'11/12), quindi passo più piccolo
    fit("R4, solo System One", f, n[n.is_s1], T_NAME, target_accept=0.99)
    fit("R4, senza see_look_en (la frase che contiene 'look around')", f, n[n["query"].ne("see_look_en")], T_NAME)
    out("## R5, schema di go_to (solo LLM)")
    s = a[a.block.eq("R5") & a.included & ~a.failed].copy()
    s["enum"] = s.variant.eq("enum").astype(int)
    for col, lab in (("passed", "tool + argomento"), ("tool_only", "solo il tool")):
        fit(f"R5, {lab}", "y ~ enum + (1 | query) + (1 + enum | model)", s.assign(y=s[col].astype(int)), T_ENUM)
    save()
    print("\n".join(lines))


if __name__ == "__main__":
    main()
