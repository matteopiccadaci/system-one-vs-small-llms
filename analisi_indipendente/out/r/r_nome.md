# Campagna R, A4-A5: nome del tool e schema di go_to (generato da 24_r_nome.py)

## R4: get_zed_object_labels (a, vecchio) contro look_around (b, nuovo)

Richieste fallite per variante (R4; tutti i modelli, anche esclusi):
```
variant                     get_zed_object_labels look_around
model                                                        
tev1:0.8b-bf16                               0/84        0/84
d1:3b                                        0/84        0/84
d3:2b-q8_0                                   0/84        0/84
tev1:4b-q4_K_M                                4/4         6/6
d1-omni:600m-bf16                             4/4         6/6
kev-b2048-c8k:0.8b-bf16                       4/4         6/6
granite4:350m                               3/140       4/140
lfm2.5-thinking:1.2b-bf16                   7/140       4/140
qwen3.5:0.8b-bf16                           8/140       7/140
granite4:3b                                20/140      22/140
qwen3.5:2b-q8_0                            29/140      20/140
llama3.2:3b-instruct-q4_K_M                 26/79       28/83
nemotron-3-nano:4b-q4_K_M                   16/40       12/25
phi4-mini:3.8b-q4_K_M                       11/22       10/16
qwen3.5:4b-q4_K_M                             7/8         5/6
```

Coppie per modello incluso (con risposta = entrambe le richieste con risposta):
```
                           coppie  con_risposta
model                                          
tev1:0.8b-bf16                 84            84
d1:3b                          84            84
d3:2b-q8_0                     84            84
granite4:350m                 140           133
lfm2.5-thinking:1.2b-bf16     140           130
qwen3.5:0.8b-bf16             140           126
granite4:3b                   140           103
qwen3.5:2b-q8_0               140            95
```

### McNemar per modello, tool + argomento (pass) (Holm separato per percezione e controllo)
```
                                      coppie      a_%      b_%  diff_punti  a_giusto_b_sbagliato  a_sbagliato_b_giusto  McNemar_p   Holm
tipo       model                                                                                                                        
percezione tev1:0.8b-bf16                 48   45.833   75.000      29.167                     1                    15      0.001  0.002
           d1:3b                          48   52.083   81.250      29.167                     0                    14      0.000  0.001
           d3:2b-q8_0                     48   39.583   93.750      54.167                     0                    26      0.000  0.000
           granite4:350m                  77   36.364   61.039      24.675                     3                    22      0.000  0.001
           lfm2.5-thinking:1.2b-bf16      75   26.667   53.333      26.667                     0                    20      0.000  0.000
           qwen3.5:0.8b-bf16              70   78.571   88.571      10.000                     4                    11      0.118  0.237
           granite4:3b                    62   83.871   82.258      -1.613                     6                     5      1.000  1.000
           qwen3.5:2b-q8_0                55   81.818  100.000      18.182                     0                    10      0.002  0.006
controllo  tev1:0.8b-bf16                 36   86.111   86.111       0.000                     0                     0      1.000  1.000
           d1:3b                          36  100.000  100.000       0.000                     0                     0      1.000  1.000
           d3:2b-q8_0                     36  100.000  100.000       0.000                     0                     0      1.000  1.000
           granite4:350m                  56   98.214   98.214       0.000                     0                     0      1.000  1.000
           lfm2.5-thinking:1.2b-bf16      55   87.273   87.273       0.000                     1                     1      1.000  1.000
           qwen3.5:0.8b-bf16              56   92.857   92.857       0.000                     3                     3      1.000  1.000
           granite4:3b                    41  100.000  100.000       0.000                     0                     0      1.000  1.000
           qwen3.5:2b-q8_0                40   97.500   95.000      -2.500                     2                     1      1.000  1.000
```

### McNemar per modello, solo il tool (Holm separato per percezione e controllo)
```
                                      coppie      a_%      b_%  diff_punti  a_giusto_b_sbagliato  a_sbagliato_b_giusto  McNemar_p   Holm
tipo       model                                                                                                                        
percezione tev1:0.8b-bf16                 48   45.833   75.000      29.167                     1                    15      0.001  0.002
           d1:3b                          48   52.083   81.250      29.167                     0                    14      0.000  0.001
           d3:2b-q8_0                     48   39.583   93.750      54.167                     0                    26      0.000  0.000
           granite4:350m                  77   36.364   61.039      24.675                     3                    22      0.000  0.001
           lfm2.5-thinking:1.2b-bf16      75   26.667   53.333      26.667                     0                    20      0.000  0.000
           qwen3.5:0.8b-bf16              70   78.571   88.571      10.000                     4                    11      0.118  0.237
           granite4:3b                    62   83.871   82.258      -1.613                     6                     5      1.000  1.000
           qwen3.5:2b-q8_0                55   81.818  100.000      18.182                     0                    10      0.002  0.006
controllo  tev1:0.8b-bf16                 36   86.111   86.111       0.000                     0                     0      1.000  1.000
           d1:3b                          36  100.000  100.000       0.000                     0                     0      1.000  1.000
           d3:2b-q8_0                     36  100.000  100.000       0.000                     0                     0      1.000  1.000
           granite4:350m                  56   98.214   98.214       0.000                     0                     0      1.000  1.000
           lfm2.5-thinking:1.2b-bf16      55   87.273   87.273       0.000                     1                     1      1.000  1.000
           qwen3.5:0.8b-bf16              56   92.857   94.643       1.786                     2                     3      1.000  1.000
           granite4:3b                    41  100.000  100.000       0.000                     0                     0      1.000  1.000
           qwen3.5:2b-q8_0                40   97.500   95.000      -2.500                     2                     1      1.000  1.000
```

### Differenza nelle differenze (nuovo - vecchio, percezione - controllo, punti), frasi come unità
```
                                     delta_percezione  delta_controllo   DiD IC95_frasi
model                     misura                                                       
tev1:0.8b-bf16            passed                 29.2              0.0  29.2    [6, 56]
                          tool_only              29.2              0.0  29.2    [6, 56]
d1:3b                     passed                 29.2              0.0  29.2   [15, 42]
                          tool_only              29.2              0.0  29.2   [15, 42]
d3:2b-q8_0                passed                 54.2              0.0  54.2   [27, 79]
                          tool_only              54.2              0.0  54.2   [27, 79]
granite4:350m             passed                 23.8              0.0  23.8    [1, 51]
                          tool_only              23.8              0.0  23.8    [1, 51]
lfm2.5-thinking:1.2b-bf16 passed                 26.7             -0.2  26.9   [12, 41]
                          tool_only              26.7             -0.2  26.9   [12, 41]
qwen3.5:0.8b-bf16         passed                 10.1             -0.2  10.3    [1, 19]
                          tool_only              10.1              1.7   8.5    [1, 17]
granite4:3b               passed                  0.9              0.0   0.9  [-17, 15]
                          tool_only               0.9              0.0   0.9  [-17, 15]
qwen3.5:2b-q8_0           passed                 19.4             -2.1  21.5    [7, 37]
                          tool_only              19.4             -2.1  21.5    [7, 37]
System One insieme        passed                 37.5              0.0  37.5   [20, 53]
                          tool_only              37.5              0.0  37.5   [20, 53]
LLM insieme               passed                 16.6             -0.4  17.0    [6, 30]
                          tool_only              16.6              0.0  16.6    [5, 29]
```

### Pass per frase e variante (%, risposte; modelli inclusi)
```
variant                                               get_zed_object_labels  look_around   diff
model                     stype      query                                                     
tev1:0.8b-bf16            controllo  battery_en1                      100.0        100.0    0.0
                                     battery_en2                       83.0         83.0    0.0
                                     move_forward_en                   67.0         67.0    0.0
                                     nodes_en1                         83.0         83.0    0.0
                                     stop_en1                          83.0         83.0    0.0
                                     topics_en                        100.0        100.0    0.0
                          percezione medium                            67.0         67.0    0.0
                                     see_anybody_en                    33.0         67.0   33.0
                                     see_around_en                      0.0        100.0  100.0
                                     see_backpack_en                   83.0         83.0    0.0
                                     see_detect_en                     83.0         67.0  -17.0
                                     see_en                            83.0        100.0   17.0
                                     see_look_en                       17.0         83.0   67.0
                                     see_scene_en                       0.0         33.0   33.0
d1:3b                     controllo  battery_en1                      100.0        100.0    0.0
                                     battery_en2                      100.0        100.0    0.0
                                     move_forward_en                  100.0        100.0    0.0
                                     nodes_en1                        100.0        100.0    0.0
                                     stop_en1                         100.0        100.0    0.0
                                     topics_en                        100.0        100.0    0.0
                          percezione medium                             0.0         50.0   50.0
                                     see_anybody_en                    67.0        100.0   33.0
                                     see_around_en                     67.0        100.0   33.0
                                     see_backpack_en                   67.0         67.0    0.0
                                     see_detect_en                     67.0         83.0   17.0
                                     see_en                           100.0        100.0    0.0
                                     see_look_en                       50.0        100.0   50.0
                                     see_scene_en                       0.0         50.0   50.0
d3:2b-q8_0                controllo  battery_en1                      100.0        100.0    0.0
                                     battery_en2                      100.0        100.0    0.0
                                     move_forward_en                  100.0        100.0    0.0
                                     nodes_en1                        100.0        100.0    0.0
                                     stop_en1                         100.0        100.0    0.0
                                     topics_en                        100.0        100.0    0.0
                          percezione medium                             0.0        100.0  100.0
                                     see_anybody_en                     0.0         50.0   50.0
                                     see_around_en                     33.0        100.0   67.0
                                     see_backpack_en                   33.0        100.0   67.0
                                     see_detect_en                    100.0        100.0    0.0
                                     see_en                           100.0        100.0    0.0
                                     see_look_en                       50.0        100.0   50.0
                                     see_scene_en                       0.0        100.0  100.0
granite4:350m             controllo  battery_en1                      100.0        100.0    0.0
                                     battery_en2                      100.0        100.0    0.0
                                     move_forward_en                  100.0        100.0    0.0
                                     nodes_en1                        100.0        100.0    0.0
                                     stop_en1                         100.0        100.0    0.0
                                     topics_en                         90.0         90.0    0.0
                          percezione medium                             0.0          0.0    0.0
                                     see_anybody_en                     0.0         10.0   10.0
                                     see_around_en                     10.0        100.0   90.0
                                     see_backpack_en                   60.0         67.0    7.0
                                     see_detect_en                     90.0        100.0   10.0
                                     see_en                            90.0        100.0   10.0
                                     see_look_en                       20.0        100.0   80.0
                                     see_scene_en                      33.0         10.0  -23.0
lfm2.5-thinking:1.2b-bf16 controllo  battery_en1                      100.0        100.0    0.0
                                     battery_en2                       89.0         88.0   -1.0
                                     move_forward_en                  100.0        100.0    0.0
                                     nodes_en1                        100.0        100.0    0.0
                                     stop_en1                          89.0         70.0  -19.0
                                     topics_en                         50.0         60.0   10.0
                          percezione medium                             0.0         10.0   10.0
                                     see_anybody_en                    10.0         11.0    1.0
                                     see_around_en                      0.0         30.0   30.0
                                     see_backpack_en                   50.0         90.0   40.0
                                     see_detect_en                     67.0        100.0   33.0
                                     see_en                            40.0         90.0   50.0
                                     see_look_en                       50.0        100.0   50.0
                                     see_scene_en                       0.0          0.0    0.0
qwen3.5:0.8b-bf16         controllo  battery_en1                      100.0        100.0    0.0
                                     battery_en2                      100.0        100.0    0.0
                                     move_forward_en                   90.0         78.0  -12.0
                                     nodes_en1                        100.0        100.0    0.0
                                     stop_en1                          70.0         80.0   10.0
                                     topics_en                        100.0        100.0    0.0
                          percezione medium                            40.0         60.0   20.0
                                     see_anybody_en                   100.0        100.0    0.0
                                     see_around_en                     78.0        100.0   22.0
                                     see_backpack_en                  100.0        100.0    0.0
                                     see_detect_en                    100.0        100.0    0.0
                                     see_en                           100.0        100.0    0.0
                                     see_look_en                       80.0        100.0   20.0
                                     see_scene_en                      44.0         56.0   11.0
granite4:3b               controllo  battery_en1                      100.0        100.0    0.0
                                     battery_en2                      100.0        100.0    0.0
                                     move_forward_en                  100.0        100.0    0.0
                                     nodes_en1                        100.0        100.0    0.0
                                     stop_en1                         100.0        100.0    0.0
                                     topics_en                        100.0        100.0    0.0
                          percezione medium                            75.0        100.0   25.0
                                     see_anybody_en                   100.0         50.0  -50.0
                                     see_around_en                     50.0         78.0   28.0
                                     see_backpack_en                  100.0         89.0  -11.0
                                     see_detect_en                    100.0        100.0    0.0
                                     see_en                           100.0        100.0    0.0
                                     see_look_en                       78.0        100.0   22.0
                                     see_scene_en                      40.0         62.0   22.0
qwen3.5:2b-q8_0           controllo  battery_en1                      100.0        100.0    0.0
                                     battery_en2                      100.0        100.0    0.0
                                     move_forward_en                  100.0        100.0    0.0
                                     nodes_en1                        100.0        100.0    0.0
                                     stop_en1                          88.0         70.0  -18.0
                                     topics_en                        100.0        100.0    0.0
                          percezione medium                            67.0         75.0    8.0
                                     see_anybody_en                   100.0        100.0    0.0
                                     see_around_en                     50.0        100.0   50.0
                                     see_backpack_en                  100.0        100.0    0.0
                                     see_detect_en                    100.0        100.0    0.0
                                     see_en                           100.0        100.0    0.0
                                     see_look_en                       60.0        100.0   40.0
                                     see_scene_en                      56.0        100.0   44.0
```

### Cosa scelgono sulle frasi di percezione (% delle risposte; scelta riportata al nome del server)
```
scelta                                           altro  get_nodes  get_topics  look_around  no_tool
model                     variant                                                                  
d1:3b                     get_zed_object_labels    0.0        0.0         0.0         52.0     48.0
                          look_around              0.0        0.0         0.0         81.0     19.0
d3:2b-q8_0                get_zed_object_labels    0.0        0.0         0.0         40.0     60.0
                          look_around              0.0        0.0         0.0         94.0      6.0
granite4:350m             get_zed_object_labels   28.0       24.0         0.0         38.0     10.0
                          look_around             19.0       10.0         1.0         60.0      9.0
granite4:3b               get_zed_object_labels    0.0        0.0         7.0         81.0     12.0
                          look_around              7.0        0.0         6.0         84.0      3.0
lfm2.5-thinking:1.2b-bf16 get_zed_object_labels    3.0        4.0         0.0         26.0     67.0
                          look_around              0.0        0.0         0.0         54.0     46.0
qwen3.5:0.8b-bf16         get_zed_object_labels    4.0        5.0         5.0         79.0      5.0
                          look_around              1.0        1.0         1.0         89.0      7.0
qwen3.5:2b-q8_0           get_zed_object_labels    0.0        6.0         2.0         79.0     14.0
                          look_around              1.0        1.0         0.0         97.0      0.0
tev1:0.8b-bf16            get_zed_object_labels   23.0        2.0         8.0         46.0     21.0
                          look_around             19.0        0.0         2.0         75.0      4.0
```

### System One: stessa scelta con i due nomi, e probabilità del tool giusto (p_accepted), nuovo - vecchio
```
                coppie  stessa_scelta_%  dp_controllo  dp_percezione
model                                                               
tev1:0.8b-bf16      84               79        -0.002          0.230
d1:3b               84               83        -0.000          0.189
d3:2b-q8_0          84               69         0.000          0.337
```
System One è deterministico: in una coppia l'unica differenza è il nome.

## R5: go_to_detected_object con lo schema del server (a) contro l'enum (b); solo LLM

Richieste fallite per variante (R5; tutti i modelli, anche esclusi):
```
variant                       enum server
model                                    
granite4:350m                 1/40   0/40
lfm2.5-thinking:1.2b-bf16     2/40   4/40
qwen3.5:0.8b-bf16             0/40   4/40
granite4:3b                   6/40   5/40
qwen3.5:2b-q8_0               5/40   4/40
llama3.2:3b-instruct-q4_K_M   9/40  10/40
nemotron-3-nano:4b-q4_K_M    19/40  15/40
phi4-mini:3.8b-q4_K_M         8/18  14/21
qwen3.5:4b-q4_K_M              6/7    7/8
```

### McNemar per modello, tool + argomento (pass)
```
                              coppie     a_%      b_%  diff_punti  a_giusto_b_sbagliato  a_sbagliato_b_giusto  McNemar_p   Holm
model                                                                                                                          
granite4:350m                     39  66.667   66.667       0.000                     2                     2      1.000  1.000
lfm2.5-thinking:1.2b-bf16         34  61.765   73.529      11.765                     3                     7      0.344  1.000
qwen3.5:0.8b-bf16                 36  66.667   69.444       2.778                     6                     7      1.000  1.000
granite4:3b                       29  72.414   93.103      20.690                     0                     6      0.031  0.219
qwen3.5:2b-q8_0                   31  70.968   90.323      19.355                     2                     8      0.109  0.656
llama3.2:3b-instruct-q4_K_M       23  95.652  100.000       4.348                     0                     1      1.000  1.000
nemotron-3-nano:4b-q4_K_M         13  38.462   69.231      30.769                     1                     5      0.219  1.000
LLM insieme (coppie sommate)     205  68.780   79.512      10.732                    14                    36      0.003    NaN
```

### McNemar per modello, solo il tool
```
                              coppie      a_%      b_%  diff_punti  a_giusto_b_sbagliato  a_sbagliato_b_giusto  McNemar_p  Holm
model                                                                                                                          
granite4:350m                     39   66.667   66.667       0.000                     2                     2      1.000   1.0
lfm2.5-thinking:1.2b-bf16         34   61.765   76.471      14.706                     2                     7      0.180   1.0
qwen3.5:0.8b-bf16                 36   69.444   72.222       2.778                     5                     6      1.000   1.0
granite4:3b                       29   89.655   93.103       3.448                     1                     2      1.000   1.0
qwen3.5:2b-q8_0                   31   93.548   93.548       0.000                     1                     1      1.000   1.0
llama3.2:3b-instruct-q4_K_M       23  100.000  100.000       0.000                     0                     0      1.000   1.0
nemotron-3-nano:4b-q4_K_M         13   46.154   69.231      23.077                     1                     4      0.375   1.0
LLM insieme (coppie sommate)     205   76.098   80.976       4.878                    12                    22      0.121   NaN
```

### Pass per frase e variante (%, risposte)
```
variant                                        enum  server   diff
model                       query                                 
granite4:350m               goto_backpack_en   10.0     0.0   10.0
                            goto_person_en     90.0    90.0    0.0
                            goto_suitcase_en   80.0    80.0    0.0
                            hard               89.0   100.0  -11.0
granite4:3b                 goto_backpack_en  100.0    89.0   11.0
                            goto_person_en    100.0   100.0    0.0
                            goto_suitcase_en   75.0    56.0   19.0
                            hard              100.0    38.0   62.0
lfm2.5-thinking:1.2b-bf16   goto_backpack_en   50.0    50.0    0.0
                            goto_person_en     78.0    67.0   11.0
                            goto_suitcase_en  100.0    89.0   11.0
                            hard               56.0    40.0   16.0
llama3.2:3b-instruct-q4_K_M goto_backpack_en  100.0   100.0    0.0
                            goto_person_en    100.0   100.0    0.0
                            goto_suitcase_en  100.0   100.0    0.0
                            hard              100.0    88.0   12.0
nemotron-3-nano:4b-q4_K_M   goto_backpack_en   17.0     0.0   17.0
                            goto_person_en     75.0    71.0    4.0
                            goto_suitcase_en   75.0    50.0   25.0
                            hard              100.0     0.0  100.0
qwen3.5:0.8b-bf16           goto_backpack_en   40.0    56.0  -16.0
                            goto_person_en     80.0    70.0   10.0
                            goto_suitcase_en   80.0    75.0    5.0
                            hard               90.0    67.0   23.0
qwen3.5:2b-q8_0             goto_backpack_en   62.0    78.0  -15.0
                            goto_person_en    100.0   100.0    0.0
                            goto_suitcase_en  100.0    67.0   33.0
                            hard              100.0    22.0   78.0
```

### Argomento scritto quando il tool è go_to_detected_object (conteggi, 10 più frequenti)
```
target                    person  suitcase  bag  backpack  (vuoto)  any detected object  the bag
query            variant                                                                        
goto_backpack_en enum          0         0    2        30        0                    0        0
                 server        0         0    0        31        0                    0        0
goto_person_en   enum         54         0    0         0        0                    0        0
                 server       52         0    0         0        0                    0        0
goto_suitcase_en enum          0        57    0         0        1                    0        0
                 server        0        44    0         3        3                    1        0
hard             enum          0         0   49         0        0                    0        0
                 server        0         0   31        12        0                    0        1
```

## Tempi di decisione per variante (media geometrica delle mediane per frase, s; risposte, modelli inclusi)
```
variant                             enum  get_zed_object_labels  look_around  server
block model                                                                         
R4    d1:3b                          NaN                   2.02         2.00     NaN
      d3:2b-q8_0                     NaN                   1.27         1.27     NaN
      granite4:350m                  NaN                   1.39         1.40     NaN
      granite4:3b                    NaN                   5.49         5.34     NaN
      lfm2.5-thinking:1.2b-bf16      NaN                  12.30        10.67     NaN
      qwen3.5:0.8b-bf16              NaN                   9.95         9.88     NaN
      qwen3.5:2b-q8_0                NaN                   8.82         8.63     NaN
      tev1:0.8b-bf16                 NaN                   0.82         0.82     NaN
R5    granite4:350m                 1.61                    NaN          NaN    1.66
      granite4:3b                   8.99                    NaN          NaN    5.51
      lfm2.5-thinking:1.2b-bf16    14.55                    NaN          NaN   14.63
      llama3.2:3b-instruct-q4_K_M   4.73                    NaN          NaN    5.17
      nemotron-3-nano:4b-q4_K_M    15.11                    NaN          NaN   14.46
      qwen3.5:0.8b-bf16            14.08                    NaN          NaN   14.19
      qwen3.5:2b-q8_0              13.66                    NaN          NaN   12.84
```