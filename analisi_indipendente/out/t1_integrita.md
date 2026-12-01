# Test T1: integrità dei dati e condizioni (generato da 12_t1_carica.py)

## Run
Righe attese: T1-B 14 frasi x 2 set x 2 varianti x 3 (System One) o x 5 (LLM) = 168 / 280; schema 4 x 2 x 2 x 5 = 80; T1-A+ 8 frasi x 5 set x 3 = 120. `digest_come_prima`: il digest è uno di quelli dei run del 25/11 e prima.

### T1-B (Benchmark/runs_t1b)
```
                                             braccio                    modello        digest digest_come_prima  completo  righe  attese  fallite  righe_rotte  NUL  chiavi_doppie  timeout_s  num_ctx  sel_only  ollama  MiB_liberi  ZED_inizio  ZED_fine  ZED_accesa_%pause
run                                                                                                                                                                                                                                                                          
20261126-223410_s1_d1-3b                        name                      d1:3b  8c2d9ddae441                sì      True    168     168      168            0    0              0        NaN      NaN     False  0.40.6        4446        True      True                100
20261127-050148_llm_granite4-350m               name              granite4:350m  5eee845b49c4                sì      True    280     280        5            0    0              0      300.0   8192.0      True  0.40.6        3970        True     False                 69
20261127-054527_llm_granite4-350m             schema              granite4:350m  5eee845b49c4                sì      True     80      80        1            0    0              0      300.0   8192.0      True  0.40.6        4342        True      True                100
20261127-010632_llm_granite4-3b                 name                granite4:3b  89962fcc7523                sì      True    280     280       24            0    0              0      300.0   8192.0      True  0.40.6        4600        True     False                  3
20261127-021927_llm_granite4-3b               schema                granite4:3b  89962fcc7523                sì      True     80      80       11            0    0              0      300.0   8192.0      True  0.40.6        4392        True      True                100
20261127-055925_llm_lfm2.5-thinking-1.2b-bf1    name  lfm2.5-thinking:1.2b-bf16  7a6bd9bb72a7                sì      True    280     280       12            0    0              0      300.0   8192.0      True  0.40.6        4176        True     False                 38
20261127-074535_llm_lfm2.5-thinking-1.2b-bf1  schema  lfm2.5-thinking:1.2b-bf16  7a6bd9bb72a7                sì      True     80      80       13            0    0              0      300.0   8192.0      True  0.40.6        1038       False     False                  4
20261127-025144_llm_qwen3.5-0.8b-bf16           name          qwen3.5:0.8b-bf16  53aad6f8ef31                sì      True    280     280       23            0    0              0      300.0   8192.0      True  0.40.6        4406        True      True                100
20261127-042049_llm_qwen3.5-0.8b-bf16         schema          qwen3.5:0.8b-bf16  53aad6f8ef31                sì      True     80      80        7            0    0              0      300.0   8192.0      True  0.40.6        4040        True      True                100
20261126-204126_s1_tev1-4b-q4_K_M               name             tev1:4b-q4_K_M  608e3a13eec3                sì      True    168     168      102            0    0              0        NaN      NaN     False  0.40.6        4939        True     False                 61
```

### T1-A+ (MultiStepPlanning/runs_t1a)
```
                                             braccio                    modello        digest digest_come_prima  completo  righe  attese  fallite  righe_rotte  NUL  chiavi_doppie  timeout_s  num_ctx sel_only  ollama  MiB_liberi ZED_inizio ZED_fine  ZED_accesa_%pause
run                                                                                                                                                                                                                                                                       
20261126-092659_s1_tev1-0.8b-bf16                                tev1:0.8b-bf16  e3e061c8b4e6                sì      True    120     120        0            0    0              0        NaN      NaN     None  0.40.6        5591       None     None                100
20261126-095017_s1_tev1-4b-q4_K_M                                tev1:4b-q4_K_M  608e3a13eec3                sì      True    120     120        0            0    0              0        NaN      NaN     None  0.40.6        4454       None     None                100
20261126-103704_s1_d1-3b                                                  d1:3b  8c2d9ddae441                sì      True    120     120        3            0    0              0        NaN      NaN     None  0.40.6        4634       None     None                  3
20261126-110018_s1_d1-omni-600m-bf16                          d1-omni:600m-bf16  c1e95fce6627                sì      True    120     120        0            0    0              0        NaN      NaN     None  0.40.6        4838       None     None                100
20261126-111446_llm_granite4-350m                                 granite4:350m  5eee845b49c4                sì      True    120     120        3            0    0              0      300.0   8192.0     None  0.40.6        4646       None     None                 99
20261126-114056_llm_granite4-3b                                     granite4:3b  89962fcc7523                sì      True    120     120        9            0    0              0      300.0   8192.0     None  0.40.6        4436       None     None                 15
20261126-122009_llm_qwen3.5-0.8b-bf16                         qwen3.5:0.8b-bf16  53aad6f8ef31                sì      True    120     120       12            0    0              0      300.0   8192.0     None  0.40.6        4840       None     None                100
20261126-134314_llm_qwen3.5-2b-q8_0                             qwen3.5:2b-q8_0  0689d44085e0                sì      True    120     120        9            0    0              0      300.0   8192.0     None  0.40.6        4496       None     None                  2
20261126-150132_llm_nemotron-3-nano-4b-q4_K_          nemotron-3-nano:4b-q4_K_M  6cc467f05439                sì      True    120     120       40            0    0              0      300.0   8192.0     None  0.40.6        5050       None     None                 42
20261126-164859_llm_lfm2.5-thinking-1.2b-bf1          lfm2.5-thinking:1.2b-bf16  7a6bd9bb72a7                sì      True    120     120        4            0    0              0      300.0   8192.0     None  0.40.6        5313       None     None                100
20261126-185423_llm_qwen3.5-4b-q4_K_M                         qwen3.5:4b-q4_K_M  d8b0f5e9760c                sì      True    120     120       38            0    0              0      300.0   8192.0     None  0.40.6        5120       None     None                  1
```

## Richieste fallite in ordine di tempo (X = fallita, . = con risposta; 102X = 102 fallite di fila)
- T1-B d1:3b (20261126-223410_s1_d1-3b): 168X
    - 167 x System One HTTP N: llama-server process has terminated: signal: terminated
    - 1 x System One HTTP N: Post "http://N.0.0.1:N/v1/systemone": EOF
- T1-B granite4:350m (20261127-050148_llm_granite4-350m): 35. 1X 39. 1X 45. 1X 34. 1X 31. 1X 91.
    - 2 x Ollama chat HTTP N: model runner has unexpectedly stopped, this may be due to re
    - 2 x Chat request timed out: no answer after N s (ReadTimeout). The model was still g
    - 1 x Ollama chat HTTP N: an error was encountered while running the model: unexpected
- T1-B granite4:350m (20261127-054527_llm_granite4-350m): 52. 1X 27.
    - 1 x Ollama chat HTTP N: an error was encountered while running the model: unexpected
- T1-B granite4:3b (20261127-010632_llm_granite4-3b): 2. 1X 12. 1X 10. 1X 15. 1X 11. 1X 12. 1X 10. 1X 10. 1X 13. 1X 13. 1X 9. 1X 9. 1X 10. 1X 14. 1X 12. 1X 7. 1X 7. 1X 13. 1X 13. 1X 9. 1X 9. 1X 11. 1X 10. 1X 9. 1X 6.
    - 19 x Ollama chat HTTP N: model runner has unexpectedly stopped, this may be due to re
    - 4 x Ollama chat HTTP N: an error was encountered while running the model: unexpected
    - 1 x Chat request timed out: no answer after N s (ReadTimeout). The model was still g
- T1-B granite4:3b (20261127-021927_llm_granite4-3b): 3. 1X 7. 1X 7. 1X 4. 1X 7. 1X 7. 1X 7. 1X 9. 1X 4. 1X 8. 1X 4. 1X 2.
    - 10 x Ollama chat HTTP N: model runner has unexpectedly stopped, this may be due to re
    - 1 x Chat request timed out: no answer after N s (ReadTimeout). The model was still g
- T1-B lfm2.5-thinking:1.2b-bf16 (20261127-055925_llm_lfm2.5-thinking-1.2b-bf1): 26. 1X 28. 1X 22. 1X 25. 1X 21. 1X 16. 1X 5. 1X 1. 1X 26. 1X 17. 1X 21. 1X 16. 1X 44.
    - 9 x Ollama chat HTTP N: an error was encountered while running the model: unexpected
    - 2 x Chat request timed out: no answer after N s (ReadTimeout). The model was still g
    - 1 x Ollama chat HTTP N: model runner has unexpectedly stopped, this may be due to re
- T1-B lfm2.5-thinking:1.2b-bf16 (20261127-074535_llm_lfm2.5-thinking-1.2b-bf1): 8. 1X 19. 1X 2. 1X 2. 2X 13. 2X 1. 1X 2. 1X 5. 1X 1. 1X 5. 1X 6. 1X 3.
    - 11 x Chat request timed out: no answer after N s (ReadTimeout). The model was still g
    - 2 x Ollama chat HTTP N: an error was encountered while running the model: unexpected
- T1-B qwen3.5:0.8b-bf16 (20261127-025144_llm_qwen3.5-0.8b-bf16): 14. 1X 13. 1X 16. 1X 14. 1X 13. 1X 13. 1X 13. 1X 12. 1X 10. 1X 10. 1X 9. 1X 14. 1X 14. 1X 10. 1X 10. 1X 12. 1X 10. 1X 9. 1X 9. 1X 8. 1X 9. 1X 8. 1X 7. 1X
    - 12 x Ollama chat HTTP N: an error was encountered while running the model: unexpected
    - 11 x Ollama chat HTTP N: model runner has unexpectedly stopped, this may be due to re
- T1-B qwen3.5:0.8b-bf16 (20261127-042049_llm_qwen3.5-0.8b-bf16): 6. 1X 12. 1X 12. 1X 11. 1X 11. 1X 9. 1X 9. 1X 3.
    - 3 x Ollama chat HTTP N: an error was encountered while running the model: unexpected
    - 2 x Ollama chat HTTP N: model runner has unexpectedly stopped, this may be due to re
    - 2 x Chat request timed out: no answer after N s (ReadTimeout). The model was still g
- T1-B tev1:4b-q4_K_M (20261126-204126_s1_tev1-4b-q4_K_M): 102X 66.
    - 101 x System One HTTP N: llama-server process has terminated: signal: terminated
    - 1 x System One HTTP N: llama-server process has terminated: signal: killed
- T1-A+ d1:3b (20261126-103704_s1_d1-3b): 3X 117.
    - 2 x System One HTTP N: llama-server process has terminated: signal: terminated
    - 1 x System One HTTP N: llama-server process has terminated: signal: killed
- T1-A+ granite4:350m (20261126-111446_llm_granite4-350m): 47. 1X 7. 1X 58. 1X 5.
    - 2 x Ollama chat HTTP N: an error was encountered while running the model: unexpected
    - 1 x Chat request timed out: no answer after N s (ReadTimeout). The model was still g
- T1-A+ granite4:3b (20261126-114056_llm_granite4-3b): 5. 1X 6. 1X 14. 1X 14. 1X 12. 1X 14. 1X 13. 1X 14. 1X 16. 1X 3.
    - 7 x Ollama chat HTTP N: model runner has unexpectedly stopped, this may be due to re
    - 2 x Ollama chat HTTP N: an error was encountered while running the model: unexpected
- T1-A+ qwen3.5:0.8b-bf16 (20261126-122009_llm_qwen3.5-0.8b-bf16): 9. 1X 11. 1X 9. 1X 9. 1X 8. 1X 9. 1X 8. 1X 9. 1X 9. 1X 9. 1X 9. 1X 8. 1X 1.
    - 11 x Ollama chat HTTP N: model runner has unexpectedly stopped, this may be due to re
    - 1 x Ollama chat HTTP N: an error was encountered while running the model: unexpected
- T1-A+ qwen3.5:2b-q8_0 (20261126-134314_llm_qwen3.5-2b-q8_0): 10. 1X 12. 1X 10. 1X 12. 1X 12. 1X 10. 1X 12. 1X 11. 1X 13. 1X 9.
    - 5 x Ollama chat HTTP N: an error was encountered while running the model: unexpected
    - 3 x Ollama chat HTTP N: model runner has unexpectedly stopped, this may be due to re
    - 1 x Chat request timed out: no answer after N s (ReadTimeout). The model was still g
- T1-A+ nemotron-3-nano:4b-q4_K_M (20261126-150132_llm_nemotron-3-nano-4b-q4_K_): 1X 2. 1X 2. 1X 1. 1X 1. 2X 1. 1X 2. 1X 2. 1X 1. 1X 1. 1X 2. 1X 2. 1X 2. 1X 1. 1X 1. 1X 1. 1X 1. 1X 1. 3X 1. 1X 1. 1X 4. 1X 4. 1X 4. 1X 4. 1X 3. 1X 3. 2X 3. 1X 3. 1X 3. 2X 3. 1X 4. 1X 4. 1X 3. 1X 4. 1X 3. 1X 2.
    - 24 x Ollama chat HTTP N: model runner has unexpectedly stopped, this may be due to re
    - 11 x Ollama chat HTTP N: an error was encountered while running the model: unexpected
    - 3 x Ollama chat HTTP N: XML syntax error on line 5: element <function> closed by </p
    - 2 x Chat request timed out: no answer after N s (ReadTimeout). The model was still g
- T1-A+ lfm2.5-thinking:1.2b-bf16 (20261126-164859_llm_lfm2.5-thinking-1.2b-bf1): 28. 1X 27. 1X 27. 1X 26. 1X 8.
    - 3 x Ollama chat HTTP N: an error was encountered while running the model: unexpected
    - 1 x Ollama chat HTTP N: model runner has unexpectedly stopped, this may be due to re
- T1-A+ qwen3.5:4b-q4_K_M (20261126-185423_llm_qwen3.5-4b-q4_K_M): 1. 1X 3. 1X 3. 1X 3. 1X 3. 1X 2. 1X 1. 1X 2. 1X 2. 1X 2. 1X 2. 1X 2. 1X 2. 1X 1. 1X 2. 1X 2. 1X 2. 1X 3. 1X 2. 1X 2. 1X 2. 1X 2. 1X 2. 1X 2. 1X 2. 1X 2. 1X 2. 1X 3. 1X 3. 1X 2. 1X 2. 1X 2. 1X 3. 1X 2. 1X 2. 1X 2. 1X 3. 1X 2. 1X
    - 31 x Ollama chat HTTP N: model runner has unexpectedly stopped, this may be due to re
    - 7 x Ollama chat HTTP N: an error was encountered while running the model: unexpected

## ZED durante i run (potenza e GPU nelle pause prima di ogni richiesta)
Accesa se VDD_IN > 5 W o GPU > 5% nella pausa. 'prima richiesta a ZED spenta' = quando smette di esserlo.

### T1-B
```
                                                                modello  richieste  ZED accesa  ZED spenta  senza pausa misurata prima richiesta a ZED spenta  W pausa accesa  W pausa spenta
run                                                                                                                                                                                          
20261126-223410_s1_d1-3b                                          d1:3b        168         168           0                     0                            -             5.0             NaN
20261127-050148_llm_granite4-350m                         granite4:350m        280         193          85                     2        194/278 (27/11 05:35)             5.3             3.8
20261127-054527_llm_granite4-350m                         granite4:350m         80          78           0                     2                            -             5.9             NaN
20261127-010632_llm_granite4-3b                             granite4:3b        280           9         269                     2          8/278 (27/11 01:10)             6.1             3.8
20261127-021927_llm_granite4-3b                             granite4:3b         80          80           0                     0                            -             5.5             NaN
20261127-055925_llm_lfm2.5-thinking-1.2b-bf1  lfm2.5-thinking:1.2b-bf16        280         106         173                     1        104/279 (27/11 06:36)             6.5             4.3
20261127-074535_llm_lfm2.5-thinking-1.2b-bf1  lfm2.5-thinking:1.2b-bf16         80           3          75                     2           2/78 (27/11 07:46)             6.6             4.4
20261127-025144_llm_qwen3.5-0.8b-bf16                 qwen3.5:0.8b-bf16        280         279           0                     1                            -             5.5             NaN
20261127-042049_llm_qwen3.5-0.8b-bf16                 qwen3.5:0.8b-bf16         80          80           0                     0                            -             5.6             NaN
20261126-204126_s1_tev1-4b-q4_K_M                        tev1:4b-q4_K_M        168         102          65                     1        103/167 (26/11 22:17)             5.1             3.8
```

T1-B: richieste a ZED accesa per variante (le due varianti sono mescolate nello stesso run: la ZED che si spegne a metà colpisce entrambe allo stesso modo)
```
variant                            enum  get_zed_object_labels  look_around  server
arm    model                                                                       
name   d1:3b                        NaN                  100.0        100.0     NaN
       granite4:350m                NaN                   66.0         73.0     NaN
       granite4:3b                  NaN                    4.0          2.0     NaN
       lfm2.5-thinking:1.2b-bf16    NaN                   38.0         38.0     NaN
       qwen3.5:0.8b-bf16            NaN                  100.0        100.0     NaN
       tev1:4b-q4_K_M               NaN                   64.0         58.0     NaN
schema granite4:350m              100.0                    NaN          NaN   100.0
       granite4:3b                100.0                    NaN          NaN   100.0
       lfm2.5-thinking:1.2b-bf16    5.0                    NaN          NaN     2.0
       qwen3.5:0.8b-bf16          100.0                    NaN          NaN   100.0
```

T1-B, System One: messaggi dello strumento eseguito (look_around) quando la ZED non c'è
34 risposte su 66 con 'Topic ... does not exist'; ZED accesa (pause) in 0 risposte su 65.

### T1-A+
```
                                                                modello  richieste  ZED accesa  ZED spenta  senza pausa misurata prima richiesta a ZED spenta  W pausa accesa  W pausa spenta
run                                                                                                                                                                                          
20261126-092659_s1_tev1-0.8b-bf16                        tev1:0.8b-bf16        120         120           0                     0                            -             6.0             NaN
20261126-095017_s1_tev1-4b-q4_K_M                        tev1:4b-q4_K_M        120         119           0                     1                            -             6.7             NaN
20261126-103704_s1_d1-3b                                          d1:3b        120           4         115                     1          5/119 (26/11 10:42)             6.1             3.9
20261126-110018_s1_d1-omni-600m-bf16                  d1-omni:600m-bf16        120         119           0                     1                            -             5.9             NaN
20261126-111446_llm_granite4-350m                         granite4:350m        120         117           1                     2         70/118 (26/11 11:30)             6.3             4.8
20261126-114056_llm_granite4-3b                             granite4:3b        120          18         100                     2         19/118 (26/11 11:47)             6.0             4.0
20261126-122009_llm_qwen3.5-0.8b-bf16                 qwen3.5:0.8b-bf16        120         120           0                     0                            -             6.5             NaN
20261126-134314_llm_qwen3.5-2b-q8_0                     qwen3.5:2b-q8_0        120           2         117                     1          3/119 (26/11 13:46)            10.3             3.9
20261126-150132_llm_nemotron-3-nano-4b-q4_K_  nemotron-3-nano:4b-q4_K_M        120          50          69                     1         51/119 (26/11 15:59)             6.8             3.9
20261126-164859_llm_lfm2.5-thinking-1.2b-bf1  lfm2.5-thinking:1.2b-bf16        120         120           0                     0                            -             7.5             NaN
20261126-185423_llm_qwen3.5-4b-q4_K_M                 qwen3.5:4b-q4_K_M        120           1         118                     1          2/119 (26/11 18:57)            16.6             3.8
```

## Stimoli
- name: 524 coppie con risposta da entrambe le varianti; stessa posizione del tool giusto e stesso primo tool in 100%; differenza di caratteri del blocco dei tool (look_around - get_zed_object_labels): {-10.0: 524}
  token di prompt (mediana, LLM) per variante e set: {'L1': {'get_zed_object_labels': 882.0, 'look_around': 870.0}, 'all': {'get_zed_object_labels': 4426.0, 'look_around': 4422.0}}
- schema: 129 coppie con risposta da entrambe le varianti; stessa posizione del tool giusto e stesso primo tool in 100%; differenza di caratteri del blocco dei tool (server - enum): {-129.0: 129}
  token di prompt (mediana, LLM) per variante e set: {'L1': {'enum': 816.0, 'server': 783.0}, 'all': {'enum': 4451.0, 'server': 5212.0}}
- Stessa cella (frase, set, variante, ripetizione) tra modelli diversi: stessa posizione in 100% di 360 celle.
- T1-A+: stesso ordine dei tool (order_hash) tra modelli nella stessa cella in 100% di 120 celle.

## Contesto degli LLM (num_ctx 8192)
T1-B:
```
                           prompt_min  prompt_max  ctx_fill_max
model                                                          
granite4:350m                   783.0      4451.0          0.54
granite4:3b                     783.0      4451.0          0.54
lfm2.5-thinking:1.2b-bf16       797.0      5265.0          0.64
qwen3.5:0.8b-bf16               978.0      5339.0          0.65
```
T1-A+:
```
                           prompt_min  prompt_max  ctx_fill_max
model                                                          
granite4:350m                  1859.0     18189.0          0.55
granite4:3b                    1036.0     18421.0          0.55
lfm2.5-thinking:1.2b-bf16       923.0     12614.0          0.64
nemotron-3-nano:4b-q4_K_M      1370.0     45703.0          0.85
qwen3.5:0.8b-bf16              2499.0     31213.0          0.65
qwen3.5:2b-q8_0                2472.0     23508.0          0.65
qwen3.5:4b-q4_K_M              2354.0     22443.0          0.65
```

## Baseline (30 s a riposo, prima della prima richiesta)
```
                                                                  model  base_ram_mb  base_vdd_in_mw  base_gpu_pct  base_tj_c
run                                                                                                                          
20261126-223410_s1_d1-3b                                          d1:3b       3175.0          5174.0          61.0       59.0
20261127-050148_llm_granite4-350m                         granite4:350m       3654.0          5174.0          61.0       58.0
20261127-054527_llm_granite4-350m                         granite4:350m       3267.0          5469.0          56.0       61.0
20261127-010632_llm_granite4-3b                             granite4:3b       3044.0          5300.0          61.0       61.0
20261127-021927_llm_granite4-3b                             granite4:3b       3215.0          5236.0          59.0       61.0
20261127-055925_llm_lfm2.5-thinking-1.2b-bf1  lfm2.5-thinking:1.2b-bf16       3472.0          6541.0          20.0       50.0
20261127-074535_llm_lfm2.5-thinking-1.2b-bf1  lfm2.5-thinking:1.2b-bf16       6580.0          4391.0           3.0       58.0
20261127-025144_llm_qwen3.5-0.8b-bf16                 qwen3.5:0.8b-bf16       3241.0          4995.0          63.0       49.0
20261127-042049_llm_qwen3.5-0.8b-bf16                 qwen3.5:0.8b-bf16       3550.0          5412.0          58.0       61.0
20261126-204126_s1_tev1-4b-q4_K_M                        tev1:4b-q4_K_M       2757.0          5022.0          61.0       47.0
20261126-092659_s1_tev1-0.8b-bf16                        tev1:0.8b-bf16       2072.0          5599.0          50.0       50.0
20261126-095017_s1_tev1-4b-q4_K_M                        tev1:4b-q4_K_M       3242.0          6356.0          14.0       64.0
20261126-103704_s1_d1-3b                                          d1:3b       3028.0          6331.0          21.0       62.0
20261126-110018_s1_d1-omni-600m-bf16                  d1-omni:600m-bf16       2789.0          6065.0          39.0       47.0
20261126-111446_llm_granite4-350m                         granite4:350m       2954.0          5838.0          29.0       61.0
20261126-114056_llm_granite4-3b                             granite4:3b       3211.0          6451.0          15.0       50.0
20261126-122009_llm_qwen3.5-0.8b-bf16                 qwen3.5:0.8b-bf16       2745.0          5498.0          52.0       47.0
20261126-134314_llm_qwen3.5-2b-q8_0                     qwen3.5:2b-q8_0       3159.0          6351.0           6.0       51.0
20261126-150132_llm_nemotron-3-nano-4b-q4_K_  nemotron-3-nano:4b-q4_K_M       2615.0          5618.0          42.0       46.0
20261126-164859_llm_lfm2.5-thinking-1.2b-bf1  lfm2.5-thinking:1.2b-bf16       2327.0          4664.0          23.0       60.0
20261126-185423_llm_qwen3.5-4b-q4_K_M                 qwen3.5:4b-q4_K_M       2422.0          4573.0          24.0       52.0
```