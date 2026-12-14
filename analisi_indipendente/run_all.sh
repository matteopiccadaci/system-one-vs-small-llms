#!/bin/bash
# Rifà tutta l'analisi indipendente dai dati grezzi (solo lettura di runs*, scrive in out/).
# Prima volta: python3 -m venv .venv && .venv/bin/pip install pandas numpy scipy statsmodels bambi numba
#   (bambi e numba servono ai GLMM di 15 e 16; ci mettono da decine di minuti a più di un'ora)
# 01-11: dati fino al 25/11 (REPORT.md, REVISIONE.md). 12-15: test T1 del 26-27/11 (REPORT_T1.md).
# 16: GLMM con MCMC e SLO della scelta singola. Sintesi di tutto: REPORT_FINALE.md.
# 20-27: campagna R del 03-11/12 (REPORT_FINALE.md §9), uscite in out/r/; 27 (GLMM) richiede circa 25 minuti.
set -e
cd "$(dirname "$0")"
PY=${PY:-.venv/bin/python}   # es. PY=~/.venvs/analisi_r/bin/python ./run_all.sh
for s in 01_inventario 02_carica 03_integrita 04_risorse 05_scelta_singola 06_multistep 07_rename 08_bag 09_validita 10_sensibilita 11_revisione \
         12_t1_carica 13_t1a_multistep 14_t1b_interfaccia 15_t1_glmm 16_scelta_singola_paper \
         20_r_carica 21_r_fattibilita 22_r_nca 23_r_scelta_singola 24_r_nome 25_r_multistep 26_r_validita 27_r_glmm; do
  echo "== $s"; $PY $s.py > /dev/null
done
echo "Risultati in out/ (integrita.md, q2.md, q2_sensibilita.md, q3.md, q4.md, q5.md, q6.md, rev.md;"
echo "  T1: t1_integrita.md, t1a.md, t1b.md, t1_glmm.md; scelta singola per il paper: q2_paper.md; e i CSV)"
echo "Campagna R in out/r/ (r_integrita, r_fattibilita, r_nca, r_scelta_singola, r_nome, r_multistep, r_validita, r_glmm)"
