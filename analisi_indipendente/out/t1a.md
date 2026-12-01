# T1-A+: MultiStep omogeneo (generato da 13_t1a_multistep.py)

8 frasi x 5 set (7, 10, 18, 25, 36 tool) x 3 ripetizioni = 120 piani per modello; stessi ordini dei tool per tutti i modelli. Percentuali = media sulle 8 frasi (ogni frase pesa uguale), IC 95% bootstrap sulle frasi.

## Per modello
```
                          backend  richieste  fallite  fallite_%  ZED_accesa_%  piano_ok_%  IC_piano  solo_tool_%   IC_tool  primo_ok_%   IC_primo  piano_ok_fallite_errore_%  solo_tool_fallite_errore_%  t_piano_s            IC_t  t_ultimo_tool_s  t_piano_medio_s  passi_medi  piani_con_ripetizioni_%
model                                                                                                                                                                                                                                                                                                      
tev1:0.8b-bf16                 S1        120        0        0.0           100        10.0   [0, 23]         10.0   [0, 23]        49.2   [22, 77]                       10.0                        10.0       2.54    [2.10, 3.00]             2.15             3.65        3.50                     67.5
tev1:4b-q4_K_M                 S1        120        0        0.0           100        43.3  [18, 70]         55.0  [29, 79]        55.8   [28, 81]                       43.3                        55.0      10.18   [9.68, 10.73]             7.03            13.04        2.04                     11.7
d1:3b                          S1        120        3        2.5             3        50.2  [24, 77]         50.2  [24, 77]        66.1   [39, 89]                       48.3                        48.3       2.13    [1.85, 2.39]             1.49             2.89        2.06                      9.4
d1-omni:600m-bf16              S1        120        0        0.0           100         0.0    [0, 0]          0.0    [0, 0]        43.3   [12, 75]                        0.0                         0.0       0.88    [0.58, 1.25]             0.37             1.07        3.88                     78.3
granite4:350m                 LLM        120        3        2.5            99        46.7  [25, 69]         49.3  [29, 71]        72.9   [53, 90]                       45.8                        48.3       2.71    [2.21, 3.27]             1.87             2.86        2.12                      3.4
granite4:3b                   LLM        120        9        7.5            15        89.6  [76, 98]         89.6  [76, 98]        98.1  [96, 100]                       83.3                        83.3       8.70   [7.17, 10.98]             5.33             9.72        2.21                      1.8
qwen3.5:0.8b-bf16             LLM        120       12       10.0           100        74.4  [55, 92]         74.4  [55, 92]        87.4   [70, 99]                       67.5                        67.5      28.30  [24.03, 32.45]            17.07            31.98        2.60                      4.6
qwen3.5:2b-q8_0               LLM        120        9        7.5             2        84.0  [67, 97]         84.0  [67, 97]        94.9   [89, 99]                       76.7                        76.7      22.92  [18.92, 27.36]            13.45            25.79        2.21                      1.8
qwen3.5:4b-q4_K_M             LLM        120       38       31.7             1        80.7  [56, 98]         80.7  [56, 98]        98.8  [96, 100]                       55.0                        55.0      32.39  [26.92, 37.93]            20.40            34.48        2.12                      0.0
nemotron-3-nano:4b-q4_K_M     LLM        120       40       33.3            42        48.8  [27, 72]         48.8  [27, 72]        70.2   [49, 87]                       30.0                        30.0      21.80  [17.83, 26.72]            14.00            28.52        1.79                      2.5
lfm2.5-thinking:1.2b-bf16     LLM        120        4        3.3           100        54.0  [33, 74]         54.9  [33, 75]        75.9   [58, 89]                       51.7                        52.5      45.41  [30.75, 63.61]            20.12            54.26        1.47                      0.0
```

## System One contro LLM
Permutazione esatta tra modelli: 4 System One contro 7 LLM, 330 assegnazioni, p minimo 0.0030. Ogni modello pesa uguale; il valore di un modello è la media sulle 8 frasi.

| misura | S1 | LLM | differenza | p |
| --- | --- | --- | --- | --- |
| piano giusto (risposte) | 25.9% | 68.3% | -42.4 punti | 0.0121 |
| solo tool (risposte) | 28.8% | 68.8% | -40.0 punti | 0.0303 |
| primo passo giusto | 53.6% | 85.5% | -31.9 punti | 0.0061 |
| piano giusto, fallite = errore | 25.4% | 58.6% | -33.2 punti | 0.0364 |
| solo tool, fallite = errore | 28.3% | 59.0% | -30.7 punti | 0.0576 |
| richieste fallite | 0.6% | 13.7% | -13.1 punti | 0.0788 |
| tempo del piano (media geometrica) | 2.64 s | 17.44 s | LLM 6.6 volte | 0.0212 |
| tempo fino all'ultimo tool (media geometrica) | 1.70 s | 10.40 s | LLM 6.1 volte | 0.0242 |

Classifica per piano giusto (1 = migliore): granite4:3b 1, qwen3.5:2b-q8_0 2, qwen3.5:4b-q4_K_M 3, qwen3.5:0.8b-bf16 4, lfm2.5-thinking:1.2b-bf16 5, d1:3b 6, nemotron-3-nano:4b-q4_K_M 7, granite4:350m 8, tev1:4b-q4_K_M 9, tev1:0.8b-bf16 10, d1-omni:600m-bf16 11

Senza d1-omni:600m (0% di piani giusti, il peggiore) la differenza resta? Permutazione 3 contro 7:
- piano_ok_%: S1 34.5, LLM 68.3, p = 0.0417 (p minimo 0.0083)
- solo_tool_%: S1 38.4, LLM 68.8, p = 0.1000 (p minimo 0.0083)
- primo_ok_%: S1 57.0, LLM 85.5, p = 0.0167 (p minimo 0.0083)

## Per frase
Piano giusto (%)
```
query                      battery_and_look  battery_then_forward  go_then_right  left_then_right  look_backpack_left  look_then_person  person_then_stop  topics_nodes_battery
model                                                                                                                                                                          
tev1:0.8b-bf16                          0.0                   0.0            0.0             53.3                 0.0               0.0              26.7                   0.0
tev1:4b-q4_K_M                          0.0                  80.0           86.7              0.0                 0.0              40.0              93.3                  46.7
d1:3b                                   0.0                 100.0           26.7            100.0                 0.0              85.7              35.7                  53.3
d1-omni:600m-bf16                       0.0                   0.0            0.0              0.0                 0.0               0.0               0.0                   0.0
granite4:350m                           0.0                 100.0           66.7             73.3                 7.1              20.0              40.0                  66.7
granite4:3b                            46.2                 100.0          100.0            100.0                92.9              93.3              84.6                 100.0
qwen3.5:0.8b-bf16                     100.0                 100.0           50.0             93.3                57.1              71.4              23.1                 100.0
qwen3.5:2b-q8_0                        26.7                 100.0           80.0             92.9                92.3             100.0              80.0                 100.0
qwen3.5:4b-q4_K_M                       0.0                 100.0           90.0            100.0                88.9             100.0              66.7                 100.0
nemotron-3-nano:4b-q4_K_M               0.0                  50.0           30.0             88.9                50.0              60.0              11.1                 100.0
lfm2.5-thinking:1.2b-bf16              13.3                  80.0           80.0             84.6                 0.0              42.9              60.0                  71.4
```
Solo tool (%)
```
query                      battery_and_look  battery_then_forward  go_then_right  left_then_right  look_backpack_left  look_then_person  person_then_stop  topics_nodes_battery
model                                                                                                                                                                          
tev1:0.8b-bf16                          0.0                   0.0            0.0             53.3                 0.0               0.0              26.7                   0.0
tev1:4b-q4_K_M                          0.0                  80.0           86.7             93.3                 0.0              40.0              93.3                  46.7
d1:3b                                   0.0                 100.0           26.7            100.0                 0.0              85.7              35.7                  53.3
d1-omni:600m-bf16                       0.0                   0.0            0.0              0.0                 0.0               0.0               0.0                   0.0
granite4:350m                           0.0                 100.0           66.7             73.3                21.4              20.0              46.7                  66.7
granite4:3b                            46.2                 100.0          100.0            100.0                92.9              93.3              84.6                 100.0
qwen3.5:0.8b-bf16                     100.0                 100.0           50.0             93.3                57.1              71.4              23.1                 100.0
qwen3.5:2b-q8_0                        26.7                 100.0           80.0             92.9                92.3             100.0              80.0                 100.0
qwen3.5:4b-q4_K_M                       0.0                 100.0           90.0            100.0                88.9             100.0              66.7                 100.0
nemotron-3-nano:4b-q4_K_M               0.0                  50.0           30.0             88.9                50.0              60.0              11.1                 100.0
lfm2.5-thinking:1.2b-bf16              13.3                  80.0           86.7             84.6                 0.0              42.9              60.0                  71.4
```
Primo passo giusto (%)
```
query                      battery_and_look  battery_then_forward  go_then_right  left_then_right  look_backpack_left  look_then_person  person_then_stop  topics_nodes_battery
model                                                                                                                                                                          
tev1:0.8b-bf16                         93.3                  93.3           13.3            100.0                 0.0              40.0              53.3                   0.0
tev1:4b-q4_K_M                        100.0                  80.0           86.7              0.0                 0.0              40.0              93.3                  46.7
d1:3b                                 100.0                 100.0           26.7            100.0                 0.0              92.9              35.7                  73.3
d1-omni:600m-bf16                     100.0                  80.0            0.0            100.0                 0.0               0.0               0.0                  66.7
granite4:350m                         100.0                 100.0           73.3             80.0                50.0              20.0              60.0                 100.0
granite4:3b                           100.0                 100.0          100.0            100.0                92.9             100.0              92.3                 100.0
qwen3.5:0.8b-bf16                     100.0                 100.0           75.0             93.3               100.0             100.0              30.8                 100.0
qwen3.5:2b-q8_0                       100.0                 100.0           80.0             92.9               100.0             100.0              86.7                 100.0
qwen3.5:4b-q4_K_M                     100.0                 100.0           90.0            100.0               100.0             100.0             100.0                 100.0
nemotron-3-nano:4b-q4_K_M              91.7                  66.7           40.0             88.9                83.3              80.0              11.1                 100.0
lfm2.5-thinking:1.2b-bf16             100.0                  80.0           93.3             84.6                20.0              71.4              86.7                  71.4
```
Tempo del piano, mediana (s)
```
query                      battery_and_look  battery_then_forward  go_then_right  left_then_right  look_backpack_left  look_then_person  person_then_stop  topics_nodes_battery
model                                                                                                                                                                          
tev1:0.8b-bf16                          3.3                   3.2            3.0              2.3                 2.3               2.0               1.6                   3.3
tev1:4b-q4_K_M                          8.9                   9.6           10.6             10.3                10.6              10.1               9.9                  11.7
d1:3b                                   1.4                   2.1            2.3              2.2                 2.4               2.1               2.2                   2.8
d1-omni:600m-bf16                       1.1                   1.1            1.4              1.3                 1.4               0.3               0.5                   0.8
granite4:350m                           1.5                   2.7            2.5              2.3                 3.7               3.0               2.7                   4.1
granite4:3b                             8.0                   6.5            6.8              6.5                10.7              10.1               7.6                  17.4
qwen3.5:0.8b-bf16                      24.1                  17.5           29.7             31.7                36.7              29.5              35.4                  27.0
qwen3.5:2b-q8_0                        13.7                  16.6           25.6             20.6                32.6              25.6              25.9                  29.4
qwen3.5:4b-q4_K_M                      18.5                  28.2           34.0             28.6                43.8              34.2              41.5                  38.4
nemotron-3-nano:4b-q4_K_M              13.7                  16.6           26.1             16.3                32.9              23.5              22.4                  30.6
lfm2.5-thinking:1.2b-bf16              15.0                  39.1           54.8             41.8                84.6              84.2              34.3                  55.0
```
Piano giusto (%) per tipo di frase
```
qtype                      2 tool  2 tool, senza ordine  3 tool
model                                                          
tev1:0.8b-bf16               16.0                   0.0     0.0
tev1:4b-q4_K_M               60.0                   0.0    23.3
d1:3b                        69.6                   0.0    26.7
d1-omni:600m-bf16             0.0                   0.0     0.0
granite4:350m                60.0                   0.0    36.9
granite4:3b                  95.6                  46.2    96.4
qwen3.5:0.8b-bf16            67.6                 100.0    78.6
qwen3.5:2b-q8_0              90.6                  26.7    96.2
qwen3.5:4b-q4_K_M            91.3                   0.0    94.4
nemotron-3-nano:4b-q4_K_M    48.0                   0.0    75.0
lfm2.5-thinking:1.2b-bf16    69.5                  13.3    35.7
```

## Per numero di tool
Piano giusto (%)
```
tools_count                 7.0   10.0  18.0  25.0  36.0
model                                                   
tev1:0.8b-bf16               8.3   8.3  16.7  16.7   0.0
tev1:4b-q4_K_M              45.8  50.0  54.2  33.3  33.3
d1:3b                       50.0  50.0  54.2  45.8  50.0
d1-omni:600m-bf16            0.0   0.0   0.0   0.0   0.0
granite4:350m               58.3  50.0  45.8  45.8  33.3
granite4:3b                100.0  85.4  91.7  83.3  87.5
qwen3.5:0.8b-bf16           72.9  91.7  70.8  62.5  77.1
qwen3.5:2b-q8_0             81.2  83.3  83.3  87.5  83.3
qwen3.5:4b-q4_K_M           75.0  85.7  75.0  64.3  85.7
nemotron-3-nano:4b-q4_K_M   56.2  70.8  52.1  38.1  21.4
lfm2.5-thinking:1.2b-bf16   47.9  66.7  47.9  50.0  54.2
```
Primo passo giusto (%)
```
tools_count                 7.0    10.0   18.0   25.0   36.0
model                                                       
tev1:0.8b-bf16              54.2   50.0   45.8   58.3   37.5
tev1:4b-q4_K_M              58.3   62.5   66.7   45.8   45.8
d1:3b                       66.7   75.0   66.7   58.3   62.5
d1-omni:600m-bf16           45.8   50.0   50.0   37.5   33.3
granite4:350m               83.3   66.7   70.8   79.2   66.7
granite4:3b                100.0   95.8  100.0   95.8  100.0
qwen3.5:0.8b-bf16           89.6   91.7   91.7   79.2   89.6
qwen3.5:2b-q8_0             91.7   91.7   95.8  100.0   95.8
qwen3.5:4b-q4_K_M           87.5  100.0  100.0  100.0  100.0
nemotron-3-nano:4b-q4_K_M   64.6   83.3   81.2   64.3   64.3
lfm2.5-thinking:1.2b-bf16   60.4   83.3   72.9   77.1   83.3
```
Tempo del piano (s)
```
tools_count                7.0   10.0  18.0  25.0  36.0
model                                                  
tev1:0.8b-bf16              1.8   1.7   2.1   4.1   7.9
tev1:4b-q4_K_M              7.6   7.4  10.2  17.1  22.9
d1:3b                       1.3   1.6   2.1   3.9   5.3
d1-omni:600m-bf16           0.9   0.7   1.0   0.9   1.2
granite4:350m               2.3   2.5   2.5   3.0   3.4
granite4:3b                 7.5   7.2   8.4  10.4  12.7
qwen3.5:0.8b-bf16          24.9  29.1  30.0  29.7  29.2
qwen3.5:2b-q8_0            22.2  20.8  21.9  25.5  26.3
qwen3.5:4b-q4_K_M          27.3  27.0  31.8  38.3  39.1
nemotron-3-nano:4b-q4_K_M  20.3  18.2  24.4  28.0  31.3
lfm2.5-thinking:1.2b-bf16  53.8  48.4  48.8  42.3  41.6
```
Richieste fallite (%)
```
tools_count                7.0   10.0  18.0  25.0  36.0
model                                                  
tev1:0.8b-bf16              0.0   0.0   0.0   0.0   0.0
tev1:4b-q4_K_M              0.0   0.0   0.0   0.0   0.0
d1:3b                       0.0   0.0   4.2   0.0   8.3
d1-omni:600m-bf16           0.0   0.0   0.0   0.0   0.0
granite4:350m              12.5   0.0   0.0   0.0   0.0
granite4:3b                12.5   4.2   8.3   0.0  12.5
qwen3.5:0.8b-bf16           8.3  12.5   4.2   8.3  16.7
qwen3.5:2b-q8_0             8.3   4.2   8.3  12.5   4.2
qwen3.5:4b-q4_K_M          16.7  45.8  25.0  25.0  45.8
nemotron-3-nano:4b-q4_K_M  25.0  33.3  37.5  33.3  37.5
lfm2.5-thinking:1.2b-bf16   4.2   0.0   8.3   4.2   0.0
```
Variazione 7 -> 36 tool per modello (punti, piano giusto; media sulle frasi) e rapporto dei tempi
```
                               7    36  diff_punti  tempo_36/7
model                                                         
tev1:0.8b-bf16               8.0   0.0        -8.0         4.4
tev1:4b-q4_K_M              46.0  33.0       -12.0         3.0
d1:3b                       50.0  50.0         0.0         4.0
d1-omni:600m-bf16            0.0   0.0         0.0         1.4
granite4:350m               58.0  33.0       -25.0         1.5
granite4:3b                100.0  88.0       -12.0         1.7
qwen3.5:0.8b-bf16           73.0  77.0         4.0         1.2
qwen3.5:2b-q8_0             81.0  83.0         2.0         1.2
qwen3.5:4b-q4_K_M           75.0  86.0        11.0         1.4
nemotron-3-nano:4b-q4_K_M   56.0  21.0       -35.0         1.5
lfm2.5-thinking:1.2b-bf16   48.0  54.0         6.0         0.8
```

## Come sbagliano (% delle risposte)
```
error_class                no_tool    ok  too_long  too_short  unknown_tool  wrong_args  wrong_order  wrong_tool
model                                                                                                           
tev1:0.8b-bf16                10.0  10.0       6.7        3.3           0.0         0.0          8.3        61.7
tev1:4b-q4_K_M                 0.8  43.3       0.0        5.0           0.0        11.7         13.3        25.8
d1:3b                          0.0  49.6       0.0       12.8           0.0         0.0          6.0        31.6
d1-omni:600m-bf16             18.3   0.0      13.3        1.7           0.0         0.0          2.5        64.2
granite4:350m                  1.7  47.0       0.0       15.4           0.0         2.6          3.4        29.9
granite4:3b                    0.9  90.1       1.8        6.3           0.0         0.0          0.9         0.0
qwen3.5:0.8b-bf16              0.0  75.0       6.5        0.9           0.9         0.0         13.9         2.8
qwen3.5:2b-q8_0                0.0  82.9       0.9       11.7           0.0         0.0          4.5         0.0
qwen3.5:4b-q4_K_M              0.0  80.5       0.0       17.1           0.0         0.0          2.4         0.0
nemotron-3-nano:4b-q4_K_M     15.0  45.0       0.0       21.2           5.0         0.0          7.5         6.2
lfm2.5-thinking:1.2b-bf16     20.7  53.4       0.0       19.8           0.0         0.9          0.0         5.2
```
Motivo di fine del piano (stop_reason), conteggi
```
stop_reason                max_steps  stopped
model                                        
tev1:0.8b-bf16                    65       55
tev1:4b-q4_K_M                     0      120
d1:3b                              6      111
d1-omni:600m-bf16                 90       30
granite4:350m                      2      115
granite4:3b                        1      110
qwen3.5:0.8b-bf16                  4      104
qwen3.5:2b-q8_0                    2      109
qwen3.5:4b-q4_K_M                  0       82
nemotron-3-nano:4b-q4_K_M          1       79
lfm2.5-thinking:1.2b-bf16          0      116
```

## Latenze affiancate (risposte; media aritmetica e mediana)
```
                           piano_medio  piano_mediano  ultimo_tool_medio  primo_passo_mediano  chiusura_mediana  chiamate_medie
model                                                                                                                          
tev1:0.8b-bf16                    3.65           2.43               3.41                 0.82              0.48            5.74
tev1:4b-q4_K_M                   13.04          10.11               9.16                 3.87              2.90            4.18
d1:3b                             2.89           2.26               2.02                 0.74              0.62            4.14
d1-omni:600m-bf16                 1.07           1.10               1.01                 0.26              0.23            7.00
granite4:350m                     2.86           2.74               2.00                 1.59              0.63            2.56
granite4:3b                       9.72           8.96               6.24                 4.32              2.17            3.09
qwen3.5:0.8b-bf16                31.98          28.36              21.66                11.27             10.40            3.15
qwen3.5:2b-q8_0                  25.79          23.63              16.61                 9.30              7.81            2.86
qwen3.5:4b-q4_K_M                34.48          32.61              22.53                23.54              9.59            2.60
nemotron-3-nano:4b-q4_K_M        28.52          21.58              15.92                18.38              6.27            2.74
lfm2.5-thinking:1.2b-bf16        54.26          47.84              26.24                26.54             13.96            1.79
```

## SLO di NCA (correttezza >= 95% contando le fallite, latenza media del piano <= 10 s)
IC esatti (Clopper-Pearson). Per frase n = 15 (5 set x 3): anche 15/15 ha limite inferiore 78%, quindi per frase lo SLO di correttezza non si può dimostrare, solo stimare. Per modello n = 120.
```
                             n  corr_% IC_esatto  solo_tool_%  lat_media_s  lat_ultimo_tool_s  SLO_entrambi frasi_con_SLO_(stima) frasi_corr>=95% frasi_lat<=10s
model                                                                                                                                                           
tev1:0.8b-bf16             120    10.0   [5, 17]         10.0          3.7                3.4         False                   0/8             0/8            8/8
tev1:4b-q4_K_M             120    43.3  [34, 53]         55.0         13.0                9.2         False                   0/8             0/8            0/8
d1:3b                      120    48.3  [39, 58]         48.3          2.9                2.0         False                   1/8             1/8            8/8
d1-omni:600m-bf16          120     0.0    [0, 3]          0.0          1.1                1.0         False                   0/8             0/8            8/8
granite4:350m              120    45.8  [37, 55]         48.3          2.9                2.0         False                   0/8             0/8            8/8
granite4:3b                120    83.3  [75, 90]         83.3          9.7                6.2         False                   1/8             1/8            5/8
qwen3.5:0.8b-bf16          120    67.5  [58, 76]         67.5         32.0               21.7         False                   0/8             1/8            0/8
qwen3.5:2b-q8_0            120    76.7  [68, 84]         76.7         25.8               16.6         False                   0/8             0/8            0/8
qwen3.5:4b-q4_K_M          120    55.0  [46, 64]         55.0         34.5               22.5         False                   0/8             0/8            0/8
nemotron-3-nano:4b-q4_K_M  120    30.0  [22, 39]         30.0         28.5               15.9         False                   0/8             0/8            0/8
lfm2.5-thinking:1.2b-bf16  120    51.7  [42, 61]         52.5         54.3               26.2         False                   0/8             0/8            0/8
```
Correttezza per frase (tool + argomenti, fallite = errore, %)
```
query                      battery_and_look  battery_then_forward  go_then_right  left_then_right  look_backpack_left  look_then_person  person_then_stop  topics_nodes_battery
model                                                                                                                                                                          
tev1:0.8b-bf16                          0.0                   0.0            0.0             53.0                 0.0               0.0              27.0                   0.0
tev1:4b-q4_K_M                          0.0                  80.0           87.0              0.0                 0.0              40.0              93.0                  47.0
d1:3b                                   0.0                  93.0           27.0            100.0                 0.0              80.0              33.0                  53.0
d1-omni:600m-bf16                       0.0                   0.0            0.0              0.0                 0.0               0.0               0.0                   0.0
granite4:350m                           0.0                  93.0           67.0             73.0                 7.0              20.0              40.0                  67.0
granite4:3b                            40.0                  93.0           93.0            100.0                87.0              93.0              73.0                  87.0
qwen3.5:0.8b-bf16                     100.0                  73.0           40.0             93.0                53.0              67.0              20.0                  93.0
qwen3.5:2b-q8_0                        27.0                  87.0           80.0             87.0                80.0              87.0              80.0                  87.0
qwen3.5:4b-q4_K_M                       0.0                  67.0           60.0             87.0                53.0              47.0              40.0                  87.0
nemotron-3-nano:4b-q4_K_M               0.0                  40.0           20.0             53.0                40.0              40.0               7.0                  40.0
lfm2.5-thinking:1.2b-bf16              13.0                  80.0           80.0             73.0                 0.0              40.0              60.0                  67.0
```
Latenza media del piano per frase (s)
```
query                      battery_and_look  battery_then_forward  go_then_right  left_then_right  look_backpack_left  look_then_person  person_then_stop  topics_nodes_battery
model                                                                                                                                                                          
tev1:0.8b-bf16                          4.2                   4.0            4.1              3.5                 3.5               2.9               3.1                   3.9
tev1:4b-q4_K_M                         10.5                  13.7           14.2             12.3                13.9              11.8              12.2                  15.9
d1:3b                                   1.9                   2.8            3.2              3.0                 3.3               2.8               2.3                   3.7
d1-omni:600m-bf16                       1.2                   1.2            1.4              1.4                 1.4               0.4               0.7                   0.8
granite4:350m                           1.7                   2.7            2.8              2.5                 3.7               2.7               2.6                   4.3
granite4:3b                             8.4                   7.7            7.8              7.4                10.6              10.5               7.8                  17.9
qwen3.5:0.8b-bf16                      25.5                  18.8           35.2             37.2                43.5              30.0              36.9                  26.9
qwen3.5:2b-q8_0                        14.5                  17.2           29.4             31.7                33.1              25.8              26.1                  29.2
qwen3.5:4b-q4_K_M                      19.4                  27.0           38.0             27.9                50.6              33.7              45.6                  38.5
nemotron-3-nano:4b-q4_K_M              15.3                  16.9           40.1             18.2                41.1              37.5              27.4                  36.1
lfm2.5-thinking:1.2b-bf16              19.6                  45.5           56.0             43.9                91.1              78.7              42.0                  57.9
```

## Condizioni: ZED e richieste fallite
Il protocollo voleva la ZED accesa per tutti; misurata nelle pause, si è spenta durante il run per diversi modelli (vedi out/t1_integrita.md). La ZED non entra nella scelta (tool simulati), ma cambia memoria libera e tempi.
```
                           median_spenta  median_accesa  size_spenta  size_accesa
model                                                                            
tev1:0.8b-bf16                       NaN           2.43          NaN        120.0
tev1:4b-q4_K_M                       NaN          10.12          NaN        119.0
d1:3b                               2.26            NaN        115.0          1.0
d1-omni:600m-bf16                    NaN           1.10          NaN        119.0
granite4:350m                       2.16           2.73          1.0        114.0
granite4:3b                         8.87          10.01         94.0         16.0
qwen3.5:0.8b-bf16                    NaN          28.36          NaN        108.0
qwen3.5:2b-q8_0                    23.36          28.13        108.0          2.0
qwen3.5:4b-q4_K_M                  32.61          45.90         80.0          1.0
nemotron-3-nano:4b-q4_K_M          19.76          24.12         52.0         27.0
lfm2.5-thinking:1.2b-bf16            NaN          47.84          NaN        116.0
```
Richieste fallite per set (LLM, tutte insieme) e per stato della ZED
```
             mean  sum  size
tools_count                 
7.0          12.5   21   168
10.0         14.3   24   168
18.0         13.1   22   168
25.0         11.9   20   168
36.0         16.7   28   168
```
```
        mean  sum  size
zed_on                 
0.0     17.3   70   405
1.0     10.3   44   428
```

## Confronto con i run MultiStep di prima (9/11: nome vecchio, ZED spenta, timeout 120 s per qwen3.5)
Descrittivo: condizioni diverse, ed era proprio lo scopo di T1-A+ uniformarle. Stesse 8 frasi e stessi set.
```
                   prima_tutte_%  T1A_tutte_%  prima_con look_around_%  T1A_con look_around_%  t_prima_s  t_T1A_s
model                                                                                                            
tev1:0.8b-bf16              10.0         10.0                      0.0                    0.0       2.06     2.54
tev1:4b-q4_K_M              36.7         43.3                      4.4                   13.3       6.91    10.18
granite4:350m               52.5         46.7                     22.2                    9.0       2.21     2.71
granite4:3b                 88.5         89.6                     76.0                   77.4       8.99     8.70
qwen3.5:0.8b-bf16           67.9         74.4                     67.8                   76.2      28.12    28.30
qwen3.5:2b-q8_0             80.4         84.0                     57.1                   73.0      21.86    22.92
qwen3.5:4b-q4_K_M           78.4         80.7                     63.0                   63.0      30.85    32.39
```

## Carico della scheda (risposte)
```
                           ram_mb  ram_max_mb  gpu_pct  vdd_in_w  energia_j_mediana  tj_c
model                                                                                    
tev1:0.8b-bf16             5058.9      5138.0     63.1      12.7               35.2  68.3
tev1:4b-q4_K_M             7081.8      7194.0     68.7      12.5              124.3  68.5
d1:3b                      5962.3      5977.0     51.7      10.9               25.5  62.9
d1-omni:600m-bf16          7196.5      7249.0     44.2       9.0                9.7  59.2
granite4:350m              5459.7      7416.0     58.8      11.8               32.5  69.0
granite4:3b                5578.6      6843.0     70.9      14.6              127.2  68.5
qwen3.5:0.8b-bf16          6051.1      6827.0     76.0      15.0              414.0  65.3
qwen3.5:2b-q8_0            5853.0      6861.0     64.3      14.3              328.8  68.9
qwen3.5:4b-q4_K_M          5890.6      6806.0     57.5      12.9              401.2  64.2
nemotron-3-nano:4b-q4_K_M  5785.6      6853.0     68.3      15.1              342.0  66.9
lfm2.5-thinking:1.2b-bf16  6002.3      6817.0     88.8      20.0              987.0  73.3
```