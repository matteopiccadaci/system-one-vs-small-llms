# Integrità dei dati (generato da 03_integrita.py)

## Completezza dei run
```
      dir                                          short                      model  completed  schedule_req  rows_in_csv  requests  mancano
6   S_old                   20261022-100021_s1_tev1-0.8b                  tev1:0.8b      False           720            0         0      720
15  S_old              20261027-081516_s1_tev1-4b-q4_K_M             tev1:4b-q4_K_M      False           720            0         0      720
17  S_old  20261027-104845_llm_lfm2.5-thinking-1.2b-bf16  lfm2.5-thinking:1.2b-bf16      False            50            0         0       50
18  S_old  20261027-110434_llm_lfm2.5-thinking-1.2b-bf16  lfm2.5-thinking:1.2b-bf16      False            50            0         0       50
58  S_la1              20261111-113335_s1_tev1-4b-q4_K_M             tev1:4b-q4_K_M      False           150           67        67       83
95  M_old          20261109-132024_llm_qwen3.5-4b-q4_K_M          qwen3.5:4b-q4_K_M      False           120          104         0       16
```

## File con righe rotte, NUL, header ripetuti o chiavi doppie
```
Empty DataFrame
Columns: [dir, run, file, rows, bad_rows, nul_bytes, ends_with_newline, dup_keys]
Index: []
```

## Run con lo stesso modello (digest), le stesse query e gli stessi set nella stessa cartella
```
      dir                              short           model        digest  rows_in_csv  completed                  qkey
7   S_old  20261022-103201_s1_d1-omni-latest  d1-omni:latest  1ba59f63e836           50       True                simple
11  S_old  20261026-081623_s1_d1-omni-latest  d1-omni:latest  1ba59f63e836           50       True                simple
55  S_la1  20261111-095644_s1_tev1-0.8b-bf16  tev1:0.8b-bf16  e3e061c8b4e6          150       True  medium see_en see_it
56  S_la1  20261111-102902_s1_tev1-4b-q4_K_M  tev1:4b-q4_K_M  608e3a13eec3          150       True  medium see_en see_it
57  S_la1  20261111-110046_s1_tev1-0.8b-bf16  tev1:0.8b-bf16  e3e061c8b4e6          150       True  medium see_en see_it
58  S_la1  20261111-113335_s1_tev1-4b-q4_K_M  tev1:4b-q4_K_M  608e3a13eec3           67      False  medium see_en see_it
```

## Tag e digest
```
                                        run                                 dir        size
model                     digest                                                           
d1-omni:600m-bf16         c1e95fce6627    4                               S_old  1206501574
d1-omni:latest            1ba59f63e836    5                               S_old   849660102
d1:3b                     8c2d9ddae441    1                               S_old  3730544597
d1:latest                 8c2d9ddae441    3                               S_old  3730544597
granite4:350m             5eee845b49c4    9        M_la M_old S_la1 S_la2 S_old   708458314
granite4:3b               89962fcc7523   12  M_la M_old S_bag S_la1 S_la2 S_old  2099521385
lfm2.5-thinking:1.2b      95bd9d45385f    2                          M_la S_la1   731163903
lfm2.5-thinking:1.2b-bf16 7a6bd9bb72a7    6                         S_la2 S_old  2343595228
nemotron-3-nano:4b        d94b6dfae26d    2                          M_la S_la1  2837597147
nemotron-3-nano:4b-q4_K_M 6cc467f05439    6                         S_la2 S_old  2837597147
qwen3.5:0.8b-bf16         53aad6f8ef31    9        M_la M_old S_la1 S_la2 S_old  1766011928
qwen3.5:2b-q8_0           0689d44085e0   12  M_la M_old S_bag S_la1 S_la2 S_old  2683396812
qwen3.5:4b-q4_K_M         d8b0f5e9760c    7        M_la M_old S_la1 S_la2 S_old  3324173934
tev1:0.8b                 abc31fdb0bf5    3                               S_old   833606657
tev1:0.8b-bf16            e3e061c8b4e6   10        M_la M_old S_la1 S_la2 S_old  1557677057
tev1:4b-q4_K_M            608e3a13eec3   10        M_la M_old S_la1 S_la2 S_old  2783461248
```

## Gli ordini dei tool sono gli stessi tra modelli? (stessa query, set e indice -> stesso order_hash)
S_old: celle (query, set, indice) = 870, con più di un order_hash = 0
M_old: celle = 120, con più di un order_hash = 0

## Determinismo e riproducibilità di System One
```
      dir                                          short                      model                                                                                                                                                                                                                                                                                                                             determinism
0   S_old                   20261021-103759_s1_d1-latest                  d1:latest                                                                                                                                                                                                 {"requests": 50, "choices": {"get_topics": 50}, "identical_choice": true, "max_probability_diff": 0.0, "answered": null, "error": null}
1   S_old                   20261022-072459_s1_d1-latest                  d1:latest                                                                                                                                                                                                    {"requests": 50, "choices": {"no_tool": 50}, "identical_choice": true, "max_probability_diff": 0.0, "answered": null, "error": null}
2   S_old                   20261022-075246_s1_d1-latest                  d1:latest                                                                                                                                                                                      {"requests": 50, "choices": {"go_to_detected_object": 50}, "identical_choice": true, "max_probability_diff": 0.0, "answered": null, "error": null}
3   S_old                   20261022-093238_s1_tev1-0.8b                  tev1:0.8b                                                                                                                                                                                                 {"requests": 50, "choices": {"get_topics": 50}, "identical_choice": true, "max_probability_diff": 0.0, "answered": null, "error": null}
4   S_old                   20261022-094454_s1_tev1-0.8b                  tev1:0.8b                                                                                                                                                                                                {"requests": 50, "choices": {"get_actions": 50}, "identical_choice": true, "max_probability_diff": 0.0, "answered": null, "error": null}
5   S_old                   20261022-095228_s1_tev1-0.8b                  tev1:0.8b                                                                                                                                                                                      {"requests": 50, "choices": {"go_to_detected_object": 50}, "identical_choice": true, "max_probability_diff": 0.0, "answered": null, "error": null}
7   S_old              20261022-103201_s1_d1-omni-latest             d1-omni:latest                                                                                                                                                                                                 {"requests": 50, "choices": {"get_topics": 50}, "identical_choice": true, "max_probability_diff": 0.0, "answered": null, "error": null}
11  S_old              20261026-081623_s1_d1-omni-latest             d1-omni:latest                                                                                                                                                                                                 {"requests": 50, "choices": {"get_topics": 50}, "identical_choice": true, "max_probability_diff": 0.0, "answered": null, "error": null}
14  S_old              20261026-101819_s1_tev1-4b-q4_K_M             tev1:4b-q4_K_M                                                                                                                                                                                                 {"requests": 50, "choices": {"get_topics": 50}, "identical_choice": true, "max_probability_diff": 0.0, "answered": null, "error": null}
15  S_old              20261027-081516_s1_tev1-4b-q4_K_M             tev1:4b-q4_K_M                                                                                                                                                                                                 {"requests": 50, "choices": {"move_robot": 50}, "identical_choice": true, "max_probability_diff": 0.0, "answered": null, "error": null}
16  S_old              20261027-081956_s1_tev1-4b-q4_K_M             tev1:4b-q4_K_M                                                                                                                                                                               {"requests": 50, "choices": {"move_robot": 50}, "identical_choice": true, "max_probability_diff": 0.0030321791283611788, "answered": null, "error": null}
19  S_old                       20261027-115542_s1_d1-3b                      d1:3b                                                                                                                            {"requests": 50, "choices": {}, "identical_choice": null, "max_probability_diff": null, "answered": 0, "error": "OllamaError: System One HTTP 500: llama-server process has terminated: signal: terminated"}
23  S_old           20261028-090613_s1_d1-omni-600m-bf16          d1-omni:600m-bf16                                                                                                                                                                                                 {"requests": 50, "choices": {"get_topics": 50}, "identical_choice": true, "max_probability_diff": 0.0, "answered": null, "error": null}
30  S_old              20261029-083334_llm_granite4-350m              granite4:350m                                                                                                                                                                                     {"requests": 10, "choices": {"get_zed_object_labels": 10}, "identical_choice": true, "max_probability_diff": null, "answered": null, "error": null}
34  S_old                20261029-101825_llm_granite4-3b                granite4:3b                                                                                                                                                                                                {"requests": 10, "choices": {"get_topics": 10}, "identical_choice": true, "max_probability_diff": null, "answered": null, "error": null}
37  S_old  20261029-200635_llm_lfm2.5-thinking-1.2b-bf16  lfm2.5-thinking:1.2b-bf16  {"requests": 10, "choices": {}, "identical_choice": null, "max_probability_diff": null, "answered": 0, "error": "OllamaError: Chat request timed out: no answer after 120 s (ReadTimeout). The model was still generating (a thinking model can go on for minutes): raise --request-timeout, or limit the answer with --num-predict."}
40  S_old  20261029-184045_llm_nemotron-3-nano-4b-q4_K_M  nemotron-3-nano:4b-q4_K_M                                                                                              {"requests": 10, "choices": {"get_topics": 1}, "identical_choice": null, "max_probability_diff": null, "answered": 1, "error": "OllamaError: Ollama chat HTTP 500: XML syntax error on line 5: element <function> closed by </parameter>"}
43  S_old          20261029-141022_llm_qwen3.5-0.8b-bf16          qwen3.5:0.8b-bf16                                                                                                                                                                                                {"requests": 10, "choices": {"get_topics": 10}, "identical_choice": true, "max_probability_diff": null, "answered": null, "error": null}
46  S_old            20261029-150347_llm_qwen3.5-2b-q8_0            qwen3.5:2b-q8_0                                                                                                                                                                                                {"requests": 10, "choices": {"get_topics": 10}, "identical_choice": true, "max_probability_diff": null, "answered": null, "error": null}
49  S_old          20261029-161048_llm_qwen3.5-4b-q4_K_M          qwen3.5:4b-q4_K_M                                                                                                                           {"requests": 10, "choices": {}, "identical_choice": null, "max_probability_diff": null, "answered": 0, "error": "OllamaError: Ollama chat HTTP 500: llama-server process has terminated: signal: terminated"}
50  S_old              20261103-083252_llm_granite4-350m              granite4:350m                                                                                                                                                                                                {"requests": 10, "choices": {"get_topics": 10}, "identical_choice": true, "max_probability_diff": null, "answered": null, "error": null}
51  S_old              20261027-133406_s1_tev1-0.8b-bf16             tev1:0.8b-bf16                                                                                                                                                                              {"requests": 50, "choices": {"move_robot": 50}, "identical_choice": true, "max_probability_diff": 0.00032226950505132024, "answered": null, "error": null}
67  S_la2              20261116-083905_s1_tev1-0.8b-bf16             tev1:0.8b-bf16                                                                                                                                                                                                {"requests": 50, "choices": {"look_around": 50}, "identical_choice": true, "max_probability_diff": 0.0, "answered": null, "error": null}
68  S_la2              20261117-090006_llm_granite4-350m              granite4:350m                                                                                                                                                                                               {"requests": 10, "choices": {"look_around": 10}, "identical_choice": true, "max_probability_diff": null, "answered": null, "error": null}
70  S_la2                20261117-091009_llm_granite4-3b                granite4:3b                                                                                                                                                                                               {"requests": 10, "choices": {"look_around": 10}, "identical_choice": true, "max_probability_diff": null, "answered": null, "error": null}
72  S_la2  20261123-121109_llm_lfm2.5-thinking-1.2b-bf16  lfm2.5-thinking:1.2b-bf16                                                                                                                                                                                                   {"requests": 10, "choices": {"no_tool": 10}, "identical_choice": true, "max_probability_diff": null, "answered": null, "error": null}
74  S_la2  20261123-130222_llm_nemotron-3-nano-4b-q4_K_M  nemotron-3-nano:4b-q4_K_M                                                                                                                                                                                               {"requests": 10, "choices": {"look_around": 10}, "identical_choice": true, "max_probability_diff": null, "answered": null, "error": null}
76  S_la2          20261117-094021_llm_qwen3.5-0.8b-bf16          qwen3.5:0.8b-bf16                                                                                                                                                                                 {"requests": 10, "choices": {"no_tool": 3, "look_around": 7}, "identical_choice": false, "max_probability_diff": null, "answered": null, "error": null}
78  S_la2            20261117-102752_llm_qwen3.5-2b-q8_0            qwen3.5:2b-q8_0                                                                                                                                                                                 {"requests": 10, "choices": {"look_around": 9, "no_tool": 1}, "identical_choice": false, "max_probability_diff": null, "answered": null, "error": null}
81  S_la2              20261116-103354_s1_tev1-4b-q4_K_M             tev1:4b-q4_K_M                                                                                                                            {"requests": 50, "choices": {}, "identical_choice": null, "max_probability_diff": null, "answered": 0, "error": "OllamaError: System One HTTP 500: llama-server process has terminated: signal: terminated"}
82  S_la2              20261125-082147_llm_granite4-350m              granite4:350m                                                                                                                                                         {"requests": 10, "choices": {"no_tool": 3, "look_around": 2, "get_battery_state": 5}, "identical_choice": false, "max_probability_diff": null, "answered": null, "error": null}
```
d1-omni:latest, query simple, run 20261022-103201_s1_d1-omni-latest vs 20261026-081623_s1_d1-omni-latest: coppie 50, stesso ordine 100%, stessa scelta 100%, differenza massima di confidenza 0.0000

## Richieste fallite per run e motivo
### scelta singola
```
                                 runner_error_eof  runner_stopped  server_terminated  timeout  xml_tool_call  righe
src   model                                                                                                        
S_bag granite4:3b                               2              13                  0        2              0    150
      qwen3.5:2b-q8_0                           6               9                  0        0              0    150
S_la1 granite4:350m                             0               0                  0        1              0    150
      qwen3.5:0.8b-bf16                         1               0                  0        0              0    150
      qwen3.5:2b-q8_0                           1               0                  0        0              0    150
      qwen3.5:4b-q4_K_M                         0               1                  0        9              0    150
S_la2 granite4:3b                               1              11                  0        0              0    100
      lfm2.5-thinking:1.2b-bf16                 2               0                  0        0              0    100
      nemotron-3-nano:4b-q4_K_M                 3              13                  0        0              0    100
      qwen3.5:0.8b-bf16                         1               3                  0        2              0    100
      qwen3.5:2b-q8_0                          11               6                  0        0              0    100
      qwen3.5:4b-q4_K_M                         0               1                 36        0              0     50
S_old granite4:350m                            12               5                  0        1              0    870
      granite4:3b                              21              88                  0        1              0    870
      lfm2.5-thinking:1.2b-bf16                 5               2                  0        4              0    294
      nemotron-3-nano:4b-q4_K_M                12              52                  0        2             15    294
      qwen3.5:0.8b-bf16                         8               7                  0        0              0    294
      qwen3.5:2b-q8_0                          26              12                  0        2              0    294
      qwen3.5:4b-q4_K_M                         0               0                147        0              0    150
```
### MultiStep
```
                          runner_error_eof  runner_stopped  timeout  xml_tool_call  righe
src   model                                                                              
M_la  granite4:350m                      0               1        0              0     75
      granite4:3b                        0               4        0              0     75
      nemotron-3-nano:4b                 5              10        0              1     75
      qwen3.5:0.8b-bf16                  2               2        0              0     75
      qwen3.5:2b-q8_0                    0               5        0              0     75
      qwen3.5:4b-q4_K_M                  2              18        1              0     75
M_old granite4:350m                      0               1        0              0    120
      granite4:3b                        0               7        0              0    120
      qwen3.5:0.8b-bf16                  2               4        0              0    120
      qwen3.5:2b-q8_0                    4               3        1              0    120
      qwen3.5:4b-q4_K_M                  2              24        1              0    104
```
