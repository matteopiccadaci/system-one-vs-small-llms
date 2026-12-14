# Campagna R, A7: validità delle condizioni (generato da 26_r_validita.py)

## (i) Ancore
```
                          data  richieste  fallite  pass firma_scelte  t_decisione_mediana_s  ZED_accesa_%
item                                                                                                      
01_tev1-0.8b-bf16  03/12 09:39        100        0    87   d6a0058392                   0.61           100
06_tev1-0.8b-bf16  03/12 19:40        100        0    87   d6a0058392                   0.67           100
11_tev1-0.8b-bf16  10/12 18:26        100        0    87   d6a0058392                   0.59            91
16_tev1-0.8b-bf16  09/12 10:46        100        0    87   d6a0058392                   0.60           100
21_tev1-0.8b-bf16  10/12 00:14        100        0    87   d6a0058392                   0.67           100
```
Stessa firma = stessa scelta in ogni cella (frase, set, ripetizione).

Contro il 16/11 (Benchmark/runs_look_around2, medium e see_en, nome look_around):
```
                   celle_stessi_stimoli  stessa_scelta  pass_R  pass_16/11  diff_p_accepted_mediana  diff_p_accepted_max
item                                                                                                                    
01_tev1-0.8b-bf16                   100            100      87          87                   0.0011               0.0128
06_tev1-0.8b-bf16                   100            100      87          87                   0.0011               0.0128
11_tev1-0.8b-bf16                   100            100      87          87                   0.0011               0.0128
16_tev1-0.8b-bf16                   100            100      87          87                   0.0011               0.0128
21_tev1-0.8b-bf16                   100            100      87          87                   0.0011               0.0128
```

## (ii) Riavvio pulito
Per ogni passo: memoria disponibile all'inizio del primo run (run.json) e quota di fallite. Gli item 07-14 (secondo giro) non hanno avuto il riavvio prima del modello. Il confronto è descrittivo: con o senza riavvio cambiano anche i modelli.
```
                                                                   fallite_pct                            mem_mb_start                                
block                                                                       R1     R2     R3     R4    R5           R1      R2      R3      R4      R5
item                           model                       riavvio                                                                                    
03_llama3.2-3b-instruct-q4_K_M llama3.2:3b-instruct-q4_K_M True           30.3   22.7   42.2   33.3  23.8       1451.0  4677.0  4877.0  4751.0  4640.0
04_tev1-4b-q4_K_M              tev1:4b-q4_K_M              True          100.0  100.0  100.0  100.0   NaN       4744.0  5499.0  4830.0  4696.0     NaN
05_granite4-350m               granite4:350m               True            2.1    1.3    1.7    2.5   1.2       1072.0  5501.0  2095.0  3660.0  3339.0
07_granite4-3b                 granite4:3b                 False          14.6   11.3   12.5   15.0  13.8       1231.0  4711.0  1324.0  1091.0  4794.0
08_qwen3.5-4b-q4_K_M           qwen3.5:4b-q4_K_M           False         100.0   67.8  100.0   85.7  86.7       4887.0  5317.0  4985.0  4891.0  4899.0
09_lfm2.5-thinking-1.2b-bf16   lfm2.5-thinking:1.2b-bf16   False           3.5    7.3    5.0    3.9   7.5       1652.0  5362.0  1902.0  1907.0  2185.0
10_phi4-mini-3.8b-q4_K_M       phi4-mini:3.8b-q4_K_M       False          48.1   60.0  100.0   55.3  56.4       4892.0  4973.0  4899.0  4820.0  4817.0
12_d1-omni-600m-bf16           d1-omni:600m-bf16           False         100.0  100.0  100.0  100.0   NaN       4780.0  4721.0  4890.0  4799.0     NaN
13_qwen3.5-0.8b-bf16           qwen3.5:0.8b-bf16           False           5.6    5.3   10.0    5.4   5.0       1658.0  4858.0  1145.0  4836.0  1101.0
14_d1-3b                       d1:3b                       False           0.0    0.0    0.0    0.0   NaN       1004.0  5378.0  1084.0  1009.0     NaN
15_nemotron-3-nano-4b-q4_K_M   nemotron-3-nano:4b-q4_K_M   True           37.9   29.3   50.0   43.1  42.5        963.0  5459.0  5599.0  4548.0  4548.0
17_tev1-0.8b-bf16              tev1:0.8b-bf16              True            0.0    0.0    0.0    0.0   NaN       2461.0  5500.0  2526.0  2448.0     NaN
18_kev-b2048-c8k-0.8b-bf16     kev-b2048-c8k:0.8b-bf16     True          100.0  100.0  100.0  100.0   NaN       4663.0  5439.0  4909.0  4695.0     NaN
19_qwen3.5-2b-q8_0             qwen3.5:2b-q8_0             True           14.6   13.3   17.5   17.5  11.2       1115.0  1158.0  4938.0  4828.0  1413.0
20_d3-2b-q8_0                  d3:2b-q8_0                  True            0.0    2.0    0.0    0.0   NaN        811.0  5452.0   875.0   826.0     NaN
```

LLM, blocchi inclusi, per riavvio pulito:
```
         passi  fallite_media_pct  mem_media_mb
riavvio                                        
False       15                8.4        2650.5
True        14               14.4        3460.2
```
Memoria all'inizio del blocco R2 (il primo dopo la preparazione) contro i blocchi successivi:
```
                 mean   min   max  size
riavvio primo                          
False   False  3134.0  1004  4985    26
        True   5046.0  4711  5378     7
True    False  3297.0   811  5599    28
        True   4836.0  1158  5501     8
```

## (iii) ZED per run
Run con meno del 100% di richieste a ZED accesa (pause misurate):
```
                                     richieste  con_pausa_misurata  ZED_accesa_pct
item                         block                                                
05_granite4-350m             R2            150                 149            98.7
08_qwen3.5-4b-q4_K_M         R2             87                  87            98.9
11_tev1-0.8b-bf16            anchor        100                 100            91.0
12_d1-omni-600m-bf16         R2             28                  28            92.9
15_nemotron-3-nano-4b-q4_K_M R2            150                 150            98.7
17_tev1-0.8b-bf16            R2            150                 149            98.0
                             R3            120                 120            99.2
19_qwen3.5-2b-q8_0           R3            120                 119            93.3
```

R3, zed.csv (un controllo ogni 30 s circa); `max_silent_di_fila` = controlli 'silent' consecutivi più lunghi:
```
                                   zed_csv_ok  zed_csv_silent   status evento_finale  max_silent_di_fila
passo                                                                                                   
03_llama3.2-3b-instruct-q4_K_M/R3          99               0  breaker       breaker                   0
04_tev1-4b-q4_K_M/R3                       18               0  breaker       breaker                   0
05_granite4-350m/R3                        34               0       ok          done                   0
07_granite4-3b/R3                          78               0       ok          done                   0
08_qwen3.5-4b-q4_K_M/R3                    32               0  breaker       breaker                   0
09_lfm2.5-thinking-1.2b-bf16/R3           218               0       ok          done                   0
10_phi4-mini-3.8b-q4_K_M/R3                16               0  breaker       breaker                   0
12_d1-omni-600m-bf16/R3                     4               3  breaker           zed                   3
13_qwen3.5-0.8b-bf16/R3                   152               3       ok           zed                   1
14_d1-3b/R3                                38               0       ok          done                   0
15_nemotron-3-nano-4b-q4_K_M/R3           168               2  breaker           zed                   1
17_tev1-0.8b-bf16/R3                       32               0       ok          done                   0
18_kev-b2048-c8k-0.8b-bf16/R3               8               6  breaker           zed                   4
19_qwen3.5-2b-q8_0/R3                     132               5       ok           zed                   1
20_d3-2b-q8_0/R3                           32               0       ok          done                   0
```
Le richieste in R3 non usano la ZED (tool simulati): la ZED conta per memoria e carico.

## (iv) Disposizione del modello (journal di Ollama)
`caricamenti` = righe 'offloaded' nel journal copiato per l'item (un caricamento per avvio del runner; ogni uccisione di earlyoom ne costa uno). `layer GPU` = min / mediana / max dei layer in GPU sui caricamenti.
```
                                caricamenti  layer_totali     layer_GPU  tutti_in_GPU_%
item                                                                                   
01_tev1-0.8b-bf16                         1          26.0  26 / 26 / 26           100.0
02_lfm3-1.7b-bf16                         0           NaN           NaN             NaN
03_llama3.2-3b-instruct-q4_K_M          192          29.0  26 / 29 / 29            89.0
04_tev1-4b-q4_K_M                        78          34.0  25 / 28 / 30             0.0
05_granite4-350m                         17          29.0  29 / 29 / 29           100.0
06_tev1-0.8b-bf16                         1          26.0  26 / 26 / 26           100.0
07_granite4-3b                          108          41.0  41 / 41 / 41           100.0
08_qwen3.5-4b-q4_K_M                    106          33.0  28 / 30 / 32             0.0
09_lfm2.5-thinking-1.2b-bf16             25          17.0  17 / 17 / 17           100.0
10_phi4-mini-3.8b-q4_K_M                131          33.0  29 / 31 / 33            16.0
11_tev1-0.8b-bf16                         1          26.0  26 / 26 / 26           100.0
12_d1-omni-600m-bf16                     67          19.0  19 / 19 / 19           100.0
13_qwen3.5-0.8b-bf16                     48          26.0  26 / 26 / 26           100.0
14_d1-3b                                  1          31.0  27 / 27 / 27             0.0
15_nemotron-3-nano-4b-q4_K_M            151          43.0  43 / 43 / 43           100.0
16_tev1-0.8b-bf16                         1          26.0  26 / 26 / 26           100.0
17_tev1-0.8b-bf16                         0           NaN           NaN             NaN
18_kev-b2048-c8k-0.8b-bf16              191          25.0  25 / 25 / 25           100.0
19_qwen3.5-2b-q8_0                      143          25.0  24 / 25 / 25            99.0
20_d3-2b-q8_0                            13          25.0  22 / 24 / 24             0.0
21_tev1-0.8b-bf16                         1          26.0  26 / 26 / 26           100.0
```
