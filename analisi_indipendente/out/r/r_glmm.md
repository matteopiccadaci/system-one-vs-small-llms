# Campagna R: GLMM con MCMC (generato da 27_r_glmm.py)

bambi 0.15.0 (PyMC), Bernoulli con logit, prior predefiniti; scala logit; l2n = log2 N centrato. Modelli inclusi per blocco secondo la regola del §3.

## R1, scelta singola
### R1, pass sulle risposte (primario)

`y ~ s1 * l2n + (1 + l2n | model) + (1 | query) + (1 | query:model)`, 1094 righe, 8 modelli, 18 frasi; divergenze 0; R-hat massimo 1.000; ESS bulk minimo 1730.

| termine | media a posteriori | sd | HDI 95% | P(> 0) | R-hat | ESS |
| --- | --- | --- | --- | --- | --- | --- |
| Intercept | +3.48 | 1.09 | [+1.23, +5.46] | 0.994 | 1.000 | 4090 |
| s1 | +0.46 | 1.38 | [-2.22, +3.27] | 0.641 | 1.000 | 6805 |
| l2n | -0.17 | 0.61 | [-1.45, +1.02] | 0.408 | 1.000 | 5065 |
| s1:l2n | -0.87 | 1.08 | [-2.90, +1.37] | 0.194 | 1.000 | 5569 |
| 1|model_sigma | +2.43 | 1.11 | [+0.65, +4.68] |  | 1.000 | 3183 |
| l2n|model_sigma | +1.27 | 0.67 | [+0.01, +2.55] |  | 1.000 | 2701 |
| 1|query_sigma | +0.97 | 0.46 | [+0.00, +1.77] |  | 1.000 | 1730 |
| 1|query:model_sigma | +1.99 | 0.37 | [+1.30, +2.74] |  | 1.000 | 3773 |

### R1, pass con le fallite come errori (sensibilità)

`y ~ s1 * l2n + (1 + l2n | model) + (1 | query) + (1 | query:model)`, 1152 righe, 8 modelli, 18 frasi; divergenze 1; R-hat massimo 1.000; ESS bulk minimo 1603.

| termine | media a posteriori | sd | HDI 95% | P(> 0) | R-hat | ESS |
| --- | --- | --- | --- | --- | --- | --- |
| Intercept | +2.18 | 0.48 | [+1.22, +3.15] | 0.999 | 1.000 | 5538 |
| s1 | +1.69 | 0.77 | [+0.08, +3.16] | 0.979 | 1.000 | 5539 |
| l2n | +0.19 | 0.40 | [-0.62, +1.00] | 0.723 | 1.000 | 4877 |
| s1:l2n | -1.15 | 0.75 | [-2.69, +0.35] | 0.063 | 1.000 | 5835 |
| 1|model_sigma | +0.85 | 0.58 | [+0.00, +1.97] |  | 1.000 | 1603 |
| l2n|model_sigma | +0.78 | 0.49 | [+0.00, +1.69] |  | 1.000 | 2185 |
| 1|query_sigma | +0.62 | 0.27 | [+0.08, +1.14] |  | 1.000 | 2068 |
| 1|query:model_sigma | +1.22 | 0.20 | [+0.85, +1.65] |  | 1.000 | 3419 |

## R3, MultiStep
### R3, piano giusto (risposte)

`y ~ s1 * l2n + (1 + l2n | model) + (1 | query) + (1 | query:model)`, 904 righe, 8 modelli, 8 frasi; divergenze 0; R-hat massimo 1.000; ESS bulk minimo 2294.

| termine | media a posteriori | sd | HDI 95% | P(> 0) | R-hat | ESS |
| --- | --- | --- | --- | --- | --- | --- |
| Intercept | +1.17 | 1.05 | [-0.88, +3.29] | 0.872 | 1.000 | 4398 |
| s1 | -1.68 | 1.38 | [-4.47, +1.00] | 0.106 | 1.000 | 5119 |
| l2n | -0.57 | 0.24 | [-1.07, -0.10] | 0.014 | 1.000 | 5588 |
| s1:l2n | +0.20 | 0.41 | [-0.64, +1.00] | 0.709 | 1.000 | 6251 |
| 1|model_sigma | +2.32 | 0.80 | [+0.93, +3.91] |  | 1.000 | 2996 |
| l2n|model_sigma | +0.34 | 0.27 | [+0.00, +0.84] |  | 1.000 | 2294 |
| 1|query_sigma | +1.89 | 0.74 | [+0.64, +3.48] |  | 1.000 | 2569 |
| 1|query:model_sigma | +2.49 | 0.44 | [+1.69, +3.34] |  | 1.000 | 2520 |

### R3, solo i tool (risposte)

`y ~ s1 * l2n + (1 + l2n | model) + (1 | query) + (1 | query:model)`, 904 righe, 8 modelli, 8 frasi; divergenze 0; R-hat massimo 1.000; ESS bulk minimo 2531.

| termine | media a posteriori | sd | HDI 95% | P(> 0) | R-hat | ESS |
| --- | --- | --- | --- | --- | --- | --- |
| Intercept | +1.28 | 1.06 | [-0.82, +3.35] | 0.888 | 1.000 | 4259 |
| s1 | -1.75 | 1.40 | [-4.49, +0.98] | 0.102 | 1.000 | 4673 |
| l2n | -0.52 | 0.22 | [-0.94, -0.07] | 0.012 | 1.000 | 6264 |
| s1:l2n | +0.12 | 0.37 | [-0.59, +0.85] | 0.642 | 1.000 | 5637 |
| 1|model_sigma | +2.38 | 0.84 | [+0.97, +4.08] |  | 1.000 | 2872 |
| l2n|model_sigma | +0.29 | 0.25 | [+0.00, +0.76] |  | 1.000 | 2531 |
| 1|query_sigma | +1.99 | 0.75 | [+0.65, +3.53] |  | 1.000 | 2730 |
| 1|query:model_sigma | +2.54 | 0.45 | [+1.72, +3.43] |  | 1.000 | 3134 |

## R4, nome del tool
### R4, tutti i modelli inclusi

`y ~ new * perc + (1 | query) + (1 + new | model)`, 1780 righe, 8 modelli, 14 frasi; divergenze 0; R-hat massimo 1.000; ESS bulk minimo 2379.

| termine | media a posteriori | sd | HDI 95% | P(> 0) | R-hat | ESS |
| --- | --- | --- | --- | --- | --- | --- |
| Intercept | +3.21 | 0.84 | [+1.50, +4.80] | 0.999 | 1.000 | 3460 |
| new | -0.10 | 0.49 | [-1.09, +0.81] | 0.417 | 1.000 | 4654 |
| perc | -2.97 | 0.87 | [-4.67, -1.21] | 0.001 | 1.000 | 3443 |
| new:perc | +1.73 | 0.39 | [+0.94, +2.48] | 1.000 | 1.000 | 7902 |
| 1|query_sigma | +1.66 | 0.44 | [+0.93, +2.51] |  | 1.000 | 2379 |
| 1|model_sigma | +1.42 | 0.49 | [+0.66, +2.37] |  | 1.000 | 2789 |
| new|model_sigma | +0.92 | 0.46 | [+0.14, +1.87] |  | 1.000 | 2573 |

### R4, solo LLM

`y ~ new * perc + (1 | query) + (1 + new | model)`, 1276 righe, 5 modelli, 14 frasi; divergenze 0; R-hat massimo 1.000; ESS bulk minimo 2218.

| termine | media a posteriori | sd | HDI 95% | P(> 0) | R-hat | ESS |
| --- | --- | --- | --- | --- | --- | --- |
| Intercept | +3.22 | 1.11 | [+1.00, +5.31] | 0.997 | 1.000 | 3404 |
| new | -0.27 | 0.52 | [-1.28, +0.75] | 0.305 | 1.000 | 5895 |
| perc | -2.98 | 1.03 | [-4.99, -1.00] | 0.005 | 1.000 | 2737 |
| new:perc | +1.51 | 0.47 | [+0.56, +2.43] | 0.999 | 1.000 | 7403 |
| 1|query_sigma | +1.99 | 0.55 | [+1.11, +3.06] |  | 1.000 | 2218 |
| 1|model_sigma | +1.97 | 0.82 | [+0.76, +3.62] |  | 1.000 | 2856 |
| new|model_sigma | +0.53 | 0.49 | [+0.00, +1.42] |  | 1.000 | 2869 |

### R4, solo System One

`y ~ new * perc + (1 | query) + (1 + new | model)`, 504 righe, 3 modelli, 14 frasi; divergenze 0; R-hat massimo 1.000; ESS bulk minimo 2482.

| termine | media a posteriori | sd | HDI 95% | P(> 0) | R-hat | ESS |
| --- | --- | --- | --- | --- | --- | --- |
| Intercept | +2.71 | 0.90 | [+0.89, +4.47] | 0.994 | 1.000 | 4056 |
| new | +0.12 | 1.08 | [-2.13, +2.15] | 0.576 | 1.000 | 3645 |
| perc | -2.98 | 0.87 | [-4.68, -1.21] | 0.001 | 1.000 | 3594 |
| new:perc | +1.82 | 0.69 | [+0.45, +3.11] | 0.996 | 1.000 | 7195 |
| 1|query_sigma | +1.46 | 0.46 | [+0.70, +2.37] |  | 1.000 | 2518 |
| 1|model_sigma | +0.80 | 0.81 | [+0.00, +2.46] |  | 1.000 | 2632 |
| new|model_sigma | +1.96 | 1.46 | [+0.01, +4.83] |  | 1.000 | 2482 |

### R4, senza see_look_en (la frase che contiene 'look around')

`y ~ new * perc + (1 | query) + (1 + new | model)`, 1654 righe, 8 modelli, 13 frasi; divergenze 0; R-hat massimo 1.000; ESS bulk minimo 2388.

| termine | media a posteriori | sd | HDI 95% | P(> 0) | R-hat | ESS |
| --- | --- | --- | --- | --- | --- | --- |
| Intercept | +3.15 | 0.89 | [+1.31, +4.86] | 0.999 | 1.000 | 3280 |
| new | -0.12 | 0.50 | [-1.12, +0.86] | 0.408 | 1.000 | 4859 |
| perc | -2.85 | 0.96 | [-4.75, -0.96] | 0.004 | 1.000 | 2636 |
| new:perc | +1.50 | 0.40 | [+0.75, +2.32] | 1.000 | 1.000 | 7823 |
| 1|query_sigma | +1.77 | 0.50 | [+0.94, +2.75] |  | 1.000 | 2388 |
| 1|model_sigma | +1.50 | 0.52 | [+0.74, +2.52] |  | 1.000 | 2967 |
| new|model_sigma | +0.98 | 0.48 | [+0.19, +1.99] |  | 1.000 | 2586 |

## R5, schema di go_to (solo LLM)
### R5, tool + argomento

`y ~ enum + (1 | query) + (1 + enum | model)`, 476 righe, 7 modelli, 4 frasi; divergenze 0; R-hat massimo 1.000; ESS bulk minimo 2518.

| termine | media a posteriori | sd | HDI 95% | P(> 0) | R-hat | ESS |
| --- | --- | --- | --- | --- | --- | --- |
| Intercept | +0.59 | 0.80 | [-1.03, +2.17] | 0.795 | 1.000 | 3694 |
| enum | +0.89 | 0.43 | [+0.06, +1.77] | 0.980 | 1.000 | 4386 |
| 1|query_sigma | +1.33 | 0.72 | [+0.39, +2.79] |  | 1.000 | 2518 |
| 1|model_sigma | +1.44 | 0.59 | [+0.54, +2.62] |  | 1.000 | 3133 |
| enum|model_sigma | +0.78 | 0.57 | [+0.00, +1.85] |  | 1.000 | 2711 |

### R5, solo il tool

`y ~ enum + (1 | query) + (1 + enum | model)`, 476 righe, 7 modelli, 4 frasi; divergenze 0; R-hat massimo 1.000; ESS bulk minimo 2889.

| termine | media a posteriori | sd | HDI 95% | P(> 0) | R-hat | ESS |
| --- | --- | --- | --- | --- | --- | --- |
| Intercept | +1.03 | 0.92 | [-0.97, +2.70] | 0.874 | 1.000 | 3861 |
| enum | +0.50 | 0.33 | [-0.16, +1.12] | 0.944 | 1.000 | 7590 |
| 1|query_sigma | +1.47 | 0.76 | [+0.42, +3.00] |  | 1.000 | 3730 |
| 1|model_sigma | +2.00 | 0.78 | [+0.79, +3.59] |  | 1.000 | 2889 |
| enum|model_sigma | +0.39 | 0.36 | [+0.00, +1.07] |  | 1.000 | 4011 |
