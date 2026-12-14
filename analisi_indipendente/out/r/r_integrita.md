# Campagna R: integrità dei dati e condizioni (generato da 20_r_carica.py)

Tentativo finale di ogni passo (PIANO_ANALISI_R §1). `incluso` = status=ok in esito.txt, la regola del §3. `riavvio_pulito` = il tentativo è partito in un boot nato da un riavvio per quell'item (falso per gli item 07-14, ripresi nel secondo giro dopo il limite di riavvii).

```
                                   tentativo  riavvio_pulito      evento_finale      status  incluso  righe  attese  fallite fallite_esito richieste_esito  zed_csv_ok  zed_csv_silent
passo                                                                                                                                                                                 
01_tev1-0.8b-bf16/anchor                   1            True               done          ok     True    100     100        0             0             100           0               0
03_llama3.2-3b-instruct-q4_K_M/R1          1            True            breaker     breaker    False    122     144       37            37             122           0               0
03_llama3.2-3b-instruct-q4_K_M/R2          1            True               done          ok     True    150     150       34            34             150           0               0
03_llama3.2-3b-instruct-q4_K_M/R3          1            True            breaker     breaker    False    102     120       43            43             102          99               0
03_llama3.2-3b-instruct-q4_K_M/R4          1            True            breaker     breaker    False    162     280       54            54             162           0               0
03_llama3.2-3b-instruct-q4_K_M/R5          1            True               done          ok     True     80      80       19            19              80           0               0
04_tev1-4b-q4_K_M/R1                       1            True            breaker     breaker    False     10     144       10            10              10           0               0
04_tev1-4b-q4_K_M/R2                       1            True            breaker     breaker    False     30     150       30            30              30           0               0
04_tev1-4b-q4_K_M/R3                       2            True            breaker     breaker    False     10     120       10            10              10          18               0
04_tev1-4b-q4_K_M/R4                       1            True            breaker     breaker    False     10     168       10            10              10           0               0
05_granite4-350m/R1                        1            True               done          ok     True    144     144        3             3             144           0               0
05_granite4-350m/R2                        1            True               done          ok     True    150     150        2             2             150           0               0
05_granite4-350m/R3                        1            True               done          ok     True    120     120        2             2             120          34               0
05_granite4-350m/R4                        1            True               done          ok     True    280     280        7             7             280           0               0
05_granite4-350m/R5                        1            True               done          ok     True     80      80        1             1              80           0               0
06_tev1-0.8b-bf16/anchor                   1            True               done          ok     True    100     100        0             0             100           0               0
07_granite4-3b/R1                          3           False               done          ok     True    144     144       21            21             144           0               0
07_granite4-3b/R2                          3           False               done          ok     True    150     150       17            17             150           0               0
07_granite4-3b/R3                          3           False               done          ok     True    120     120       15            15             120          78               0
07_granite4-3b/R4                          3           False               done          ok     True    280     280       42            42             280           0               0
07_granite4-3b/R5                          3           False               done          ok     True     80      80       11            11              80           0               0
08_qwen3.5-4b-q4_K_M/R1                    3           False            breaker     breaker    False     10     144       10            10              10           0               0
08_qwen3.5-4b-q4_K_M/R2                    3           False            breaker     breaker    False     87     150       59            59              87           0               0
08_qwen3.5-4b-q4_K_M/R3                    3           False            breaker     breaker    False     10     120       10            10              10          32               0
08_qwen3.5-4b-q4_K_M/R4                    3           False            breaker     breaker    False     14     280       12            12              14           0               0
08_qwen3.5-4b-q4_K_M/R5                    3           False            breaker     breaker    False     15      80       13            13              15           0               0
09_lfm2.5-thinking-1.2b-bf16/R1            3           False               done          ok     True    144     144        5             5             144           0               0
09_lfm2.5-thinking-1.2b-bf16/R2            3           False               done          ok     True    150     150       11            11             150           0               0
09_lfm2.5-thinking-1.2b-bf16/R3            3           False               done          ok     True    120     120        6             6             120         218               0
09_lfm2.5-thinking-1.2b-bf16/R4            3           False               done          ok     True    280     280       11            11             280           0               0
09_lfm2.5-thinking-1.2b-bf16/R5            3           False               done          ok     True     80      80        6             6              80           0               0
10_phi4-mini-3.8b-q4_K_M/R1                3           False            breaker     breaker    False     54     144       26            26              54           0               0
10_phi4-mini-3.8b-q4_K_M/R2                3           False            breaker     breaker    False     80     150       48            48              80           0               0
10_phi4-mini-3.8b-q4_K_M/R3                3           False            breaker     breaker    False     10     120       10            10              10          16               0
10_phi4-mini-3.8b-q4_K_M/R4                3           False            breaker     breaker    False     38     280       21            21              38           0               0
10_phi4-mini-3.8b-q4_K_M/R5                3           False            breaker     breaker    False     39      80       22            22              39           0               0
11_tev1-0.8b-bf16/anchor                   3            True               done          ok     True    100     100        0             0             100           0               0
12_d1-omni-600m-bf16/R1                    3           False            breaker     breaker    False     10     144       10            10              10           0               0
12_d1-omni-600m-bf16/R2                    3           False  failed:incomplete  incomplete    False     28     150       28            28              28           0               0
12_d1-omni-600m-bf16/R3                    3           False                zed     breaker    False     10     120       10            10              10           4               3
12_d1-omni-600m-bf16/R4                    3           False            breaker     breaker    False     10     168       10            10              10           0               0
13_qwen3.5-0.8b-bf16/R1                    3           False               done          ok     True    144     144        8             8             144           0               0
13_qwen3.5-0.8b-bf16/R2                    3           False               done          ok     True    150     150        8             8             150           0               0
13_qwen3.5-0.8b-bf16/R3                    3           False                zed          ok     True    120     120       12            12             120         152               3
13_qwen3.5-0.8b-bf16/R4                    3           False               done          ok     True    280     280       15            15             280           0               0
13_qwen3.5-0.8b-bf16/R5                    3           False               done          ok     True     80      80        4             4              80           0               0
14_d1-3b/R1                                3           False               done          ok     True    144     144        0             0             144           0               0
14_d1-3b/R2                                3           False               done          ok     True    150     150        0             0             150           0               0
14_d1-3b/R3                                3           False               done          ok     True    120     120        0             0             120          38               0
14_d1-3b/R4                                3           False               done          ok     True    168     168        0             0             168           0               0
15_nemotron-3-nano-4b-q4_K_M/R1            3            True            breaker     breaker    False    116     144       44            44             116           0               0
15_nemotron-3-nano-4b-q4_K_M/R2            3            True               done          ok     True    150     150       44            44             150           0               0
15_nemotron-3-nano-4b-q4_K_M/R3            2            True                zed     breaker    False    108     120       54            54             108         168               2
15_nemotron-3-nano-4b-q4_K_M/R4            3            True            breaker     breaker    False     65     280       28            28              65           0               0
15_nemotron-3-nano-4b-q4_K_M/R5            3            True               done          ok     True     80      80       34            34              80           0               0
16_tev1-0.8b-bf16/anchor                   1            True               done          ok     True    100     100        0             0             100           0               0
17_tev1-0.8b-bf16/R1                       2            True               done          ok     True    144     144        0             0             144           0               0
17_tev1-0.8b-bf16/R2                       1            True               done          ok     True    150     150        0             0             150           0               0
17_tev1-0.8b-bf16/R3                       1            True               done          ok     True    120     120        0             0             120          32               0
17_tev1-0.8b-bf16/R4                       1            True               done          ok     True    168     168        0             0             168           0               0
18_kev-b2048-c8k-0.8b-bf16/R1              1            True            breaker     breaker    False     10     144       10            10              10           0               0
18_kev-b2048-c8k-0.8b-bf16/R2              1            True            breaker     breaker    False     30     150       30            30              30           0               0
18_kev-b2048-c8k-0.8b-bf16/R3              2            True                zed     breaker    False     10     120       10            10              10           8               6
18_kev-b2048-c8k-0.8b-bf16/R4              1            True            breaker     breaker    False     10     168       10            10              10           0               0
19_qwen3.5-2b-q8_0/R1                      1            True               done          ok     True    144     144       21            21             144           0               0
19_qwen3.5-2b-q8_0/R2                      2            True               done          ok     True    150     150       20            20             150           0               0
19_qwen3.5-2b-q8_0/R3                      2            True                zed          ok     True    120     120       21            21             120         132               5
19_qwen3.5-2b-q8_0/R4                      1            True               done          ok     True    280     280       49            49             280           0               0
19_qwen3.5-2b-q8_0/R5                      1            True               done          ok     True     80      80        9             9              80           0               0
20_d3-2b-q8_0/R1                           1            True               done          ok     True    144     144        0             0             144           0               0
20_d3-2b-q8_0/R2                           1            True               done          ok     True    150     150        3             3             150           0               0
20_d3-2b-q8_0/R3                           1            True               done          ok     True    120     120        0             0             120          32               0
20_d3-2b-q8_0/R4                           1            True               done          ok     True    168     168        0             0             168           0               0
21_tev1-0.8b-bf16/anchor                   1            True               done          ok     True    100     100        0             0             100           0               0
```

Righe e fallite contate qui contro esito.txt: 74 passi su 74 uguali.

## Run (run.json)
```
                                                                                        model        digest  completed  timeout_s  num_ctx selection_only  ollama  mem_mb_start zed_start zed_end  battery_v
step                              tag                                                                                                                                                                       
01_tev1-0.8b-bf16/anchor          id-see_en__sweep                             tev1:0.8b-bf16  e3e061c8b4e6       True        NaN      NaN          False  0.40.9          2525      True    True      12.61
                                  medium__sweep                                tev1:0.8b-bf16  e3e061c8b4e6       True        NaN      NaN          False  0.40.9          5488      True    True      12.61
03_llama3.2-3b-instruct-q4_K_M/R1 ext__sweep                      llama3.2:3b-instruct-q4_K_M  a80c4f17acd5       True      300.0   8192.0           True  0.40.9          1451      True    True      12.61
03_llama3.2-3b-instruct-q4_K_M/R2 hard__sweep                     llama3.2:3b-instruct-q4_K_M  a80c4f17acd5       True      300.0   8192.0           True  0.40.9          4267      True    True      12.61
                                  medium__sweep                   llama3.2:3b-instruct-q4_K_M  a80c4f17acd5       True      300.0   8192.0           True  0.40.9          4392      True    True      12.61
                                  simple__sweep                   llama3.2:3b-instruct-q4_K_M  a80c4f17acd5       True      300.0   8192.0           True  0.40.9          4677      True    True      12.61
03_llama3.2-3b-instruct-q4_K_M/R3 .                               llama3.2:3b-instruct-q4_K_M  a80c4f17acd5       True      300.0   8192.0           None  0.40.9          4877      None    None        NaN
03_llama3.2-3b-instruct-q4_K_M/R4 tag-t1b_name__sweep__names      llama3.2:3b-instruct-q4_K_M  a80c4f17acd5       True      300.0   8192.0           True  0.40.9          4751      True    True      12.61
03_llama3.2-3b-instruct-q4_K_M/R5 tag-t1b_schema__sweep__schemas  llama3.2:3b-instruct-q4_K_M  a80c4f17acd5       True      300.0   8192.0           True  0.40.9          4640      True    True      12.35
04_tev1-4b-q4_K_M/R1              ext__sweep                                   tev1:4b-q4_K_M  608e3a13eec3       True        NaN      NaN          False  0.40.9          4744      True    True      12.61
04_tev1-4b-q4_K_M/R2              hard__sweep                                  tev1:4b-q4_K_M  608e3a13eec3       True        NaN      NaN          False  0.40.9          4352      True    True      12.54
                                  medium__sweep                                tev1:4b-q4_K_M  608e3a13eec3       True        NaN      NaN          False  0.40.9          4467      True    True      12.42
                                  simple__sweep                                tev1:4b-q4_K_M  608e3a13eec3       True        NaN      NaN          False  0.40.9          5499      True    True      12.16
04_tev1-4b-q4_K_M/R3              .                                            tev1:4b-q4_K_M  608e3a13eec3       True        NaN      NaN           None  0.40.9          4830      None    None        NaN
04_tev1-4b-q4_K_M/R4              tag-t1b_name__sweep__names                   tev1:4b-q4_K_M  608e3a13eec3       True        NaN      NaN          False  0.40.9          4696      True    True      12.61
05_granite4-350m/R1               ext__sweep                                    granite4:350m  5eee845b49c4       True      300.0   8192.0           True  0.40.9          1072      True    True      12.61
05_granite4-350m/R2               hard__sweep                                   granite4:350m  5eee845b49c4       True      300.0   8192.0           True  0.40.9          1008      True    True      12.61
                                  medium__sweep                                 granite4:350m  5eee845b49c4       True      300.0   8192.0           True  0.40.9           890      True    True      12.61
                                  simple__sweep                                 granite4:350m  5eee845b49c4       True      300.0   8192.0           True  0.40.9          5501      True    True      12.61
05_granite4-350m/R3               .                                             granite4:350m  5eee845b49c4       True      300.0   8192.0           None  0.40.9          2095      None    None        NaN
05_granite4-350m/R4               tag-t1b_name__sweep__names                    granite4:350m  5eee845b49c4       True      300.0   8192.0           True  0.40.9          3660      True    True      12.61
05_granite4-350m/R5               tag-t1b_schema__sweep__schemas                granite4:350m  5eee845b49c4       True      300.0   8192.0           True  0.40.9          3339      True    True      12.61
06_tev1-0.8b-bf16/anchor          id-see_en__sweep                             tev1:0.8b-bf16  e3e061c8b4e6       True        NaN      NaN          False  0.40.9          2581      True    True      12.61
                                  medium__sweep                                tev1:0.8b-bf16  e3e061c8b4e6       True        NaN      NaN          False  0.40.9          5488      True    True      12.61
07_granite4-3b/R1                 ext__sweep                                      granite4:3b  89962fcc7523       True      300.0   8192.0           True  0.40.9          1231      True    True      12.61
07_granite4-3b/R2                 hard__sweep                                     granite4:3b  89962fcc7523       True      300.0   8192.0           True  0.40.9          1297      True    True      12.61
                                  medium__sweep                                   granite4:3b  89962fcc7523       True      300.0   8192.0           True  0.40.9          1981      True    True      12.61
                                  simple__sweep                                   granite4:3b  89962fcc7523       True      300.0   8192.0           True  0.40.9          4711      True    True      12.61
07_granite4-3b/R3                 .                                               granite4:3b  89962fcc7523       True      300.0   8192.0           None  0.40.9          1324      None    None        NaN
07_granite4-3b/R4                 tag-t1b_name__sweep__names                      granite4:3b  89962fcc7523       True      300.0   8192.0           True  0.40.9          1091      True    True      12.61
07_granite4-3b/R5                 tag-t1b_schema__sweep__schemas                  granite4:3b  89962fcc7523       True      300.0   8192.0           True  0.40.9          4794      True    True      12.61
08_qwen3.5-4b-q4_K_M/R1           ext__sweep                                qwen3.5:4b-q4_K_M  d8b0f5e9760c       True      300.0   8192.0           True  0.40.9          4887      True    True      12.61
08_qwen3.5-4b-q4_K_M/R2           hard__sweep                               qwen3.5:4b-q4_K_M  d8b0f5e9760c       True      300.0   8192.0           True  0.40.9          4883      True    True      12.61
                                  medium__sweep                             qwen3.5:4b-q4_K_M  d8b0f5e9760c       True      300.0   8192.0           True  0.40.9          4826      True    True      12.61
                                  simple__sweep                             qwen3.5:4b-q4_K_M  d8b0f5e9760c       True      300.0   8192.0           True  0.40.9          5317      True    True      12.61
08_qwen3.5-4b-q4_K_M/R3           .                                         qwen3.5:4b-q4_K_M  d8b0f5e9760c       True      300.0   8192.0           None  0.40.9          4985      None    None        NaN
08_qwen3.5-4b-q4_K_M/R4           tag-t1b_name__sweep__names                qwen3.5:4b-q4_K_M  d8b0f5e9760c       True      300.0   8192.0           True  0.40.9          4891      True    True      12.61
08_qwen3.5-4b-q4_K_M/R5           tag-t1b_schema__sweep__schemas            qwen3.5:4b-q4_K_M  d8b0f5e9760c       True      300.0   8192.0           True  0.40.9          4899      True    True      12.61
09_lfm2.5-thinking-1.2b-bf16/R1   ext__sweep                        lfm2.5-thinking:1.2b-bf16  7a6bd9bb72a7       True      300.0   8192.0           True  0.40.9          1652      True    True      12.61
09_lfm2.5-thinking-1.2b-bf16/R2   hard__sweep                       lfm2.5-thinking:1.2b-bf16  7a6bd9bb72a7       True      300.0   8192.0           True  0.40.9           958      True    True      12.61
                                  medium__sweep                     lfm2.5-thinking:1.2b-bf16  7a6bd9bb72a7       True      300.0   8192.0           True  0.40.9          1685      True    True      12.61
                                  simple__sweep                     lfm2.5-thinking:1.2b-bf16  7a6bd9bb72a7       True      300.0   8192.0           True  0.40.9          5362      True    True      12.61
09_lfm2.5-thinking-1.2b-bf16/R3   .                                 lfm2.5-thinking:1.2b-bf16  7a6bd9bb72a7       True      300.0   8192.0           None  0.40.9          1902      None    None        NaN
09_lfm2.5-thinking-1.2b-bf16/R4   tag-t1b_name__sweep__names        lfm2.5-thinking:1.2b-bf16  7a6bd9bb72a7       True      300.0   8192.0           True  0.40.9          1907      True    True      12.61
09_lfm2.5-thinking-1.2b-bf16/R5   tag-t1b_schema__sweep__schemas    lfm2.5-thinking:1.2b-bf16  7a6bd9bb72a7       True      300.0   8192.0           True  0.40.9          2185      True    True      12.61
10_phi4-mini-3.8b-q4_K_M/R1       ext__sweep                            phi4-mini:3.8b-q4_K_M  78fad5d182a7       True      300.0   8192.0           True  0.40.9          4892      True    True      12.61
10_phi4-mini-3.8b-q4_K_M/R2       hard__sweep                           phi4-mini:3.8b-q4_K_M  78fad5d182a7       True      300.0   8192.0           True  0.40.9          4391      True    True      12.61
                                  medium__sweep                         phi4-mini:3.8b-q4_K_M  78fad5d182a7       True      300.0   8192.0           True  0.40.9          4831      True    True      12.61
                                  simple__sweep                         phi4-mini:3.8b-q4_K_M  78fad5d182a7       True      300.0   8192.0           True  0.40.9          4973      True    True      12.61
10_phi4-mini-3.8b-q4_K_M/R3       .                                     phi4-mini:3.8b-q4_K_M  78fad5d182a7       True      300.0   8192.0           None  0.40.9          4899      None    None        NaN
10_phi4-mini-3.8b-q4_K_M/R4       tag-t1b_name__sweep__names            phi4-mini:3.8b-q4_K_M  78fad5d182a7       True      300.0   8192.0           True  0.40.9          4820      True    True      12.61
10_phi4-mini-3.8b-q4_K_M/R5       tag-t1b_schema__sweep__schemas        phi4-mini:3.8b-q4_K_M  78fad5d182a7       True      300.0   8192.0           True  0.40.9          4817      True    True      12.61
11_tev1-0.8b-bf16/anchor          id-see_en__sweep                             tev1:0.8b-bf16  e3e061c8b4e6       True        NaN      NaN          False  0.40.9          2574      True    True      12.61
                                  medium__sweep                                tev1:0.8b-bf16  e3e061c8b4e6       True        NaN      NaN          False  0.40.9          5463      True    True      12.61
12_d1-omni-600m-bf16/R1           ext__sweep                                d1-omni:600m-bf16  c1e95fce6627       True        NaN      NaN          False  0.40.9          4780      True    True      12.61
12_d1-omni-600m-bf16/R2           hard__sweep                               d1-omni:600m-bf16  c1e95fce6627       True        NaN      NaN          False  0.40.9          4761      True    True      12.61
                                  medium__sweep                             d1-omni:600m-bf16  c1e95fce6627       True        NaN      NaN          False  0.40.9          4688      True    True      12.61
                                  simple__sweep                             d1-omni:600m-bf16  c1e95fce6627      False        NaN      NaN          False  0.40.9          4721      True    None      12.61
12_d1-omni-600m-bf16/R3           .                                         d1-omni:600m-bf16  c1e95fce6627       True        NaN      NaN           None  0.40.9          4890      None    None        NaN
12_d1-omni-600m-bf16/R4           tag-t1b_name__sweep__names                d1-omni:600m-bf16  c1e95fce6627       True        NaN      NaN          False  0.40.9          4799      True    True      12.61
13_qwen3.5-0.8b-bf16/R1           ext__sweep                                qwen3.5:0.8b-bf16  53aad6f8ef31       True      300.0   8192.0           True  0.40.9          1658      True    True      12.61
13_qwen3.5-0.8b-bf16/R2           hard__sweep                               qwen3.5:0.8b-bf16  53aad6f8ef31       True      300.0   8192.0           True  0.40.9          1446      True    True      12.61
                                  medium__sweep                             qwen3.5:0.8b-bf16  53aad6f8ef31       True      300.0   8192.0           True  0.40.9           917      True    True      12.61
                                  simple__sweep                             qwen3.5:0.8b-bf16  53aad6f8ef31       True      300.0   8192.0           True  0.40.9          4858      True    True      12.61
13_qwen3.5-0.8b-bf16/R3           .                                         qwen3.5:0.8b-bf16  53aad6f8ef31       True      300.0   8192.0           None  0.40.9          1145      None    None        NaN
13_qwen3.5-0.8b-bf16/R4           tag-t1b_name__sweep__names                qwen3.5:0.8b-bf16  53aad6f8ef31       True      300.0   8192.0           True  0.40.9          4836      True    True      12.61
13_qwen3.5-0.8b-bf16/R5           tag-t1b_schema__sweep__schemas            qwen3.5:0.8b-bf16  53aad6f8ef31       True      300.0   8192.0           True  0.40.9          1101      True    True      12.61
14_d1-3b/R1                       ext__sweep                                            d1:3b  8c2d9ddae441       True        NaN      NaN          False  0.40.9          1004      True    True      12.61
14_d1-3b/R2                       hard__sweep                                           d1:3b  8c2d9ddae441       True        NaN      NaN          False  0.40.9          1013      True    True      12.61
                                  medium__sweep                                         d1:3b  8c2d9ddae441       True        NaN      NaN          False  0.40.9          1032      True    True      12.61
                                  simple__sweep                                         d1:3b  8c2d9ddae441       True        NaN      NaN          False  0.40.9          5378      True    True      12.61
14_d1-3b/R3                       .                                                     d1:3b  8c2d9ddae441       True        NaN      NaN           None  0.40.9          1084      None    None        NaN
14_d1-3b/R4                       tag-t1b_name__sweep__names                            d1:3b  8c2d9ddae441       True        NaN      NaN          False  0.40.9          1009      True    True      12.61
15_nemotron-3-nano-4b-q4_K_M/R1   ext__sweep                        nemotron-3-nano:4b-q4_K_M  6cc467f05439       True      300.0   8192.0           True  0.40.9           963      True    True      12.61
15_nemotron-3-nano-4b-q4_K_M/R2   hard__sweep                       nemotron-3-nano:4b-q4_K_M  6cc467f05439       True      300.0   8192.0           True  0.40.9          1302      True    True      12.61
                                  medium__sweep                     nemotron-3-nano:4b-q4_K_M  6cc467f05439       True      300.0   8192.0           True  0.40.9           896      True    True      12.61
                                  simple__sweep                     nemotron-3-nano:4b-q4_K_M  6cc467f05439       True      300.0   8192.0           True  0.40.9          5459      True    True      12.61
15_nemotron-3-nano-4b-q4_K_M/R3   .                                 nemotron-3-nano:4b-q4_K_M  6cc467f05439       True      300.0   8192.0           None  0.40.9          5599      None    None        NaN
15_nemotron-3-nano-4b-q4_K_M/R4   tag-t1b_name__sweep__names        nemotron-3-nano:4b-q4_K_M  6cc467f05439       True      300.0   8192.0           True  0.40.9          4548      True    True      12.61
15_nemotron-3-nano-4b-q4_K_M/R5   tag-t1b_schema__sweep__schemas    nemotron-3-nano:4b-q4_K_M  6cc467f05439       True      300.0   8192.0           True  0.40.9          4548      True    True      12.61
16_tev1-0.8b-bf16/anchor          id-see_en__sweep                             tev1:0.8b-bf16  e3e061c8b4e6       True        NaN      NaN          False  0.40.9          2527      True    True      12.61
                                  medium__sweep                                tev1:0.8b-bf16  e3e061c8b4e6       True        NaN      NaN          False  0.40.9          5488      True    True      12.61
17_tev1-0.8b-bf16/R1              ext__sweep                                   tev1:0.8b-bf16  e3e061c8b4e6       True        NaN      NaN          False  0.40.9          2461      True    True      12.61
17_tev1-0.8b-bf16/R2              hard__sweep                                  tev1:0.8b-bf16  e3e061c8b4e6       True        NaN      NaN          False  0.40.9          2443      True    True      12.61
                                  medium__sweep                                tev1:0.8b-bf16  e3e061c8b4e6       True        NaN      NaN          False  0.40.9          2521      True    True      12.61
                                  simple__sweep                                tev1:0.8b-bf16  e3e061c8b4e6       True        NaN      NaN          False  0.40.9          5500      True    True      12.61
17_tev1-0.8b-bf16/R3              .                                            tev1:0.8b-bf16  e3e061c8b4e6       True        NaN      NaN           None  0.40.9          2526      None    None        NaN
17_tev1-0.8b-bf16/R4              tag-t1b_name__sweep__names                   tev1:0.8b-bf16  e3e061c8b4e6       True        NaN      NaN          False  0.40.9          2448      True    True      12.61
18_kev-b2048-c8k-0.8b-bf16/R1     ext__sweep                          kev-b2048-c8k:0.8b-bf16  70dc6eaa9ace       True        NaN      NaN          False  0.40.9          4663      True    True      12.61
18_kev-b2048-c8k-0.8b-bf16/R2     hard__sweep                         kev-b2048-c8k:0.8b-bf16  70dc6eaa9ace       True        NaN      NaN          False  0.40.9          4449      True    True      12.61
                                  medium__sweep                       kev-b2048-c8k:0.8b-bf16  70dc6eaa9ace       True        NaN      NaN          False  0.40.9          4390      True    True      12.61
                                  simple__sweep                       kev-b2048-c8k:0.8b-bf16  70dc6eaa9ace       True        NaN      NaN          False  0.40.9          5439      True    True      12.61
18_kev-b2048-c8k-0.8b-bf16/R3     .                                   kev-b2048-c8k:0.8b-bf16  70dc6eaa9ace       True        NaN      NaN           None  0.40.9          4909      None    None        NaN
18_kev-b2048-c8k-0.8b-bf16/R4     tag-t1b_name__sweep__names          kev-b2048-c8k:0.8b-bf16  70dc6eaa9ace       True        NaN      NaN          False  0.40.9          4695      True    True      12.61
19_qwen3.5-2b-q8_0/R1             ext__sweep                                  qwen3.5:2b-q8_0  0689d44085e0       True      300.0   8192.0           True  0.40.9          1115      True    True      12.61
19_qwen3.5-2b-q8_0/R2             hard__sweep                                 qwen3.5:2b-q8_0  0689d44085e0       True      300.0   8192.0           True  0.40.9          1230      True    True      12.61
                                  medium__sweep                               qwen3.5:2b-q8_0  0689d44085e0       True      300.0   8192.0           True  0.40.9          1384      True    True      12.61
                                  simple__sweep                               qwen3.5:2b-q8_0  0689d44085e0       True      300.0   8192.0           True  0.40.9          1158      True    True      12.61
19_qwen3.5-2b-q8_0/R3             .                                           qwen3.5:2b-q8_0  0689d44085e0       True      300.0   8192.0           None  0.40.9          4938      None    None        NaN
19_qwen3.5-2b-q8_0/R4             tag-t1b_name__sweep__names                  qwen3.5:2b-q8_0  0689d44085e0       True      300.0   8192.0           True  0.40.9          4828      True    True      12.61
19_qwen3.5-2b-q8_0/R5             tag-t1b_schema__sweep__schemas              qwen3.5:2b-q8_0  0689d44085e0       True      300.0   8192.0           True  0.40.9          1413      True    True      12.61
20_d3-2b-q8_0/R1                  ext__sweep                                       d3:2b-q8_0  e1b3991aa480       True        NaN      NaN          False  0.40.9           811      True    True      12.61
20_d3-2b-q8_0/R2                  hard__sweep                                      d3:2b-q8_0  e1b3991aa480       True        NaN      NaN          False  0.40.9           807      True    True      12.61
                                  medium__sweep                                    d3:2b-q8_0  e1b3991aa480       True        NaN      NaN          False  0.40.9          4594      True    True      12.61
                                  simple__sweep                                    d3:2b-q8_0  e1b3991aa480       True        NaN      NaN          False  0.40.9          5452      True    True      12.61
20_d3-2b-q8_0/R3                  .                                                d3:2b-q8_0  e1b3991aa480       True        NaN      NaN           None  0.40.9           875      None    None        NaN
20_d3-2b-q8_0/R4                  tag-t1b_name__sweep__names                       d3:2b-q8_0  e1b3991aa480       True        NaN      NaN          False  0.40.9           826      True    True      12.61
21_tev1-0.8b-bf16/anchor          id-see_en__sweep                             tev1:0.8b-bf16  e3e061c8b4e6       True        NaN      NaN          False  0.40.9          2557      True    True      12.61
                                  medium__sweep                                tev1:0.8b-bf16  e3e061c8b4e6       True        NaN      NaN          False  0.40.9          5461      True    True      12.61
```

Digest per modello (uno solo per modello = stessi pesi in tutti i blocchi):
```
                                   digest
model                                    
d1-omni:600m-bf16            c1e95fce6627
d1:3b                        8c2d9ddae441
d3:2b-q8_0                   e1b3991aa480
granite4:350m                5eee845b49c4
granite4:3b                  89962fcc7523
kev-b2048-c8k:0.8b-bf16      70dc6eaa9ace
lfm2.5-thinking:1.2b-bf16    7a6bd9bb72a7
llama3.2:3b-instruct-q4_K_M  a80c4f17acd5
nemotron-3-nano:4b-q4_K_M    6cc467f05439
phi4-mini:3.8b-q4_K_M        78fad5d182a7
qwen3.5:0.8b-bf16            53aad6f8ef31
qwen3.5:2b-q8_0              0689d44085e0
qwen3.5:4b-q4_K_M            d8b0f5e9760c
tev1:0.8b-bf16               e3e061c8b4e6
tev1:4b-q4_K_M               608e3a13eec3
```

## Cause delle richieste fallite
```
causa                        earlyoom  journal mancante  timeout  totale
model                                                                   
d3:2b-q8_0                          3                 0        0       3
tev1:4b-q4_K_M                     60                 0        0      60
d1-omni:600m-bf16                  58                 0        0      58
kev-b2048-c8k:0.8b-bf16            60                 0        0      60
granite4:350m                      14                 0        1      15
lfm2.5-thinking:1.2b-bf16          24                 0       15      39
qwen3.5:0.8b-bf16                  47                 0        0      47
granite4:3b                       106                 0        0     106
qwen3.5:2b-q8_0                   120                 0        0     120
llama3.2:3b-instruct-q4_K_M       187                 0        0     187
nemotron-3-nano:4b-q4_K_M         150                54        0     204
phi4-mini:3.8b-q4_K_M             127                 0        0     127
qwen3.5:4b-q4_K_M                 104                 0        0     104
```

Messaggi d'errore delle fallite che non coincidono con un SIGTERM di earlyoom (prime 3 per modello)

Processi colpiti da earlyoom per item (tutto il periodo dell'item)
```
                                llama-server  nvargus-daemon  ros2  rosbot-bench-s1  tailscaled
item                                                                                           
01_tev1-0.8b-bf16                          0               0     0                0           0
03_llama3.2-3b-instruct-q4_K_M           356               0     0                0           0
04_tev1-4b-q4_K_M                         80               0     0                0           0
05_granite4-350m                          26               0     0                0           0
06_tev1-0.8b-bf16                          0               0     0                0           0
07_granite4-3b                           202               0     0                0           0
08_qwen3.5-4b-q4_K_M                     170               0     0                0           0
09_lfm2.5-thinking-1.2b-bf16              39               0     0                0           0
10_phi4-mini-3.8b-q4_K_M                 195               0     0                0           0
11_tev1-0.8b-bf16                          0               0     0                0           0
12_d1-omni-600m-bf16                      67               0     0                1           0
13_qwen3.5-0.8b-bf16                      86               0     0                0           0
14_d1-3b                                   0               0     0                0           0
15_nemotron-3-nano-4b-q4_K_M             284               0     0                0           0
16_tev1-0.8b-bf16                          0               0     0                0           0
17_tev1-0.8b-bf16                          0               0     0                0           0
18_kev-b2048-c8k-0.8b-bf16               191               1     2                0           1
19_qwen3.5-2b-q8_0                       270               0     0                0           0
20_d3-2b-q8_0                             12               0     0                0           0
21_tev1-0.8b-bf16                          0               0     0                0           0
```

## ZED
Accesa per richiesta = VDD_IN > 5 W o GPU > 5% nella pausa prima della richiesta (soglia di 09_validita.py).
```
block                           R1     R2     R3     R4     R5  anchor
model                                                                 
tev1:0.8b-bf16               100.0   98.0   99.0  100.0    NaN    98.0
d1:3b                        100.0  100.0  100.0  100.0    NaN     NaN
d3:2b-q8_0                   100.0  100.0  100.0  100.0    NaN     NaN
tev1:4b-q4_K_M               100.0  100.0  100.0  100.0    NaN     NaN
d1-omni:600m-bf16            100.0   93.0  100.0  100.0    NaN     NaN
kev-b2048-c8k:0.8b-bf16      100.0  100.0  100.0  100.0    NaN     NaN
granite4:350m                100.0   99.0  100.0  100.0  100.0     NaN
lfm2.5-thinking:1.2b-bf16    100.0  100.0  100.0  100.0  100.0     NaN
qwen3.5:0.8b-bf16            100.0  100.0  100.0  100.0  100.0     NaN
granite4:3b                  100.0  100.0  100.0  100.0  100.0     NaN
qwen3.5:2b-q8_0              100.0  100.0   93.0  100.0  100.0     NaN
llama3.2:3b-instruct-q4_K_M  100.0  100.0  100.0  100.0  100.0     NaN
nemotron-3-nano:4b-q4_K_M    100.0   99.0  100.0  100.0  100.0     NaN
phi4-mini:3.8b-q4_K_M        100.0  100.0  100.0  100.0  100.0     NaN
qwen3.5:4b-q4_K_M            100.0   99.0  100.0  100.0  100.0     NaN
```
Run con la ZED che non pubblica all'inizio o alla fine (run.json):
```
Empty DataFrame
Columns: [nessuno]
Index: []
```