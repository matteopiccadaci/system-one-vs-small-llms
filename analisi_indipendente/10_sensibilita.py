"""Analisi di sensibilità per la domanda 2 (scelta singola).

a) Errori "XML syntax error" (Ollama non riesce a leggere la chiamata al tool scritta dal modello): contati come
   richiesta fallita (convenzione del ricercatore) oppure come scelta sbagliata.
b) Tempo di decisione degli LLM senza le richieste che seguono subito una richiesta fallita (Ollama ricarica il
   modello e il tempo di caricamento non è registrato nella scelta singola).
c) Accuratezza micro (ogni richiesta pesa uguale) contro macro (ogni query pesa uguale).

Uscita: out/q2_sensibilita.md
"""

from __future__ import annotations

import warnings

import pandas as pd

from ai_lib import OUT
from ai_sets import single_main
from ai_stats import gmean

warnings.filterwarnings("ignore")


def main() -> None:
    s = single_main(with_res=False)
    lines = ["# Sensibilità, scelta singola (generato da 10_sensibilita.py)", ""]
    llm = s[~s.is_s1].sort_values(["run_id", "started_at"]).copy()
    llm["xml"] = llm.error.fillna("").str.contains("XML syntax")
    rows = []
    for suite, reps in (("ext", 2), ("legacy", 10)):
        d = llm[llm.suite.eq(suite) & (llm["index"] <= reps)]
        for m, g in d.groupby("model"):
            ok = g[~g.failed]
            alt = g[~g.failed | g.xml].copy()
            alt.loc[alt.xml, "passed"] = False
            rows.append({"suite": suite, "model": m, "xml": int(g.xml.sum()), "fallite": int(g.failed.sum()),
                         "acc_macro_convenzione": 100 * ok.groupby("query").passed.mean().mean(),
                         "acc_macro_xml_sbagliate": 100 * alt.groupby("query").passed.mean().mean(),
                         "acc_micro_convenzione": 100 * ok.passed.mean()})
    lines += ["## a) e c) Errori XML come scelta sbagliata; micro vs macro", "```",
              pd.DataFrame(rows).set_index(["suite", "model"]).round(1).to_string(), "```", ""]
    llm["prev_failed"] = llm.groupby("run_id").failed.shift(1).fillna(False).astype(bool)
    rows = []
    for suite, reps in (("ext", 2), ("legacy", 10)):
        d = llm[llm.suite.eq(suite) & (llm["index"] <= reps) & ~llm.failed]
        for m, g in d.groupby("model"):
            a = gmean(g.groupby("query").decision_s.median())
            b = gmean(g[~g.prev_failed].groupby("query").decision_s.median())
            rows.append({"suite": suite, "model": m, "dopo_un_fallimento": int(g.prev_failed.sum()),
                         "t_tutte_s": a, "t_senza_post_crash_s": b,
                         "media_aritmetica_tutte_s": g.decision_s.mean(),
                         "media_aritmetica_senza_s": g[~g.prev_failed].decision_s.mean()})
    lines += ["## b) Tempo di decisione LLM senza le richieste dopo un fallimento", "```",
              pd.DataFrame(rows).set_index(["suite", "model"]).round(2).to_string(), "```"]
    (OUT / "q2_sensibilita.md").write_text("\n".join(lines))
    print("\n".join(lines))


if __name__ == "__main__":
    main()
