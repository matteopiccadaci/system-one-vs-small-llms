# Verifiche per la revisione (generato da 11_revisione.py)

## A. Sensibilità del GLMM (interazione S1 x log2 N)
```
                                                        righe            s1            lN         s1:lN                                              sd
variante                                                                                                                                               
V0 come in 05 (ext rip. 1-2, 4 S1 + 6 LLM)               1347  +0.12 (0.20)  +0.53 (0.18)  -1.35 (0.29)                   query=1.29 model=0.78 qm=1.95
V1 senza tev1:0.8b-bf16                                  1203  +0.37 (0.25)  +0.55 (0.20)  -0.71 (0.37)                   query=1.46 model=0.89 qm=2.03
V2 senza il livello da 36 tool                           1012  +0.69 (0.26)  +0.77 (0.27)  -0.91 (0.47)                   query=1.29 model=0.60 qm=2.30
V3 V0 + pendenza casuale per modello                     1347  +0.13 (0.20)  +0.39 (0.18)  -1.04 (0.30)  query=1.28 model=0.43 qm=2.13 model_slope=0.82
V4 V1 + pendenza casuale per modello                     1203  +0.39 (0.26)  +0.47 (0.20)  -0.50 (0.37)  query=1.48 model=0.86 qm=2.09 model_slope=0.57
V5 ext rip. 1-10 (4 S1 + 2 granite) + pendenza casuale   4207  +1.55 (0.10)  -0.53 (0.12)  -0.33 (0.15)  query=0.13 model=2.57 qm=3.27 model_slope=0.91
V6 V5 senza tev1:0.8b-bf16                               3487  +2.26 (0.14)  -0.37 (0.14)  -0.03 (0.21)  query=0.15 model=4.28 qm=4.72 model_slope=0.52
```
Media a posteriori (sd) dei coefficienti sulla scala logit; lN = log2 N centrato.
Jackknife (V0 togliendo un modello alla volta):
```
                           s1:lN    sd
tolto                                 
tev1:0.8b-bf16             -0.71  0.37
tev1:4b-q4_K_M             -1.61  0.31
d1:3b                      -1.71  0.33
d1-omni:600m-bf16          -1.16  0.35
granite4:350m              -1.26  0.29
granite4:3b                -1.42  0.29
qwen3.5:0.8b-bf16          -1.46  0.30
qwen3.5:2b-q8_0            -1.37  0.29
nemotron-3-nano:4b-q4_K_M  -1.38  0.30
lfm2.5-thinking:1.2b-bf16  -1.13  0.29
```
Due stadi: variazione dell'accuratezza da 10 a 36 tool per modello (punti, media sulle query, rip. 1-2):
```
                           delta_36_10
model                                 
d1-omni:600m-bf16                -11.1
d1:3b                              5.6
granite4:350m                     11.1
granite4:3b                       -5.6
lfm2.5-thinking:1.2b-bf16         13.9
nemotron-3-nano:4b-q4_K_M          2.9
qwen3.5:0.8b-bf16                  0.0
qwen3.5:2b-q8_0                    3.1
tev1:0.8b-bf16                   -27.8
tev1:4b-q4_K_M                     5.6
```
S1 media -6.9 contro LLM +4.3, permutazione p = 0.162; senza tev1:0.8b-bf16: S1 +0.0, p = 0.512

## B. Quote della varianza latente (dal GLMM V0)
query: sd 1.29, quota 17.9%
model: sd 0.78, quota 6.5%
qm: sd 1.95, quota 40.5%
totale tra cluster: 64.9%; residuo logistico (pi^2/3): 35.1%

## C. SLO del paper NCA 2026: latenza media <= 10 s e correttezza >= 95%
Latenza = tempo di decisione (non end-to-end: per gli LLM è un limite inferiore). Correttezza sulle risposte e sulle richieste totali (fallite contate come non corrette).
```
                                  risposte  fallite_%  corr_risposte_%  corr_tutte_%  t_medio_s  t_p90_s  quota_>10s_%  SLO_tempo  SLO_corr(tutte)
query  model                                                                                                                                      
ext    d1-omni:600m-bf16               144        0.0             77.8          77.8       0.26     0.34           0.0       True            False
       d1:3b                           144        0.0             93.1          93.1       2.78     4.07           0.7       True            False
       granite4:350m                   139        3.5             80.6          77.8       1.46     1.77           1.4       True            False
       granite4:3b                     123       14.6             99.2          84.7      11.48    34.97          20.3      False            False
       lfm2.5-thinking:1.2b-bf16       141        2.1             87.9          86.1      13.52    29.13          46.8      False            False
       nemotron-3-nano:4b-q4_K_M       110       23.6             90.0          68.8      18.80    48.04          66.4      False            False
       qwen3.5:0.8b-bf16               137        4.9             92.0          87.5      10.40    18.65          29.2      False            False
       qwen3.5:2b-q8_0                 121       16.0             95.0          79.9      17.14    50.07          35.5      False            False
       tev1:0.8b-bf16                  144        0.0             89.6          89.6       0.93     1.38           0.0       True            False
       tev1:4b-q4_K_M                  144        0.0             97.2          97.2       4.26     6.78           0.0       True             True
legacy d1-omni:600m-bf16               150        0.0             35.3          35.3       0.25     0.34           0.0       True            False
       d1:3b                           150        0.0             70.7          70.7       2.05     4.82           0.0       True            False
       granite4:350m                   149        0.7             71.1          70.7       1.39     1.84           0.7       True            False
       granite4:3b                     136        9.3             66.9          60.7       8.57    20.07          15.4       True            False
       lfm2.5-thinking:1.2b-bf16       142        5.3             55.6          52.7      21.28    43.52          77.5      False            False
       nemotron-3-nano:4b-q4_K_M       103       31.3             71.8          49.3      29.98    60.21          77.7      False            False
       qwen3.5:0.8b-bf16               142        5.3             62.7          59.3      12.70    26.17          46.5      False            False
       qwen3.5:2b-q8_0                 133       11.3             71.4          63.3      16.73    51.19          51.1      False            False
       qwen3.5:4b-q4_K_M                 3       98.0            100.0           2.0      29.55    51.69         100.0      False            False
       tev1:0.8b-bf16                  150        0.0             76.0          76.0       0.88     1.40           0.0       True            False
       tev1:4b-q4_K_M                  150        0.0             86.7          86.7       3.87     6.68           0.0       True            False
```
Le tre query del paper NCA (legacy, 50 richieste per modello): tool giusto (come in NCA) e pass (tool + argomento)
```
                          tool_ok               pass_               t_medio              
query                        hard medium simple  hard medium simple    hard medium simple
model                                                                                    
d1-omni:600m-bf16               4      6    100     0      6    100     0.3    0.2    0.2
d1:3b                         100     12    100   100     12    100     1.1    2.5    2.6
granite4:350m                  92     26     96    92     26     96     1.8    1.2    1.1
granite4:3b                    77     80    100    18     80    100     8.7   11.3    5.9
lfm2.5-thinking:1.2b-bf16      77     12     78    77     12     78    22.4   20.9   20.5
nemotron-3-nano:4b-q4_K_M      27     97     92    17     97     92    48.5   31.3   14.2
qwen3.5:0.8b-bf16              60     46    100    43     46    100    12.7   19.0    6.3
qwen3.5:2b-q8_0                93     75    100    36     75    100    21.5   20.9    8.6
tev1:0.8b-bf16                 70     62     96    70     62     96     0.9    0.9    0.8
tev1:4b-q4_K_M                 98     62    100    98     62    100     4.5    3.5    3.6
```
MultiStep (runs/, 8 query, piano intero)
```
                   piano_risposte_%  piano_tutte_%  t_medio_s  t_p90_s  SLO_tempo  SLO_corr(tutte)
model                                                                                             
granite4:350m                  52.9           52.5       2.42     3.42       True            False
granite4:3b                    88.5           83.3      10.11    15.73      False            False
qwen3.5:0.8b-bf16              68.4           65.0      33.45    51.75      False            False
qwen3.5:2b-q8_0                80.4           75.0      25.73    37.93      False            False
qwen3.5:4b-q4_K_M              74.0           54.8      35.39    48.39      False            False
tev1:0.8b-bf16                 10.0           10.0       3.17     6.69       True            False
tev1:4b-q4_K_M                 36.7           36.7       8.96    16.08       True            False
```
Costo della risposta finale degli LLM (primo tentativo runs_look_around: selection_only False, prompt di selezione troncato, quindi solo indicativo per la chiamata di risposta, il cui prompt non contiene i tool)
```
                      answer_s_mediana  tool_s_mediana  latenza_tot_mediana    n
model                                                                           
granite4:350m                     0.47            0.14                 1.31  149
granite4:3b                       2.07            0.23                 2.25  150
lfm2.5-thinking:1.2b             11.80            5.06                24.06  150
nemotron-3-nano:4b                5.10            5.05                15.49  150
qwen3.5:0.8b-bf16               148.09            5.06               158.71  149
qwen3.5:2b-q8_0                  88.53            5.05               103.39  149
qwen3.5:4b-q4_K_M                75.51            5.05                94.41  140
```

## D. La confidence di System One come innesco di fallback
Disponibili al momento della decisione: `confidence` (probabilità della scelta, la minima tra tool e argomenti) e `entropy_bits`. `p_accepted` e `margin` usano la risposta giusta: non si possono usare a runtime (riportati solo come riferimento). Dati: ext, ripetizioni 1-10, richieste con risposta. IC 95% bootstrap sulle query (18 cluster).
```
                      n  errori   AUROC_confidence     AUROC_entropia  AUROC_p_accepted(oracolo)  ECE_confidence  conf_media_giuste  conf_media_sbagliate
model                                                                                                                                                    
d1-omni:600m-bf16   720     159  0.96 [0.90, 1.00]  0.80 [0.70, 0.91]                        1.0           0.122              0.814                 0.378
d1:3b               720      41  0.95 [0.90, 1.00]  0.96 [0.90, 1.00]                        1.0           0.065              0.897                 0.564
tev1:0.8b-bf16      720      86  0.95 [0.89, 0.99]  0.93 [0.87, 0.97]                        1.0           0.105              0.852                 0.448
tev1:4b-q4_K_M      720      17  0.99 [0.97, 0.99]  0.99 [0.98, 0.99]                        1.0           0.020              0.974                 0.640
tutti i S1         2880     303  0.96 [0.93, 0.99]  0.91 [0.87, 0.95]                        1.0           0.071              0.889                 0.438
```
Accuratezza selettiva: tenendo su S1 solo le richieste con confidence >= soglia (per modello)
```
                  copertura_%                          accuratezza_%                         
soglia                    0.0    0.3   0.5   0.7   0.9           0.0   0.3   0.5   0.7    0.9
model                                                                                        
d1-omni:600m-bf16       100.0   89.4  81.5  61.5  31.0          77.9  86.6  90.8  99.5  100.0
d1:3b                   100.0  100.0  96.1  85.8  69.3          94.3  94.3  96.2  98.7  100.0
tev1:0.8b-bf16          100.0   99.0  88.1  71.7  48.6          88.1  88.9  96.2  98.8  100.0
tev1:4b-q4_K_M          100.0  100.0  99.3  97.6  92.4          97.6  97.6  98.2  99.1   99.8
```

Cascata simulata S1 -> granite4:3b (stessi stimoli; granite sul robot, cioè On-CPS: per un nodo Off-CPS cambierebbero tempi e crash). Una richiesta fallita di granite conta come non corretta. Soglia scelta su 17 query per avere accuratezza >= 95% instradando il meno possibile, applicata alla 18a (leave-one-query-out).
```
                   coppie  S1_solo_%  granite_solo_%(fallite=errore)  cascata_%  instradate_%  soglia_mediana  t_S1_s  t_cascata_s  t_granite_solo_s  query_sotto_95%
S1                                                                                                                                                                   
tev1:0.8b-bf16        720       88.1                            85.6       92.1          37.5           0.588    0.94         4.67              9.55                6
tev1:4b-q4_K_M        720       97.6                            85.6       97.6           0.0           0.000    4.04         4.04              9.55                1
d1:3b                 720       94.3                            85.6       94.3           0.0           0.464    2.54         2.54              9.55                3
d1-omni:600m-bf16     720       77.9                            85.6       82.8          75.0           1.010    0.26         7.55              9.55               14
```
Soglie fissate a priori (0.5, 0.7, 0.9):
```
                          instradate_%  cascata_%  t_cascata_s  errori_S1_intercettati_%  giuste_S1_mandate_via_%
S1                soglia                                                                                         
tev1:0.8b-bf16    0.5             11.9       94.4         2.26                      72.1                      3.8
                  0.7             28.3       95.1         3.82                      93.0                     19.6
                  0.9             51.4       92.6         5.87                     100.0                     44.8
tev1:4b-q4_K_M    0.5              0.7       97.9         4.12                      23.5                      0.1
                  0.7              2.4       98.8         4.28                      64.7                      0.9
                  0.9              7.6       98.8         4.68                      94.1                      5.5
d1:3b             0.5              3.9       96.1         2.97                      36.6                      1.9
                  0.7             14.2       96.8         3.98                      80.5                     10.2
                  0.9             30.7       95.1         5.62                     100.0                     26.5
d1-omni:600m-bf16 0.5             18.5       89.6         2.31                      66.0                      5.0
                  0.7             38.5       94.0         4.30                      98.7                     21.4
                  0.9             69.0       89.9         7.17                     100.0                     60.2
```
Le tre query del paper NCA (legacy, 50 coppie per query), soglia 0.7:
```
                          S1_solo_%  granite_solo_%  instradate_%  cascata_%  t_cascata_s
S1                query                                                                  
tev1:0.8b-bf16    hard           70              16            66         46          6.2
                  medium         62              70            70         66          8.9
                  simple         96              96             6        100          1.3
tev1:4b-q4_K_M    hard           98              16             2        100          4.7
                  medium         62              70            62         64         10.9
                  simple        100              96             0        100          3.6
d1:3b             hard          100              16            48         60          5.9
                  medium         12              70            48         40          6.5
                  simple        100              96             0        100          2.6
d1-omni:600m-bf16 hard            0              16           100         16          8.6
                  medium          6              70            62         48          5.9
                  simple        100              96             2        100          0.4
```

## E. Richieste fallite di granite4:3b e stato della ZED (misurato nelle pause)
```
                                       richieste  fallite                 query  fallite_%     ZED
src   run_id                                                                                      
S_bag 20261104-104400_llm_granite4-3b         50        4                  hard        8.0  accesa
      20261104-105627_llm_granite4-3b         50        6                  hard       12.0  accesa
      20261104-111358_llm_granite4-3b         50        7                  hard       14.0  accesa
S_la2 20261117-091009_llm_granite4-3b         50        5                medium       10.0  accesa
      20261117-092322_llm_granite4-3b         50        7                see_en       14.0  accesa
S_old 20261029-101825_llm_granite4-3b         50        2                simple        4.0  spenta
      20261029-102939_llm_granite4-3b         50        6                medium       12.0  accesa
      20261029-104500_llm_granite4-3b         50        6                  hard       12.0  accesa
      20261029-105822_llm_granite4-3b        720       96  actions_en battery_e       13.3  spenta
```
