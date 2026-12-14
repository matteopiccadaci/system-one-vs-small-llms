# Campagna R, A6: MultiStep (generato da 25_r_multistep.py)

8 frasi x 5 set x 3 ripetizioni = 120 piani per modello. Percentuali = media sulle 8 frasi, IC 95% bootstrap sulle frasi. Tutti i modelli in tabella; nei confronti solo gli inclusi.

## Per modello
```
                            backend  incluso  richieste  fallite  fallite_%  ZED_accesa_%  piano_ok_%    IC_piano  solo_tool_%     IC_tool  primo_ok_%    IC_primo  piano_ok_fallite_errore_%  solo_tool_fallite_errore_%  t_piano_s            IC_t  t_ultimo_tool_s  t_piano_medio_s  passi_medi  piani_con_ripetizioni_%
model                                                                                                                                                                                                                                                                                                                      
tev1:0.8b-bf16                   S1     True        120        0        0.0            99        10.0     [0, 23]         10.0     [0, 23]        49.2    [22, 77]                       10.0                        10.0       2.37    [1.95, 2.81]             1.94             3.37        3.48                     67.5
d1:3b                            S1     True        120        0        0.0           100        50.0    [25, 77]         50.0    [25, 77]        66.7    [40, 90]                       50.0                        50.0       3.57    [3.11, 3.96]             2.48             4.97        2.03                      9.2
d3:2b-q8_0                       S1     True        120        0        0.0           100        67.5    [37, 93]         68.3    [39, 93]        80.8    [56, 98]                       67.5                        68.3       2.60    [2.19, 3.00]             1.84             3.47        2.17                     11.7
tev1:4b-q4_K_M                   S1    False         10       10      100.0           100         NaN  [nan, nan]          NaN  [nan, nan]         NaN  [nan, nan]                        0.0                         0.0        NaN      [nan, nan]              NaN              NaN         NaN                      NaN
d1-omni:600m-bf16                S1    False         10       10      100.0           100         NaN  [nan, nan]          NaN  [nan, nan]         NaN  [nan, nan]                        0.0                         0.0        NaN      [nan, nan]              NaN              NaN         NaN                      NaN
kev-b2048-c8k:0.8b-bf16          S1    False         10       10      100.0           100         NaN  [nan, nan]          NaN  [nan, nan]         NaN  [nan, nan]                        0.0                         0.0        NaN      [nan, nan]              NaN              NaN         NaN                      NaN
granite4:350m                   LLM     True        120        2        1.7           100        49.5    [27, 72]         51.1    [29, 74]        76.1    [57, 93]                       49.2                        50.8       2.96    [2.41, 3.58]             2.02             3.22        2.06                      3.4
lfm2.5-thinking:1.2b-bf16       LLM     True        120        6        5.0           100        60.1    [39, 80]         62.8    [41, 85]        89.8    [81, 97]                       56.7                        59.2      40.74  [28.24, 57.68]            26.20            52.06        1.74                      0.0
qwen3.5:0.8b-bf16               LLM     True        120       12       10.0           100        69.5    [50, 86]         70.3    [51, 87]        80.5    [61, 95]                       63.3                        64.2      32.61  [27.78, 38.73]            18.88            36.07        2.63                      6.5
granite4:3b                     LLM     True        120       15       12.5           100        88.7   [75, 100]         89.6   [75, 100]        96.7   [90, 100]                       76.7                        77.5      11.27   [9.44, 13.88]             6.81            12.08        2.21                      1.0
qwen3.5:2b-q8_0                 LLM     True        120       21       17.5            93        87.1    [74, 96]         87.1    [74, 96]       100.0  [100, 100]                       72.5                        72.5      24.17  [19.62, 29.08]            14.72            25.96        2.18                      0.0
llama3.2:3b-instruct-q4_K_M     LLM    False        102       43       42.2           100        44.5    [23, 67]         44.5    [23, 67]        85.9    [67, 99]                       23.8                        23.8       5.79    [4.76, 7.00]             3.51             6.64        1.80                      3.4
nemotron-3-nano:4b-q4_K_M       LLM    False        108       54       50.0           100        60.0    [39, 78]         61.2    [40, 79]        82.6    [67, 96]                       29.8                        30.6      30.13  [22.45, 40.27]            19.28            40.09        2.30                      1.9
phi4-mini:3.8b-q4_K_M           LLM    False         10       10      100.0           100         NaN  [nan, nan]          NaN  [nan, nan]         NaN  [nan, nan]                        0.0                         0.0        NaN      [nan, nan]              NaN              NaN         NaN                      NaN
qwen3.5:4b-q4_K_M               LLM    False         10       10      100.0           100         NaN  [nan, nan]          NaN  [nan, nan]         NaN  [nan, nan]                        0.0                         0.0        NaN      [nan, nan]              NaN              NaN         NaN                      NaN
```

## System One contro LLM (modelli inclusi)
Modelli inclusi: 3 System One (tev1:0.8b-bf16, d1:3b, d3:2b-q8_0) contro 5 LLM (granite4:350m, lfm2.5-thinking:1.2b-bf16, qwen3.5:0.8b-bf16, granite4:3b, qwen3.5:2b-q8_0); p minimo 0.0179. Valore di un modello = media sulle 8 frasi.

| misura | S1 | LLM | differenza | p (permutazione esatta) |
| --- | --- | --- | --- | --- |
| piano giusto, risposte (primario) | 42.5% | 71.0% | -28.5 punti | 0.1429 |
| solo tool, risposte | 42.8% | 72.2% | -29.4 punti | 0.1250 |
| primo passo giusto | 65.6% | 88.6% | -23.1 punti | 0.0714 |
| piano giusto, fallite = errore | 42.5% | 63.7% | -21.2 punti | 0.1786 |
| solo tool, fallite = errore | 42.8% | 64.8% | -22.1 punti | 0.1429 |
| richieste fallite | 0.0% | 9.3% | -9.3 punti | 0.0357 |
| tempo del piano (media geometrica) | 2.80 s | 16.07 s | LLM 5.7 volte | 0.0536 |
| tempo fino all'ultimo tool (media geometrica) | 2.07 s | 10.00 s | LLM 4.8 volte | 0.0714 |

## Per frase (modelli inclusi)
Piano giusto (%)
```
query                      battery_and_look  battery_then_forward  go_then_right  left_then_right  look_backpack_left  look_then_person  person_then_stop  topics_nodes_battery
model                                                                                                                                                                          
tev1:0.8b-bf16                          0.0                   0.0            0.0             53.3                 0.0               0.0              26.7                   0.0
d1:3b                                   0.0                 100.0           26.7            100.0                 0.0              80.0              40.0                  53.3
d3:2b-q8_0                              0.0                 100.0          100.0              0.0                80.0             100.0              93.3                  66.7
granite4:350m                           0.0                  93.3           53.3             86.7                 0.0              35.7              53.3                  73.3
lfm2.5-thinking:1.2b-bf16              14.3                  83.3           78.6             93.3                13.3              40.0              71.4                  86.7
qwen3.5:0.8b-bf16                     100.0                 100.0           23.1             60.0                53.8              64.3              54.5                 100.0
granite4:3b                            50.0                 100.0          100.0            100.0               100.0              92.9              66.7                 100.0
qwen3.5:2b-q8_0                        45.5                 100.0           84.6            100.0                88.9              92.9              84.6                 100.0
```
Solo tool (%)
```
query                      battery_and_look  battery_then_forward  go_then_right  left_then_right  look_backpack_left  look_then_person  person_then_stop  topics_nodes_battery
model                                                                                                                                                                          
tev1:0.8b-bf16                          0.0                   0.0            0.0             53.3                 0.0               0.0              26.7                   0.0
d1:3b                                   0.0                 100.0           26.7            100.0                 0.0              80.0              40.0                  53.3
d3:2b-q8_0                              0.0                 100.0          100.0              6.7                80.0             100.0              93.3                  66.7
granite4:350m                           0.0                 100.0           53.3             86.7                 6.7              35.7              53.3                  73.3
lfm2.5-thinking:1.2b-bf16              14.3                  83.3          100.0             93.3                13.3              40.0              71.4                  86.7
qwen3.5:0.8b-bf16                     100.0                 100.0           23.1             66.7                53.8              64.3              54.5                 100.0
granite4:3b                            50.0                 100.0          100.0            100.0               100.0             100.0              66.7                 100.0
qwen3.5:2b-q8_0                        45.5                 100.0           84.6            100.0                88.9              92.9              84.6                 100.0
```
Tempo del piano, mediana (s)
```
query                      battery_and_look  battery_then_forward  go_then_right  left_then_right  look_backpack_left  look_then_person  person_then_stop  topics_nodes_battery
model                                                                                                                                                                          
tev1:0.8b-bf16                          3.0                   3.0            2.8              2.3                 2.1               1.9               1.4                   3.1
d1:3b                                   2.3                   3.4            3.9              3.6                 3.9               3.7               3.9                   4.4
d3:2b-q8_0                              1.5                   2.5            2.8              3.6                 2.8               2.6               2.5                   3.1
granite4:350m                           1.6                   2.8            3.3              2.5                 3.5               3.2               2.9                   4.7
lfm2.5-thinking:1.2b-bf16              14.4                  32.2           54.8             43.5                87.9              66.3              37.4                  31.7
qwen3.5:0.8b-bf16                      25.5                  21.6           47.8             35.3                36.3              31.5              42.7                  28.3
granite4:3b                            10.9                   9.1           10.1              8.8                13.8              13.0               8.1                  20.2
qwen3.5:2b-q8_0                        13.5                  18.0           27.7             23.1                35.0              28.5              24.3                  31.1
```
Piano giusto (%) per tipo di frase
```
qtype                      2 tool  2 tool, senza ordine  3 tool
model                                                          
tev1:0.8b-bf16               16.0                   0.0     0.0
d1:3b                        69.3                   0.0    26.7
d3:2b-q8_0                   78.7                   0.0    73.3
granite4:350m                64.5                   0.0    36.7
lfm2.5-thinking:1.2b-bf16    73.3                  14.3    50.0
qwen3.5:0.8b-bf16            60.4                 100.0    76.9
granite4:3b                  91.9                  50.0   100.0
qwen3.5:2b-q8_0              92.4                  45.5    94.4
```

## Per numero di tool (modelli inclusi)
Piano giusto (%)
```
tools_count                 7.0    10.0  18.0  25.0  36.0
model                                                    
tev1:0.8b-bf16               8.3    8.3  16.7  16.7   0.0
d1:3b                       50.0   50.0  58.3  45.8  45.8
d3:2b-q8_0                  70.8   75.0  66.7  70.8  54.2
granite4:350m               41.7   58.3  54.2  58.3  33.3
lfm2.5-thinking:1.2b-bf16   64.6   77.1  62.5  50.0  50.0
qwen3.5:0.8b-bf16           77.1   64.6  70.8  62.5  66.7
granite4:3b                 95.8  100.0  91.7  79.2  79.2
qwen3.5:2b-q8_0            100.0   79.2  85.4  79.2  89.6
```
Primo passo giusto (%)
```
tools_count                 7.0    10.0   18.0   25.0   36.0
model                                                       
tev1:0.8b-bf16              54.2   50.0   45.8   58.3   37.5
d1:3b                       66.7   75.0   70.8   58.3   62.5
d3:2b-q8_0                  83.3   87.5   79.2   83.3   70.8
granite4:350m               66.7   75.0   87.5   83.3   66.7
lfm2.5-thinking:1.2b-bf16   81.2   91.7   95.8   87.5   91.7
qwen3.5:0.8b-bf16           87.5   79.2   83.3   66.7   79.2
granite4:3b                100.0  100.0   95.8   91.7   95.8
qwen3.5:2b-q8_0            100.0  100.0  100.0  100.0  100.0
```
Tempo del piano (s)
```
tools_count                7.0   10.0  18.0  25.0  36.0
model                                                  
tev1:0.8b-bf16              1.6   1.6   2.0   3.8   7.2
d1:3b                       2.1   2.5   3.5   6.7   9.2
d3:2b-q8_0                  1.8   2.0   2.6   4.7   6.0
granite4:350m               2.8   2.7   2.9   3.3   3.9
lfm2.5-thinking:1.2b-bf16  47.2  37.1  41.9  40.9  40.8
qwen3.5:0.8b-bf16          31.0  36.1  31.4  38.5  31.2
granite4:3b                 8.7   9.1  10.9  13.3  15.6
qwen3.5:2b-q8_0            21.3  20.0  26.6  24.9  26.8
```
Richieste fallite (%)
```
tools_count                7.0   10.0  18.0  25.0  36.0
model                                                  
tev1:0.8b-bf16              0.0   0.0   0.0   0.0   0.0
d1:3b                       0.0   0.0   0.0   0.0   0.0
d3:2b-q8_0                  0.0   0.0   0.0   0.0   0.0
granite4:350m               4.2   0.0   0.0   0.0   4.2
lfm2.5-thinking:1.2b-bf16   8.3  12.5   4.2   0.0   0.0
qwen3.5:0.8b-bf16           4.2  16.7   8.3  16.7   4.2
granite4:3b                12.5  20.8   8.3  12.5   8.3
qwen3.5:2b-q8_0            12.5  29.2  25.0   8.3  12.5
```

## Come sbagliano (% delle risposte)
```
error_class                no_tool    ok  too_long  too_short  wrong_args  wrong_order  wrong_tool
model                                                                                             
tev1:0.8b-bf16                10.0  10.0       6.7        3.3         0.0          8.3        61.7
d1:3b                          0.0  50.0       0.8       12.5         0.0          5.8        30.8
d3:2b-q8_0                     0.8  67.5      11.7       12.5         0.8          1.7         5.0
granite4:350m                  1.7  50.0       0.0       16.9         1.7          4.2        25.4
lfm2.5-thinking:1.2b-bf16      6.1  59.6       0.0       27.2         2.6          0.0         4.4
qwen3.5:0.8b-bf16              0.9  70.4       3.7        1.9         0.9         19.4         2.8
granite4:3b                    0.0  87.6       1.0        6.7         1.0          3.8         0.0
qwen3.5:2b-q8_0                0.0  87.9       1.0        8.1         0.0          2.0         1.0
```

## SLO di NCA (correttezza >= 95% contando le fallite, latenza media del piano <= 10 s)
```
                             n  corr_% IC_esatto  solo_tool_%  lat_media_s  lat_ultimo_tool_s  SLO_entrambi frasi_con_SLO_(stima) frasi_corr>=95% frasi_lat<=10s
model                                                                                                                                                           
tev1:0.8b-bf16             120    10.0   [5, 17]         10.0          3.4                3.1         False                   0/8             0/8            8/8
d1:3b                      120    50.0  [41, 59]         50.0          5.0                3.4         False                   2/8             2/8            8/8
d3:2b-q8_0                 120    67.5  [58, 76]         68.3          3.5                2.5         False                   3/8             3/8            8/8
granite4:350m              120    49.2  [40, 58]         50.8          3.2                2.2         False                   0/8             0/8            8/8
lfm2.5-thinking:1.2b-bf16  120    56.7  [47, 66]         59.2         52.1               33.3         False                   0/8             0/8            0/8
qwen3.5:0.8b-bf16          120    63.3  [54, 72]         64.2         36.1               24.1         False                   0/8             1/8            0/8
granite4:3b                120    76.7  [68, 84]         77.5         12.1                7.8         False                   0/8             0/8            4/8
qwen3.5:2b-q8_0            120    72.5  [64, 80]         72.5         26.0               16.5         False                   0/8             1/8            0/8
```

## Confronto con T1-A+ (26/11, stesso banco, ZED non sempre accesa)
Descrittivo: piano giusto sulle risposte, media sulle frasi; fallite in %.
```
                           T1A_piano_%  R_piano_%  T1A_fallite_%  R_fallite_%  T1A_ZED_accesa_%  R_ZED_accesa_%  T1A_t_piano_s  R_t_piano_s
model                                                                                                                                      
tev1:0.8b-bf16                    10.0       10.0            0.0          0.0               100              99           2.54         2.37
d1:3b                             50.2       50.0            2.5          0.0                 3             100           2.13         3.57
tev1:4b-q4_K_M                    43.3        NaN            0.0        100.0               100             100          10.18          NaN
d1-omni:600m-bf16                  0.0        NaN            0.0        100.0               100             100           0.88          NaN
granite4:350m                     46.7       49.5            2.5          1.7                99             100           2.71         2.96
lfm2.5-thinking:1.2b-bf16         54.0       60.1            3.3          5.0               100             100          45.41        40.74
qwen3.5:0.8b-bf16                 74.4       69.5           10.0         10.0               100             100          28.30        32.61
granite4:3b                       89.6       88.7            7.5         12.5                15             100           8.70        11.27
qwen3.5:2b-q8_0                   84.0       87.1            7.5         17.5                 2              93          22.92        24.17
nemotron-3-nano:4b-q4_K_M         48.8       60.0           33.3         50.0                42             100          21.80        30.13
qwen3.5:4b-q4_K_M                 80.7        NaN           31.7        100.0                 1             100          32.39          NaN
```

## Carico della scheda (risposte, modelli inclusi)
```
                           ram_mb  gpu_pct  vdd_in_w  energia_j_mediana
model                                                                  
tev1:0.8b-bf16             5242.1     63.3      12.8               30.4
d1:3b                      6561.3     67.7      11.7               45.0
d3:2b-q8_0                 6759.7     71.5      11.7               33.8
granite4:350m              5600.5     70.8      11.0               33.7
lfm2.5-thinking:1.2b-bf16  6202.6     89.0      20.7              913.9
qwen3.5:0.8b-bf16          5943.8     85.6      14.0              425.0
granite4:3b                6097.6     83.7      14.1              155.4
qwen3.5:2b-q8_0            6294.9     78.9      14.8              367.4
```