# Campagna R, A2: i tre intenti di NCA (generato da 22_r_nca.py)

3 intenti x 5 livelli (5-6, 10, 18, 25, 36 tool) x 10 ripetizioni = 150 richieste per modello. Percentuali sulle risposte salvo dove scritto; `incluso` = R2 con status=ok.

## Per modello
```
                            backend  incluso  richieste  risposta_%  simple_%  medium_%  hard_%  pass_%  pass_ITT_%  solo_tool_%  t_decisione_s
model                                                                                                                                          
tev1:0.8b-bf16                   S1     True        150       100.0      96.0      80.0    72.0    82.7        82.7         82.7           0.67
d1:3b                            S1     True        150       100.0     100.0      74.0   100.0    91.3        91.3         91.3           1.28
d3:2b-q8_0                       S1     True        150        98.0     100.0     100.0   100.0   100.0        98.0        100.0           0.91
tev1:4b-q4_K_M                   S1    False         30         0.0       NaN       NaN     NaN     NaN         0.0          NaN            NaN
d1-omni:600m-bf16                S1    False         28         0.0       NaN       NaN     NaN     NaN         0.0          NaN            NaN
kev-b2048-c8k:0.8b-bf16          S1    False         30         0.0       NaN       NaN     NaN     NaN         0.0          NaN            NaN
granite4:350m                   LLM     True        150        98.7      98.0       2.0    87.8    62.6        62.0         62.6           1.17
lfm2.5-thinking:1.2b-bf16       LLM     True        150        92.7      80.0      22.4    84.4    62.3        56.7         62.3          11.42
qwen3.5:0.8b-bf16               LLM     True        150        94.7     100.0      72.3    53.2    75.2        71.3         83.0           9.81
granite4:3b                     LLM     True        150        88.7     100.0      93.2    31.1    74.8        66.0         94.0           4.41
qwen3.5:2b-q8_0                 LLM     True        150        86.7     100.0      84.1    34.1    72.7        62.7         92.4           9.39
llama3.2:3b-instruct-q4_K_M     LLM     True        150        77.3     100.0      41.5    94.4    78.6        60.0         80.5           3.05
nemotron-3-nano:4b-q4_K_M       LLM     True        150        70.7      86.5     100.0    11.8    66.1        47.3         72.9          12.12
phi4-mini:3.8b-q4_K_M           LLM    False         80        40.0       0.0       0.0     NaN     0.0         0.0          0.0          10.02
qwen3.5:4b-q4_K_M               LLM    False         87        32.2     100.0     100.0     0.0    66.7        22.0        100.0          24.56
```

## System One contro LLM (modelli inclusi)
Modelli inclusi: 3 System One (tev1:0.8b-bf16, d1:3b, d3:2b-q8_0) contro 7 LLM (granite4:350m, lfm2.5-thinking:1.2b-bf16, qwen3.5:0.8b-bf16, granite4:3b, qwen3.5:2b-q8_0, llama3.2:3b-instruct-q4_K_M, nemotron-3-nano:4b-q4_K_M); 120 assegnazioni, p minimo 0.0083. Valore di un modello = media sui 3 intenti.

| misura | S1 | LLM | differenza | p (permutazione esatta) |
| --- | --- | --- | --- | --- |
| pass sulle risposte (primario) | 91.3% | 70.3% | +21.0 punti | 0.0083 |
|   simple | 98.7% | 94.9% | +3.7 punti | 0.7167 |
|   medium | 84.7% | 59.4% | +25.3 punti | 0.3333 |
|   hard | 90.7% | 56.7% | +34.0 punti | 0.1417 |
| pass, fallite = errore | 90.7% | 60.9% | +29.8 punti | 0.0083 |
| solo il tool, sulle risposte | 91.3% | 78.2% | +13.1 punti | 0.2000 |
| richieste con risposta | 99.3% | 87.1% | +12.3 punti | 0.0667 |
| tempo di decisione (media geometrica) | 0.92 s | 5.72 s | LLM 6.2 volte | 0.0167 |

## Per intento e livello (pass sulle risposte, %; tra parentesi le risposte su 10)
### simple
```
nbin                              5-6        10        18        25        36
model                                                                        
tev1:0.8b-bf16               100 (10)  100 (10)  100 (10)  100 (10)   80 (10)
d1:3b                        100 (10)  100 (10)  100 (10)  100 (10)  100 (10)
d3:2b-q8_0                    100 (9)  100 (10)   100 (9)  100 (10)   100 (9)
granite4:350m                100 (10)  100 (10)   90 (10)  100 (10)  100 (10)
lfm2.5-thinking:1.2b-bf16      43 (7)    50 (8)   90 (10)  100 (10)  100 (10)
qwen3.5:0.8b-bf16            100 (10)   100 (8)  100 (10)  100 (10)  100 (10)
granite4:3b                   100 (8)  100 (10)   100 (9)  100 (10)   100 (7)
qwen3.5:2b-q8_0               100 (6)   100 (9)   100 (9)   100 (9)   100 (9)
llama3.2:3b-instruct-q4_K_M   100 (9)   100 (5)   100 (7)  100 (10)   100 (8)
nemotron-3-nano:4b-q4_K_M     100 (8)   100 (7)    75 (8)   100 (7)    57 (7)
phi4-mini:3.8b-q4_K_M           0 (3)     0 (1)     0 (3)     0 (2)     0 (1)
qwen3.5:4b-q4_K_M             100 (2)   100 (2)   100 (2)     — (0)     — (0)
```
### medium
```
nbin                              5-6        10        18        25        36
model                                                                        
tev1:0.8b-bf16                70 (10)  100 (10)  100 (10)   90 (10)   40 (10)
d1:3b                        100 (10)  100 (10)   80 (10)   50 (10)   40 (10)
d3:2b-q8_0                   100 (10)  100 (10)  100 (10)  100 (10)  100 (10)
granite4:350m                   0 (9)    0 (10)   10 (10)    0 (10)    0 (10)
lfm2.5-thinking:1.2b-bf16     10 (10)    0 (10)    11 (9)   60 (10)   30 (10)
qwen3.5:0.8b-bf16             90 (10)    89 (9)    78 (9)   50 (10)    56 (9)
granite4:3b                   100 (8)   100 (9)   100 (9)  100 (10)    62 (8)
qwen3.5:2b-q8_0                88 (8)    78 (9)    89 (9)   90 (10)    75 (8)
llama3.2:3b-instruct-q4_K_M   100 (8)    25 (8)    33 (9)    44 (9)     0 (7)
nemotron-3-nano:4b-q4_K_M     100 (7)   100 (7)   100 (9)   100 (7)   100 (5)
phi4-mini:3.8b-q4_K_M           0 (6)     0 (5)     0 (5)     0 (3)     0 (3)
qwen3.5:4b-q4_K_M             100 (5)   100 (5)   100 (3)   100 (4)   100 (4)
```
### hard
```
nbin                              5-6        10        18        25        36
model                                                                        
tev1:0.8b-bf16                40 (10)   60 (10)   90 (10)  100 (10)   70 (10)
d1:3b                        100 (10)  100 (10)  100 (10)  100 (10)  100 (10)
d3:2b-q8_0                   100 (10)  100 (10)  100 (10)  100 (10)  100 (10)
granite4:350m                  78 (9)   70 (10)  100 (10)   90 (10)  100 (10)
lfm2.5-thinking:1.2b-bf16      17 (6)   90 (10)   100 (9)   90 (10)  100 (10)
qwen3.5:0.8b-bf16              62 (8)    56 (9)   60 (10)   30 (10)   60 (10)
granite4:3b                     0 (9)     0 (9)   30 (10)    86 (7)   50 (10)
qwen3.5:2b-q8_0               20 (10)    57 (7)    33 (9)    12 (8)   50 (10)
llama3.2:3b-instruct-q4_K_M    75 (8)   100 (9)   100 (8)   100 (7)   100 (4)
nemotron-3-nano:4b-q4_K_M       0 (6)    12 (8)    29 (7)    14 (7)     0 (6)
qwen3.5:4b-q4_K_M               0 (1)     — (0)     — (0)     — (0)     — (0)
```

## Come sbagliano (classi d'errore, % delle risposte)
```
error_class                  model_format_error  no_tool     ok  sibling  unknown_tool  unrelated  wrong_args
model                                                                                                        
tev1:0.8b-bf16                              0.0      9.3   82.7      2.0           0.0        6.0         0.0
d1:3b                                       0.0      8.7   91.3      0.0           0.0        0.0         0.0
d3:2b-q8_0                                  0.0      0.0  100.0      0.0           0.0        0.0         0.0
granite4:350m                               0.0      4.1   62.8      1.4           0.0       31.8         0.0
lfm2.5-thinking:1.2b-bf16                   0.0     38.1   61.2      0.7           0.0        0.0         0.0
qwen3.5:0.8b-bf16                           0.0      2.8   75.4      2.1           0.0       12.0         7.7
granite4:3b                                 0.0      1.5   74.4      0.0           0.0        4.5        19.5
qwen3.5:2b-q8_0                             0.0      4.6   72.3      0.0           0.0        3.1        20.0
llama3.2:3b-instruct-q4_K_M                 0.0      0.9   77.6      0.0           0.0       19.8         1.7
nemotron-3-nano:4b-q4_K_M                   2.8      0.9   67.0      0.0           6.6       16.0         6.6
phi4-mini:3.8b-q4_K_M                       0.0    100.0    0.0      0.0           0.0        0.0         0.0
qwen3.5:4b-q4_K_M                           0.0      0.0   96.4      0.0           0.0        0.0         3.6
```

## SLO di NCA per intento (correttezza >= 95% contando le fallite, tempo di decisione medio <= 10 s)
n = 50 per intento (5 livelli x 10): 50/50 ha limite inferiore esatto 92.9%, quindi lo SLO di correttezza si può solo stimare, non dimostrare. Il tempo è quello di decisione (per gli LLM un limite inferiore della latenza end-to-end).
```
                            corr_%                       IC                       t_medio_s               SLO_stima              
intento                       hard medium simple       hard     medium     simple      hard medium simple      hard medium simple
model                                                                                                                            
tev1:0.8b-bf16                  72     80     96   [58, 84]   [66, 90]  [86, 100]       0.9    0.8    0.7     False  False   True
d1:3b                          100     74    100  [93, 100]   [60, 85]  [93, 100]       1.9    1.7    1.6      True  False   True
d3:2b-q8_0                     100    100     94  [93, 100]  [93, 100]   [83, 99]       1.3    4.7    2.1      True   True  False
tev1:4b-q4_K_M                   0      0      0    [0, 31]    [0, 31]    [0, 31]       NaN    NaN    NaN     False  False  False
d1-omni:600m-bf16                0      0      0    [0, 31]    [0, 31]    [0, 37]       NaN    NaN    NaN     False  False  False
kev-b2048-c8k:0.8b-bf16          0      0      0    [0, 31]    [0, 31]    [0, 31]       NaN    NaN    NaN     False  False  False
granite4:350m                   86      2     98   [73, 94]    [0, 11]  [89, 100]       1.4    1.2    1.1     False  False   True
lfm2.5-thinking:1.2b-bf16       76     22     72   [62, 87]   [12, 36]   [58, 84]      17.3   17.1   14.5     False  False  False
qwen3.5:0.8b-bf16               50     68     96   [36, 64]   [53, 80]  [86, 100]      14.7   16.7    5.5     False  False   True
granite4:3b                     28     82     88   [16, 42]   [69, 91]   [76, 95]       5.8    6.9    5.3     False  False  False
qwen3.5:2b-q8_0                 30     74     84   [18, 45]   [60, 85]   [71, 93]      12.7   12.3    6.2     False  False  False
llama3.2:3b-instruct-q4_K_M     68     34     78   [53, 80]   [21, 49]   [64, 88]       3.9    4.0    4.1     False  False  False
nemotron-3-nano:4b-q4_K_M        8     70     64    [2, 19]   [55, 82]   [49, 77]      22.0   12.7   10.5     False  False  False
phi4-mini:3.8b-q4_K_M            0      0      0    [0, 31]     [0, 8]    [0, 14]       NaN   14.2    7.7     False  False  False
qwen3.5:4b-q4_K_M                0     42     24    [0, 26]   [28, 57]    [9, 45]      59.0   19.7   12.8     False  False  False
```

## Coerenza tra le 10 ripetizioni (ordini dei tool diversi)
Per ogni cella (intento, livello) con almeno 2 risposte: quota delle risposte che coincidono con la scelta più frequente (tool + argomento come stringa), media sulle celle; e celle con la stessa scelta in tutte le risposte.
```
                             celle  modale_medio_pct  celle_unanimi
model                                                              
tev1:0.8b-bf16                  15              84.0              7
d1:3b                           15              92.7             12
d3:2b-q8_0                      15             100.0             15
granite4:350m                   15              65.6              4
lfm2.5-thinking:1.2b-bf16       15              79.3              4
qwen3.5:0.8b-bf16               15              58.9              5
granite4:3b                     15              77.6              7
qwen3.5:2b-q8_0                 15              70.9              5
llama3.2:3b-instruct-q4_K_M     15              64.6              6
nemotron-3-nano:4b-q4_K_M       15              70.9              5
phi4-mini:3.8b-q4_K_M            8             100.0              8
qwen3.5:4b-q4_K_M                8              79.0              3
```

## Confronto con ottobre (runs/, 50 richieste per intento)
Descrittivo. Differenze di condizione: a ottobre il tool di percezione si chiamava get_zed_object_labels (riguarda medium) e la ZED non era controllata; ora look_around e ZED accesa. Pass sulle risposte.
```
                           simple_ott  simple_R  medium_ott  medium_R  hard_ott  hard_R
model                                                                                  
tev1:0.8b-bf16                     96        96        62.0        80      70.0      72
d1:3b                             100       100        12.0        74     100.0     100
granite4:350m                      96        98        26.0         2      92.0      88
lfm2.5-thinking:1.2b-bf16          78        80        12.0        22      77.0      84
qwen3.5:0.8b-bf16                 100       100        46.0        72      43.0      53
granite4:3b                       100       100        80.0        93      18.0      31
qwen3.5:2b-q8_0                   100       100        75.0        84      36.0      34
nemotron-3-nano:4b-q4_K_M          92        86        97.0       100      17.0      12
qwen3.5:4b-q4_K_M                 100       100         NaN       100       NaN       0
```
