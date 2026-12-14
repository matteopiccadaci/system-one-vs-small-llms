# Campagna R, A1: fattibilità (generato da 21_r_fattibilita.py)

Quota di richieste **con risposta** (%), tentativo finale. `*` = blocco fermato dall'interruttore o incompleto (quota sulle richieste fatte; il modello non entra nei confronti di quel blocco, regola del §3).

```
block                               R2         R1         R4        R5         R3  tutte_% blocchi_ok backend
model                                                                                                        
tev1:0.8b-bf16               100 (150)  100 (144)  100 (168)         —  100 (120)    100.0        4/4      S1
d1:3b                        100 (150)  100 (144)  100 (168)         —  100 (120)    100.0        4/4      S1
d3:2b-q8_0                    98 (150)  100 (144)  100 (168)         —  100 (120)     99.5        4/4      S1
tev1:4b-q4_K_M                 0* (30)    0* (10)    0* (10)         —    0* (10)      0.0        0/4      S1
d1-omni:600m-bf16              0* (28)    0* (10)    0* (10)         —    0* (10)      0.0        0/4      S1
kev-b2048-c8k:0.8b-bf16        0* (30)    0* (10)    0* (10)         —    0* (10)      0.0        0/4      S1
granite4:350m                 99 (150)   98 (144)   98 (280)   99 (80)   98 (120)     98.1        5/5     LLM
lfm2.5-thinking:1.2b-bf16     93 (150)   97 (144)   96 (280)   92 (80)   95 (120)     95.0        5/5     LLM
qwen3.5:0.8b-bf16             95 (150)   94 (144)   95 (280)   95 (80)   90 (120)     93.9        5/5     LLM
granite4:3b                   89 (150)   85 (144)   85 (280)   86 (80)   88 (120)     86.3        5/5     LLM
qwen3.5:2b-q8_0               87 (150)   85 (144)   82 (280)   89 (80)   82 (120)     84.5        5/5     LLM
llama3.2:3b-instruct-q4_K_M   77 (150)  70* (122)  67* (162)   76 (80)  58* (102)     69.6        2/5     LLM
nemotron-3-nano:4b-q4_K_M     71 (150)  62* (116)   57* (65)   57 (80)  50* (108)     60.7        2/5     LLM
phi4-mini:3.8b-q4_K_M         40* (80)   52* (54)   45* (38)  44* (39)    0* (10)     42.5        0/5     LLM
qwen3.5:4b-q4_K_M             32* (87)    0* (10)   14* (14)  13* (15)    0* (10)     23.5        0/5     LLM
```

## Chi entra nei confronti (regola del §3: blocco con status=ok)
- R2: 3 System One (tev1:0.8b-bf16, d1:3b, d3:2b-q8_0); 7 LLM (granite4:350m, lfm2.5-thinking:1.2b-bf16, qwen3.5:0.8b-bf16, granite4:3b, qwen3.5:2b-q8_0, llama3.2:3b-instruct-q4_K_M, nemotron-3-nano:4b-q4_K_M). Permutazione: p minimo 0.0083
- R1: 3 System One (tev1:0.8b-bf16, d1:3b, d3:2b-q8_0); 5 LLM (granite4:350m, lfm2.5-thinking:1.2b-bf16, qwen3.5:0.8b-bf16, granite4:3b, qwen3.5:2b-q8_0). Permutazione: p minimo 0.0179
- R4: 3 System One (tev1:0.8b-bf16, d1:3b, d3:2b-q8_0); 5 LLM (granite4:350m, lfm2.5-thinking:1.2b-bf16, qwen3.5:0.8b-bf16, granite4:3b, qwen3.5:2b-q8_0). Permutazione: p minimo 0.0179
- R5: nessun System One
- R3: 3 System One (tev1:0.8b-bf16, d1:3b, d3:2b-q8_0); 5 LLM (granite4:350m, lfm2.5-thinking:1.2b-bf16, qwen3.5:0.8b-bf16, granite4:3b, qwen3.5:2b-q8_0). Permutazione: p minimo 0.0179

## Le fallite crescono con il prompt?
Quota di richieste fallite (%) per numero di tool nel prompt; solo i blocchi inclusi (dove la quota non è troncata dall'interruttore). R5 ha solo L1 (7 tool) e all (36).
### R2
```
tools_count                  5.0   6.0   10.0  18.0  25.0  36.0
model                                                          
granite4:350m                10.0   0.0   0.0   0.0   0.0   0.0
lfm2.5-thinking:1.2b-bf16    20.0  30.0   7.0   7.0   0.0   0.0
qwen3.5:0.8b-bf16            10.0   0.0  13.0   3.0   0.0   3.0
granite4:3b                  15.0  20.0   7.0   7.0  10.0  17.0
qwen3.5:2b-q8_0              10.0  40.0  17.0  10.0  10.0  10.0
llama3.2:3b-instruct-q4_K_M  20.0  10.0  27.0  20.0  13.0  37.0
nemotron-3-nano:4b-q4_K_M    35.0  20.0  27.0  20.0  30.0  40.0
```
### R1
```
tools_count                10.0  18.0  25.0  36.0
model                                            
granite4:350m               0.0   3.0   3.0   3.0
lfm2.5-thinking:1.2b-bf16   8.0   3.0   0.0   3.0
qwen3.5:0.8b-bf16           3.0   6.0   8.0   6.0
granite4:3b                17.0  17.0  14.0  11.0
qwen3.5:2b-q8_0            19.0  14.0  17.0   8.0
```
### R4
```
tools_count                7.0   36.0
model                                
granite4:350m               3.0   2.0
lfm2.5-thinking:1.2b-bf16   6.0   2.0
qwen3.5:0.8b-bf16           6.0   4.0
granite4:3b                14.0  16.0
qwen3.5:2b-q8_0            17.0  18.0
```
### R5
```
tools_count                  5.0   36.0
model                                  
granite4:350m                 2.0   0.0
lfm2.5-thinking:1.2b-bf16    15.0   0.0
qwen3.5:0.8b-bf16             5.0   5.0
granite4:3b                  20.0   8.0
qwen3.5:2b-q8_0              22.0   0.0
llama3.2:3b-instruct-q4_K_M  25.0  22.0
nemotron-3-nano:4b-q4_K_M    45.0  40.0
```
### R3
```
tools_count                7.0   10.0  18.0  25.0  36.0
model                                                  
granite4:350m               4.0   0.0   0.0   0.0   4.0
lfm2.5-thinking:1.2b-bf16   8.0  12.0   4.0   0.0   0.0
qwen3.5:0.8b-bf16           4.0  17.0   8.0  17.0   4.0
granite4:3b                12.0  21.0   8.0  12.0   8.0
qwen3.5:2b-q8_0            12.0  29.0  25.0   8.0  12.0
```

Tutti i blocchi inclusi degli LLM insieme: fallite per numero di tool, con IC di Wilson; tendenza con la regressione logistica fallita ~ log2(tool) + modello (effetti fissi per modello).
```
             sum  size     %          IC95
tools_count                               
5.0           78   420  18.6  [15.1, 22.6]
6.0           12    70  17.1  [10.1, 27.6]
7.0           74   820   9.0   [7.2, 11.2]
10.0          65   510  12.7  [10.1, 15.9]
18.0          46   510   9.0   [6.8, 11.8]
25.0          43   510   8.4   [6.3, 11.2]
36.0         140  1490   9.4   [8.0, 11.0]
```
Coefficiente di log2(tool): -0.159 (SE 0.047, p = 0.00072): ogni raddoppio dei tool moltiplica l'odds di fallire per 0.85 [0.78, 0.94].

## Le fallite si raggruppano nel tempo?
Per gli LLM inclusi: probabilità di fallire dopo una fallita contro dopo una risposta (stesso run, in ordine). Se earlyoom colpisce a ondate (memoria che resta piena), la prima è molto più alta.
```
                             dopo_fallita_%   n1  dopo_risposta_%   n0      Fisher_p
model                                                                               
granite4:350m                           0.0   15              2.0  758  1.000000e+00
lfm2.5-thinking:1.2b-bf16               2.6   39              5.2  734  7.148548e-01
qwen3.5:0.8b-bf16                       0.0   47              6.5  726  1.058272e-01
granite4:3b                             0.0  106             15.9  667  6.673619e-08
qwen3.5:2b-q8_0                         0.0  120             18.4  653  4.871980e-10
llama3.2:3b-instruct-q4_K_M             1.9   52             29.4  177  3.986902e-06
nemotron-3-nano:4b-q4_K_M               7.8   77             47.4  152  4.492539e-10
```

## Cause (da 20_r_carica.py)
```
causa                        earlyoom  journal mancante  timeout
model                                                           
d3:2b-q8_0                          3                 0        0
tev1:4b-q4_K_M                     60                 0        0
d1-omni:600m-bf16                  58                 0        0
kev-b2048-c8k:0.8b-bf16            60                 0        0
granite4:350m                      14                 0        1
lfm2.5-thinking:1.2b-bf16          24                 0       15
qwen3.5:0.8b-bf16                  47                 0        0
granite4:3b                       106                 0        0
qwen3.5:2b-q8_0                   120                 0        0
llama3.2:3b-instruct-q4_K_M       187                 0        0
nemotron-3-nano:4b-q4_K_M         150                54        0
phi4-mini:3.8b-q4_K_M             127                 0        0
qwen3.5:4b-q4_K_M                 104                 0        0
```