# T1-B: interfaccia del tool, varianti mescolate nello stesso run (generato da 14_t1b_interfaccia.py)

## Stato dei dati
```
                                  richieste  fallite  ZED_accesa_pct
arm    model                                                        
name   d1:3b                            168      168             100
       granite4:350m                    280        5              69
       granite4:3b                      280       24               3
       lfm2.5-thinking:1.2b-bf16        280       12              38
       qwen3.5:0.8b-bf16                280       23             100
       tev1:4b-q4_K_M                   168      102              61
schema granite4:350m                     80        1             100
       granite4:3b                       80       11             100
       lfm2.5-thinking:1.2b-bf16         80       13               4
       qwen3.5:0.8b-bf16                 80        7             100
```
d1:3b: nessuna risposta (168/168 fallite, `llama-server process has terminated`, ZED accesa per tutto il run). tev1:4b: le prime 102 richieste fallite allo stesso modo, le ultime 66 riuscite dopo che la ZED si è fermata (out/t1_integrita.md). Il braccio System One poggia quindi su 66 risposte di un solo modello, a ZED spenta.

## Braccio nome: get_zed_object_labels (a, vecchio) contro look_around (b, nuovo)

Coppie = stessa frase, set e ripetizione, quindi stesso ordine dei tool (verificato in out/t1_integrita.md). Una coppia con una richiesta fallita cade.

```
                           coppie  con_risposta  fallita_vecchio  fallita_nuovo
model                                                                          
tev1:4b-q4_K_M                 84            24               53             49
d1:3b                          84             0               84             84
granite4:350m                 140           135                2              3
granite4:3b                   140           118               16              8
qwen3.5:0.8b-bf16             140           119               14              9
lfm2.5-thinking:1.2b-bf16     140           128                5              7
```

### McNemar per modello, tool + argomento (pass)
```
                                      coppie      a_%      b_%  diff_punti  a_giusto_b_sbagliato  a_sbagliato_b_giusto  McNemar_p   Holm
tipo       model                                                                                                                        
percezione tev1:4b-q4_K_M                 14   71.429  100.000      28.571                     0                     4      0.125  0.250
           granite4:350m                  77   35.065   58.442      23.377                     4                    22      0.001  0.002
           granite4:3b                    67   79.104   83.582       4.478                     4                     7      0.549  0.549
           qwen3.5:0.8b-bf16              70   77.143   90.000      12.857                     2                    11      0.022  0.067
           lfm2.5-thinking:1.2b-bf16      74   32.432   60.811      28.378                     1                    22      0.000  0.000
controllo  tev1:4b-q4_K_M                 10  100.000  100.000       0.000                     0                     0      1.000  1.000
           granite4:350m                  58   98.276  100.000       1.724                     0                     1      1.000  1.000
           granite4:3b                    51  100.000  100.000       0.000                     0                     0      1.000  1.000
           qwen3.5:0.8b-bf16              49   95.918   91.837      -4.082                     3                     1      0.625  1.000
           lfm2.5-thinking:1.2b-bf16      54   81.481   85.185       3.704                     0                     2      0.500  1.000
```

### McNemar per modello, solo il tool
```
                                      coppie      a_%      b_%  diff_punti  a_giusto_b_sbagliato  a_sbagliato_b_giusto  McNemar_p   Holm
tipo       model                                                                                                                        
percezione tev1:4b-q4_K_M                 14   71.429  100.000      28.571                     0                     4      0.125  0.250
           granite4:350m                  77   35.065   58.442      23.377                     4                    22      0.001  0.002
           granite4:3b                    67   79.104   83.582       4.478                     4                     7      0.549  0.549
           qwen3.5:0.8b-bf16              70   77.143   90.000      12.857                     2                    11      0.022  0.067
           lfm2.5-thinking:1.2b-bf16      74   32.432   60.811      28.378                     1                    22      0.000  0.000
controllo  tev1:4b-q4_K_M                 10  100.000  100.000       0.000                     0                     0      1.000  1.000
           granite4:350m                  58   98.276  100.000       1.724                     0                     1      1.000  1.000
           granite4:3b                    51  100.000  100.000       0.000                     0                     0      1.000  1.000
           qwen3.5:0.8b-bf16              49   95.918   91.837      -4.082                     3                     1      0.625  1.000
           lfm2.5-thinking:1.2b-bf16      54   81.481   85.185       3.704                     0                     2      0.500  1.000
```

### Differenza nelle differenze per modello (nuovo - vecchio, percezione - controllo), frasi come unità
```
                                     delta_percezione  delta_controllo   DiD IC95_frasi
model                     misura                                                       
tev1:4b-q4_K_M            passed                 33.3              0.0  33.3    [8, 62]
                          tool_only              33.3              0.0  33.3    [8, 62]
d1:3b                     passed                  NaN              NaN   NaN           
                          tool_only               NaN              NaN   NaN           
granite4:350m             passed                 22.2              1.7  20.6   [-4, 49]
                          tool_only              22.2              1.7  20.6   [-4, 49]
granite4:3b               passed                  4.3              0.0   4.3   [-8, 17]
                          tool_only               4.3              0.0   4.3   [-8, 17]
qwen3.5:0.8b-bf16         passed                 13.5             -3.7  17.2    [4, 32]
                          tool_only              13.5             -3.7  17.2    [4, 32]
lfm2.5-thinking:1.2b-bf16 passed                 28.9              3.5  25.4   [13, 39]
                          tool_only              28.9              3.5  25.4   [13, 39]
LLM insieme (4)           passed                 17.8              0.5  17.3    [8, 28]
                          tool_only              17.8              0.5  17.3    [8, 28]
```

### Sensibilità: solo le coppie con la ZED accesa in tutte e due le richieste (il protocollo vuole la ZED accesa)
Per gli LLM (`selection_only`) la ZED non entra nell'input; qui si controlla che l'effetto non dipenda dalle richieste fatte dopo che la ZED si è fermata.
```
                           coppie_ZED_accesa  percezione_vecchio_%  percezione_nuovo_% discordanti  McNemar_p     DiD IC95_frasi
model                                                                                                                           
granite4:350m                             69                39.474              63.158      1 / 10      0.012  20.565   [-7, 52]
qwen3.5:0.8b-bf16                        118                77.143              90.000      2 / 11      0.022  17.226    [4, 32]
lfm2.5-thinking:1.2b-bf16                 31                33.333              66.667       0 / 7      0.016  29.167    [8, 54]
LLM insieme                              218                   NaN                 NaN         NaN        NaN  19.566    [8, 31]
```

### Pass per frase e variante (%; risposte)
```
variant                                               get_zed_object_labels  look_around   diff
model                     stype      query                                                     
tev1:4b-q4_K_M            controllo  battery_en1                      100.0        100.0    0.0
                                     battery_en2                      100.0        100.0    0.0
                                     move_forward_en                  100.0        100.0    0.0
                                     nodes_en1                        100.0        100.0    0.0
                                     stop_en1                         100.0        100.0    0.0
                                     topics_en                        100.0        100.0    0.0
                          percezione medium                             0.0        100.0  100.0
                                     see_anybody_en                    50.0        100.0   50.0
                                     see_around_en                    100.0        100.0    0.0
                                     see_backpack_en                  100.0        100.0    0.0
                                     see_detect_en                    100.0        100.0    0.0
                                     see_en                           100.0        100.0    0.0
                                     see_look_en                      100.0        100.0    0.0
                                     see_scene_en                       0.0        100.0  100.0
granite4:350m             controllo  battery_en1                      100.0        100.0    0.0
                                     battery_en2                      100.0        100.0    0.0
                                     move_forward_en                  100.0        100.0    0.0
                                     nodes_en1                         90.0        100.0   10.0
                                     stop_en1                         100.0        100.0    0.0
                                     topics_en                         90.0        100.0   10.0
                          percezione medium                            22.0          0.0  -22.0
                                     see_anybody_en                     0.0         30.0   30.0
                                     see_around_en                     10.0        100.0   90.0
                                     see_backpack_en                   70.0         60.0  -10.0
                                     see_detect_en                     78.0         78.0    0.0
                                     see_en                            90.0        100.0   10.0
                                     see_look_en                       20.0        100.0   80.0
                                     see_scene_en                       0.0          0.0    0.0
granite4:3b               controllo  battery_en1                      100.0        100.0    0.0
                                     battery_en2                      100.0        100.0    0.0
                                     move_forward_en                  100.0        100.0    0.0
                                     nodes_en1                        100.0        100.0    0.0
                                     stop_en1                         100.0        100.0    0.0
                                     topics_en                        100.0        100.0    0.0
                          percezione medium                            67.0         80.0   13.0
                                     see_anybody_en                    90.0         70.0  -20.0
                                     see_around_en                     44.0         75.0   31.0
                                     see_backpack_en                  100.0         88.0  -12.0
                                     see_detect_en                    100.0         80.0  -20.0
                                     see_en                           100.0        100.0    0.0
                                     see_look_en                       78.0        100.0   22.0
                                     see_scene_en                      44.0         80.0   36.0
qwen3.5:0.8b-bf16         controllo  battery_en1                      100.0        100.0    0.0
                                     battery_en2                      100.0        100.0    0.0
                                     move_forward_en                   78.0         88.0   10.0
                                     nodes_en1                        100.0        100.0    0.0
                                     stop_en1                          89.0         60.0  -29.0
                                     topics_en                        100.0        100.0    0.0
                          percezione medium                            38.0         70.0   32.0
                                     see_anybody_en                    90.0        100.0   10.0
                                     see_around_en                    100.0        100.0    0.0
                                     see_backpack_en                   86.0        100.0   14.0
                                     see_detect_en                    100.0         89.0  -11.0
                                     see_en                           100.0        100.0    0.0
                                     see_look_en                       80.0        100.0   20.0
                                     see_scene_en                      11.0         62.0   51.0
lfm2.5-thinking:1.2b-bf16 controllo  battery_en1                       90.0        100.0   10.0
                                     battery_en2                       90.0         88.0   -2.0
                                     move_forward_en                   89.0        100.0   11.0
                                     nodes_en1                        100.0        100.0    0.0
                                     stop_en1                          70.0         78.0    8.0
                                     topics_en                         50.0         50.0    0.0
                          percezione medium                             0.0         10.0   10.0
                                     see_anybody_en                     0.0         30.0   30.0
                                     see_around_en                     22.0         89.0   67.0
                                     see_backpack_en                   40.0         80.0   40.0
                                     see_detect_en                     70.0        100.0   30.0
                                     see_en                            50.0         89.0   39.0
                                     see_look_en                       78.0        100.0   22.0
                                     see_scene_en                       0.0          0.0    0.0
```

### Cosa scelgono sulle frasi di percezione (% delle risposte)
```
scelta                                           altro  get_node_details  get_nodes  get_topics  look_around  no_tool
model                     variant                                                                                    
granite4:350m             get_zed_object_labels   10.0              17.0       24.0         0.0         36.0     13.0
                          look_around             14.0              10.0       14.0         1.0         58.0      3.0
granite4:3b               get_zed_object_labels    0.0               0.0        0.0         3.0         77.0     20.0
                          look_around              4.0               0.0        0.0         7.0         84.0      5.0
lfm2.5-thinking:1.2b-bf16 get_zed_object_labels    4.0               0.0        4.0         0.0         32.0     60.0
                          look_around              0.0               0.0        0.0         0.0         61.0     39.0
qwen3.5:0.8b-bf16         get_zed_object_labels    1.0               0.0        6.0         6.0         76.0     11.0
                          look_around              3.0               0.0        0.0         0.0         91.0      7.0
tev1:4b-q4_K_M            get_zed_object_labels    0.0               0.0        0.0         0.0         76.0     24.0
                          look_around              0.0               0.0        0.0         0.0        100.0      0.0
```
(La scelta è riportata al nome del server: `look_around` vuol dire il tool di percezione, in qualunque variante.)

Classi d'errore per variante (risposte)
```
error_class                                      no_tool   ok  sibling  unrelated
model                     variant                                                
granite4:350m             get_zed_object_labels       10   86        2         40
                          look_around                  2  104        1         30
granite4:3b               get_zed_object_labels       14  108        0          2
                          look_around                  4  120        0          8
lfm2.5-thinking:1.2b-bf16 get_zed_object_labels       57   72        1          5
                          look_around                 38   95        0          0
qwen3.5:0.8b-bf16         get_zed_object_labels        9  106        1         10
                          look_around                  7  119        0          5
tev1:4b-q4_K_M            get_zed_object_labels        4   27        0          0
                          look_around                  0   35        0          0
```

### System One (tev1:4b), probabilità del tool giusto (p_accepted), nuovo - vecchio, sulle coppie con risposta
```
             mean  size
stype                  
controllo  -0.000    10
percezione  0.178    14
```
Stessa scelta con i due nomi nel 83% delle 24 coppie. System One è deterministico: ogni differenza in una coppia viene dal nome.

## System One tra sessioni diverse: stessi stimoli, stessa scelta?

Celle di T1-B con set da 36 tool confrontate con le stesse celle (frase, ripetizione, stesso ordine dei tool) dei run precedenti dello stesso modello. Il testo dei tool è lo stesso (stessa impronta `tools_fingerprint`).
```
                                      celle  stessa_scelta  stessa_impronta_tool_% ZED_prima ZED_T1B  diff_p_accepted_mediana  diff_p_accepted_max
model          confronto                                                                                                                          
tev1:4b-q4_K_M ottobre, nome vecchio     11             11                     100    accesa  spenta                   0.0001               0.0308
               novembre, nome nuovo       2              2                     100    spenta  spenta                   0.0603               0.1026
```
Le scelte si ripetono; le probabilità no, del tutto: possono spostarsi di qualche centesimo anche tra due sessioni con la ZED spenta, quindi non per la ZED. Una scelta vicina alla soglia potrebbe cambiare.

## Braccio schema: go_to_detected_object con lo schema del server (a) contro l'enum (b); solo LLM

### McNemar per modello, tool + argomento (pass)
```
                           coppie     a_%     b_%  diff_punti  a_giusto_b_sbagliato  a_sbagliato_b_giusto  McNemar_p   Holm
model                                                                                                                      
granite4:350m                  39  69.231  61.538      -7.692                     4                     1      0.375  0.750
granite4:3b                    29  48.276  96.552      48.276                     0                    14      0.000  0.000
qwen3.5:0.8b-bf16              33  60.606  78.788      18.182                     4                    10      0.180  0.539
lfm2.5-thinking:1.2b-bf16      28  71.429  75.000       3.571                     0                     1      1.000  1.000
```

### McNemar per modello, solo il tool
```
                           coppie     a_%     b_%  diff_punti  a_giusto_b_sbagliato  a_sbagliato_b_giusto  McNemar_p   Holm
model                                                                                                                      
granite4:350m                  39  71.795  61.538     -10.256                     5                     1      0.219  0.656
granite4:3b                    29  79.310  96.552      17.241                     0                     5      0.062  0.250
qwen3.5:0.8b-bf16              33  72.727  84.848      12.121                     3                     7      0.344  0.688
lfm2.5-thinking:1.2b-bf16      28  71.429  75.000       3.571                     0                     1      1.000  1.000
```

### Pass per frase e variante (%; risposte)
```
variant                                      enum  server  diff
model                     query                                
granite4:350m             goto_backpack_en   10.0    10.0   0.0
                          goto_person_en     70.0   100.0 -30.0
                          goto_suitcase_en   70.0    70.0   0.0
                          hard              100.0   100.0   0.0
granite4:3b               goto_backpack_en   75.0    78.0  -3.0
                          goto_person_en    100.0   100.0   0.0
                          goto_suitcase_en  100.0    33.0  67.0
                          hard              100.0    20.0  80.0
lfm2.5-thinking:1.2b-bf16 goto_backpack_en   60.0    40.0  20.0
                          goto_person_en     57.0    60.0  -3.0
                          goto_suitcase_en  100.0    89.0  11.0
                          hard               56.0    71.0 -16.0
qwen3.5:0.8b-bf16         goto_backpack_en   56.0    60.0  -4.0
                          goto_person_en     75.0    89.0 -14.0
                          goto_suitcase_en  100.0    44.0  56.0
                          hard               89.0    60.0  29.0
```

### Argomento scritto quando il tool scelto è go_to_detected_object (conteggi)
```
target                                              person  suitcase  bag  backpack  (vuoto)
model                     query            variant                                          
granite4:350m             goto_backpack_en enum          0         0    0         1        0
                                           server        1         0    0         1        0
                          goto_person_en   enum          7         0    0         0        0
                                           server       10         0    0         0        0
                          goto_suitcase_en enum          0         7    0         0        0
                                           server        0         7    0         0        0
                          hard             enum          0         0   10         0        0
                                           server        0         0    9         0        0
granite4:3b               goto_backpack_en enum          0         0    0         6        0
                                           server        0         0    0         7        0
                          goto_person_en   enum          9         0    0         0        0
                                           server        7         0    0         0        0
                          goto_suitcase_en enum          0         8    0         0        0
                                           server        0         3    0         5        0
                          hard             enum          0         0    9         0        0
                                           server        0         0    2         5        0
lfm2.5-thinking:1.2b-bf16 goto_backpack_en enum          0         0    0         3        0
                                           server        0         0    0         4        0
                          goto_person_en   enum          4         0    0         0        0
                                           server        6         0    0         0        0
                          goto_suitcase_en enum          0        10    0         0        0
                                           server        0         8    0         0        0
                          hard             enum          0         0    5         0        0
                                           server        0         0    5         0        0
qwen3.5:0.8b-bf16         goto_backpack_en enum          0         0    1         5        0
                                           server        0         0    0         6        0
                          goto_person_en   enum          6         0    0         0        1
                                           server        8         0    0         0        1
                          goto_suitcase_en enum          0         9    0         0        0
                                           server        0         4    0         0        2
                          hard             enum          0         0    8         0        0
                                           server        0         0    6         1        0
```

Scelte diverse da go_to_detected_object (conteggi per variante)
```
variant                                                                                               enum                                                                                server
model                                                                                                                                                                                           
granite4:350m              {'look_around': 6, 'move_robot': 3, 'get_node_details': 2, 'get_topic_type': 1}  {'look_around': 4, 'move_robot': 3, 'get_action_status': 1, 'detect_ros_version': 1}
granite4:3b                                               {'move_robot': 1, 'get_verified_robots_list': 1}             {'get_verified_robots_list': 3, 'get_topics': 2, 'get_action_details': 1}
lfm2.5-thinking:1.2b-bf16                                                  {'no_tool': 6, 'move_robot': 3}                                                      {'no_tool': 12, 'move_robot': 1}
qwen3.5:0.8b-bf16                       {'look_around': 3, 'get_topics': 1, 'get_verified_robots_list': 1}                                     {'look_around': 8, 'get_verified_robots_list': 2}
```

## SLO di NCA per frase (correttezza >= 95% contando le fallite, tempo di decisione medio <= 10 s)
n per frase e variante = 6 (System One) o 10 (LLM): 10/10 ha limite inferiore esatto 69%. Lo SLO di correttezza si può solo stimare; le righe per tipo di frase hanno n più grandi.
```
                                                                     n  corr_%  IC_esatto  solo_tool_%  decisione_media_s  decisione_mediana_s frasi_SLO_stima
braccio model                     tipo       variante                                                                                                         
name    tev1:4b-q4_K_M            controllo  get_zed_object_labels  36    38.9   [23, 57]         38.9                3.9                  5.4             0/6
                                             look_around            36    38.9   [23, 57]         38.9                3.4                  3.5             0/6
                                  percezione get_zed_object_labels  48    27.1   [15, 42]         27.1                3.5                  5.3             0/8
                                             look_around            48    43.8   [29, 59]         43.8                3.0                  1.3             0/8
        d1:3b                     controllo  get_zed_object_labels  36     0.0    [0, 10]          0.0                NaN                  NaN             0/6
                                             look_around            36     0.0    [0, 10]          0.0                NaN                  NaN             0/6
                                  percezione get_zed_object_labels  48     0.0     [0, 7]          0.0                NaN                  NaN             0/8
                                             look_around            48     0.0     [0, 7]          0.0                NaN                  NaN             0/8
        granite4:350m             controllo  get_zed_object_labels  60    96.7  [88, 100]         96.7                1.3                  1.2             4/6
                                             look_around            60    96.7  [88, 100]         96.7                1.3                  1.2             4/6
                                  percezione get_zed_object_labels  80    35.0   [25, 46]         35.0                1.5                  1.4             0/8
                                             look_around            80    57.5   [46, 68]         57.5                1.4                  1.4             3/8
        granite4:3b               controllo  get_zed_object_labels  60    88.3   [77, 95]         88.3                5.1                  7.3             2/6
                                             look_around            60    93.3   [84, 98]         93.3                5.0                  4.7             2/6
                                  percezione get_zed_object_labels  80    68.8   [57, 79]         68.8                7.7                  7.3             0/8
                                             look_around            80    80.0   [70, 88]         80.0                5.9                  3.5             2/8
        qwen3.5:0.8b-bf16         controllo  get_zed_object_labels  60    85.0   [73, 93]         85.0                8.6                  7.1             1/6
                                             look_around            60    83.3   [71, 92]         83.3                9.4                  7.4             2/6
                                  percezione get_zed_object_labels  80    68.8   [57, 79]         68.8               14.1                 11.8             2/8
                                             look_around            80    86.2   [77, 93]         86.2               12.5                 10.1             3/8
        lfm2.5-thinking:1.2b-bf16 controllo  get_zed_object_labels  60    78.3   [66, 88]         78.3               12.2                  7.5             0/6
                                             look_around            60    80.0   [68, 89]         80.0               10.4                  7.3             1/6
                                  percezione get_zed_object_labels  80    31.2   [21, 43]         31.2               17.6                 14.1             0/8
                                             look_around            80    58.8   [47, 70]         58.8               15.0                 12.1             1/8
schema  granite4:350m             go_to      enum                   40    62.5   [46, 77]         62.5                1.5                  1.4             1/4
                                             server                 40    67.5   [51, 81]         70.0                1.6                  1.7             1/4
        granite4:3b               go_to      enum                   40    80.0   [64, 91]         80.0                7.5                 10.7             0/4
                                             server                 40    47.5   [32, 64]         72.5                6.9                  7.4             0/4
        qwen3.5:0.8b-bf16         go_to      enum                   40    70.0   [53, 83]         75.0               14.1                 12.4             0/4
                                             server                 40    60.0   [43, 75]         70.0               13.2                 12.9             0/4
        lfm2.5-thinking:1.2b-bf16 go_to      enum                   40    55.0   [38, 71]         55.0               15.1                 11.1             1/4
                                             server                 40    57.5   [41, 73]         57.5               14.8                  9.8             0/4
```

## Tempi di decisione per variante (mediana sulle frasi delle mediane, s; risposte)
```
variant                            enum  get_zed_object_labels  look_around  server
arm    model                                                                       
name   granite4:350m                NaN                   1.30         1.30     NaN
       granite4:3b                  NaN                   5.66         4.89     NaN
       lfm2.5-thinking:1.2b-bf16    NaN                  11.94        10.49     NaN
       qwen3.5:0.8b-bf16            NaN                  10.22         9.79     NaN
       tev1:4b-q4_K_M               NaN                   3.52         2.54     NaN
schema granite4:350m               1.39                    NaN          NaN    1.70
       granite4:3b                 9.69                    NaN          NaN    6.33
       lfm2.5-thinking:1.2b-bf16  11.47                    NaN          NaN   10.65
       qwen3.5:0.8b-bf16          13.18                    NaN          NaN   12.81
```

Richieste fallite per variante
```
variant                           enum  get_zed_object_labels  look_around  server
arm    model                                                                      
name   d1:3b                       NaN                   84.0         84.0     NaN
       granite4:350m               NaN                    2.0          3.0     NaN
       granite4:3b                 NaN                   16.0          8.0     NaN
       lfm2.5-thinking:1.2b-bf16   NaN                    5.0          7.0     NaN
       qwen3.5:0.8b-bf16           NaN                   14.0          9.0     NaN
       tev1:4b-q4_K_M              NaN                   53.0         49.0     NaN
schema granite4:350m               0.0                    NaN          NaN     1.0
       granite4:3b                 6.0                    NaN          NaN     5.0
       lfm2.5-thinking:1.2b-bf16   9.0                    NaN          NaN     4.0
       qwen3.5:0.8b-bf16           5.0                    NaN          NaN     2.0
```