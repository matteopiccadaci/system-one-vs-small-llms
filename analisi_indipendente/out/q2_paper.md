# Scelta singola: GLMM con MCMC e SLO con IC esatti (generato da 16_scelta_singola_paper.py)

## SLO di NCA con IC esatti (correttezza >= 95% contando le fallite, tempo di decisione medio <= 10 s)

Il tempo è quello di decisione: per gli LLM è un limite inferiore della latenza end-to-end di NCA (REVISIONE §2.1).

### Query ext (18 frasi, ripetizioni 1-2: stessi stimoli per tutti)
```
                          backend    n  corr_%     IC_esatto  t_medio_s  SLO_corr_stima  SLO_corr_dimostrato  SLO_tempo
model                                                                                                                  
tev1:0.8b-bf16                 S1  144    89.6  [83.4, 94.1]       0.93           False                False       True
tev1:4b-q4_K_M                 S1  144    97.2  [93.0, 99.2]       4.26            True                False       True
d1:3b                          S1  144    93.1  [87.6, 96.6]       2.78           False                False       True
d1-omni:600m-bf16              S1  144    77.8  [70.1, 84.3]       0.26           False                False       True
granite4:350m                 LLM  144    77.8  [70.1, 84.3]       1.46           False                False       True
granite4:3b                   LLM  144    84.7  [77.8, 90.2]      11.48           False                False      False
qwen3.5:0.8b-bf16             LLM  144    87.5  [81.0, 92.4]      10.40           False                False      False
qwen3.5:2b-q8_0               LLM  144    79.9  [72.4, 86.1]      17.14           False                False      False
nemotron-3-nano:4b-q4_K_M     LLM  144    68.8  [60.5, 76.2]      18.80           False                False      False
lfm2.5-thinking:1.2b-bf16     LLM  144    86.1  [79.4, 91.3]      13.52           False                False      False
```

### I tre intenti di NCA (legacy, 50 richieste per modello e query): tool + argomento, fallite = errore
```
                          corr_%                IC_esatto                      t_medio_s              
query                       hard medium simple       hard    medium     simple      hard medium simple
model                                                                                                 
tev1:0.8b-bf16                70     62     96   [55, 82]  [47, 75]  [86, 100]       0.9    0.9    0.8
tev1:4b-q4_K_M                98     62    100  [89, 100]  [47, 75]  [93, 100]       4.5    3.5    3.6
d1:3b                        100     12    100  [93, 100]   [5, 24]  [93, 100]       1.1    2.5    2.6
d1-omni:600m-bf16              0      6    100     [0, 7]   [1, 17]  [93, 100]       0.3    0.2    0.2
granite4:350m                 90     26     96   [78, 97]  [15, 40]  [86, 100]       1.8    1.2    1.1
granite4:3b                   16     70     96    [7, 29]  [55, 82]  [86, 100]       8.7   11.3    5.9
qwen3.5:0.8b-bf16             40     44     94   [26, 55]  [30, 59]   [83, 99]      12.7   19.0    6.3
qwen3.5:2b-q8_0               30     66     94   [18, 45]  [51, 79]   [83, 99]      21.5   20.9    8.6
nemotron-3-nano:4b-q4_K_M     10     68     70    [3, 22]  [53, 80]   [55, 82]      48.5   31.3   14.2
lfm2.5-thinking:1.2b-bf16     74     12     72   [60, 85]   [5, 24]   [58, 84]      22.4   20.9   20.5
```

## GLMM con MCMC (sostituisce le stime variazionali di 05 e 11)

bambi 0.15.0 (PyMC), Bernoulli con logit, prior predefiniti; scala logit; l2n = log2 N centrato.

### G1 (= V3): ext, ripetizioni 1-2, 4 System One + 6 LLM

1347 risposte, 10 modelli (4 System One), 18 query; divergenze 0; R-hat massimo 1.000; ESS bulk minimo 1482.

| termine | media a posteriori | sd | HDI 95% | P(> 0) | R-hat | ESS |
| --- | --- | --- | --- | --- | --- | --- |
| Intercept | +4.07 | 0.93 | [+2.18, +5.82] | 1.000 | 1.000 | 4005 |
| s1 | -0.07 | 1.08 | [-2.23, +2.03] | 0.481 | 1.000 | 5923 |
| l2n | +0.30 | 0.52 | [-0.77, +1.28] | 0.741 | 1.000 | 4792 |
| s1:l2n | -0.90 | 0.84 | [-2.47, +0.93] | 0.133 | 1.000 | 4904 |
| 1|model_sigma | +1.69 | 0.83 | [+0.00, +3.23] |  | 1.000 | 1482 |
| l2n|model_sigma | +1.18 | 0.53 | [+0.26, +2.30] |  | 1.000 | 2489 |
| 1|query_sigma | +1.98 | 0.60 | [+0.95, +3.21] |  | 1.000 | 3028 |
| 1|query:model_sigma | +2.74 | 0.40 | [+1.99, +3.52] |  | 1.000 | 4462 |

### G2 (= V4): G1 senza tev1:0.8b-bf16

1203 risposte, 9 modelli (3 System One), 18 query; divergenze 0; R-hat massimo 1.000; ESS bulk minimo 1768.

| termine | media a posteriori | sd | HDI 95% | P(> 0) | R-hat | ESS |
| --- | --- | --- | --- | --- | --- | --- |
| Intercept | +3.94 | 1.03 | [+1.84, +5.93] | 0.999 | 1.000 | 4037 |
| s1 | +0.12 | 1.28 | [-2.35, +2.70] | 0.544 | 1.000 | 5905 |
| l2n | +0.41 | 0.46 | [-0.53, +1.28] | 0.837 | 1.000 | 4694 |
| s1:l2n | -0.41 | 0.81 | [-1.96, +1.28] | 0.279 | 1.000 | 5342 |
| 1|model_sigma | +2.05 | 0.98 | [+0.34, +4.09] |  | 1.000 | 1768 |
| l2n|model_sigma | +0.88 | 0.53 | [+0.00, +1.85] |  | 1.000 | 2115 |
| 1|query_sigma | +2.29 | 0.73 | [+0.97, +3.73] |  | 1.000 | 2476 |
| 1|query:model_sigma | +2.94 | 0.47 | [+2.07, +3.89] |  | 1.000 | 3585 |

### G3 (= V5): ext, ripetizioni 1-10, 4 System One + 2 granite

4207 risposte, 6 modelli (4 System One), 18 query; divergenze 0; R-hat massimo 1.000; ESS bulk minimo 1204.

| termine | media a posteriori | sd | HDI 95% | P(> 0) | R-hat | ESS |
| --- | --- | --- | --- | --- | --- | --- |
| Intercept | +2.68 | 1.75 | [-0.82, +5.93] | 0.932 | 1.000 | 3965 |
| s1 | -0.00 | 1.76 | [-3.49, +3.43] | 0.503 | 1.000 | 5492 |
| l2n | -0.49 | 0.75 | [-2.00, +0.97] | 0.245 | 1.000 | 3356 |
| s1:l2n | -0.31 | 0.92 | [-2.13, +1.54] | 0.357 | 1.000 | 3103 |
| 1|model_sigma | +3.75 | 1.29 | [+1.48, +6.27] |  | 1.000 | 2661 |
| l2n|model_sigma | +1.35 | 0.62 | [+0.47, +2.61] |  | 1.000 | 3379 |
| 1|query_sigma | +1.79 | 0.66 | [+0.55, +3.24] |  | 1.000 | 1204 |
| 1|query:model_sigma | +3.05 | 0.43 | [+2.27, +3.93] |  | 1.000 | 2416 |
