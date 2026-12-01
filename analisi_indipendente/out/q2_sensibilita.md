# Sensibilità, scelta singola (generato da 10_sensibilita.py)

## a) e c) Errori XML come scelta sbagliata; micro vs macro
```
                                  xml  fallite  acc_macro_convenzione  acc_macro_xml_sbagliate  acc_micro_convenzione
suite  model                                                                                                         
ext    granite4:350m                0        5                   80.2                     80.2                   80.6
       granite4:3b                  0       21                   99.2                     99.2                   99.2
       lfm2.5-thinking:1.2b-bf16    0        3                   88.0                     88.0                   87.9
       nemotron-3-nano:4b-q4_K_M   10       34                   91.0                     81.2                   90.0
       qwen3.5:0.8b-bf16            0        7                   92.1                     92.1                   92.0
       qwen3.5:2b-q8_0              0       23                   94.6                     94.6                   95.0
legacy granite4:350m                0        1                   71.3                     71.3                   71.1
       granite4:3b                  0       14                   65.9                     65.9                   66.9
       lfm2.5-thinking:1.2b-bf16    0        8                   55.9                     55.9                   55.6
       nemotron-3-nano:4b-q4_K_M    5       47                   68.6                     65.1                   71.8
       qwen3.5:0.8b-bf16            0        8                   62.8                     62.8                   62.7
       qwen3.5:2b-q8_0              0       17                   70.2                     70.2                   71.4
       qwen3.5:4b-q4_K_M            0      147                  100.0                    100.0                  100.0
```

## b) Tempo di decisione LLM senza le richieste dopo un fallimento
```
                                  dopo_un_fallimento  t_tutte_s  t_senza_post_crash_s  media_aritmetica_tutte_s  media_aritmetica_senza_s
suite  model                                                                                                                             
ext    granite4:350m                               1       1.24                  1.23                      1.46                      1.37
       granite4:3b                                23       6.40                  5.19                     11.48                      5.85
       lfm2.5-thinking:1.2b-bf16                   3      10.06                  9.93                     13.52                     12.72
       nemotron-3-nano:4b-q4_K_M                  32      14.38                  9.88                     18.80                     11.10
       qwen3.5:0.8b-bf16                           7       7.82                  7.54                     10.40                      8.75
       qwen3.5:2b-q8_0                            23      10.16                  7.87                     17.14                      9.14
legacy granite4:350m                               1       1.27                  1.26                      1.39                      1.28
       granite4:3b                                12       5.01                  4.13                      8.57                      5.94
       lfm2.5-thinking:1.2b-bf16                   7      14.55                 14.59                     21.28                     20.21
       nemotron-3-nano:4b-q4_K_M                  45      23.36                 14.19                     29.98                     15.33
       qwen3.5:0.8b-bf16                           7       9.46                  9.20                     12.70                     11.22
       qwen3.5:2b-q8_0                            17      10.09                  9.40                     16.73                     10.81
       qwen3.5:4b-q4_K_M                           1      14.53                 13.83                     29.55                     13.83
```