#!/bin/bash
# Rifà tutta l'analisi indipendente dai dati grezzi (solo lettura di runs*, scrive in out/).
# Prima volta: python3 -m venv .venv && .venv/bin/pip install pandas numpy scipy statsmodels bambi numba
#   (bambi e numba servono ai GLMM di 15 e 16; ci mettono da decine di minuti a più di un'ora)
# 01-11: dati fino al 25/11 (REPORT.md, REVISIONE.md). 12-15: test T1 del 26-27/11 (REPORT_T1.md).
# 16: GLMM con MCMC e SLO della scelta singola. Sintesi di tutto: REPORT_FINALE.md.
set -e
cd "$(dirname "$0")"
PY=.venv/bin/python
for s in 01_inventario 02_carica 03_integrita 04_risorse 05_scelta_singola 06_multistep 07_rename 08_bag 09_validita 10_sensibilita 11_revisione \
         12_t1_carica 13_t1a_multistep 14_t1b_interfaccia 15_t1_glmm 16_scelta_singola_paper; do
  echo "== $s"; $PY $s.py > /dev/null
done
echo "Risultati in out/ (integrita.md, q2.md, q2_sensibilita.md, q3.md, q4.md, q5.md, q6.md, rev.md;"
echo "  T1: t1_integrita.md, t1a.md, t1b.md, t1_glmm.md; scelta singola per il paper: q2_paper.md; e i CSV)"
