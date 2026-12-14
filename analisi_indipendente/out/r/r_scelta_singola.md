# Campagna R, A3: scelta singola, 18 query ext (generato da 23_r_scelta_singola.py)

18 query x 4 set x 2 ripetizioni = 144 richieste per modello. Percentuali = media sulle query, IC 95% bootstrap sulle query. `SLO_corr` = correttezza contando le fallite, IC esatto; SLO = corr >= 95% e tempo medio <= 10 s.

## Per modello
```
                            backend  incluso  richieste  risposta_%  pass_%     IC_pass  solo_tool_%     IC_tool  pass_ITT_%  solo_tool_ITT_%  t_decisione_s            IC_t        SLO_corr  t_medio_s  SLO_stima
model                                                                                                                                                                                                             
tev1:0.8b-bf16                   S1     True        144       100.0    88.9    [81, 95]         88.9    [81, 95]        88.9             88.9           0.82    [0.80, 0.85]    89% [83, 94]       0.88      False
d1:3b                            S1     True        144       100.0    93.8   [83, 100]         93.8   [83, 100]        93.8             93.8           1.84    [1.80, 1.88]    94% [88, 97]       1.95      False
d3:2b-q8_0                       S1     True        144       100.0   100.0  [100, 100]        100.0  [100, 100]       100.0            100.0           1.18    [1.15, 1.22]  100% [97, 100]       1.60       True
tev1:4b-q4_K_M                   S1    False         10         0.0     NaN  [nan, nan]          NaN  [nan, nan]         0.0              0.0            NaN                      0% [0, 31]        NaN      False
d1-omni:600m-bf16                S1    False         10         0.0     NaN  [nan, nan]          NaN  [nan, nan]         0.0              0.0            NaN                      0% [0, 31]        NaN      False
kev-b2048-c8k:0.8b-bf16          S1    False         10         0.0     NaN  [nan, nan]          NaN  [nan, nan]         0.0              0.0            NaN                      0% [0, 31]        NaN      False
granite4:350m                   LLM     True        144        97.9    82.4    [71, 92]         82.4    [71, 92]        80.6             80.6           1.36    [1.28, 1.45]    81% [73, 87]       1.41      False
lfm2.5-thinking:1.2b-bf16       LLM     True        144        96.5    92.8    [86, 98]         92.8    [86, 98]        89.6             89.6           9.40   [7.94, 11.39]    90% [83, 94]      12.14      False
qwen3.5:0.8b-bf16               LLM     True        144        94.4    93.0    [86, 99]         93.0    [86, 99]        88.2             88.2           7.94    [7.05, 9.02]    88% [82, 93]       9.12      False
granite4:3b                     LLM     True        144        85.4    99.3   [98, 100]         99.3   [98, 100]        84.7             84.7           5.92    [5.39, 6.48]    85% [78, 90]       6.39      False
qwen3.5:2b-q8_0                 LLM     True        144        85.4    97.2   [92, 100]         97.2   [92, 100]        83.3             83.3           7.92    [6.94, 9.11]    83% [76, 89]       8.39      False
llama3.2:3b-instruct-q4_K_M     LLM    False        122        69.7    81.5    [67, 94]         81.5    [67, 94]        56.3             56.3           4.10    [3.60, 4.69]    57% [47, 66]       4.63      False
nemotron-3-nano:4b-q4_K_M       LLM    False        116        62.1    81.1    [69, 92]         81.1    [69, 92]        51.0             51.0          13.02  [10.98, 15.61]    51% [41, 60]      14.68      False
phi4-mini:3.8b-q4_K_M           LLM    False         54        51.9    20.0     [0, 40]         20.0     [0, 40]        16.7             16.7           9.07   [6.73, 12.04]      9% [3, 20]      11.84      False
qwen3.5:4b-q4_K_M               LLM    False         10         0.0     NaN  [nan, nan]          NaN  [nan, nan]         0.0              0.0            NaN                      0% [0, 31]        NaN      False
```

## System One contro LLM (modelli inclusi)
Modelli inclusi: 3 System One (tev1:0.8b-bf16, d1:3b, d3:2b-q8_0) contro 5 LLM (granite4:350m, lfm2.5-thinking:1.2b-bf16, qwen3.5:0.8b-bf16, granite4:3b, qwen3.5:2b-q8_0); p minimo 0.0179.

| misura | S1 | LLM | differenza | p (permutazione esatta) |
| --- | --- | --- | --- | --- |
| pass sulle risposte (primario) | 94.2% | 92.9% | +1.3 punti | 0.7857 |
| solo il tool, sulle risposte | 94.2% | 92.9% | +1.3 punti | 0.7857 |
| pass, fallite = errore | 94.2% | 85.3% | +9.0 punti | 0.0536 |
| solo il tool, fallite = errore | 94.2% | 85.3% | +9.0 punti | 0.0536 |
| richieste con risposta | 100.0% | 91.9% | +8.1 punti | 0.0714 |
| tempo di decisione (media geometrica) | 1.21 s | 5.44 s | LLM 4.5 volte | 0.0536 |

Senza ciascun System One a turno (sensibilità al singolo modello, pass sulle risposte):
- senza tev1:0.8b-bf16: S1 96.9, LLM 92.9, p = 0.4762
- senza d1:3b: S1 94.5, LLM 92.9, p = 0.8571
- senza d3:2b-q8_0: S1 91.3, LLM 92.9, p = 0.8095

## Per set di tool
Pass sulle risposte (%)
```
set                             L1     L3     L4    all
model                                                  
tev1:0.8b-bf16                97.2   94.4   97.2   66.7
d1:3b                         91.7   97.2   91.7   94.4
d3:2b-q8_0                   100.0  100.0  100.0  100.0
granite4:350m                 77.8   80.6   86.1   83.3
lfm2.5-thinking:1.2b-bf16     86.1   91.7   97.2   94.4
qwen3.5:0.8b-bf16             94.4   91.7   94.4   94.1
granite4:3b                  100.0  100.0  100.0   97.2
qwen3.5:2b-q8_0              100.0   94.4  100.0   94.4
llama3.2:3b-instruct-q4_K_M   80.0   83.3   81.2   78.6
nemotron-3-nano:4b-q4_K_M     92.3   78.6   83.3   84.6
phi4-mini:3.8b-q4_K_M         22.2   14.3    0.0   25.0
```
Solo il tool (%)
```
set                             L1     L3     L4    all
model                                                  
tev1:0.8b-bf16                97.2   94.4   97.2   66.7
d1:3b                         91.7   97.2   91.7   94.4
d3:2b-q8_0                   100.0  100.0  100.0  100.0
granite4:350m                 77.8   80.6   86.1   83.3
lfm2.5-thinking:1.2b-bf16     86.1   91.7   97.2   94.4
qwen3.5:0.8b-bf16             94.4   91.7   94.4   94.1
granite4:3b                  100.0  100.0  100.0   97.2
qwen3.5:2b-q8_0              100.0   94.4  100.0   94.4
llama3.2:3b-instruct-q4_K_M   80.0   83.3   81.2   78.6
nemotron-3-nano:4b-q4_K_M     92.3   78.6   83.3   84.6
phi4-mini:3.8b-q4_K_M         22.2   14.3    0.0   25.0
```
Tempo di decisione (s, media geometrica delle mediane per query)
```
set                            L1     L3     L4    all
model                                                 
tev1:0.8b-bf16               0.48   0.64   1.02   1.36
d1:3b                        0.78   1.26   2.44   3.30
d3:2b-q8_0                   0.64   0.85   1.52   2.32
granite4:350m                0.96   1.18   1.55   1.89
lfm2.5-thinking:1.2b-bf16    9.78  10.32  10.17  11.96
qwen3.5:0.8b-bf16            7.88   7.24   8.50   9.80
granite4:3b                  3.40   4.33   7.47   9.99
qwen3.5:2b-q8_0              6.24   7.09   8.28   9.69
llama3.2:3b-instruct-q4_K_M  2.55   3.19   5.60   7.39
nemotron-3-nano:4b-q4_K_M    8.19  11.03  16.49  20.94
phi4-mini:3.8b-q4_K_M        6.71  10.02  13.22  18.38
```
Richieste fallite (%)
```
set                             L1     L3     L4    all
model                                                  
tev1:0.8b-bf16                 0.0    0.0    0.0    0.0
d1:3b                          0.0    0.0    0.0    0.0
d3:2b-q8_0                     0.0    0.0    0.0    0.0
tev1:4b-q4_K_M               100.0  100.0  100.0  100.0
d1-omni:600m-bf16            100.0  100.0  100.0  100.0
kev-b2048-c8k:0.8b-bf16      100.0  100.0  100.0  100.0
granite4:350m                  0.0    2.8    2.8    2.8
lfm2.5-thinking:1.2b-bf16      8.3    2.8    0.0    2.8
qwen3.5:0.8b-bf16              2.8    5.6    8.3    5.6
granite4:3b                   16.7   16.7   13.9   11.1
qwen3.5:2b-q8_0               19.4   13.9   16.7    8.3
llama3.2:3b-instruct-q4_K_M   39.4   21.9   24.1   35.7
nemotron-3-nano:4b-q4_K_M     41.9   45.2   32.1   30.8
phi4-mini:3.8b-q4_K_M         43.8   30.8   64.3   54.5
qwen3.5:4b-q4_K_M            100.0  100.0  100.0  100.0
```
Variazione L1 (7) -> all (36): punti di pass e rapporto dei tempi
```
                             diff_punti  tempo_all/L1
model                                                
tev1:0.8b-bf16                    -31.0           2.9
d1:3b                               3.0           4.2
d3:2b-q8_0                          0.0           3.6
granite4:350m                       6.0           2.0
lfm2.5-thinking:1.2b-bf16           8.0           1.2
qwen3.5:0.8b-bf16                  -0.0           1.2
granite4:3b                        -3.0           2.9
qwen3.5:2b-q8_0                    -6.0           1.6
llama3.2:3b-instruct-q4_K_M        -1.0           2.9
nemotron-3-nano:4b-q4_K_M          -8.0           2.6
phi4-mini:3.8b-q4_K_M               3.0           2.7
```

## Per query (pass sulle risposte, %)
```
model             tev1:0.8b-bf16  d1:3b  d3:2b-q8_0  granite4:350m  lfm2.5-thinking:1.2b-bf16  qwen3.5:0.8b-bf16  granite4:3b  qwen3.5:2b-q8_0  llama3.2:3b-instruct-q4_K_M  nemotron-3-nano:4b-q4_K_M  phi4-mini:3.8b-q4_K_M
query                                                                                                                                                                                                                        
actions_en                  38.0  100.0       100.0           88.0                      100.0              100.0        100.0            100.0                        100.0                       33.0                    0.0
battery_en1                100.0  100.0       100.0          100.0                      100.0              100.0        100.0            100.0                        100.0                       67.0                    0.0
battery_en2                 88.0  100.0       100.0          100.0                      100.0              100.0        100.0            100.0                        100.0                       75.0                    0.0
goto_backpack_en            88.0   12.0       100.0           12.0                       86.0               50.0        100.0            100.0                        100.0                       50.0                    0.0
goto_person_en              88.0  100.0       100.0           88.0                      100.0               88.0        100.0            100.0                        100.0                       20.0                    0.0
move_forward_en             88.0  100.0       100.0          100.0                      100.0               88.0        100.0            100.0                        100.0                      100.0                    0.0
move_left_en               100.0  100.0       100.0           75.0                      100.0               86.0        100.0            100.0                        100.0                      100.0                    NaN
nodes_en1                   88.0  100.0       100.0           88.0                      100.0              100.0        100.0            100.0                        100.0                      100.0                    0.0
nodes_en2                  100.0  100.0       100.0          100.0                      100.0              100.0        100.0            100.0                        100.0                       75.0                    NaN
none_geo                    75.0  100.0       100.0           50.0                      100.0              100.0        100.0            100.0                         75.0                      100.0                  100.0
none_hello                  75.0  100.0       100.0           71.0                      100.0              100.0        100.0            100.0                         25.0                      100.0                  100.0
none_joke                   75.0  100.0       100.0           38.0                      100.0              100.0        100.0            100.0                         50.0                      100.0                  100.0
see_en                     100.0   88.0       100.0           88.0                       50.0              100.0        100.0            100.0                        100.0                      100.0                    0.0
services_en                100.0  100.0       100.0          100.0                       75.0              100.0        100.0            100.0                         80.0                      100.0                    0.0
stop_en1                   100.0  100.0       100.0          100.0                       71.0               62.0        100.0             50.0                         20.0                       80.0                    0.0
stop_en2                   100.0  100.0       100.0          100.0                      100.0              100.0         88.0            100.0                         17.0                      100.0                    0.0
topics_en                  100.0  100.0       100.0          100.0                       88.0              100.0        100.0            100.0                        100.0                       60.0                    0.0
version_en                 100.0   88.0       100.0           88.0                      100.0              100.0        100.0            100.0                        100.0                      100.0                    NaN
```

## Come sbagliano (classi d'errore, % delle risposte)
```
error_class                  model_format_error  no_tool     ok  sibling  unexpected_tool  unknown_tool  unrelated
model                                                                                                             
tev1:0.8b-bf16                              0.0      2.8   88.9      0.7              4.2           0.0        3.5
d1:3b                                       0.0      6.2   93.8      0.0              0.0           0.0        0.0
d3:2b-q8_0                                  0.0      0.0  100.0      0.0              0.0           0.0        0.0
granite4:350m                               0.0      0.0   82.3      2.1              7.8           0.0        7.8
lfm2.5-thinking:1.2b-bf16                   0.0      6.5   92.8      0.7              0.0           0.0        0.0
qwen3.5:0.8b-bf16                           0.0      0.7   93.4      0.0              0.0           0.0        5.9
granite4:3b                                 0.0      0.0   99.2      0.8              0.0           0.0        0.0
qwen3.5:2b-q8_0                             0.0      2.4   97.6      0.0              0.0           0.0        0.0
llama3.2:3b-instruct-q4_K_M                 0.0      2.4   81.2      7.1              7.1           0.0        2.4
nemotron-3-nano:4b-q4_K_M                   5.6      1.4   81.9      0.0              0.0           5.6        5.6
phi4-mini:3.8b-q4_K_M                       0.0     82.1   17.9      0.0              0.0           0.0        0.0
```

## Confronto con ottobre (runs/, ext, ripetizioni 1-2)
Descrittivo: a ottobre il tool di percezione si chiamava get_zed_object_labels e la ZED non era controllata; set da 5-6, 10, 18, 25, 36 tool (qui L1 = 7, L3 = 18, L4 = 25, all = 36). Pass sulle risposte, media sulle query.
```
                           ott_tutti_%  R_tutti_%  ott_18  R_18  ott_25  R_25  ott_36  R_36
model                                                                                      
tev1:0.8b-bf16                    89.6       88.9      94    94      97    97      69    67
d1:3b                             93.1       93.8      97    97      92    92      94    94
granite4:350m                     80.2       82.4      81    81      81    86      86    83
lfm2.5-thinking:1.2b-bf16         88.0       92.8      89    92      94    97      92    94
qwen3.5:0.8b-bf16                 92.1       93.0      92    92      94    94      92    94
granite4:3b                       99.2       99.3     100   100     100   100      94    97
qwen3.5:2b-q8_0                   94.6       97.2      94    94      94   100      97    94
nemotron-3-nano:4b-q4_K_M         91.0       81.1      88    79      94    83      91    85
```

## Carico della scheda (risposte)
```
                             ram_mb  gpu_pct  vdd_in_w  energia_j_mediana  tj_c
model                                                                          
tev1:0.8b-bf16               5288.8     42.1       8.8                7.5  61.6
d1:3b                        6622.2     60.1       9.1               17.2  63.7
d3:2b-q8_0                   6816.6     59.9       8.7               10.5  61.8
granite4:350m                5273.2     62.1       8.9               11.9  63.2
lfm2.5-thinking:1.2b-bf16    6149.1     79.9      18.3              171.7  73.5
qwen3.5:0.8b-bf16            6007.9     78.7      12.8              101.1  72.4
granite4:3b                  6128.1     78.4      11.8               63.6  66.5
qwen3.5:2b-q8_0              6429.2     68.4      14.4              110.3  72.3
llama3.2:3b-instruct-q4_K_M  6093.6     59.1      11.0               45.3  65.2
nemotron-3-nano:4b-q4_K_M    6168.1     79.0      12.0              157.0  69.0
phi4-mini:3.8b-q4_K_M        6071.0     47.5      10.5              113.2  65.8
```