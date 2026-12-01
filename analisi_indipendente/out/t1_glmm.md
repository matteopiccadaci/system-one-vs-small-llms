# GLMM dei test T1 (generato da 15_t1_glmm.py)

Bayesiano, bambi 0.15.0 (PyMC), famiglia Bernoulli con logit; prior predefiniti di bambi. Coefficienti sulla scala logit. HDI = intervallo di massima densità a posteriori. Il piano (REVISIONE §5) chiedeva `glmer` o `brms`: R non c'è su questo Mac, bambi è l'equivalente Python di brms.

## A. T1-A+, MultiStep (4 System One, 7 LLM)

### A, piano giusto (tool + argomenti)

`y ~ s1 * l2n + (1 + l2n | model) + (1 | query) + (1 | query:model)`, 1202 righe, 11 modelli, 8 frasi; divergenze 0; R-hat massimo 1.000; ESS bulk minimo 2359.

| termine | media a posteriori | sd | HDI 95% | P(> 0) | R-hat | ESS |
| --- | --- | --- | --- | --- | --- | --- |
| Intercept | +0.97 | 1.06 | [-1.25, +2.95] | 0.826 | 1.000 | 2602 |
| s1 | -2.84 | 1.40 | [-5.47, +0.02] | 0.029 | 1.000 | 3145 |
| l2n | -0.41 | 0.18 | [-0.76, -0.06] | 0.013 | 1.000 | 4617 |
| s1:l2n | +0.15 | 0.32 | [-0.49, +0.75] | 0.690 | 1.000 | 4828 |
| 1|model_sigma | +2.57 | 0.78 | [+1.25, +4.18] |  | 1.000 | 2498 |
| l2n|model_sigma | +0.26 | 0.19 | [+0.00, +0.61] |  | 1.000 | 2359 |
| 1|query_sigma | +2.12 | 0.68 | [+0.99, +3.52] |  | 1.000 | 3126 |
| 1|query:model_sigma | +2.03 | 0.30 | [+1.45, +2.63] |  | 1.000 | 2892 |

### A, solo i tool

`y ~ s1 * l2n + (1 + l2n | model) + (1 | query) + (1 | query:model)`, 1202 righe, 11 modelli, 8 frasi; divergenze 0; R-hat massimo 1.000; ESS bulk minimo 2398.

| termine | media a posteriori | sd | HDI 95% | P(> 0) | R-hat | ESS |
| --- | --- | --- | --- | --- | --- | --- |
| Intercept | +0.97 | 1.03 | [-1.07, +2.98] | 0.831 | 1.000 | 2905 |
| s1 | -2.63 | 1.40 | [-5.39, +0.10] | 0.037 | 1.000 | 3100 |
| l2n | -0.39 | 0.17 | [-0.75, -0.05] | 0.016 | 1.000 | 4940 |
| s1:l2n | +0.17 | 0.31 | [-0.46, +0.79] | 0.716 | 1.000 | 5628 |
| 1|model_sigma | +2.61 | 0.79 | [+1.32, +4.18] |  | 1.000 | 2398 |
| l2n|model_sigma | +0.25 | 0.18 | [+0.00, +0.59] |  | 1.000 | 2499 |
| 1|query_sigma | +2.13 | 0.66 | [+1.06, +3.46] |  | 1.000 | 3253 |
| 1|query:model_sigma | +1.81 | 0.28 | [+1.29, +2.37] |  | 1.000 | 2831 |

## B. T1-B, braccio nome

Solo tool e pass differiscono in 0 risposte su 1122 (l'unico argomento è la direzione di move_forward_en): il modello è stimato solo sul pass.

### B, principale: pendenza casuale del nome per modello (tev1:4b + 4 LLM)

`y ~ new * perc + (1 | query) + (1 + new | model)`, 1122 righe, 5 modelli, 14 frasi; divergenze 0; R-hat massimo 1.000; ESS bulk minimo 1975.

| termine | media a posteriori | sd | HDI 95% | P(> 0) | R-hat | ESS |
| --- | --- | --- | --- | --- | --- | --- |
| Intercept | +2.81 | 1.03 | [+0.68, +4.75] | 0.992 | 1.000 | 3593 |
| new | +0.21 | 0.63 | [-1.01, +1.42] | 0.667 | 1.000 | 4030 |
| perc | -2.69 | 0.88 | [-4.43, -0.99] | 0.004 | 1.000 | 3238 |
| new:perc | +1.19 | 0.47 | [+0.32, +2.15] | 0.994 | 1.000 | 7300 |
| 1|query_sigma | +1.62 | 0.41 | [+0.91, +2.43] |  | 1.000 | 2253 |
| 1|model_sigma | +1.95 | 0.86 | [+0.75, +3.71] |  | 1.000 | 2973 |
| new|model_sigma | +0.88 | 0.95 | [+0.00, +2.74] |  | 1.000 | 1975 |

### B0, formula scritta in §5 T1-B (senza pendenza casuale)

`y ~ new * perc + (1 | query) + (1 | model)`, 1122 righe, 5 modelli, 14 frasi; divergenze 0; R-hat massimo 1.000; ESS bulk minimo 2463.

| termine | media a posteriori | sd | HDI 95% | P(> 0) | R-hat | ESS |
| --- | --- | --- | --- | --- | --- | --- |
| Intercept | +2.87 | 1.03 | [+0.85, +4.87] | 0.994 | 1.000 | 3035 |
| new | +0.29 | 0.40 | [-0.45, +1.09] | 0.767 | 1.000 | 5767 |
| perc | -2.70 | 0.89 | [-4.44, -0.93] | 0.004 | 1.000 | 3082 |
| new:perc | +1.10 | 0.45 | [+0.20, +1.96] | 0.991 | 1.000 | 5844 |
| 1|query_sigma | +1.61 | 0.40 | [+0.94, +2.41] |  | 1.000 | 2463 |
| 1|model_sigma | +1.88 | 0.80 | [+0.66, +3.48] |  | 1.000 | 2698 |

### B, sensibilità: solo i 4 LLM

`y ~ new * perc + (1 | query) + (1 + new | model)`, 1056 righe, 4 modelli, 14 frasi; divergenze 0; R-hat massimo 1.000; ESS bulk minimo 2407.

| termine | media a posteriori | sd | HDI 95% | P(> 0) | R-hat | ESS |
| --- | --- | --- | --- | --- | --- | --- |
| Intercept | +2.53 | 1.09 | [+0.36, +4.65] | 0.983 | 1.000 | 3490 |
| new | +0.13 | 0.53 | [-0.89, +1.21] | 0.624 | 1.000 | 4760 |
| perc | -2.69 | 0.89 | [-4.38, -0.90] | 0.005 | 1.000 | 3409 |
| new:perc | +1.10 | 0.46 | [+0.20, +1.98] | 0.992 | 1.000 | 5909 |
| 1|query_sigma | +1.60 | 0.41 | [+0.93, +2.39] |  | 1.000 | 2407 |
| 1|model_sigma | +2.00 | 0.96 | [+0.64, +3.98] |  | 1.000 | 3124 |
| new|model_sigma | +0.56 | 0.58 | [+0.00, +1.59] |  | 1.000 | 3093 |

### B, sensibilità: senza see_look_en (la frase che contiene 'look around')

`y ~ new * perc + (1 | query) + (1 + new | model)`, 1040 righe, 5 modelli, 13 frasi; divergenze 0; R-hat massimo 1.010; ESS bulk minimo 1809.

| termine | media a posteriori | sd | HDI 95% | P(> 0) | R-hat | ESS |
| --- | --- | --- | --- | --- | --- | --- |
| Intercept | +2.86 | 1.06 | [+0.61, +4.78] | 0.993 | 1.000 | 3098 |
| new | +0.18 | 0.72 | [-1.36, +1.52] | 0.628 | 1.000 | 4709 |
| perc | -2.80 | 0.92 | [-4.67, -1.04] | 0.003 | 1.000 | 3403 |
| new:perc | +1.06 | 0.48 | [+0.08, +1.95] | 0.986 | 1.000 | 8351 |
| 1|query_sigma | +1.68 | 0.44 | [+0.97, +2.61] |  | 1.000 | 2512 |
| 1|model_sigma | +1.99 | 0.85 | [+0.73, +3.71] |  | 1.000 | 3132 |
| new|model_sigma | +1.20 | 1.10 | [+0.00, +3.32] |  | 1.010 | 1809 |

## C. T1-B, braccio schema (4 LLM, 4 frasi go_to)

### C, tool + argomento

`y ~ enum + (1 | query) + (1 + enum | model)`, 288 righe, 4 modelli, 4 frasi; divergenze 0; R-hat massimo 1.000; ESS bulk minimo 2360.

| termine | media a posteriori | sd | HDI 95% | P(> 0) | R-hat | ESS |
| --- | --- | --- | --- | --- | --- | --- |
| Intercept | +0.45 | 0.62 | [-0.81, +1.66] | 0.802 | 1.000 | 3377 |
| enum | +0.63 | 0.80 | [-1.08, +2.23] | 0.829 | 1.000 | 3024 |
| 1|query_sigma | +1.12 | 0.65 | [+0.26, +2.42] |  | 1.000 | 2627 |
| 1|model_sigma | +0.34 | 0.37 | [+0.00, +1.04] |  | 1.000 | 3148 |
| enum|model_sigma | +1.59 | 1.07 | [+0.13, +3.79] |  | 1.000 | 2360 |

### C, solo il tool

`y ~ enum + (1 | query) + (1 + enum | model)`, 288 righe, 4 modelli, 4 frasi; divergenze 1; R-hat massimo 1.000; ESS bulk minimo 2361.

| termine | media a posteriori | sd | HDI 95% | P(> 0) | R-hat | ESS |
| --- | --- | --- | --- | --- | --- | --- |
| Intercept | +0.88 | 0.77 | [-0.70, +2.39] | 0.878 | 1.000 | 3832 |
| enum | +0.25 | 0.71 | [-1.22, +1.65] | 0.683 | 1.000 | 3517 |
| 1|query_sigma | +1.36 | 0.74 | [+0.34, +2.83] |  | 1.000 | 2711 |
| 1|model_sigma | +0.72 | 0.60 | [+0.00, +1.89] |  | 1.000 | 2686 |
| enum|model_sigma | +1.23 | 1.00 | [+0.00, +3.12] |  | 1.000 | 2361 |
