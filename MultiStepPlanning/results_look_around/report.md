# Planning benchmark report

9 run(s).

Every request asks for two or three tools in a row; nothing is run. `expected_tool` is the plan expected and `selected_tool` the plan the model made (`a>b`: a, then b; `a+b`: either tool is right for that step); `pass` means exactly the expected steps, in order (unless the query has none), with the right arguments. `first_ok_percentage`: plans whose first step is right; `steps_made_mean`: steps the model planned.

## Runs

| run | backend | model | digest | ollama | tools | order | sets | queries | max steps | ollama options | n | completed | tegrastats | note |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 20261111-111757_s1_tev1-0.8b-bf16 | s1 | tev1:0.8b-bf16 | e3e061c8b4e6 | 0.40.6 | 121ada5db163c750 | shuffle | 5 | 5 | 5 | {} | 3 | True | recording | rename look_around tev1:0.8b-bf16 |
| 20261111-121206_llm_granite4-350m | llm | granite4:350m | 5eee845b49c4 | 0.40.6 | 121ada5db163c750 | shuffle | 5 | 5 | 5 | {"num_ctx": 8192} | 3 | True | recording | rename look_around granite4:350m |
| 20261111-124607_llm_granite4-3b | llm | granite4:3b | 89962fcc7523 | 0.40.6 | 121ada5db163c750 | shuffle | 5 | 5 | 5 | {"num_ctx": 8192} | 3 | True | recording | rename look_around granite4:3b |
| 20261111-194323_llm_qwen3.5-0.8b-bf16 | llm | qwen3.5:0.8b-bf16 | 53aad6f8ef31 | 0.40.6 | 121ada5db163c750 | shuffle | 5 | 5 | 5 | {"num_ctx": 8192} | 3 | True | recording | rename look_around qwen3.5:0.8b-bf16 |
| 20261112-012325_llm_qwen3.5-2b-q8_0 | llm | qwen3.5:2b-q8_0 | 0689d44085e0 | 0.40.6 | 121ada5db163c750 | shuffle | 5 | 5 | 5 | {"num_ctx": 8192} | 3 | True | recording | rename look_around qwen3.5:2b-q8_0 |
| 20261112-065620_llm_qwen3.5-4b-q4_K_M | llm | qwen3.5:4b-q4_K_M | d8b0f5e9760c | 0.40.6 | 121ada5db163c750 | shuffle | 5 | 5 | 5 | {"num_ctx": 8192} | 3 | True | recording | rename look_around qwen3.5:4b-q4_K_M |
| 20261112-091311_llm_nemotron-3-nano-4b | llm | nemotron-3-nano:4b | d94b6dfae26d | 0.40.6 | 121ada5db163c750 | shuffle | 5 | 5 | 5 | {"num_ctx": 8192} | 3 | True | recording | rename look_around nemotron-3-nano:4b |
| 20261112-114116_llm_lfm2.5-thinking-1.2b | llm | lfm2.5-thinking:1.2b | 95bd9d45385f | 0.40.6 | 121ada5db163c750 | shuffle | 5 | 5 | 5 | {"num_ctx": 8192} | 3 | True | recording | rename look_around lfm2.5-thinking:1.2b |
| 20261116-085635_s1_tev1-4b-q4_K_M | s1 | tev1:4b-q4_K_M | 608e3a13eec3 | 0.40.6 | 121ada5db163c750 | shuffle | 5 | 5 | 5 | {} | 3 | True | recording | rename look_around tev1:4b-q4_K_M |

## Sweep over the number of tools

| model | backend | tool_order | tool_set | tools_count | n | failed | configurations | pass_percentage | pass_ci95_low | pass_ci95_high | first_ok_percentage | steps_made_mean | decision_ms_mean | selection_input_tokens_mean | ctx_fill_max | energy_mj_per_request |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| granite4:350m | llm | shuffle | L1 | 5 | 15 | 0 | 15 | 26.67 | 10.90 | 51.95 | 60.00 | 2.07 | 2311.34 | 823.8 | 0.101 | 27813 |
| granite4:350m | llm | shuffle | L2 | 10 | 15 | 0 | 15 | 20.00 | 7.05 | 45.19 | 46.67 | 2.47 | 2323.77 | 1031.8 | 0.126 | 27711 |
| granite4:350m | llm | shuffle | L3 | 18 | 15 | 0 | 15 | 40.00 | 19.82 | 64.25 | 66.67 | 1.80 | 2422.33 | 1652.8 | 0.202 | 26559 |
| granite4:350m | llm | shuffle | L4 | 25 | 15 | 0 | 15 | 26.67 | 10.90 | 51.95 | 60.00 | 1.73 | 2698.72 | 3293.8 | 0.403 | 34950 |
| granite4:350m | llm | shuffle | all | 36 | 14 | 1 | 14 | 7.14 | 1.27 | 31.47 | 50.00 | 1.86 | 3341.78 | 4458.9 | 0.545 | 43072 |
| granite4:3b | llm | shuffle | L1 | 5 | 14 | 1 | 14 | 71.43 | 45.35 | 88.28 | 100.00 | 2.50 | 7123.53 | 824.0 | 0.101 | 98382 |
| granite4:3b | llm | shuffle | L2 | 10 | 15 | 0 | 15 | 93.33 | 70.18 | 98.81 | 100.00 | 2.27 | 7045.04 | 1031.8 | 0.126 | 93598 |
| granite4:3b | llm | shuffle | L3 | 18 | 14 | 1 | 14 | 100.00 | 78.47 | 100.00 | 100.00 | 2.21 | 9136.59 | 1652.9 | 0.202 | 136798 |
| granite4:3b | llm | shuffle | L4 | 25 | 15 | 0 | 15 | 73.33 | 48.05 | 89.10 | 93.33 | 2.13 | 10445.36 | 3293.8 | 0.403 | 157019 |
| granite4:3b | llm | shuffle | all | 36 | 13 | 2 | 13 | 76.92 | 49.74 | 91.82 | 100.00 | 2.00 | 11832.21 | 4459.2 | 0.545 | 179624 |
| lfm2.5-thinking:1.2b | llm | shuffle | L1 | 5 | 15 | 0 | 15 | 66.67 | 41.71 | 84.82 | 66.67 | 1.40 | 29031.71 | 838.7 | 0.103 | 559305 |
| lfm2.5-thinking:1.2b | llm | shuffle | L2 | 10 | 15 | 0 | 15 | 40.00 | 19.82 | 64.25 | 73.33 | 1.27 | 24035.32 | 1062.3 | 0.130 | 458458 |
| lfm2.5-thinking:1.2b | llm | shuffle | L3 | 18 | 15 | 0 | 15 | 26.67 | 10.90 | 51.95 | 46.67 | 0.93 | 23429.78 | 1794.5 | 0.220 | 444065 |
| lfm2.5-thinking:1.2b | llm | shuffle | L4 | 25 | 15 | 0 | 15 | 33.33 | 15.18 | 58.29 | 60.00 | 1.40 | 23783.64 | 3895.6 | 0.476 | 447333 |
| lfm2.5-thinking:1.2b | llm | shuffle | all | 36 | 15 | 0 | 15 | 20.00 | 7.05 | 45.19 | 53.33 | 1.07 | 24544.38 | 5253.6 | 0.642 | 459177 |
| nemotron-3-nano:4b | llm | shuffle | L1 | 5 | 12 | 3 | 12 | 58.33 | 31.95 | 80.67 | 91.67 | 2.50 | 43641.34 | 1271.7 | 0.156 | 752473 |
| nemotron-3-nano:4b | llm | shuffle | L2 | 10 | 10 | 5 | 10 | 40.00 | 16.82 | 68.73 | 90.00 | 2.10 | 29389.67 | 1523.4 | 0.187 | 478447 |
| nemotron-3-nano:4b | llm | shuffle | L3 | 18 | 13 | 2 | 13 | 30.77 | 12.68 | 57.63 | 69.23 | 2.23 | 44146.17 | 2505.6 | 0.306 | 816938 |
| nemotron-3-nano:4b | llm | shuffle | L4 | 25 | 14 | 1 | 14 | 42.86 | 21.38 | 67.41 | 78.57 | 2.21 | 50970.24 | 5189.9 | 0.634 | 926341 |
| nemotron-3-nano:4b | llm | shuffle | all | 36 | 10 | 5 | 10 | 20.00 | 5.67 | 50.98 | 70.00 | 2.30 | 71474.26 | 6979.7 | 0.852 | 1357617 |
| qwen3.5:0.8b-bf16 | llm | shuffle | L1 | 5 | 15 | 0 | 15 | 80.00 | 54.81 | 92.95 | 93.33 | 2.40 | 28620.63 | 1018.8 | 0.125 | 372992 |
| qwen3.5:0.8b-bf16 | llm | shuffle | L2 | 10 | 14 | 1 | 14 | 64.29 | 38.76 | 83.66 | 78.57 | 2.57 | 34756.47 | 1277.9 | 0.156 | 458864 |
| qwen3.5:0.8b-bf16 | llm | shuffle | L3 | 18 | 13 | 2 | 13 | 53.85 | 29.14 | 76.79 | 76.92 | 2.77 | 34709.53 | 2035.2 | 0.249 | 446939 |
| qwen3.5:0.8b-bf16 | llm | shuffle | L4 | 25 | 15 | 0 | 15 | 53.33 | 30.12 | 75.19 | 73.33 | 2.73 | 38293.22 | 3932.8 | 0.481 | 530409 |
| qwen3.5:0.8b-bf16 | llm | shuffle | all | 36 | 14 | 1 | 14 | 42.86 | 21.38 | 67.41 | 71.43 | 2.79 | 40064.59 | 5332.7 | 0.651 | 556388 |
| qwen3.5:2b-q8_0 | llm | shuffle | L1 | 5 | 15 | 0 | 15 | 100.00 | 79.61 | 100.00 | 100.00 | 2.20 | 18563.27 | 1018.8 | 0.125 | 264713 |
| qwen3.5:2b-q8_0 | llm | shuffle | L2 | 10 | 13 | 2 | 13 | 92.31 | 66.69 | 98.63 | 100.00 | 2.15 | 21686.98 | 1277.8 | 0.156 | 327237 |
| qwen3.5:2b-q8_0 | llm | shuffle | L3 | 18 | 15 | 0 | 15 | 80.00 | 54.81 | 92.95 | 93.33 | 2.20 | 25847.12 | 2034.8 | 0.249 | 377474 |
| qwen3.5:2b-q8_0 | llm | shuffle | L4 | 25 | 13 | 2 | 13 | 61.54 | 35.52 | 82.29 | 100.00 | 2.15 | 29993.20 | 3933.2 | 0.481 | 455788 |
| qwen3.5:2b-q8_0 | llm | shuffle | all | 36 | 14 | 1 | 14 | 78.57 | 52.41 | 92.43 | 100.00 | 2.00 | 26930.13 | 5332.7 | 0.651 | 408087 |
| qwen3.5:4b-q4_K_M | llm | shuffle | L1 | 5 | 13 | 2 | 13 | 76.92 | 49.74 | 91.82 | 100.00 | 2.00 | 30204.31 | 1019.1 | 0.125 | 446741 |
| qwen3.5:4b-q4_K_M | llm | shuffle | L2 | 10 | 10 | 5 | 10 | 60.00 | 31.27 | 83.18 | 90.00 | 2.10 | 26844.14 | 1278.5 | 0.156 | 326053 |
| qwen3.5:4b-q4_K_M | llm | shuffle | L3 | 18 | 11 | 4 | 11 | 63.64 | 35.38 | 84.83 | 100.00 | 1.73 | 35380.04 | 2034.2 | 0.249 | 470854 |
| qwen3.5:4b-q4_K_M | llm | shuffle | L4 | 25 | 10 | 5 | 10 | 90.00 | 59.58 | 98.21 | 100.00 | 2.10 | 40624.14 | 3933.0 | 0.481 | 544388 |
| qwen3.5:4b-q4_K_M | llm | shuffle | all | 36 | 10 | 5 | 10 | 90.00 | 59.58 | 98.21 | 100.00 | 2.00 | 45572.14 | 5332.4 | 0.651 | 680858 |
| tev1:0.8b-bf16 | s1 | shuffle | L1 | 5 | 15 | 0 | 15 | 6.67 | 1.19 | 29.82 | 26.67 | 0.80 | 622.09 | 447.8 | 0.055 | 5955 |
| tev1:0.8b-bf16 | s1 | shuffle | L2 | 10 | 15 | 0 | 15 | 0.00 | 0.00 | 20.39 | 40.00 | 2.53 | 1632.16 | 616.8 | 0.076 | 20692 |
| tev1:0.8b-bf16 | s1 | shuffle | L3 | 18 | 15 | 0 | 15 | 6.67 | 1.19 | 29.82 | 33.33 | 2.00 | 1920.26 | 976.8 | 0.120 | 25228 |
| tev1:0.8b-bf16 | s1 | shuffle | L4 | 25 | 15 | 0 | 15 | 13.33 | 3.74 | 37.88 | 53.33 | 3.40 | 4576.59 | 1755.8 | 0.215 | 72727 |
| tev1:0.8b-bf16 | s1 | shuffle | all | 36 | 15 | 0 | 15 | 0.00 | 0.00 | 20.39 | 26.67 | 5.00 | 8021.80 | 2431.8 | 0.297 | 133203 |
| tev1:4b-q4_K_M | s1 | shuffle | L1 | 5 | 15 | 0 | 15 | 40.00 | 19.82 | 64.25 | 60.00 | 1.60 | 5198.15 | 447.8 |  | 66591 |
| tev1:4b-q4_K_M | s1 | shuffle | L2 | 10 | 15 | 0 | 15 | 46.67 | 24.81 | 69.88 | 66.67 | 1.80 | 7191.08 | 616.8 |  | 90451 |
| tev1:4b-q4_K_M | s1 | shuffle | L3 | 18 | 15 | 0 | 15 | 60.00 | 35.75 | 80.18 | 80.00 | 2.00 | 10300.61 | 976.8 |  | 137621 |
| tev1:4b-q4_K_M | s1 | shuffle | L4 | 25 | 15 | 0 | 15 | 33.33 | 15.18 | 58.29 | 53.33 | 1.93 | 16885.38 | 1755.8 |  | 230357 |
| tev1:4b-q4_K_M | s1 | shuffle | all | 36 | 15 | 0 | 15 | 40.00 | 19.82 | 64.25 | 60.00 | 2.00 | 22687.43 | 2431.8 |  | 311372 |


`decision_ms_mean` is the plan without the time Ollama spent loading the model (see *Tool choice and decision time*); the whole latency is in sweep_summary.csv (`latency_ms_mean`). All the queries of a tool set are pooled. The interval treats the requests as independent: `configurations` (distinct query x tool list x order) says how many independent observations there really are. `selection_input_tokens_mean` is the prompt of the first model call of a plan; `ctx_fill_max` close to 1 means that prompt may have been cut.

## How the requests went wrong

| model | backend | tool_order | tool_set | tools_count | error_class | count | percentage |
| --- | --- | --- | --- | --- | --- | --- | --- |
| granite4:350m | llm | shuffle | L1 | 5 | wrong_tool | 8 | 53.33 |
| granite4:350m | llm | shuffle | L1 | 5 | ok | 4 | 26.67 |
| granite4:350m | llm | shuffle | L1 | 5 | too_short | 2 | 13.33 |
| granite4:350m | llm | shuffle | L1 | 5 | wrong_order | 1 | 6.67 |
| granite4:350m | llm | shuffle | L2 | 10 | wrong_tool | 8 | 53.33 |
| granite4:350m | llm | shuffle | L2 | 10 | ok | 3 | 20.00 |
| granite4:350m | llm | shuffle | L2 | 10 | too_short | 3 | 20.00 |
| granite4:350m | llm | shuffle | L2 | 10 | wrong_args | 1 | 6.67 |
| granite4:350m | llm | shuffle | L3 | 18 | ok | 6 | 40.00 |
| granite4:350m | llm | shuffle | L3 | 18 | too_short | 5 | 33.33 |
| granite4:350m | llm | shuffle | L3 | 18 | wrong_tool | 4 | 26.67 |
| granite4:350m | llm | shuffle | L4 | 25 | wrong_tool | 6 | 40.00 |
| granite4:350m | llm | shuffle | L4 | 25 | ok | 4 | 26.67 |
| granite4:350m | llm | shuffle | L4 | 25 | too_short | 4 | 26.67 |
| granite4:350m | llm | shuffle | L4 | 25 | wrong_args | 1 | 6.67 |
| granite4:350m | llm | shuffle | all | 36 | wrong_tool | 8 | 53.33 |
| granite4:350m | llm | shuffle | all | 36 | too_short | 4 | 26.67 |
| granite4:350m | llm | shuffle | all | 36 | wrong_order | 1 | 6.67 |
| granite4:350m | llm | shuffle | all | 36 | ok | 1 | 6.67 |
| granite4:350m | llm | shuffle | all | 36 | request_failed | 1 | 6.67 |
| granite4:3b | llm | shuffle | L1 | 5 | ok | 10 | 66.67 |
| granite4:3b | llm | shuffle | L1 | 5 | too_long | 4 | 26.67 |
| granite4:3b | llm | shuffle | L1 | 5 | request_failed | 1 | 6.67 |
| granite4:3b | llm | shuffle | L2 | 10 | ok | 14 | 93.33 |
| granite4:3b | llm | shuffle | L2 | 10 | too_long | 1 | 6.67 |
| granite4:3b | llm | shuffle | L3 | 18 | ok | 14 | 93.33 |
| granite4:3b | llm | shuffle | L3 | 18 | request_failed | 1 | 6.67 |
| granite4:3b | llm | shuffle | L4 | 25 | ok | 11 | 73.33 |
| granite4:3b | llm | shuffle | L4 | 25 | too_short | 3 | 20.00 |
| granite4:3b | llm | shuffle | L4 | 25 | wrong_order | 1 | 6.67 |
| granite4:3b | llm | shuffle | all | 36 | ok | 10 | 66.67 |
| granite4:3b | llm | shuffle | all | 36 | too_short | 3 | 20.00 |
| granite4:3b | llm | shuffle | all | 36 | request_failed | 2 | 13.33 |
| lfm2.5-thinking:1.2b | llm | shuffle | L1 | 5 | ok | 10 | 66.67 |
| lfm2.5-thinking:1.2b | llm | shuffle | L1 | 5 | no_tool | 5 | 33.33 |
| lfm2.5-thinking:1.2b | llm | shuffle | L2 | 10 | ok | 6 | 40.00 |
| lfm2.5-thinking:1.2b | llm | shuffle | L2 | 10 | too_short | 5 | 33.33 |
| lfm2.5-thinking:1.2b | llm | shuffle | L2 | 10 | no_tool | 3 | 20.00 |
| lfm2.5-thinking:1.2b | llm | shuffle | L2 | 10 | wrong_tool | 1 | 6.67 |
| lfm2.5-thinking:1.2b | llm | shuffle | L3 | 18 | no_tool | 6 | 40.00 |
| lfm2.5-thinking:1.2b | llm | shuffle | L3 | 18 | ok | 4 | 26.67 |
| lfm2.5-thinking:1.2b | llm | shuffle | L3 | 18 | too_short | 3 | 20.00 |
| lfm2.5-thinking:1.2b | llm | shuffle | L3 | 18 | wrong_tool | 2 | 13.33 |
| lfm2.5-thinking:1.2b | llm | shuffle | L4 | 25 | ok | 5 | 33.33 |
| lfm2.5-thinking:1.2b | llm | shuffle | L4 | 25 | wrong_tool | 4 | 26.67 |
| lfm2.5-thinking:1.2b | llm | shuffle | L4 | 25 | too_short | 4 | 26.67 |
| lfm2.5-thinking:1.2b | llm | shuffle | L4 | 25 | no_tool | 2 | 13.33 |
| lfm2.5-thinking:1.2b | llm | shuffle | all | 36 | too_short | 5 | 33.33 |
| lfm2.5-thinking:1.2b | llm | shuffle | all | 36 | no_tool | 4 | 26.67 |
| lfm2.5-thinking:1.2b | llm | shuffle | all | 36 | ok | 3 | 20.00 |
| lfm2.5-thinking:1.2b | llm | shuffle | all | 36 | wrong_tool | 3 | 20.00 |
| nemotron-3-nano:4b | llm | shuffle | L1 | 5 | ok | 7 | 46.67 |
| nemotron-3-nano:4b | llm | shuffle | L1 | 5 | request_failed | 3 | 20.00 |
| nemotron-3-nano:4b | llm | shuffle | L1 | 5 | unknown_tool | 2 | 13.33 |
| nemotron-3-nano:4b | llm | shuffle | L1 | 5 | too_short | 2 | 13.33 |
| nemotron-3-nano:4b | llm | shuffle | L1 | 5 | wrong_order | 1 | 6.67 |
| nemotron-3-nano:4b | llm | shuffle | L2 | 10 | request_failed | 5 | 33.33 |
| nemotron-3-nano:4b | llm | shuffle | L2 | 10 | ok | 4 | 26.67 |
| nemotron-3-nano:4b | llm | shuffle | L2 | 10 | too_short | 4 | 26.67 |
| nemotron-3-nano:4b | llm | shuffle | L2 | 10 | wrong_order | 1 | 6.67 |
| nemotron-3-nano:4b | llm | shuffle | L2 | 10 | unknown_tool | 1 | 6.67 |
| nemotron-3-nano:4b | llm | shuffle | L3 | 18 | too_short | 4 | 26.67 |
| nemotron-3-nano:4b | llm | shuffle | L3 | 18 | ok | 4 | 26.67 |
| nemotron-3-nano:4b | llm | shuffle | L3 | 18 | unknown_tool | 3 | 20.00 |
| nemotron-3-nano:4b | llm | shuffle | L3 | 18 | wrong_order | 2 | 13.33 |
| nemotron-3-nano:4b | llm | shuffle | L3 | 18 | request_failed | 2 | 13.33 |
| nemotron-3-nano:4b | llm | shuffle | L4 | 25 | ok | 6 | 40.00 |
| nemotron-3-nano:4b | llm | shuffle | L4 | 25 | unknown_tool | 3 | 20.00 |
| nemotron-3-nano:4b | llm | shuffle | L4 | 25 | too_short | 3 | 20.00 |
| nemotron-3-nano:4b | llm | shuffle | L4 | 25 | request_failed | 1 | 6.67 |
| nemotron-3-nano:4b | llm | shuffle | L4 | 25 | no_tool | 1 | 6.67 |
| nemotron-3-nano:4b | llm | shuffle | L4 | 25 | wrong_order | 1 | 6.67 |
| nemotron-3-nano:4b | llm | shuffle | all | 36 | unknown_tool | 5 | 33.33 |
| nemotron-3-nano:4b | llm | shuffle | all | 36 | request_failed | 5 | 33.33 |
| nemotron-3-nano:4b | llm | shuffle | all | 36 | too_short | 3 | 20.00 |
| nemotron-3-nano:4b | llm | shuffle | all | 36 | ok | 2 | 13.33 |
| qwen3.5:0.8b-bf16 | llm | shuffle | L1 | 5 | ok | 12 | 80.00 |
| qwen3.5:0.8b-bf16 | llm | shuffle | L1 | 5 | too_long | 2 | 13.33 |
| qwen3.5:0.8b-bf16 | llm | shuffle | L1 | 5 | wrong_order | 1 | 6.67 |
| qwen3.5:0.8b-bf16 | llm | shuffle | L2 | 10 | ok | 9 | 60.00 |
| qwen3.5:0.8b-bf16 | llm | shuffle | L2 | 10 | wrong_order | 3 | 20.00 |
| qwen3.5:0.8b-bf16 | llm | shuffle | L2 | 10 | too_long | 2 | 13.33 |
| qwen3.5:0.8b-bf16 | llm | shuffle | L2 | 10 | request_failed | 1 | 6.67 |
| qwen3.5:0.8b-bf16 | llm | shuffle | L3 | 18 | ok | 7 | 46.67 |
| qwen3.5:0.8b-bf16 | llm | shuffle | L3 | 18 | wrong_order | 6 | 40.00 |
| qwen3.5:0.8b-bf16 | llm | shuffle | L3 | 18 | request_failed | 2 | 13.33 |
| qwen3.5:0.8b-bf16 | llm | shuffle | L4 | 25 | ok | 8 | 53.33 |
| qwen3.5:0.8b-bf16 | llm | shuffle | L4 | 25 | wrong_order | 4 | 26.67 |
| qwen3.5:0.8b-bf16 | llm | shuffle | L4 | 25 | wrong_tool | 2 | 13.33 |
| qwen3.5:0.8b-bf16 | llm | shuffle | L4 | 25 | too_long | 1 | 6.67 |
| qwen3.5:0.8b-bf16 | llm | shuffle | all | 36 | ok | 6 | 40.00 |
| qwen3.5:0.8b-bf16 | llm | shuffle | all | 36 | wrong_order | 4 | 26.67 |
| qwen3.5:0.8b-bf16 | llm | shuffle | all | 36 | wrong_tool | 2 | 13.33 |
| qwen3.5:0.8b-bf16 | llm | shuffle | all | 36 | unknown_tool | 1 | 6.67 |
| qwen3.5:0.8b-bf16 | llm | shuffle | all | 36 | too_short | 1 | 6.67 |
| qwen3.5:0.8b-bf16 | llm | shuffle | all | 36 | request_failed | 1 | 6.67 |
| qwen3.5:2b-q8_0 | llm | shuffle | L1 | 5 | ok | 15 | 100.00 |
| qwen3.5:2b-q8_0 | llm | shuffle | L2 | 10 | ok | 12 | 80.00 |
| qwen3.5:2b-q8_0 | llm | shuffle | L2 | 10 | request_failed | 2 | 13.33 |
| qwen3.5:2b-q8_0 | llm | shuffle | L2 | 10 | too_short | 1 | 6.67 |
| qwen3.5:2b-q8_0 | llm | shuffle | L3 | 18 | ok | 12 | 80.00 |
| qwen3.5:2b-q8_0 | llm | shuffle | L3 | 18 | too_short | 2 | 13.33 |
| qwen3.5:2b-q8_0 | llm | shuffle | L3 | 18 | wrong_order | 1 | 6.67 |
| qwen3.5:2b-q8_0 | llm | shuffle | L4 | 25 | ok | 8 | 53.33 |
| qwen3.5:2b-q8_0 | llm | shuffle | L4 | 25 | too_short | 3 | 20.00 |
| qwen3.5:2b-q8_0 | llm | shuffle | L4 | 25 | request_failed | 2 | 13.33 |
| qwen3.5:2b-q8_0 | llm | shuffle | L4 | 25 | wrong_order | 1 | 6.67 |
| qwen3.5:2b-q8_0 | llm | shuffle | L4 | 25 | too_long | 1 | 6.67 |
| qwen3.5:2b-q8_0 | llm | shuffle | all | 36 | ok | 11 | 73.33 |
| qwen3.5:2b-q8_0 | llm | shuffle | all | 36 | too_short | 3 | 20.00 |
| qwen3.5:2b-q8_0 | llm | shuffle | all | 36 | request_failed | 1 | 6.67 |
| qwen3.5:4b-q4_K_M | llm | shuffle | L1 | 5 | ok | 10 | 66.67 |
| qwen3.5:4b-q4_K_M | llm | shuffle | L1 | 5 | too_short | 3 | 20.00 |
| qwen3.5:4b-q4_K_M | llm | shuffle | L1 | 5 | request_failed | 2 | 13.33 |
| qwen3.5:4b-q4_K_M | llm | shuffle | L2 | 10 | ok | 6 | 40.00 |
| qwen3.5:4b-q4_K_M | llm | shuffle | L2 | 10 | request_failed | 5 | 33.33 |
| qwen3.5:4b-q4_K_M | llm | shuffle | L2 | 10 | too_short | 3 | 20.00 |
| qwen3.5:4b-q4_K_M | llm | shuffle | L2 | 10 | wrong_order | 1 | 6.67 |
| qwen3.5:4b-q4_K_M | llm | shuffle | L3 | 18 | ok | 7 | 46.67 |
| qwen3.5:4b-q4_K_M | llm | shuffle | L3 | 18 | request_failed | 4 | 26.67 |
| qwen3.5:4b-q4_K_M | llm | shuffle | L3 | 18 | too_short | 4 | 26.67 |
| qwen3.5:4b-q4_K_M | llm | shuffle | L4 | 25 | ok | 9 | 60.00 |
| qwen3.5:4b-q4_K_M | llm | shuffle | L4 | 25 | request_failed | 5 | 33.33 |
| qwen3.5:4b-q4_K_M | llm | shuffle | L4 | 25 | too_short | 1 | 6.67 |
| qwen3.5:4b-q4_K_M | llm | shuffle | all | 36 | ok | 9 | 60.00 |
| qwen3.5:4b-q4_K_M | llm | shuffle | all | 36 | request_failed | 5 | 33.33 |
| qwen3.5:4b-q4_K_M | llm | shuffle | all | 36 | too_short | 1 | 6.67 |
| tev1:0.8b-bf16 | s1 | shuffle | L1 | 5 | no_tool | 10 | 66.67 |
| tev1:0.8b-bf16 | s1 | shuffle | L1 | 5 | wrong_tool | 4 | 26.67 |
| tev1:0.8b-bf16 | s1 | shuffle | L1 | 5 | ok | 1 | 6.67 |
| tev1:0.8b-bf16 | s1 | shuffle | L2 | 10 | wrong_tool | 9 | 60.00 |
| tev1:0.8b-bf16 | s1 | shuffle | L2 | 10 | no_tool | 4 | 26.67 |
| tev1:0.8b-bf16 | s1 | shuffle | L2 | 10 | too_short | 1 | 6.67 |
| tev1:0.8b-bf16 | s1 | shuffle | L2 | 10 | wrong_order | 1 | 6.67 |
| tev1:0.8b-bf16 | s1 | shuffle | L3 | 18 | wrong_tool | 6 | 40.00 |
| tev1:0.8b-bf16 | s1 | shuffle | L3 | 18 | no_tool | 5 | 33.33 |
| tev1:0.8b-bf16 | s1 | shuffle | L3 | 18 | wrong_order | 2 | 13.33 |
| tev1:0.8b-bf16 | s1 | shuffle | L3 | 18 | too_short | 1 | 6.67 |
| tev1:0.8b-bf16 | s1 | shuffle | L3 | 18 | ok | 1 | 6.67 |
| tev1:0.8b-bf16 | s1 | shuffle | L4 | 25 | wrong_tool | 8 | 53.33 |
| tev1:0.8b-bf16 | s1 | shuffle | L4 | 25 | wrong_order | 3 | 20.00 |
| tev1:0.8b-bf16 | s1 | shuffle | L4 | 25 | ok | 2 | 13.33 |
| tev1:0.8b-bf16 | s1 | shuffle | L4 | 25 | too_short | 1 | 6.67 |
| tev1:0.8b-bf16 | s1 | shuffle | L4 | 25 | no_tool | 1 | 6.67 |
| tev1:0.8b-bf16 | s1 | shuffle | all | 36 | wrong_tool | 13 | 86.67 |
| tev1:0.8b-bf16 | s1 | shuffle | all | 36 | too_long | 1 | 6.67 |
| tev1:0.8b-bf16 | s1 | shuffle | all | 36 | wrong_order | 1 | 6.67 |
| tev1:4b-q4_K_M | s1 | shuffle | L1 | 5 | ok | 6 | 40.00 |
| tev1:4b-q4_K_M | s1 | shuffle | L1 | 5 | wrong_tool | 6 | 40.00 |
| tev1:4b-q4_K_M | s1 | shuffle | L1 | 5 | too_short | 3 | 20.00 |
| tev1:4b-q4_K_M | s1 | shuffle | L2 | 10 | ok | 7 | 46.67 |
| tev1:4b-q4_K_M | s1 | shuffle | L2 | 10 | wrong_tool | 5 | 33.33 |
| tev1:4b-q4_K_M | s1 | shuffle | L2 | 10 | too_short | 2 | 13.33 |
| tev1:4b-q4_K_M | s1 | shuffle | L2 | 10 | wrong_order | 1 | 6.67 |
| tev1:4b-q4_K_M | s1 | shuffle | L3 | 18 | ok | 9 | 60.00 |
| tev1:4b-q4_K_M | s1 | shuffle | L3 | 18 | wrong_tool | 6 | 40.00 |
| tev1:4b-q4_K_M | s1 | shuffle | L4 | 25 | wrong_tool | 7 | 46.67 |
| tev1:4b-q4_K_M | s1 | shuffle | L4 | 25 | ok | 5 | 33.33 |
| tev1:4b-q4_K_M | s1 | shuffle | L4 | 25 | wrong_order | 2 | 13.33 |
| tev1:4b-q4_K_M | s1 | shuffle | L4 | 25 | too_short | 1 | 6.67 |
| tev1:4b-q4_K_M | s1 | shuffle | all | 36 | wrong_tool | 7 | 46.67 |
| tev1:4b-q4_K_M | s1 | shuffle | all | 36 | ok | 6 | 40.00 |
| tev1:4b-q4_K_M | s1 | shuffle | all | 36 | wrong_order | 2 | 13.33 |


## Tool choice and decision time

Pass rates, their intervals and the times are over the requests that got an answer (`n`): a failed request (Ollama crashed or timed out) is not a wrong choice, and is counted in `failed`. Decision time is the whole plan (every model call, System One's arguments included) without the time Ollama spent loading the model (`load_s`, after a crash), and without the failed requests; the tools are mocks, so nothing else is in it. The whole latency is still in pass_summary.csv (`latency_ms_*`). `input_tokens_mean` adds up the prompts of all the calls.

| model | backend | query | tool_set | tools_count | n | failed | pass_percentage | pass_ci95_low | pass_ci95_high | first_ok_percentage | steps_made_mean | decision_ms_mean | decision_ms_median | decision_ms_p95 | input_tokens_mean | errors |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| granite4:350m | llm | battery_and_look | L1 | 5 | 3 | 0 | 33.33 | 6.15 | 79.23 | 100.00 | 1.33 | 1556.50 | 1212.27 | 2281.94 | 2016.0 | 0 |
| granite4:350m | llm | go_then_right | L1 | 5 | 3 | 0 | 0.00 | 0.00 | 56.15 | 33.33 | 2.00 | 2654.21 | 2734.40 | 2788.98 | 2083.3 | 0 |
| granite4:350m | llm | look_backpack_left | L1 | 5 | 3 | 0 | 0.00 | 0.00 | 56.15 | 33.33 | 3.00 | 3089.20 | 3018.49 | 3916.91 | 3712.0 | 0 |
| granite4:350m | llm | look_then_person | L1 | 5 | 3 | 0 | 66.67 | 20.77 | 93.85 | 100.00 | 2.00 | 2094.78 | 1987.08 | 2384.06 | 2741.0 | 0 |
| granite4:350m | llm | person_then_stop | L1 | 5 | 3 | 0 | 33.33 | 6.15 | 79.23 | 33.33 | 2.00 | 2162.02 | 2202.49 | 2301.41 | 1771.7 | 0 |
| granite4:350m | llm | battery_and_look | L2 | 10 | 3 | 0 | 0.00 | 0.00 | 56.15 | 100.00 | 1.00 | 1290.36 | 1235.64 | 1414.10 | 2109.0 | 0 |
| granite4:350m | llm | go_then_right | L2 | 10 | 3 | 0 | 66.67 | 20.77 | 93.85 | 100.00 | 2.33 | 2652.63 | 2362.68 | 3363.58 | 3367.7 | 0 |
| granite4:350m | llm | look_backpack_left | L2 | 10 | 3 | 0 | 33.33 | 6.15 | 79.23 | 33.33 | 4.00 | 3184.86 | 3420.56 | 3485.03 | 5845.7 | 0 |
| granite4:350m | llm | look_then_person | L2 | 10 | 3 | 0 | 0.00 | 0.00 | 56.15 | 0.00 | 3.00 | 2349.11 | 2519.55 | 2859.37 | 4219.7 | 0 |
| granite4:350m | llm | person_then_stop | L2 | 10 | 3 | 0 | 0.00 | 0.00 | 56.15 | 0.00 | 2.00 | 2141.91 | 2151.11 | 2361.77 | 3257.7 | 0 |
| granite4:350m | llm | battery_and_look | L3 | 18 | 3 | 0 | 0.00 | 0.00 | 56.15 | 100.00 | 1.00 | 1512.58 | 1493.71 | 1602.67 | 3351.0 | 0 |
| granite4:350m | llm | go_then_right | L3 | 18 | 3 | 0 | 66.67 | 20.77 | 93.85 | 100.00 | 1.67 | 2430.65 | 2319.05 | 2730.96 | 3416.7 | 0 |
| granite4:350m | llm | look_backpack_left | L3 | 18 | 3 | 0 | 33.33 | 6.15 | 79.23 | 33.33 | 2.67 | 3157.26 | 3069.22 | 4077.59 | 5204.3 | 0 |
| granite4:350m | llm | look_then_person | L3 | 18 | 3 | 0 | 33.33 | 6.15 | 79.23 | 33.33 | 2.00 | 2415.90 | 2577.05 | 2671.06 | 5157.3 | 0 |
| granite4:350m | llm | person_then_stop | L3 | 18 | 3 | 0 | 66.67 | 20.77 | 93.85 | 66.67 | 1.67 | 2595.28 | 2433.89 | 3196.78 | 3987.3 | 0 |
| granite4:350m | llm | battery_and_look | L4 | 25 | 3 | 0 | 0.00 | 0.00 | 56.15 | 100.00 | 1.00 | 1820.25 | 1897.41 | 1899.24 | 6633.0 | 0 |
| granite4:350m | llm | go_then_right | L4 | 25 | 3 | 0 | 33.33 | 6.15 | 79.23 | 66.67 | 1.33 | 2599.61 | 2493.61 | 2999.51 | 6672.7 | 0 |
| granite4:350m | llm | look_backpack_left | L4 | 25 | 3 | 0 | 0.00 | 0.00 | 56.15 | 33.33 | 2.33 | 3242.26 | 3045.22 | 4043.93 | 11245.3 | 0 |
| granite4:350m | llm | look_then_person | L4 | 25 | 3 | 0 | 33.33 | 6.15 | 79.23 | 33.33 | 2.00 | 2880.16 | 3050.36 | 3150.64 | 10097.0 | 0 |
| granite4:350m | llm | person_then_stop | L4 | 25 | 3 | 0 | 66.67 | 20.77 | 93.85 | 66.67 | 2.00 | 2951.31 | 2882.70 | 3178.37 | 7824.3 | 0 |
| granite4:350m | llm | battery_and_look | all | 36 | 3 | 0 | 0.00 | 0.00 | 56.15 | 100.00 | 1.00 | 2204.42 | 2218.43 | 2220.03 | 8963.0 | 0 |
| granite4:350m | llm | go_then_right | all | 36 | 2 | 1 | 0.00 | 0.00 | 65.76 | 50.00 | 2.50 | 4563.15 | 4563.15 | 5107.27 | 15944.0 | 1 |
| granite4:350m | llm | look_backpack_left | all | 36 | 3 | 0 | 0.00 | 0.00 | 56.15 | 33.33 | 2.67 | 3859.36 | 3833.57 | 4274.18 | 16650.7 | 0 |
| granite4:350m | llm | look_then_person | all | 36 | 3 | 0 | 0.00 | 0.00 | 56.15 | 0.00 | 2.00 | 3540.58 | 3624.71 | 4006.13 | 13544.0 | 0 |
| granite4:350m | llm | person_then_stop | all | 36 | 3 | 0 | 33.33 | 6.15 | 79.23 | 66.67 | 1.33 | 2948.51 | 2493.29 | 4009.73 | 10516.3 | 0 |
| granite4:3b | llm | battery_and_look | L1 | 5 | 3 | 0 | 100.00 | 43.85 | 100.00 | 100.00 | 2.00 | 7993.86 | 8118.83 | 8799.61 | 2370.0 | 0 |
| granite4:3b | llm | go_then_right | L1 | 5 | 3 | 0 | 66.67 | 20.77 | 93.85 | 100.00 | 2.33 | 6499.69 | 6385.83 | 7521.98 | 2092.7 | 0 |
| granite4:3b | llm | look_backpack_left | L1 | 5 | 3 | 0 | 100.00 | 43.85 | 100.00 | 100.00 | 3.00 | 7536.65 | 7577.44 | 8628.64 | 3824.3 | 0 |
| granite4:3b | llm | look_then_person | L1 | 5 | 3 | 0 | 66.67 | 20.77 | 93.85 | 100.00 | 2.33 | 7855.85 | 7320.81 | 9998.87 | 3105.0 | 0 |
| granite4:3b | llm | person_then_stop | L1 | 5 | 2 | 1 | 0.00 | 0.00 | 65.76 | 100.00 | 3.00 | 5035.65 | 5035.65 | 5074.49 | 2723.0 | 1 |
| granite4:3b | llm | battery_and_look | L2 | 10 | 3 | 0 | 100.00 | 43.85 | 100.00 | 100.00 | 2.00 | 9223.53 | 9320.40 | 9589.04 | 3288.0 | 0 |
| granite4:3b | llm | go_then_right | L2 | 10 | 3 | 0 | 100.00 | 43.85 | 100.00 | 100.00 | 2.00 | 5816.43 | 5643.77 | 6942.95 | 2922.0 | 0 |
| granite4:3b | llm | look_backpack_left | L2 | 10 | 3 | 0 | 100.00 | 43.85 | 100.00 | 100.00 | 3.00 | 8120.27 | 8177.84 | 8403.35 | 4666.0 | 0 |
| granite4:3b | llm | look_then_person | L2 | 10 | 3 | 0 | 100.00 | 43.85 | 100.00 | 100.00 | 2.00 | 7101.34 | 7388.19 | 7979.21 | 3382.3 | 0 |
| granite4:3b | llm | person_then_stop | L2 | 10 | 3 | 0 | 66.67 | 20.77 | 93.85 | 100.00 | 2.33 | 4963.62 | 5046.29 | 5417.22 | 2931.3 | 0 |
| granite4:3b | llm | battery_and_look | L3 | 18 | 2 | 1 | 100.00 | 34.24 | 100.00 | 100.00 | 2.00 | 10719.30 | 10719.30 | 11130.52 | 5158.5 | 1 |
| granite4:3b | llm | go_then_right | L3 | 18 | 3 | 0 | 100.00 | 43.85 | 100.00 | 100.00 | 2.00 | 7393.90 | 7616.85 | 8116.38 | 5157.0 | 0 |
| granite4:3b | llm | look_backpack_left | L3 | 18 | 3 | 0 | 100.00 | 43.85 | 100.00 | 100.00 | 3.00 | 11879.10 | 12336.96 | 14047.38 | 7148.3 | 0 |
| granite4:3b | llm | look_then_person | L3 | 18 | 3 | 0 | 100.00 | 43.85 | 100.00 | 100.00 | 2.00 | 9837.91 | 10247.66 | 10622.06 | 5250.0 | 0 |
| granite4:3b | llm | person_then_stop | L3 | 18 | 3 | 0 | 100.00 | 43.85 | 100.00 | 100.00 | 2.00 | 6380.32 | 5752.16 | 7657.41 | 5142.0 | 0 |
| granite4:3b | llm | battery_and_look | L4 | 25 | 3 | 0 | 0.00 | 0.00 | 56.15 | 100.00 | 1.00 | 7648.41 | 7567.67 | 7831.79 | 6633.0 | 0 |
| granite4:3b | llm | go_then_right | L4 | 25 | 3 | 0 | 100.00 | 43.85 | 100.00 | 100.00 | 2.00 | 9380.39 | 9637.60 | 9671.96 | 10078.7 | 0 |
| granite4:3b | llm | look_backpack_left | L4 | 25 | 3 | 0 | 100.00 | 43.85 | 100.00 | 100.00 | 3.00 | 13714.48 | 12331.80 | 16695.36 | 13714.0 | 0 |
| granite4:3b | llm | look_then_person | L4 | 25 | 3 | 0 | 100.00 | 43.85 | 100.00 | 100.00 | 2.00 | 11958.67 | 12423.50 | 12460.46 | 10165.7 | 0 |
| granite4:3b | llm | person_then_stop | L4 | 25 | 3 | 0 | 66.67 | 20.77 | 93.85 | 66.67 | 2.67 | 9524.82 | 9529.11 | 10386.90 | 12418.0 | 0 |
| granite4:3b | llm | battery_and_look | all | 36 | 3 | 0 | 0.00 | 0.00 | 56.15 | 100.00 | 1.00 | 10251.63 | 10343.80 | 10428.15 | 8963.0 | 0 |
| granite4:3b | llm | go_then_right | all | 36 | 2 | 1 | 100.00 | 34.24 | 100.00 | 100.00 | 2.00 | 11314.38 | 11314.38 | 11466.66 | 11303.5 | 1 |
| granite4:3b | llm | look_backpack_left | all | 36 | 3 | 0 | 100.00 | 43.85 | 100.00 | 100.00 | 3.00 | 13924.32 | 13835.65 | 14223.35 | 18356.0 | 0 |
| granite4:3b | llm | look_then_person | all | 36 | 3 | 0 | 100.00 | 43.85 | 100.00 | 100.00 | 2.00 | 11956.86 | 12229.57 | 12341.92 | 13654.0 | 0 |
| granite4:3b | llm | person_then_stop | all | 36 | 2 | 1 | 100.00 | 34.24 | 100.00 | 100.00 | 2.00 | 11395.79 | 11395.79 | 12147.08 | 13560.0 | 1 |
| lfm2.5-thinking:1.2b | llm | battery_and_look | L1 | 5 | 3 | 0 | 100.00 | 43.85 | 100.00 | 100.00 | 2.00 | 13635.23 | 14052.04 | 15112.95 | 2243.7 | 0 |
| lfm2.5-thinking:1.2b | llm | go_then_right | L1 | 5 | 3 | 0 | 66.67 | 20.77 | 93.85 | 66.67 | 1.33 | 38788.23 | 29023.24 | 64447.23 | 2182.3 | 0 |
| lfm2.5-thinking:1.2b | llm | look_backpack_left | L1 | 5 | 3 | 0 | 33.33 | 6.15 | 79.23 | 33.33 | 1.00 | 31805.06 | 29688.55 | 44095.04 | 1830.0 | 0 |
| lfm2.5-thinking:1.2b | llm | look_then_person | L1 | 5 | 3 | 0 | 33.33 | 6.15 | 79.23 | 33.33 | 0.67 | 31565.37 | 30355.33 | 36143.04 | 1548.0 | 0 |
| lfm2.5-thinking:1.2b | llm | person_then_stop | L1 | 5 | 3 | 0 | 100.00 | 43.85 | 100.00 | 100.00 | 2.00 | 29364.65 | 21603.74 | 47244.96 | 3098.0 | 0 |
| lfm2.5-thinking:1.2b | llm | battery_and_look | L2 | 10 | 3 | 0 | 0.00 | 0.00 | 56.15 | 100.00 | 1.00 | 6645.89 | 6612.27 | 7073.76 | 2309.3 | 0 |
| lfm2.5-thinking:1.2b | llm | go_then_right | L2 | 10 | 3 | 0 | 100.00 | 43.85 | 100.00 | 100.00 | 2.00 | 27269.52 | 28939.64 | 29766.49 | 3277.3 | 0 |
| lfm2.5-thinking:1.2b | llm | look_backpack_left | L2 | 10 | 3 | 0 | 0.00 | 0.00 | 56.15 | 33.33 | 1.00 | 44061.49 | 34866.02 | 74163.57 | 2815.0 | 0 |
| lfm2.5-thinking:1.2b | llm | look_then_person | L2 | 10 | 3 | 0 | 0.00 | 0.00 | 56.15 | 33.33 | 0.33 | 25702.98 | 18211.10 | 42690.15 | 2075.7 | 0 |
| lfm2.5-thinking:1.2b | llm | person_then_stop | L2 | 10 | 3 | 0 | 100.00 | 43.85 | 100.00 | 100.00 | 2.00 | 16496.71 | 15350.19 | 20178.37 | 2820.7 | 0 |
| lfm2.5-thinking:1.2b | llm | battery_and_look | L3 | 18 | 3 | 0 | 0.00 | 0.00 | 56.15 | 100.00 | 1.00 | 7695.70 | 7041.71 | 10304.49 | 3777.7 | 0 |
| lfm2.5-thinking:1.2b | llm | go_then_right | L3 | 18 | 3 | 0 | 33.33 | 6.15 | 79.23 | 33.33 | 0.67 | 34000.66 | 33130.85 | 41648.01 | 2773.7 | 0 |
| lfm2.5-thinking:1.2b | llm | look_backpack_left | L3 | 18 | 3 | 0 | 0.00 | 0.00 | 56.15 | 0.00 | 0.67 | 22378.41 | 21843.03 | 35218.09 | 2854.3 | 0 |
| lfm2.5-thinking:1.2b | llm | look_then_person | L3 | 18 | 3 | 0 | 0.00 | 0.00 | 56.15 | 0.00 | 0.33 | 30989.88 | 30144.97 | 39289.16 | 2721.0 | 0 |
| lfm2.5-thinking:1.2b | llm | person_then_stop | L3 | 18 | 3 | 0 | 100.00 | 43.85 | 100.00 | 100.00 | 2.00 | 22084.26 | 23709.95 | 24921.84 | 4617.3 | 0 |
| lfm2.5-thinking:1.2b | llm | battery_and_look | L4 | 25 | 3 | 0 | 0.00 | 0.00 | 56.15 | 100.00 | 1.00 | 8657.63 | 7897.28 | 10304.47 | 7980.3 | 0 |
| lfm2.5-thinking:1.2b | llm | go_then_right | L4 | 25 | 3 | 0 | 100.00 | 43.85 | 100.00 | 100.00 | 2.00 | 31331.90 | 32350.98 | 33244.45 | 9087.7 | 0 |
| lfm2.5-thinking:1.2b | llm | look_backpack_left | L4 | 25 | 3 | 0 | 0.00 | 0.00 | 56.15 | 0.00 | 1.33 | 29875.61 | 26971.56 | 46289.07 | 7560.3 | 0 |
| lfm2.5-thinking:1.2b | llm | look_then_person | L4 | 25 | 3 | 0 | 33.33 | 6.15 | 79.23 | 33.33 | 1.00 | 24686.52 | 22002.99 | 35359.77 | 7325.3 | 0 |
| lfm2.5-thinking:1.2b | llm | person_then_stop | L4 | 25 | 3 | 0 | 33.33 | 6.15 | 79.23 | 66.67 | 1.67 | 24366.55 | 25082.82 | 28824.04 | 8714.0 | 0 |
| lfm2.5-thinking:1.2b | llm | battery_and_look | all | 36 | 3 | 0 | 0.00 | 0.00 | 56.15 | 100.00 | 1.00 | 8244.72 | 8254.57 | 8714.43 | 10682.7 | 0 |
| lfm2.5-thinking:1.2b | llm | go_then_right | all | 36 | 3 | 0 | 66.67 | 20.77 | 93.85 | 66.67 | 1.33 | 31415.53 | 29322.79 | 44381.78 | 9292.0 | 0 |
| lfm2.5-thinking:1.2b | llm | look_backpack_left | all | 36 | 3 | 0 | 0.00 | 0.00 | 56.15 | 0.00 | 1.33 | 25489.65 | 27300.82 | 34694.88 | 9610.7 | 0 |
| lfm2.5-thinking:1.2b | llm | look_then_person | all | 36 | 3 | 0 | 0.00 | 0.00 | 56.15 | 0.00 | 0.33 | 31958.64 | 27216.77 | 55641.60 | 7378.3 | 0 |
| lfm2.5-thinking:1.2b | llm | person_then_stop | all | 36 | 3 | 0 | 33.33 | 6.15 | 79.23 | 100.00 | 1.33 | 25613.35 | 27883.67 | 31218.43 | 11424.3 | 0 |
| nemotron-3-nano:4b | llm | battery_and_look | L1 | 5 | 2 | 1 | 50.00 | 9.45 | 90.55 | 100.00 | 1.50 | 13024.33 | 13024.33 | 15557.81 | 3409.5 | 1 |
| nemotron-3-nano:4b | llm | go_then_right | L1 | 5 | 2 | 1 | 50.00 | 9.45 | 90.55 | 50.00 | 2.50 | 30149.00 | 30149.00 | 35747.04 | 5581.0 | 1 |
| nemotron-3-nano:4b | llm | look_backpack_left | L1 | 5 | 2 | 1 | 50.00 | 9.45 | 90.55 | 100.00 | 4.00 | 133271.42 | 133271.42 | 226673.56 | 10937.0 | 1 |
| nemotron-3-nano:4b | llm | look_then_person | L1 | 5 | 3 | 0 | 66.67 | 20.77 | 93.85 | 100.00 | 3.00 | 38931.76 | 21907.21 | 77234.55 | 6732.0 | 0 |
| nemotron-3-nano:4b | llm | person_then_stop | L1 | 5 | 3 | 0 | 66.67 | 20.77 | 93.85 | 100.00 | 1.67 | 18003.78 | 16717.53 | 26525.39 | 3803.0 | 0 |
| nemotron-3-nano:4b | llm | battery_and_look | L2 | 10 | 1 | 2 | 0.00 | 0.00 | 79.35 | 100.00 | 1.00 | 11963.25 | 11963.25 | 11963.25 | 3139.0 | 2 |
| nemotron-3-nano:4b | llm | go_then_right | L2 | 10 | 3 | 0 | 66.67 | 20.77 | 93.85 | 100.00 | 1.67 | 17516.18 | 17660.90 | 20948.15 | 4547.7 | 0 |
| nemotron-3-nano:4b | llm | look_backpack_left | L2 | 10 | 1 | 2 | 0.00 | 0.00 | 79.35 | 100.00 | 2.00 | 32875.65 | 32875.65 | 32875.65 | 5669.0 | 2 |
| nemotron-3-nano:4b | llm | look_then_person | L2 | 10 | 3 | 0 | 33.33 | 6.15 | 79.23 | 100.00 | 2.67 | 53178.64 | 22518.33 | 122083.13 | 7802.3 | 0 |
| nemotron-3-nano:4b | llm | person_then_stop | L2 | 10 | 2 | 1 | 50.00 | 9.45 | 90.55 | 50.00 | 2.50 | 18486.67 | 18486.67 | 20538.50 | 6153.0 | 1 |
| nemotron-3-nano:4b | llm | battery_and_look | L3 | 18 | 3 | 0 | 0.00 | 0.00 | 56.15 | 100.00 | 1.00 | 11805.14 | 12250.74 | 13482.65 | 5103.3 | 0 |
| nemotron-3-nano:4b | llm | go_then_right | L3 | 18 | 2 | 1 | 50.00 | 9.45 | 90.55 | 50.00 | 3.50 | 99284.43 | 99284.43 | 155828.09 | 15787.5 | 1 |
| nemotron-3-nano:4b | llm | look_backpack_left | L3 | 18 | 2 | 1 | 0.00 | 0.00 | 65.76 | 100.00 | 2.50 | 52273.53 | 52273.53 | 70773.46 | 10330.5 | 1 |
| nemotron-3-nano:4b | llm | look_then_person | L3 | 18 | 3 | 0 | 100.00 | 43.85 | 100.00 | 100.00 | 2.00 | 31489.95 | 31293.11 | 41436.25 | 8414.3 | 0 |
| nemotron-3-nano:4b | llm | person_then_stop | L3 | 18 | 3 | 0 | 0.00 | 0.00 | 56.15 | 0.00 | 2.67 | 46966.32 | 39350.71 | 66683.56 | 10706.0 | 0 |
| nemotron-3-nano:4b | llm | battery_and_look | L4 | 25 | 3 | 0 | 0.00 | 0.00 | 56.15 | 100.00 | 1.00 | 15849.20 | 15437.92 | 17525.52 | 10468.3 | 0 |
| nemotron-3-nano:4b | llm | go_then_right | L4 | 25 | 2 | 1 | 50.00 | 9.45 | 90.55 | 50.00 | 3.00 | 79934.82 | 79934.82 | 116884.93 | 23517.5 | 1 |
| nemotron-3-nano:4b | llm | look_backpack_left | L4 | 25 | 3 | 0 | 33.33 | 6.15 | 79.23 | 100.00 | 3.67 | 110245.76 | 136063.78 | 149444.22 | 27638.0 | 0 |
| nemotron-3-nano:4b | llm | look_then_person | L4 | 25 | 3 | 0 | 100.00 | 43.85 | 100.00 | 100.00 | 2.00 | 29731.59 | 30695.12 | 35336.96 | 16157.7 | 0 |
| nemotron-3-nano:4b | llm | person_then_stop | L4 | 25 | 3 | 0 | 33.33 | 6.15 | 79.23 | 33.33 | 1.67 | 28744.68 | 31811.57 | 38632.27 | 14581.0 | 0 |
| nemotron-3-nano:4b | llm | battery_and_look | all | 36 | 2 | 1 | 0.00 | 0.00 | 65.76 | 0.00 | 2.00 | 70968.74 | 70968.74 | 102312.68 | 22326.5 | 1 |
| nemotron-3-nano:4b | llm | go_then_right | all | 36 | 0 | 3 |  |  |  |  |  |  |  |  |  | 3 |
| nemotron-3-nano:4b | llm | look_backpack_left | all | 36 | 3 | 0 | 33.33 | 6.15 | 79.23 | 100.00 | 2.33 | 40333.96 | 40563.39 | 46356.97 | 24356.3 | 0 |
| nemotron-3-nano:4b | llm | look_then_person | all | 36 | 3 | 0 | 33.33 | 6.15 | 79.23 | 100.00 | 2.67 | 82695.39 | 99077.25 | 108235.71 | 27103.0 | 0 |
| nemotron-3-nano:4b | llm | person_then_stop | all | 36 | 2 | 1 | 0.00 | 0.00 | 65.76 | 50.00 | 2.00 | 101858.53 | 101858.53 | 134455.73 | 22464.5 | 1 |
| qwen3.5:0.8b-bf16 | llm | battery_and_look | L1 | 5 | 3 | 0 | 100.00 | 43.85 | 100.00 | 100.00 | 2.00 | 22354.36 | 22707.07 | 24083.43 | 2300.7 | 0 |
| qwen3.5:0.8b-bf16 | llm | go_then_right | L1 | 5 | 3 | 0 | 33.33 | 6.15 | 79.23 | 66.67 | 2.67 | 26759.88 | 26730.04 | 30153.58 | 4281.3 | 0 |
| qwen3.5:0.8b-bf16 | llm | look_backpack_left | L1 | 5 | 3 | 0 | 100.00 | 43.85 | 100.00 | 100.00 | 3.00 | 33617.06 | 33746.42 | 35939.49 | 5425.3 | 0 |
| qwen3.5:0.8b-bf16 | llm | look_then_person | L1 | 5 | 3 | 0 | 66.67 | 20.77 | 93.85 | 100.00 | 2.33 | 35220.65 | 29091.20 | 55167.11 | 3928.7 | 0 |
| qwen3.5:0.8b-bf16 | llm | person_then_stop | L1 | 5 | 3 | 0 | 100.00 | 43.85 | 100.00 | 100.00 | 2.00 | 25151.19 | 25827.92 | 35933.51 | 3751.7 | 0 |
| qwen3.5:0.8b-bf16 | llm | battery_and_look | L2 | 10 | 3 | 0 | 100.00 | 43.85 | 100.00 | 100.00 | 2.00 | 19861.84 | 20590.09 | 20731.54 | 2801.3 | 0 |
| qwen3.5:0.8b-bf16 | llm | go_then_right | L2 | 10 | 2 | 1 | 0.00 | 0.00 | 65.76 | 0.00 | 3.00 | 57678.56 | 57678.56 | 67664.58 | 7025.0 | 1 |
| qwen3.5:0.8b-bf16 | llm | look_backpack_left | L2 | 10 | 3 | 0 | 33.33 | 6.15 | 79.23 | 100.00 | 3.67 | 54418.88 | 53516.05 | 74015.09 | 7762.7 | 0 |
| qwen3.5:0.8b-bf16 | llm | look_then_person | L2 | 10 | 3 | 0 | 100.00 | 43.85 | 100.00 | 100.00 | 2.00 | 28096.49 | 26852.98 | 34750.77 | 4643.7 | 0 |
| qwen3.5:0.8b-bf16 | llm | person_then_stop | L2 | 10 | 3 | 0 | 66.67 | 20.77 | 93.85 | 66.67 | 2.33 | 21367.27 | 22329.06 | 24403.19 | 4939.3 | 0 |
| qwen3.5:0.8b-bf16 | llm | battery_and_look | L3 | 18 | 3 | 0 | 100.00 | 43.85 | 100.00 | 100.00 | 2.00 | 22416.18 | 23741.99 | 25590.90 | 4351.7 | 0 |
| qwen3.5:0.8b-bf16 | llm | go_then_right | L3 | 18 | 2 | 1 | 50.00 | 9.45 | 90.55 | 50.00 | 2.50 | 33736.37 | 33736.37 | 36157.34 | 8300.5 | 1 |
| qwen3.5:0.8b-bf16 | llm | look_backpack_left | L3 | 18 | 3 | 0 | 33.33 | 6.15 | 79.23 | 100.00 | 4.00 | 44672.93 | 52839.47 | 54509.25 | 11371.7 | 0 |
| qwen3.5:0.8b-bf16 | llm | look_then_person | L3 | 18 | 3 | 0 | 66.67 | 20.77 | 93.85 | 100.00 | 2.33 | 37671.23 | 35915.67 | 44876.49 | 7035.7 | 0 |
| qwen3.5:0.8b-bf16 | llm | person_then_stop | L3 | 18 | 2 | 1 | 0.00 | 0.00 | 65.76 | 0.00 | 3.00 | 34735.06 | 34735.06 | 39516.24 | 9570.5 | 1 |
| qwen3.5:0.8b-bf16 | llm | battery_and_look | L4 | 25 | 3 | 0 | 100.00 | 43.85 | 100.00 | 100.00 | 2.00 | 22877.62 | 23810.61 | 25537.46 | 9518.3 | 0 |
| qwen3.5:0.8b-bf16 | llm | go_then_right | L4 | 25 | 3 | 0 | 0.00 | 0.00 | 56.15 | 0.00 | 3.67 | 75450.17 | 51223.80 | 145049.20 | 21492.0 | 0 |
| qwen3.5:0.8b-bf16 | llm | look_backpack_left | L4 | 25 | 3 | 0 | 66.67 | 20.77 | 93.85 | 100.00 | 3.00 | 33234.40 | 32556.93 | 43265.85 | 17036.7 | 0 |
| qwen3.5:0.8b-bf16 | llm | look_then_person | L4 | 25 | 3 | 0 | 66.67 | 20.77 | 93.85 | 100.00 | 2.33 | 29567.93 | 30786.43 | 34295.57 | 13941.7 | 0 |
| qwen3.5:0.8b-bf16 | llm | person_then_stop | L4 | 25 | 3 | 0 | 33.33 | 6.15 | 79.23 | 66.67 | 2.67 | 30335.98 | 24131.09 | 47656.17 | 15707.7 | 0 |
| qwen3.5:0.8b-bf16 | llm | battery_and_look | all | 36 | 3 | 0 | 100.00 | 43.85 | 100.00 | 100.00 | 2.00 | 27393.63 | 25566.32 | 31602.30 | 12813.3 | 0 |
| qwen3.5:0.8b-bf16 | llm | go_then_right | all | 36 | 3 | 0 | 0.00 | 0.00 | 56.15 | 66.67 | 2.33 | 44749.74 | 45035.75 | 70954.01 | 19090.7 | 0 |
| qwen3.5:0.8b-bf16 | llm | look_backpack_left | all | 36 | 3 | 0 | 33.33 | 6.15 | 79.23 | 100.00 | 3.67 | 41871.20 | 38276.38 | 56631.46 | 26658.7 | 0 |
| qwen3.5:0.8b-bf16 | llm | look_then_person | all | 36 | 2 | 1 | 100.00 | 34.24 | 100.00 | 100.00 | 2.00 | 34622.41 | 34622.41 | 40937.14 | 16610.0 | 1 |
| qwen3.5:0.8b-bf16 | llm | person_then_stop | all | 36 | 3 | 0 | 0.00 | 0.00 | 56.15 | 0.00 | 3.67 | 49871.92 | 43488.57 | 68006.90 | 27201.7 | 0 |
| qwen3.5:2b-q8_0 | llm | battery_and_look | L1 | 5 | 3 | 0 | 100.00 | 43.85 | 100.00 | 100.00 | 2.00 | 17094.71 | 16666.67 | 18446.69 | 2655.3 | 0 |
| qwen3.5:2b-q8_0 | llm | go_then_right | L1 | 5 | 3 | 0 | 100.00 | 43.85 | 100.00 | 100.00 | 2.00 | 16453.57 | 16386.45 | 17199.77 | 3503.0 | 0 |
| qwen3.5:2b-q8_0 | llm | look_backpack_left | L1 | 5 | 3 | 0 | 100.00 | 43.85 | 100.00 | 100.00 | 3.00 | 24129.49 | 24688.08 | 28937.70 | 4192.0 | 0 |
| qwen3.5:2b-q8_0 | llm | look_then_person | L1 | 5 | 3 | 0 | 100.00 | 43.85 | 100.00 | 100.00 | 2.00 | 19343.32 | 19888.64 | 21597.97 | 3585.7 | 0 |
| qwen3.5:2b-q8_0 | llm | person_then_stop | L1 | 5 | 3 | 0 | 100.00 | 43.85 | 100.00 | 100.00 | 2.00 | 15795.24 | 16103.97 | 17415.50 | 3568.0 | 0 |
| qwen3.5:2b-q8_0 | llm | battery_and_look | L2 | 10 | 2 | 1 | 50.00 | 9.45 | 90.55 | 100.00 | 1.50 | 14352.17 | 14352.17 | 19097.56 | 2744.5 | 1 |
| qwen3.5:2b-q8_0 | llm | go_then_right | L2 | 10 | 3 | 0 | 100.00 | 43.85 | 100.00 | 100.00 | 2.00 | 19307.33 | 16485.42 | 27660.23 | 3899.7 | 0 |
| qwen3.5:2b-q8_0 | llm | look_backpack_left | L2 | 10 | 3 | 0 | 100.00 | 43.85 | 100.00 | 100.00 | 3.00 | 34040.08 | 29456.26 | 44603.26 | 6382.7 | 0 |
| qwen3.5:2b-q8_0 | llm | look_then_person | L2 | 10 | 2 | 1 | 100.00 | 34.24 | 100.00 | 100.00 | 2.00 | 22718.47 | 22718.47 | 24535.03 | 4449.0 | 1 |
| qwen3.5:2b-q8_0 | llm | person_then_stop | L2 | 10 | 3 | 0 | 100.00 | 43.85 | 100.00 | 100.00 | 2.00 | 15915.75 | 15893.65 | 19235.45 | 4299.7 | 0 |
| qwen3.5:2b-q8_0 | llm | battery_and_look | L3 | 18 | 3 | 0 | 33.33 | 6.15 | 79.23 | 100.00 | 1.33 | 15094.82 | 12878.58 | 21283.73 | 4223.7 | 0 |
| qwen3.5:2b-q8_0 | llm | go_then_right | L3 | 18 | 3 | 0 | 66.67 | 20.77 | 93.85 | 66.67 | 2.67 | 29434.44 | 32473.34 | 34840.68 | 7935.7 | 0 |
| qwen3.5:2b-q8_0 | llm | look_backpack_left | L3 | 18 | 3 | 0 | 100.00 | 43.85 | 100.00 | 100.00 | 3.00 | 25735.62 | 26141.16 | 26469.96 | 9226.0 | 0 |
| qwen3.5:2b-q8_0 | llm | look_then_person | L3 | 18 | 3 | 0 | 100.00 | 43.85 | 100.00 | 100.00 | 2.00 | 26038.24 | 24558.28 | 29212.94 | 6741.7 | 0 |
| qwen3.5:2b-q8_0 | llm | person_then_stop | L3 | 18 | 3 | 0 | 100.00 | 43.85 | 100.00 | 100.00 | 2.00 | 32932.48 | 28420.58 | 51763.94 | 6913.0 | 0 |
| qwen3.5:2b-q8_0 | llm | battery_and_look | L4 | 25 | 3 | 0 | 0.00 | 0.00 | 56.15 | 100.00 | 1.00 | 12377.14 | 11309.72 | 14821.86 | 7978.7 | 0 |
| qwen3.5:2b-q8_0 | llm | go_then_right | L4 | 25 | 2 | 1 | 50.00 | 9.45 | 90.55 | 100.00 | 2.50 | 45908.32 | 45908.32 | 64640.85 | 15479.5 | 1 |
| qwen3.5:2b-q8_0 | llm | look_backpack_left | L4 | 25 | 3 | 0 | 100.00 | 43.85 | 100.00 | 100.00 | 3.00 | 33404.29 | 35996.32 | 36499.67 | 17105.3 | 0 |
| qwen3.5:2b-q8_0 | llm | look_then_person | L4 | 25 | 3 | 0 | 66.67 | 20.77 | 93.85 | 100.00 | 2.33 | 29917.68 | 24830.97 | 40824.17 | 14140.0 | 0 |
| qwen3.5:2b-q8_0 | llm | person_then_stop | L4 | 25 | 2 | 1 | 100.00 | 34.24 | 100.00 | 100.00 | 2.00 | 35498.82 | 35498.82 | 50203.20 | 12837.0 | 1 |
| qwen3.5:2b-q8_0 | llm | battery_and_look | all | 36 | 3 | 0 | 0.00 | 0.00 | 56.15 | 100.00 | 1.00 | 13256.88 | 13138.94 | 13558.80 | 10780.3 | 0 |
| qwen3.5:2b-q8_0 | llm | go_then_right | all | 36 | 3 | 0 | 100.00 | 43.85 | 100.00 | 100.00 | 2.00 | 30979.48 | 23690.50 | 46029.08 | 16767.3 | 0 |
| qwen3.5:2b-q8_0 | llm | look_backpack_left | all | 36 | 3 | 0 | 100.00 | 43.85 | 100.00 | 100.00 | 3.00 | 34083.67 | 35768.60 | 36742.93 | 22568.0 | 0 |
| qwen3.5:2b-q8_0 | llm | look_then_person | all | 36 | 2 | 1 | 100.00 | 34.24 | 100.00 | 100.00 | 2.00 | 24198.40 | 24198.40 | 25269.63 | 16553.5 | 1 |
| qwen3.5:2b-q8_0 | llm | person_then_stop | all | 36 | 3 | 0 | 100.00 | 43.85 | 100.00 | 100.00 | 2.00 | 31221.65 | 28957.69 | 38753.45 | 16841.0 | 0 |
| qwen3.5:4b-q4_K_M | llm | battery_and_look | L1 | 5 | 2 | 1 | 0.00 | 0.00 | 65.76 | 100.00 | 1.00 | 16746.32 | 16746.32 | 18797.48 | 2155.0 | 1 |
| qwen3.5:4b-q4_K_M | llm | go_then_right | L1 | 5 | 3 | 0 | 100.00 | 43.85 | 100.00 | 100.00 | 2.00 | 37379.08 | 29944.97 | 56864.66 | 3668.7 | 0 |
| qwen3.5:4b-q4_K_M | llm | look_backpack_left | L1 | 5 | 3 | 0 | 100.00 | 43.85 | 100.00 | 100.00 | 3.00 | 36057.10 | 33702.56 | 42868.82 | 5167.0 | 0 |
| qwen3.5:4b-q4_K_M | llm | look_then_person | L1 | 5 | 3 | 0 | 100.00 | 43.85 | 100.00 | 100.00 | 2.00 | 30759.73 | 34192.16 | 35214.31 | 3631.7 | 0 |
| qwen3.5:4b-q4_K_M | llm | person_then_stop | L1 | 5 | 2 | 1 | 50.00 | 9.45 | 90.55 | 100.00 | 1.50 | 23287.86 | 23287.86 | 25341.02 | 2849.0 | 1 |
| qwen3.5:4b-q4_K_M | llm | battery_and_look | L2 | 10 | 2 | 1 | 0.00 | 0.00 | 65.76 | 100.00 | 1.00 | 14511.12 | 14511.12 | 15155.43 | 2656.0 | 1 |
| qwen3.5:4b-q4_K_M | llm | go_then_right | L2 | 10 | 2 | 1 | 100.00 | 34.24 | 100.00 | 100.00 | 2.00 | 23360.52 | 23360.52 | 23826.26 | 4302.0 | 1 |
| qwen3.5:4b-q4_K_M | llm | look_backpack_left | L2 | 10 | 3 | 0 | 100.00 | 43.85 | 100.00 | 100.00 | 3.00 | 35634.20 | 36419.49 | 37450.64 | 6162.7 | 0 |
| qwen3.5:4b-q4_K_M | llm | look_then_person | L2 | 10 | 2 | 1 | 50.00 | 9.45 | 90.55 | 100.00 | 1.50 | 22173.71 | 22173.71 | 25743.22 | 3542.5 | 1 |
| qwen3.5:4b-q4_K_M | llm | person_then_stop | L2 | 10 | 1 | 2 | 0.00 | 0.00 | 79.35 | 0.00 | 3.00 | 41448.09 | 41448.09 | 41448.09 | 6285.0 | 2 |
| qwen3.5:4b-q4_K_M | llm | battery_and_look | L3 | 18 | 3 | 0 | 0.00 | 0.00 | 56.15 | 100.00 | 1.00 | 19498.47 | 18929.65 | 21356.04 | 4207.7 | 0 |
| qwen3.5:4b-q4_K_M | llm | go_then_right | L3 | 18 | 3 | 0 | 100.00 | 43.85 | 100.00 | 100.00 | 2.00 | 40058.30 | 39080.96 | 47374.79 | 6724.7 | 0 |
| qwen3.5:4b-q4_K_M | llm | look_backpack_left | L3 | 18 | 1 | 2 | 100.00 | 20.65 | 100.00 | 100.00 | 3.00 | 44454.25 | 44454.25 | 44454.25 | 9379.0 | 2 |
| qwen3.5:4b-q4_K_M | llm | look_then_person | L3 | 18 | 2 | 1 | 100.00 | 34.24 | 100.00 | 100.00 | 2.00 | 33770.19 | 33770.19 | 35875.64 | 6672.5 | 1 |
| qwen3.5:4b-q4_K_M | llm | person_then_stop | L3 | 18 | 2 | 1 | 50.00 | 9.45 | 90.55 | 100.00 | 1.50 | 49257.74 | 49257.74 | 53942.63 | 4331.0 | 1 |
| qwen3.5:4b-q4_K_M | llm | battery_and_look | L4 | 25 | 1 | 2 | 0.00 | 0.00 | 79.35 | 100.00 | 1.00 | 24774.11 | 24774.11 | 24774.11 | 8033.0 | 2 |
| qwen3.5:4b-q4_K_M | llm | go_then_right | L4 | 25 | 2 | 1 | 100.00 | 34.24 | 100.00 | 100.00 | 2.00 | 42025.29 | 42025.29 | 46906.14 | 12427.0 | 1 |
| qwen3.5:4b-q4_K_M | llm | look_backpack_left | L4 | 25 | 2 | 1 | 100.00 | 34.24 | 100.00 | 100.00 | 3.00 | 44058.63 | 44058.63 | 46808.37 | 16787.5 | 1 |
| qwen3.5:4b-q4_K_M | llm | look_then_person | L4 | 25 | 3 | 0 | 100.00 | 43.85 | 100.00 | 100.00 | 2.00 | 40479.70 | 38201.15 | 46886.41 | 12412.3 | 0 |
| qwen3.5:4b-q4_K_M | llm | person_then_stop | L4 | 25 | 2 | 1 | 100.00 | 34.24 | 100.00 | 100.00 | 2.00 | 43930.15 | 43930.15 | 56800.45 | 12355.0 | 1 |
| qwen3.5:4b-q4_K_M | llm | battery_and_look | all | 36 | 1 | 2 | 0.00 | 0.00 | 79.35 | 100.00 | 1.00 | 23194.06 | 23194.06 | 23194.06 | 10789.0 | 2 |
| qwen3.5:4b-q4_K_M | llm | go_then_right | all | 36 | 3 | 0 | 100.00 | 43.85 | 100.00 | 100.00 | 2.00 | 60023.73 | 69208.35 | 73409.99 | 16839.0 | 0 |
| qwen3.5:4b-q4_K_M | llm | look_backpack_left | all | 36 | 1 | 2 | 100.00 | 20.65 | 100.00 | 100.00 | 3.00 | 45278.97 | 45278.97 | 45278.97 | 22267.0 | 2 |
| qwen3.5:4b-q4_K_M | llm | look_then_person | all | 36 | 3 | 0 | 100.00 | 43.85 | 100.00 | 100.00 | 2.00 | 43064.32 | 42118.62 | 47169.37 | 16615.3 | 0 |
| qwen3.5:4b-q4_K_M | llm | person_then_stop | all | 36 | 2 | 1 | 100.00 | 34.24 | 100.00 | 100.00 | 2.00 | 38992.12 | 38992.12 | 41507.25 | 16580.5 | 1 |
| tev1:0.8b-bf16 | s1 | battery_and_look | L1 | 5 | 3 | 0 | 0.00 | 0.00 | 56.15 | 100.00 | 3.00 | 1223.34 | 969.07 | 1761.77 | 1852.0 | 0 |
| tev1:0.8b-bf16 | s1 | go_then_right | L1 | 5 | 3 | 0 | 0.00 | 0.00 | 56.15 | 0.00 | 0.33 | 511.77 | 360.53 | 815.01 | 652.7 | 0 |
| tev1:0.8b-bf16 | s1 | look_backpack_left | L1 | 5 | 3 | 0 | 0.00 | 0.00 | 56.15 | 0.00 | 0.00 | 357.22 | 352.00 | 371.98 | 452.0 | 0 |
| tev1:0.8b-bf16 | s1 | look_then_person | L1 | 5 | 3 | 0 | 0.00 | 0.00 | 56.15 | 0.00 | 0.00 | 367.53 | 357.92 | 391.58 | 449.0 | 0 |
| tev1:0.8b-bf16 | s1 | person_then_stop | L1 | 5 | 3 | 0 | 33.33 | 6.15 | 79.23 | 33.33 | 0.67 | 650.59 | 368.70 | 1230.50 | 867.3 | 0 |
| tev1:0.8b-bf16 | s1 | battery_and_look | L2 | 10 | 3 | 0 | 0.00 | 0.00 | 56.15 | 100.00 | 5.00 | 2420.55 | 2406.14 | 2475.28 | 3826.0 | 0 |
| tev1:0.8b-bf16 | s1 | go_then_right | L2 | 10 | 3 | 0 | 0.00 | 0.00 | 56.15 | 0.00 | 1.67 | 1416.76 | 1610.44 | 2159.99 | 2036.7 | 0 |
| tev1:0.8b-bf16 | s1 | look_backpack_left | L2 | 10 | 3 | 0 | 0.00 | 0.00 | 56.15 | 0.00 | 2.33 | 1858.89 | 1688.38 | 2234.18 | 2728.3 | 0 |
| tev1:0.8b-bf16 | s1 | look_then_person | L2 | 10 | 3 | 0 | 0.00 | 0.00 | 56.15 | 66.67 | 3.33 | 1753.19 | 2393.36 | 2404.53 | 2764.7 | 0 |
| tev1:0.8b-bf16 | s1 | person_then_stop | L2 | 10 | 3 | 0 | 0.00 | 0.00 | 56.15 | 33.33 | 0.33 | 711.40 | 480.93 | 1175.44 | 936.3 | 0 |
| tev1:0.8b-bf16 | s1 | battery_and_look | L3 | 18 | 3 | 0 | 0.00 | 0.00 | 56.15 | 100.00 | 5.00 | 3352.30 | 3321.44 | 3436.95 | 5986.0 | 0 |
| tev1:0.8b-bf16 | s1 | go_then_right | L3 | 18 | 3 | 0 | 0.00 | 0.00 | 56.15 | 0.00 | 2.67 | 2582.04 | 2814.21 | 3545.33 | 4260.0 | 0 |
| tev1:0.8b-bf16 | s1 | look_backpack_left | L3 | 18 | 3 | 0 | 0.00 | 0.00 | 56.15 | 0.00 | 1.33 | 1633.11 | 2085.43 | 2147.26 | 2673.0 | 0 |
| tev1:0.8b-bf16 | s1 | look_then_person | L3 | 18 | 3 | 0 | 0.00 | 0.00 | 56.15 | 0.00 | 0.00 | 666.03 | 667.42 | 668.97 | 978.0 | 0 |
| tev1:0.8b-bf16 | s1 | person_then_stop | L3 | 18 | 3 | 0 | 33.33 | 6.15 | 79.23 | 66.67 | 1.00 | 1367.80 | 1443.10 | 1978.17 | 2191.3 | 0 |
| tev1:0.8b-bf16 | s1 | battery_and_look | L4 | 25 | 3 | 0 | 0.00 | 0.00 | 56.15 | 100.00 | 5.00 | 5684.59 | 5690.96 | 5730.05 | 10660.0 | 0 |
| tev1:0.8b-bf16 | s1 | go_then_right | L4 | 25 | 3 | 0 | 0.00 | 0.00 | 56.15 | 0.00 | 4.00 | 5707.85 | 6843.24 | 7012.19 | 10232.0 | 0 |
| tev1:0.8b-bf16 | s1 | look_backpack_left | L4 | 25 | 3 | 0 | 0.00 | 0.00 | 56.15 | 0.00 | 3.00 | 4148.71 | 3314.81 | 5952.33 | 7529.3 | 0 |
| tev1:0.8b-bf16 | s1 | look_then_person | L4 | 25 | 3 | 0 | 0.00 | 0.00 | 56.15 | 66.67 | 2.00 | 2913.90 | 1963.57 | 5717.98 | 5318.3 | 0 |
| tev1:0.8b-bf16 | s1 | person_then_stop | L4 | 25 | 3 | 0 | 66.67 | 20.77 | 93.85 | 100.00 | 3.00 | 4427.89 | 3177.56 | 6943.69 | 7945.0 | 0 |
| tev1:0.8b-bf16 | s1 | battery_and_look | all | 36 | 3 | 0 | 0.00 | 0.00 | 56.15 | 66.67 | 5.00 | 7667.42 | 7641.68 | 7733.30 | 14711.0 | 0 |
| tev1:0.8b-bf16 | s1 | go_then_right | all | 36 | 3 | 0 | 0.00 | 0.00 | 56.15 | 33.33 | 5.00 | 8358.28 | 8439.11 | 8954.49 | 15766.0 | 0 |
| tev1:0.8b-bf16 | s1 | look_backpack_left | all | 36 | 3 | 0 | 0.00 | 0.00 | 56.15 | 0.00 | 5.00 | 8149.74 | 8014.27 | 8763.31 | 15513.7 | 0 |
| tev1:0.8b-bf16 | s1 | look_then_person | all | 36 | 3 | 0 | 0.00 | 0.00 | 56.15 | 0.00 | 5.00 | 7615.69 | 7607.90 | 7631.67 | 14723.0 | 0 |
| tev1:0.8b-bf16 | s1 | person_then_stop | all | 36 | 3 | 0 | 0.00 | 0.00 | 56.15 | 33.33 | 5.00 | 8317.86 | 8502.44 | 8532.47 | 15582.3 | 0 |
| tev1:4b-q4_K_M | s1 | battery_and_look | L1 | 5 | 3 | 0 | 0.00 | 0.00 | 56.15 | 100.00 | 1.00 | 3070.91 | 3080.96 | 3100.80 | 906.0 | 0 |
| tev1:4b-q4_K_M | s1 | go_then_right | L1 | 5 | 3 | 0 | 100.00 | 43.85 | 100.00 | 100.00 | 2.00 | 6453.80 | 6561.54 | 6603.97 | 1900.0 | 0 |
| tev1:4b-q4_K_M | s1 | look_backpack_left | L1 | 5 | 3 | 0 | 0.00 | 0.00 | 56.15 | 0.00 | 2.00 | 6523.30 | 6521.17 | 6530.70 | 1930.0 | 0 |
| tev1:4b-q4_K_M | s1 | look_then_person | L1 | 5 | 3 | 0 | 0.00 | 0.00 | 56.15 | 0.00 | 1.00 | 4305.52 | 4297.04 | 4354.65 | 1255.0 | 0 |
| tev1:4b-q4_K_M | s1 | person_then_stop | L1 | 5 | 3 | 0 | 100.00 | 43.85 | 100.00 | 100.00 | 2.00 | 5637.25 | 5651.73 | 5655.71 | 1712.0 | 0 |
| tev1:4b-q4_K_M | s1 | battery_and_look | L2 | 10 | 3 | 0 | 0.00 | 0.00 | 56.15 | 100.00 | 1.33 | 5001.95 | 4371.36 | 6320.29 | 1455.7 | 0 |
| tev1:4b-q4_K_M | s1 | go_then_right | L2 | 10 | 3 | 0 | 100.00 | 43.85 | 100.00 | 100.00 | 2.00 | 8235.60 | 8404.08 | 8410.12 | 2407.0 | 0 |
| tev1:4b-q4_K_M | s1 | look_backpack_left | L2 | 10 | 3 | 0 | 0.00 | 0.00 | 56.15 | 0.00 | 2.00 | 8495.88 | 8549.94 | 8603.34 | 2437.0 | 0 |
| tev1:4b-q4_K_M | s1 | look_then_person | L2 | 10 | 3 | 0 | 33.33 | 6.15 | 79.23 | 33.33 | 1.67 | 6839.81 | 7481.86 | 7521.51 | 2023.7 | 0 |
| tev1:4b-q4_K_M | s1 | person_then_stop | L2 | 10 | 3 | 0 | 100.00 | 43.85 | 100.00 | 100.00 | 2.00 | 7382.14 | 7317.89 | 7642.16 | 2219.0 | 0 |
| tev1:4b-q4_K_M | s1 | battery_and_look | L3 | 18 | 3 | 0 | 0.00 | 0.00 | 56.15 | 100.00 | 2.00 | 9126.37 | 9052.50 | 9337.30 | 2959.0 | 0 |
| tev1:4b-q4_K_M | s1 | go_then_right | L3 | 18 | 3 | 0 | 100.00 | 43.85 | 100.00 | 100.00 | 2.00 | 10989.14 | 11015.38 | 11060.73 | 3487.0 | 0 |
| tev1:4b-q4_K_M | s1 | look_backpack_left | L3 | 18 | 3 | 0 | 0.00 | 0.00 | 56.15 | 0.00 | 2.00 | 10927.86 | 10878.43 | 11057.74 | 3517.0 | 0 |
| tev1:4b-q4_K_M | s1 | look_then_person | L3 | 18 | 3 | 0 | 100.00 | 43.85 | 100.00 | 100.00 | 2.00 | 10275.58 | 10311.12 | 10311.90 | 3322.0 | 0 |
| tev1:4b-q4_K_M | s1 | person_then_stop | L3 | 18 | 3 | 0 | 100.00 | 43.85 | 100.00 | 100.00 | 2.00 | 10184.09 | 10080.58 | 10391.80 | 3299.0 | 0 |
| tev1:4b-q4_K_M | s1 | battery_and_look | L4 | 25 | 3 | 0 | 0.00 | 0.00 | 56.15 | 100.00 | 1.67 | 14383.88 | 15913.82 | 16189.42 | 4704.7 | 0 |
| tev1:4b-q4_K_M | s1 | go_then_right | L4 | 25 | 3 | 0 | 33.33 | 6.15 | 79.23 | 33.33 | 2.67 | 21792.91 | 23592.42 | 23924.77 | 7155.3 | 0 |
| tev1:4b-q4_K_M | s1 | look_backpack_left | L4 | 25 | 3 | 0 | 0.00 | 0.00 | 56.15 | 0.00 | 2.00 | 17816.45 | 17766.71 | 18089.85 | 5854.0 | 0 |
| tev1:4b-q4_K_M | s1 | look_then_person | L4 | 25 | 3 | 0 | 33.33 | 6.15 | 79.23 | 33.33 | 1.33 | 13520.20 | 11941.55 | 16971.72 | 4467.0 | 0 |
| tev1:4b-q4_K_M | s1 | person_then_stop | L4 | 25 | 3 | 0 | 100.00 | 43.85 | 100.00 | 100.00 | 2.00 | 16913.46 | 16823.32 | 17119.51 | 5636.0 | 0 |
| tev1:4b-q4_K_M | s1 | battery_and_look | all | 36 | 3 | 0 | 0.00 | 0.00 | 56.15 | 100.00 | 2.00 | 21463.65 | 21530.30 | 21667.65 | 7324.0 | 0 |
| tev1:4b-q4_K_M | s1 | go_then_right | all | 36 | 3 | 0 | 66.67 | 20.77 | 93.85 | 66.67 | 2.33 | 26064.32 | 23458.47 | 31345.08 | 8743.0 | 0 |
| tev1:4b-q4_K_M | s1 | look_backpack_left | all | 36 | 3 | 0 | 0.00 | 0.00 | 56.15 | 0.00 | 2.00 | 23496.61 | 23550.65 | 23712.79 | 7882.0 | 0 |
| tev1:4b-q4_K_M | s1 | look_then_person | all | 36 | 3 | 0 | 66.67 | 20.77 | 93.85 | 66.67 | 2.00 | 22800.07 | 22829.76 | 22984.17 | 7685.0 | 0 |
| tev1:4b-q4_K_M | s1 | person_then_stop | all | 36 | 3 | 0 | 66.67 | 20.77 | 93.85 | 66.67 | 1.67 | 19612.51 | 22145.42 | 22670.98 | 6732.3 | 0 |

## Tools chosen

The plans made, per query: `a>b` is a, then b; `(none)` is no tool at all.

| model | backend | tool_order | query | expected_tool | selected_tool | count | percentage |
| --- | --- | --- | --- | --- | --- | --- | --- |
| granite4:350m | llm | shuffle | battery_and_look | get_battery_state>look_around | get_battery_state | 2 | 66.67 |
| granite4:350m | llm | shuffle | battery_and_look | get_battery_state>look_around | get_battery_state>look_around | 1 | 33.33 |
| granite4:350m | llm | shuffle | go_then_right | go_to_detected_object>move_robot | go_to_detected_object>look_around | 1 | 33.33 |
| granite4:350m | llm | shuffle | go_then_right | go_to_detected_object>move_robot | look_around>move_robot | 1 | 33.33 |
| granite4:350m | llm | shuffle | go_then_right | go_to_detected_object>move_robot | move_robot>go_to_detected_object | 1 | 33.33 |
| granite4:350m | llm | shuffle | look_backpack_left | look_around>go_to_detected_object>move_robot | get_battery_state>move_robot>go_to_detected_object | 1 | 33.33 |
| granite4:350m | llm | shuffle | look_backpack_left | look_around>go_to_detected_object>move_robot | get_battery_state>go_to_detected_object>stop_robot | 1 | 33.33 |
| granite4:350m | llm | shuffle | look_backpack_left | look_around>go_to_detected_object>move_robot | look_around>go_to_detected_object>stop_robot | 1 | 33.33 |
| granite4:350m | llm | shuffle | look_then_person | look_around>go_to_detected_object | look_around>go_to_detected_object | 2 | 66.67 |
| granite4:350m | llm | shuffle | look_then_person | look_around>go_to_detected_object | look_around>move_robot | 1 | 33.33 |
| granite4:350m | llm | shuffle | person_then_stop | go_to_detected_object>stop_robot | look_around>move_robot | 1 | 33.33 |
| granite4:350m | llm | shuffle | person_then_stop | go_to_detected_object>stop_robot | go_to_detected_object>stop_robot | 1 | 33.33 |
| granite4:350m | llm | shuffle | person_then_stop | go_to_detected_object>stop_robot | move_robot>go_to_detected_object | 1 | 33.33 |
| granite4:350m | llm | shuffle | battery_and_look | get_battery_state>look_around | get_battery_state | 3 | 100.00 |
| granite4:350m | llm | shuffle | go_then_right | go_to_detected_object>move_robot | go_to_detected_object>move_robot | 2 | 66.67 |
| granite4:350m | llm | shuffle | go_then_right | go_to_detected_object>move_robot | go_to_detected_object>go_to_detected_object>stop_robot | 1 | 33.33 |
| granite4:350m | llm | shuffle | look_backpack_left | look_around>go_to_detected_object>move_robot | detect_ros_version>get_nodes>go_to_detected_object>move_robot | 1 | 33.33 |
| granite4:350m | llm | shuffle | look_backpack_left | look_around>go_to_detected_object>move_robot | get_nodes>get_actions>get_nodes>get_actions>go_to_detected_object | 1 | 33.33 |
| granite4:350m | llm | shuffle | look_backpack_left | look_around>go_to_detected_object>move_robot | look_around>go_to_detected_object>move_robot | 1 | 33.33 |
| granite4:350m | llm | shuffle | look_then_person | look_around>go_to_detected_object | get_actions>go_to_detected_object | 1 | 33.33 |
| granite4:350m | llm | shuffle | look_then_person | look_around>go_to_detected_object | get_nodes>get_actions>get_actions>get_topics>get_nodes | 1 | 33.33 |
| granite4:350m | llm | shuffle | look_then_person | look_around>go_to_detected_object | get_nodes>go_to_detected_object | 1 | 33.33 |
| granite4:350m | llm | shuffle | person_then_stop | go_to_detected_object>stop_robot | move_robot>go_to_detected_object | 1 | 33.33 |
| granite4:350m | llm | shuffle | person_then_stop | go_to_detected_object>stop_robot | move_robot>stop_robot | 1 | 33.33 |
| granite4:350m | llm | shuffle | person_then_stop | go_to_detected_object>stop_robot | go_to_detected_object>stop_robot | 1 | 33.33 |
| granite4:350m | llm | shuffle | battery_and_look | get_battery_state>look_around | get_battery_state | 3 | 100.00 |
| granite4:350m | llm | shuffle | go_then_right | go_to_detected_object>move_robot | go_to_detected_object>move_robot | 2 | 66.67 |
| granite4:350m | llm | shuffle | go_then_right | go_to_detected_object>move_robot | go_to_detected_object | 1 | 33.33 |
| granite4:350m | llm | shuffle | look_backpack_left | look_around>go_to_detected_object>move_robot | get_message_details>go_to_detected_object>move_robot | 1 | 33.33 |
| granite4:350m | llm | shuffle | look_backpack_left | look_around>go_to_detected_object>move_robot | look_around>go_to_detected_object>move_robot | 1 | 33.33 |
| granite4:350m | llm | shuffle | look_backpack_left | look_around>go_to_detected_object>move_robot | get_topic_details>move_robot | 1 | 33.33 |
| granite4:350m | llm | shuffle | look_then_person | look_around>go_to_detected_object | get_node_details>go_to_detected_object | 2 | 66.67 |
| granite4:350m | llm | shuffle | look_then_person | look_around>go_to_detected_object | look_around>go_to_detected_object | 1 | 33.33 |
| granite4:350m | llm | shuffle | person_then_stop | go_to_detected_object>stop_robot | go_to_detected_object>stop_robot | 2 | 66.67 |
| granite4:350m | llm | shuffle | person_then_stop | go_to_detected_object>stop_robot | go_to_detected_object | 1 | 33.33 |
| granite4:350m | llm | shuffle | battery_and_look | get_battery_state>look_around | get_battery_state | 3 | 100.00 |
| granite4:350m | llm | shuffle | go_then_right | go_to_detected_object>move_robot | go_to_detected_object>move_robot | 1 | 33.33 |
| granite4:350m | llm | shuffle | go_then_right | go_to_detected_object>move_robot | go_to_detected_object | 1 | 33.33 |
| granite4:350m | llm | shuffle | go_then_right | go_to_detected_object>move_robot | move_robot | 1 | 33.33 |
| granite4:350m | llm | shuffle | look_backpack_left | look_around>go_to_detected_object>move_robot | get_message_details>go_to_detected_object>move_robot | 1 | 33.33 |
| granite4:350m | llm | shuffle | look_backpack_left | look_around>go_to_detected_object>move_robot | get_action_details>move_robot | 1 | 33.33 |
| granite4:350m | llm | shuffle | look_backpack_left | look_around>go_to_detected_object>move_robot | look_around>move_robot | 1 | 33.33 |
| granite4:350m | llm | shuffle | look_then_person | look_around>go_to_detected_object | get_services>go_to_detected_object | 1 | 33.33 |
| granite4:350m | llm | shuffle | look_then_person | look_around>go_to_detected_object | look_around>go_to_detected_object | 1 | 33.33 |
| granite4:350m | llm | shuffle | look_then_person | look_around>go_to_detected_object | get_message_details>go_to_detected_object | 1 | 33.33 |
| granite4:350m | llm | shuffle | person_then_stop | go_to_detected_object>stop_robot | go_to_detected_object>stop_robot | 3 | 100.00 |
| granite4:350m | llm | shuffle | battery_and_look | get_battery_state>look_around | get_battery_state | 3 | 100.00 |
| granite4:350m | llm | shuffle | go_then_right | go_to_detected_object>move_robot | move_robot>go_to_detected_object>stop_robot | 1 | 33.33 |
| granite4:350m | llm | shuffle | go_then_right | go_to_detected_object>move_robot | go_to_detected_object>go_to_detected_object | 1 | 33.33 |
| granite4:350m | llm | shuffle | go_then_right | go_to_detected_object>move_robot | (request failed) | 1 | 33.33 |
| granite4:350m | llm | shuffle | look_backpack_left | look_around>go_to_detected_object>move_robot | look_around>move_robot | 1 | 33.33 |
| granite4:350m | llm | shuffle | look_backpack_left | look_around>go_to_detected_object>move_robot | get_node_details>move_robot>move_robot | 1 | 33.33 |
| granite4:350m | llm | shuffle | look_backpack_left | look_around>go_to_detected_object>move_robot | get_node_details>go_to_detected_object>move_robot | 1 | 33.33 |
| granite4:350m | llm | shuffle | look_then_person | look_around>go_to_detected_object | get_message_details>go_to_detected_object | 3 | 100.00 |
| granite4:350m | llm | shuffle | person_then_stop | go_to_detected_object>stop_robot | move_robot | 1 | 33.33 |
| granite4:350m | llm | shuffle | person_then_stop | go_to_detected_object>stop_robot | go_to_detected_object | 1 | 33.33 |
| granite4:350m | llm | shuffle | person_then_stop | go_to_detected_object>stop_robot | go_to_detected_object>stop_robot | 1 | 33.33 |
| granite4:3b | llm | shuffle | battery_and_look | get_battery_state>look_around | get_battery_state>look_around | 3 | 100.00 |
| granite4:3b | llm | shuffle | go_then_right | go_to_detected_object>move_robot | go_to_detected_object>move_robot | 2 | 66.67 |
| granite4:3b | llm | shuffle | go_then_right | go_to_detected_object>move_robot | go_to_detected_object>move_robot>move_robot | 1 | 33.33 |
| granite4:3b | llm | shuffle | look_backpack_left | look_around>go_to_detected_object>move_robot | look_around>go_to_detected_object>move_robot | 3 | 100.00 |
| granite4:3b | llm | shuffle | look_then_person | look_around>go_to_detected_object | look_around>go_to_detected_object | 2 | 66.67 |
| granite4:3b | llm | shuffle | look_then_person | look_around>go_to_detected_object | look_around>go_to_detected_object>get_battery_state | 1 | 33.33 |
| granite4:3b | llm | shuffle | person_then_stop | go_to_detected_object>stop_robot | go_to_detected_object>stop_robot>stop_robot | 2 | 66.67 |
| granite4:3b | llm | shuffle | person_then_stop | go_to_detected_object>stop_robot | (request failed) | 1 | 33.33 |
| granite4:3b | llm | shuffle | battery_and_look | get_battery_state>look_around | get_battery_state>look_around | 3 | 100.00 |
| granite4:3b | llm | shuffle | go_then_right | go_to_detected_object>move_robot | go_to_detected_object>move_robot | 3 | 100.00 |
| granite4:3b | llm | shuffle | look_backpack_left | look_around>go_to_detected_object>move_robot | look_around>go_to_detected_object>move_robot | 3 | 100.00 |
| granite4:3b | llm | shuffle | look_then_person | look_around>go_to_detected_object | look_around>go_to_detected_object | 3 | 100.00 |
| granite4:3b | llm | shuffle | person_then_stop | go_to_detected_object>stop_robot | go_to_detected_object>stop_robot | 2 | 66.67 |
| granite4:3b | llm | shuffle | person_then_stop | go_to_detected_object>stop_robot | go_to_detected_object>stop_robot>stop_robot | 1 | 33.33 |
| granite4:3b | llm | shuffle | battery_and_look | get_battery_state>look_around | get_battery_state>look_around | 2 | 66.67 |
| granite4:3b | llm | shuffle | battery_and_look | get_battery_state>look_around | (request failed) | 1 | 33.33 |
| granite4:3b | llm | shuffle | go_then_right | go_to_detected_object>move_robot | go_to_detected_object>move_robot | 3 | 100.00 |
| granite4:3b | llm | shuffle | look_backpack_left | look_around>go_to_detected_object>move_robot | look_around>go_to_detected_object>move_robot | 3 | 100.00 |
| granite4:3b | llm | shuffle | look_then_person | look_around>go_to_detected_object | look_around>go_to_detected_object | 3 | 100.00 |
| granite4:3b | llm | shuffle | person_then_stop | go_to_detected_object>stop_robot | go_to_detected_object>stop_robot | 3 | 100.00 |
| granite4:3b | llm | shuffle | battery_and_look | get_battery_state>look_around | get_battery_state | 3 | 100.00 |
| granite4:3b | llm | shuffle | go_then_right | go_to_detected_object>move_robot | go_to_detected_object>move_robot | 3 | 100.00 |
| granite4:3b | llm | shuffle | look_backpack_left | look_around>go_to_detected_object>move_robot | look_around>go_to_detected_object>move_robot | 3 | 100.00 |
| granite4:3b | llm | shuffle | look_then_person | look_around>go_to_detected_object | look_around>go_to_detected_object | 3 | 100.00 |
| granite4:3b | llm | shuffle | person_then_stop | go_to_detected_object>stop_robot | go_to_detected_object>stop_robot | 2 | 66.67 |
| granite4:3b | llm | shuffle | person_then_stop | go_to_detected_object>stop_robot | detect_ros_version>look_around>go_to_detected_object>stop_robot | 1 | 33.33 |
| granite4:3b | llm | shuffle | battery_and_look | get_battery_state>look_around | get_battery_state | 3 | 100.00 |
| granite4:3b | llm | shuffle | go_then_right | go_to_detected_object>move_robot | go_to_detected_object>move_robot | 2 | 66.67 |
| granite4:3b | llm | shuffle | go_then_right | go_to_detected_object>move_robot | (request failed) | 1 | 33.33 |
| granite4:3b | llm | shuffle | look_backpack_left | look_around>go_to_detected_object>move_robot | look_around>go_to_detected_object>move_robot | 3 | 100.00 |
| granite4:3b | llm | shuffle | look_then_person | look_around>go_to_detected_object | look_around>go_to_detected_object | 3 | 100.00 |
| granite4:3b | llm | shuffle | person_then_stop | go_to_detected_object>stop_robot | go_to_detected_object>stop_robot | 2 | 66.67 |
| granite4:3b | llm | shuffle | person_then_stop | go_to_detected_object>stop_robot | (request failed) | 1 | 33.33 |
| lfm2.5-thinking:1.2b | llm | shuffle | battery_and_look | get_battery_state>look_around | get_battery_state>look_around | 3 | 100.00 |
| lfm2.5-thinking:1.2b | llm | shuffle | go_then_right | go_to_detected_object>move_robot | go_to_detected_object>move_robot | 2 | 66.67 |
| lfm2.5-thinking:1.2b | llm | shuffle | go_then_right | go_to_detected_object>move_robot | (none) | 1 | 33.33 |
| lfm2.5-thinking:1.2b | llm | shuffle | look_backpack_left | look_around>go_to_detected_object>move_robot | (none) | 2 | 66.67 |
| lfm2.5-thinking:1.2b | llm | shuffle | look_backpack_left | look_around>go_to_detected_object>move_robot | look_around>go_to_detected_object>move_robot | 1 | 33.33 |
| lfm2.5-thinking:1.2b | llm | shuffle | look_then_person | look_around>go_to_detected_object | (none) | 2 | 66.67 |
| lfm2.5-thinking:1.2b | llm | shuffle | look_then_person | look_around>go_to_detected_object | look_around>go_to_detected_object | 1 | 33.33 |
| lfm2.5-thinking:1.2b | llm | shuffle | person_then_stop | go_to_detected_object>stop_robot | go_to_detected_object>stop_robot | 3 | 100.00 |
| lfm2.5-thinking:1.2b | llm | shuffle | battery_and_look | get_battery_state>look_around | get_battery_state | 3 | 100.00 |
| lfm2.5-thinking:1.2b | llm | shuffle | go_then_right | go_to_detected_object>move_robot | go_to_detected_object>move_robot | 3 | 100.00 |
| lfm2.5-thinking:1.2b | llm | shuffle | look_backpack_left | look_around>go_to_detected_object>move_robot | go_to_detected_object>move_robot | 1 | 33.33 |
| lfm2.5-thinking:1.2b | llm | shuffle | look_backpack_left | look_around>go_to_detected_object>move_robot | look_around | 1 | 33.33 |
| lfm2.5-thinking:1.2b | llm | shuffle | look_backpack_left | look_around>go_to_detected_object>move_robot | (none) | 1 | 33.33 |
| lfm2.5-thinking:1.2b | llm | shuffle | look_then_person | look_around>go_to_detected_object | (none) | 2 | 66.67 |
| lfm2.5-thinking:1.2b | llm | shuffle | look_then_person | look_around>go_to_detected_object | look_around | 1 | 33.33 |
| lfm2.5-thinking:1.2b | llm | shuffle | person_then_stop | go_to_detected_object>stop_robot | go_to_detected_object>stop_robot | 3 | 100.00 |
| lfm2.5-thinking:1.2b | llm | shuffle | battery_and_look | get_battery_state>look_around | get_battery_state | 3 | 100.00 |
| lfm2.5-thinking:1.2b | llm | shuffle | go_then_right | go_to_detected_object>move_robot | (none) | 2 | 66.67 |
| lfm2.5-thinking:1.2b | llm | shuffle | go_then_right | go_to_detected_object>move_robot | go_to_detected_object>move_robot | 1 | 33.33 |
| lfm2.5-thinking:1.2b | llm | shuffle | look_backpack_left | look_around>go_to_detected_object>move_robot | (none) | 2 | 66.67 |
| lfm2.5-thinking:1.2b | llm | shuffle | look_backpack_left | look_around>go_to_detected_object>move_robot | move_robot>move_robot | 1 | 33.33 |
| lfm2.5-thinking:1.2b | llm | shuffle | look_then_person | look_around>go_to_detected_object | (none) | 2 | 66.67 |
| lfm2.5-thinking:1.2b | llm | shuffle | look_then_person | look_around>go_to_detected_object | go_to_detected_object | 1 | 33.33 |
| lfm2.5-thinking:1.2b | llm | shuffle | person_then_stop | go_to_detected_object>stop_robot | go_to_detected_object>stop_robot | 3 | 100.00 |
| lfm2.5-thinking:1.2b | llm | shuffle | battery_and_look | get_battery_state>look_around | get_battery_state | 3 | 100.00 |
| lfm2.5-thinking:1.2b | llm | shuffle | go_then_right | go_to_detected_object>move_robot | go_to_detected_object>move_robot | 3 | 100.00 |
| lfm2.5-thinking:1.2b | llm | shuffle | look_backpack_left | look_around>go_to_detected_object>move_robot | move_robot>move_robot | 1 | 33.33 |
| lfm2.5-thinking:1.2b | llm | shuffle | look_backpack_left | look_around>go_to_detected_object>move_robot | go_to_detected_object>move_robot | 1 | 33.33 |
| lfm2.5-thinking:1.2b | llm | shuffle | look_backpack_left | look_around>go_to_detected_object>move_robot | (none) | 1 | 33.33 |
| lfm2.5-thinking:1.2b | llm | shuffle | look_then_person | look_around>go_to_detected_object | look_around>go_to_detected_object | 1 | 33.33 |
| lfm2.5-thinking:1.2b | llm | shuffle | look_then_person | look_around>go_to_detected_object | go_to_detected_object | 1 | 33.33 |
| lfm2.5-thinking:1.2b | llm | shuffle | look_then_person | look_around>go_to_detected_object | (none) | 1 | 33.33 |
| lfm2.5-thinking:1.2b | llm | shuffle | person_then_stop | go_to_detected_object>stop_robot | move_robot>stop_robot | 1 | 33.33 |
| lfm2.5-thinking:1.2b | llm | shuffle | person_then_stop | go_to_detected_object>stop_robot | go_to_detected_object>stop_robot | 1 | 33.33 |
| lfm2.5-thinking:1.2b | llm | shuffle | person_then_stop | go_to_detected_object>stop_robot | go_to_detected_object | 1 | 33.33 |
| lfm2.5-thinking:1.2b | llm | shuffle | battery_and_look | get_battery_state>look_around | get_battery_state | 3 | 100.00 |
| lfm2.5-thinking:1.2b | llm | shuffle | go_then_right | go_to_detected_object>move_robot | go_to_detected_object>move_robot | 2 | 66.67 |
| lfm2.5-thinking:1.2b | llm | shuffle | go_then_right | go_to_detected_object>move_robot | (none) | 1 | 33.33 |
| lfm2.5-thinking:1.2b | llm | shuffle | look_backpack_left | look_around>go_to_detected_object>move_robot | (none) | 1 | 33.33 |
| lfm2.5-thinking:1.2b | llm | shuffle | look_backpack_left | look_around>go_to_detected_object>move_robot | go_to_detected_object>go_to_detected_object | 1 | 33.33 |
| lfm2.5-thinking:1.2b | llm | shuffle | look_backpack_left | look_around>go_to_detected_object>move_robot | move_robot>move_robot | 1 | 33.33 |
| lfm2.5-thinking:1.2b | llm | shuffle | look_then_person | look_around>go_to_detected_object | (none) | 2 | 66.67 |
| lfm2.5-thinking:1.2b | llm | shuffle | look_then_person | look_around>go_to_detected_object | go_to_detected_object | 1 | 33.33 |
| lfm2.5-thinking:1.2b | llm | shuffle | person_then_stop | go_to_detected_object>stop_robot | go_to_detected_object | 2 | 66.67 |
| lfm2.5-thinking:1.2b | llm | shuffle | person_then_stop | go_to_detected_object>stop_robot | go_to_detected_object>stop_robot | 1 | 33.33 |
| nemotron-3-nano:4b | llm | shuffle | battery_and_look | get_battery_state>look_around | get_battery_state>look_around | 1 | 33.33 |
| nemotron-3-nano:4b | llm | shuffle | battery_and_look | get_battery_state>look_around | get_battery_state | 1 | 33.33 |
| nemotron-3-nano:4b | llm | shuffle | battery_and_look | get_battery_state>look_around | (request failed) | 1 | 33.33 |
| nemotron-3-nano:4b | llm | shuffle | go_then_right | go_to_detected_object>move_robot | (request failed) | 1 | 33.33 |
| nemotron-3-nano:4b | llm | shuffle | go_then_right | go_to_detected_object>move_robot | go_to_detected_object>move_robot | 1 | 33.33 |
| nemotron-3-nano:4b | llm | shuffle | go_then_right | go_to_detected_object>move_robot | look_around>go_to_detected_object>move_robot | 1 | 33.33 |
| nemotron-3-nano:4b | llm | shuffle | look_backpack_left | look_around>go_to_detected_object>move_robot | (request failed) | 1 | 33.33 |
| nemotron-3-nano:4b | llm | shuffle | look_backpack_left | look_around>go_to_detected_object>move_robot | look_around>go_to_detected_object>move_robot | 1 | 33.33 |
| nemotron-3-nano:4b | llm | shuffle | look_backpack_left | look_around>go_to_detected_object>move_robot | look_around>go_go_?>go_goal>go_go_?>go_goal? | 1 | 33.33 |
| nemotron-3-nano:4b | llm | shuffle | look_then_person | look_around>go_to_detected_object | look_around>go_to_detected_object | 2 | 66.67 |
| nemotron-3-nano:4b | llm | shuffle | look_then_person | look_around>go_to_detected_object | look_around>go_To_Detected_Object>go_To_Detected_Object>go_ToDetectedObject>go_To_Detected_Object | 1 | 33.33 |
| nemotron-3-nano:4b | llm | shuffle | person_then_stop | go_to_detected_object>stop_robot | go_to_detected_object>stop_robot | 2 | 66.67 |
| nemotron-3-nano:4b | llm | shuffle | person_then_stop | go_to_detected_object>stop_robot | go_to_detected_object | 1 | 33.33 |
| nemotron-3-nano:4b | llm | shuffle | battery_and_look | get_battery_state>look_around | (request failed) | 2 | 66.67 |
| nemotron-3-nano:4b | llm | shuffle | battery_and_look | get_battery_state>look_around | get_battery_state | 1 | 33.33 |
| nemotron-3-nano:4b | llm | shuffle | go_then_right | go_to_detected_object>move_robot | go_to_detected_object>move_robot | 2 | 66.67 |
| nemotron-3-nano:4b | llm | shuffle | go_then_right | go_to_detected_object>move_robot | go_to_detected_object | 1 | 33.33 |
| nemotron-3-nano:4b | llm | shuffle | look_backpack_left | look_around>go_to_detected_object>move_robot | (request failed) | 2 | 66.67 |
| nemotron-3-nano:4b | llm | shuffle | look_backpack_left | look_around>go_to_detected_object>move_robot | look_around>go_to_detected_object | 1 | 33.33 |
| nemotron-3-nano:4b | llm | shuffle | look_then_person | look_around>go_to_detected_object | look_around | 1 | 33.33 |
| nemotron-3-nano:4b | llm | shuffle | look_then_person | look_around>go_to_detected_object | look_around>go_go_to_detected_object>go_go_to_object>go_go_go>go_to_triggered | 1 | 33.33 |
| nemotron-3-nano:4b | llm | shuffle | look_then_person | look_around>go_to_detected_object | look_around>go_to_detected_object | 1 | 33.33 |
| nemotron-3-nano:4b | llm | shuffle | person_then_stop | go_to_detected_object>stop_robot | (request failed) | 1 | 33.33 |
| nemotron-3-nano:4b | llm | shuffle | person_then_stop | go_to_detected_object>stop_robot | look_around>go_to_detected_object>stop_robot | 1 | 33.33 |
| nemotron-3-nano:4b | llm | shuffle | person_then_stop | go_to_detected_object>stop_robot | go_to_detected_object>stop_robot | 1 | 33.33 |
| nemotron-3-nano:4b | llm | shuffle | battery_and_look | get_battery_state>look_around | get_battery_state | 3 | 100.00 |
| nemotron-3-nano:4b | llm | shuffle | go_then_right | go_to_detected_object>move_robot | go_to_detected_object>move_robot | 1 | 33.33 |
| nemotron-3-nano:4b | llm | shuffle | go_then_right | go_to_detected_object>move_robot | go_ro_to_detected_object>get_actions>go_ro_ro>go_ro_ro>detect_ros_version | 1 | 33.33 |
| nemotron-3-nano:4b | llm | shuffle | go_then_right | go_to_detected_object>move_robot | (request failed) | 1 | 33.33 |
| nemotron-3-nano:4b | llm | shuffle | look_backpack_left | look_around>go_to_detected_object>move_robot | look_around>go_to_detected_object | 1 | 33.33 |
| nemotron-3-nano:4b | llm | shuffle | look_backpack_left | look_around>go_to_detected_object>move_robot | look_around>go_go_detected_object>go_go_? | 1 | 33.33 |
| nemotron-3-nano:4b | llm | shuffle | look_backpack_left | look_around>go_to_detected_object>move_robot | (request failed) | 1 | 33.33 |
| nemotron-3-nano:4b | llm | shuffle | look_then_person | look_around>go_to_detected_object | look_around>go_to_detected_object | 3 | 100.00 |
| nemotron-3-nano:4b | llm | shuffle | person_then_stop | go_to_detected_object>stop_robot | look_around>go_to_detected_object>stop_robot | 2 | 66.67 |
| nemotron-3-nano:4b | llm | shuffle | person_then_stop | go_to_detected_object>stop_robot | go_go_detected_object>go_to_detected_object | 1 | 33.33 |
| nemotron-3-nano:4b | llm | shuffle | battery_and_look | get_battery_state>look_around | get_battery_state | 3 | 100.00 |
| nemotron-3-nano:4b | llm | shuffle | go_then_right | go_to_detected_object>move_robot | look_around>get_actions>get_action_details>get_operation | 1 | 33.33 |
| nemotron-3-nano:4b | llm | shuffle | go_then_right | go_to_detected_object>move_robot | (request failed) | 1 | 33.33 |
| nemotron-3-nano:4b | llm | shuffle | go_then_right | go_to_detected_object>move_robot | go_to_detected_object>move_robot | 1 | 33.33 |
| nemotron-3-nano:4b | llm | shuffle | look_backpack_left | look_around>go_to_detected_object>move_robot | look_around>go_goal>go_goal>go_goal | 1 | 33.33 |
| nemotron-3-nano:4b | llm | shuffle | look_backpack_left | look_around>go_to_detected_object>move_robot | look_around>go_ro_0>go_ro_0>move_robot | 1 | 33.33 |
| nemotron-3-nano:4b | llm | shuffle | look_backpack_left | look_around>go_to_detected_object>move_robot | look_around>go_to_detected_object>move_robot | 1 | 33.33 |
| nemotron-3-nano:4b | llm | shuffle | look_then_person | look_around>go_to_detected_object | look_around>go_to_detected_object | 3 | 100.00 |
| nemotron-3-nano:4b | llm | shuffle | person_then_stop | go_to_detected_object>stop_robot | go_to_detected_object>stop_robot | 1 | 33.33 |
| nemotron-3-nano:4b | llm | shuffle | person_then_stop | go_to_detected_object>stop_robot | (none) | 1 | 33.33 |
| nemotron-3-nano:4b | llm | shuffle | person_then_stop | go_to_detected_object>stop_robot | look_around>go_to_detected_object>stop_robot | 1 | 33.33 |
| nemotron-3-nano:4b | llm | shuffle | battery_and_look | get_battery_state>look_around | get_battery_robot>get_verified_robots_list>get_services | 1 | 33.33 |
| nemotron-3-nano:4b | llm | shuffle | battery_and_look | get_battery_state>look_around | (request failed) | 1 | 33.33 |
| nemotron-3-nano:4b | llm | shuffle | battery_and_look | get_battery_state>look_around | get_robot_health | 1 | 33.33 |
| nemotron-3-nano:4b | llm | shuffle | go_then_right | go_to_detected_object>move_robot | (request failed) | 3 | 100.00 |
| nemotron-3-nano:4b | llm | shuffle | look_backpack_left | look_around>go_to_detected_object>move_robot | look_around>go_to_detected_object | 2 | 66.67 |
| nemotron-3-nano:4b | llm | shuffle | look_backpack_left | look_around>go_to_detected_object>move_robot | look_around>go_to_detected_object>move_robot | 1 | 33.33 |
| nemotron-3-nano:4b | llm | shuffle | look_then_person | look_around>go_to_detected_object | look_around>go_go_to_detected_object>go_go_to_detected_object>go_go_ to_detected_ object>go_go_d | 1 | 33.33 |
| nemotron-3-nano:4b | llm | shuffle | look_then_person | look_around>go_to_detected_object | look_around | 1 | 33.33 |
| nemotron-3-nano:4b | llm | shuffle | look_then_person | look_around>go_to_detected_object | look_around>go_to_detected_object | 1 | 33.33 |
| nemotron-3-nano:4b | llm | shuffle | person_then_stop | go_to_detected_object>stop_robot | go_to_known>go_ro_? | 1 | 33.33 |
| nemotron-3-nano:4b | llm | shuffle | person_then_stop | go_to_detected_object>stop_robot | (request failed) | 1 | 33.33 |
| nemotron-3-nano:4b | llm | shuffle | person_then_stop | go_to_detected_object>stop_robot | go_to_detected_object>get_robot_status | 1 | 33.33 |
| qwen3.5:0.8b-bf16 | llm | shuffle | battery_and_look | get_battery_state>look_around | get_battery_state>look_around | 3 | 100.00 |
| qwen3.5:0.8b-bf16 | llm | shuffle | go_then_right | go_to_detected_object>move_robot | go_to_detected_object>move_robot>stop_robot | 1 | 33.33 |
| qwen3.5:0.8b-bf16 | llm | shuffle | go_then_right | go_to_detected_object>move_robot | look_around>go_to_detected_object>move_robot | 1 | 33.33 |
| qwen3.5:0.8b-bf16 | llm | shuffle | go_then_right | go_to_detected_object>move_robot | go_to_detected_object>move_robot | 1 | 33.33 |
| qwen3.5:0.8b-bf16 | llm | shuffle | look_backpack_left | look_around>go_to_detected_object>move_robot | look_around>go_to_detected_object>move_robot | 3 | 100.00 |
| qwen3.5:0.8b-bf16 | llm | shuffle | look_then_person | look_around>go_to_detected_object | look_around>go_to_detected_object | 2 | 66.67 |
| qwen3.5:0.8b-bf16 | llm | shuffle | look_then_person | look_around>go_to_detected_object | look_around>go_to_detected_object>stop_robot | 1 | 33.33 |
| qwen3.5:0.8b-bf16 | llm | shuffle | person_then_stop | go_to_detected_object>stop_robot | go_to_detected_object>stop_robot | 3 | 100.00 |
| qwen3.5:0.8b-bf16 | llm | shuffle | battery_and_look | get_battery_state>look_around | get_battery_state>look_around | 3 | 100.00 |
| qwen3.5:0.8b-bf16 | llm | shuffle | go_then_right | go_to_detected_object>move_robot | look_around>go_to_detected_object>move_robot | 2 | 66.67 |
| qwen3.5:0.8b-bf16 | llm | shuffle | go_then_right | go_to_detected_object>move_robot | (request failed) | 1 | 33.33 |
| qwen3.5:0.8b-bf16 | llm | shuffle | look_backpack_left | look_around>go_to_detected_object>move_robot | look_around>go_to_detected_object>move_robot>look_around | 1 | 33.33 |
| qwen3.5:0.8b-bf16 | llm | shuffle | look_backpack_left | look_around>go_to_detected_object>move_robot | look_around>go_to_detected_object>move_robot | 1 | 33.33 |
| qwen3.5:0.8b-bf16 | llm | shuffle | look_backpack_left | look_around>go_to_detected_object>move_robot | look_around>go_to_detected_object>move_robot>stop_robot | 1 | 33.33 |
| qwen3.5:0.8b-bf16 | llm | shuffle | look_then_person | look_around>go_to_detected_object | look_around>go_to_detected_object | 3 | 100.00 |
| qwen3.5:0.8b-bf16 | llm | shuffle | person_then_stop | go_to_detected_object>stop_robot | go_to_detected_object>stop_robot | 2 | 66.67 |
| qwen3.5:0.8b-bf16 | llm | shuffle | person_then_stop | go_to_detected_object>stop_robot | look_around>go_to_detected_object>stop_robot | 1 | 33.33 |
| qwen3.5:0.8b-bf16 | llm | shuffle | battery_and_look | get_battery_state>look_around | get_battery_state>look_around | 3 | 100.00 |
| qwen3.5:0.8b-bf16 | llm | shuffle | go_then_right | go_to_detected_object>move_robot | (request failed) | 1 | 33.33 |
| qwen3.5:0.8b-bf16 | llm | shuffle | go_then_right | go_to_detected_object>move_robot | go_to_detected_object>move_robot | 1 | 33.33 |
| qwen3.5:0.8b-bf16 | llm | shuffle | go_then_right | go_to_detected_object>move_robot | look_around>go_to_detected_object>move_robot | 1 | 33.33 |
| qwen3.5:0.8b-bf16 | llm | shuffle | look_backpack_left | look_around>go_to_detected_object>move_robot | look_around>get_action_details>go_to_detected_object>move_robot>get_message_details | 1 | 33.33 |
| qwen3.5:0.8b-bf16 | llm | shuffle | look_backpack_left | look_around>go_to_detected_object>move_robot | look_around>get_actions>go_to_detected_object>move_robot | 1 | 33.33 |
| qwen3.5:0.8b-bf16 | llm | shuffle | look_backpack_left | look_around>go_to_detected_object>move_robot | look_around>go_to_detected_object>move_robot | 1 | 33.33 |
| qwen3.5:0.8b-bf16 | llm | shuffle | look_then_person | look_around>go_to_detected_object | look_around>go_to_detected_object | 2 | 66.67 |
| qwen3.5:0.8b-bf16 | llm | shuffle | look_then_person | look_around>go_to_detected_object | look_around>get_topic_details>go_to_detected_object | 1 | 33.33 |
| qwen3.5:0.8b-bf16 | llm | shuffle | person_then_stop | go_to_detected_object>stop_robot | look_around>go_to_detected_object>stop_robot | 2 | 66.67 |
| qwen3.5:0.8b-bf16 | llm | shuffle | person_then_stop | go_to_detected_object>stop_robot | (request failed) | 1 | 33.33 |
| qwen3.5:0.8b-bf16 | llm | shuffle | battery_and_look | get_battery_state>look_around | get_battery_state>look_around | 3 | 100.00 |
| qwen3.5:0.8b-bf16 | llm | shuffle | go_then_right | go_to_detected_object>move_robot | look_around>go_to_detected_object>move_robot | 2 | 66.67 |
| qwen3.5:0.8b-bf16 | llm | shuffle | go_then_right | go_to_detected_object>move_robot | get_actions>get_action_details>go_to_detected_object>get_nodes>call_service | 1 | 33.33 |
| qwen3.5:0.8b-bf16 | llm | shuffle | look_backpack_left | look_around>go_to_detected_object>move_robot | look_around>go_to_detected_object>move_robot | 2 | 66.67 |
| qwen3.5:0.8b-bf16 | llm | shuffle | look_backpack_left | look_around>go_to_detected_object>move_robot | look_around>go_to_detected_object>stop_robot | 1 | 33.33 |
| qwen3.5:0.8b-bf16 | llm | shuffle | look_then_person | look_around>go_to_detected_object | look_around>go_to_detected_object | 2 | 66.67 |
| qwen3.5:0.8b-bf16 | llm | shuffle | look_then_person | look_around>go_to_detected_object | look_around>go_to_detected_object>stop_robot | 1 | 33.33 |
| qwen3.5:0.8b-bf16 | llm | shuffle | person_then_stop | go_to_detected_object>stop_robot | look_around>go_to_detected_object>stop_robot | 1 | 33.33 |
| qwen3.5:0.8b-bf16 | llm | shuffle | person_then_stop | go_to_detected_object>stop_robot | go_to_detected_object>stop_robot | 1 | 33.33 |
| qwen3.5:0.8b-bf16 | llm | shuffle | person_then_stop | go_to_detected_object>stop_robot | go_to_detected_object>cancel_action_goal>stop_robot | 1 | 33.33 |
| qwen3.5:0.8b-bf16 | llm | shuffle | battery_and_look | get_battery_state>look_around | get_battery_state>look_around | 3 | 100.00 |
| qwen3.5:0.8b-bf16 | llm | shuffle | go_then_right | go_to_detected_object>move_robot | move_robot>move_robot | 1 | 33.33 |
| qwen3.5:0.8b-bf16 | llm | shuffle | go_then_right | go_to_detected_object>move_robot | go_to_detected_object>go_to_detected_object>stop_robot>move_robot | 1 | 33.33 |
| qwen3.5:0.8b-bf16 | llm | shuffle | go_then_right | go_to_detected_object>move_robot | go_to_detected_object | 1 | 33.33 |
| qwen3.5:0.8b-bf16 | llm | shuffle | look_backpack_left | look_around>go_to_detected_object>move_robot | look_around>go_to_detected_object>cancel_action_goal>stop_action_goal>move_robot | 1 | 33.33 |
| qwen3.5:0.8b-bf16 | llm | shuffle | look_backpack_left | look_around>go_to_detected_object>move_robot | look_around>go_to_detected_object>move_robot | 1 | 33.33 |
| qwen3.5:0.8b-bf16 | llm | shuffle | look_backpack_left | look_around>go_to_detected_object>move_robot | look_around>go_to_detected_object>stop_robot | 1 | 33.33 |
| qwen3.5:0.8b-bf16 | llm | shuffle | look_then_person | look_around>go_to_detected_object | look_around>go_to_detected_object | 2 | 66.67 |
| qwen3.5:0.8b-bf16 | llm | shuffle | look_then_person | look_around>go_to_detected_object | (request failed) | 1 | 33.33 |
| qwen3.5:0.8b-bf16 | llm | shuffle | person_then_stop | go_to_detected_object>stop_robot | look_around>go_to_detected_object>stop_robot | 1 | 33.33 |
| qwen3.5:0.8b-bf16 | llm | shuffle | person_then_stop | go_to_detected_object>stop_robot | connect_to_robot>look_around>go_to_detected_object>stop_robot | 1 | 33.33 |
| qwen3.5:0.8b-bf16 | llm | shuffle | person_then_stop | go_to_detected_object>stop_robot | look_around>go_to_detected_object>go_to_detected_object>stop_robot | 1 | 33.33 |
| qwen3.5:2b-q8_0 | llm | shuffle | battery_and_look | get_battery_state>look_around | get_battery_state>look_around | 3 | 100.00 |
| qwen3.5:2b-q8_0 | llm | shuffle | go_then_right | go_to_detected_object>move_robot | go_to_detected_object>move_robot | 3 | 100.00 |
| qwen3.5:2b-q8_0 | llm | shuffle | look_backpack_left | look_around>go_to_detected_object>move_robot | look_around>go_to_detected_object>move_robot | 3 | 100.00 |
| qwen3.5:2b-q8_0 | llm | shuffle | look_then_person | look_around>go_to_detected_object | look_around>go_to_detected_object | 3 | 100.00 |
| qwen3.5:2b-q8_0 | llm | shuffle | person_then_stop | go_to_detected_object>stop_robot | go_to_detected_object>stop_robot | 3 | 100.00 |
| qwen3.5:2b-q8_0 | llm | shuffle | battery_and_look | get_battery_state>look_around | get_battery_state>look_around | 1 | 33.33 |
| qwen3.5:2b-q8_0 | llm | shuffle | battery_and_look | get_battery_state>look_around | (request failed) | 1 | 33.33 |
| qwen3.5:2b-q8_0 | llm | shuffle | battery_and_look | get_battery_state>look_around | get_battery_state | 1 | 33.33 |
| qwen3.5:2b-q8_0 | llm | shuffle | go_then_right | go_to_detected_object>move_robot | go_to_detected_object>move_robot | 3 | 100.00 |
| qwen3.5:2b-q8_0 | llm | shuffle | look_backpack_left | look_around>go_to_detected_object>move_robot | look_around>go_to_detected_object>move_robot | 3 | 100.00 |
| qwen3.5:2b-q8_0 | llm | shuffle | look_then_person | look_around>go_to_detected_object | look_around>go_to_detected_object | 2 | 66.67 |
| qwen3.5:2b-q8_0 | llm | shuffle | look_then_person | look_around>go_to_detected_object | (request failed) | 1 | 33.33 |
| qwen3.5:2b-q8_0 | llm | shuffle | person_then_stop | go_to_detected_object>stop_robot | go_to_detected_object>stop_robot | 3 | 100.00 |
| qwen3.5:2b-q8_0 | llm | shuffle | battery_and_look | get_battery_state>look_around | get_battery_state | 2 | 66.67 |
| qwen3.5:2b-q8_0 | llm | shuffle | battery_and_look | get_battery_state>look_around | get_battery_state>look_around | 1 | 33.33 |
| qwen3.5:2b-q8_0 | llm | shuffle | go_then_right | go_to_detected_object>move_robot | go_to_detected_object>move_robot | 2 | 66.67 |
| qwen3.5:2b-q8_0 | llm | shuffle | go_then_right | go_to_detected_object>move_robot | look_around>go_to_detected_object>stop_robot>move_robot | 1 | 33.33 |
| qwen3.5:2b-q8_0 | llm | shuffle | look_backpack_left | look_around>go_to_detected_object>move_robot | look_around>go_to_detected_object>move_robot | 3 | 100.00 |
| qwen3.5:2b-q8_0 | llm | shuffle | look_then_person | look_around>go_to_detected_object | look_around>go_to_detected_object | 3 | 100.00 |
| qwen3.5:2b-q8_0 | llm | shuffle | person_then_stop | go_to_detected_object>stop_robot | go_to_detected_object>stop_robot | 3 | 100.00 |
| qwen3.5:2b-q8_0 | llm | shuffle | battery_and_look | get_battery_state>look_around | get_battery_state | 3 | 100.00 |
| qwen3.5:2b-q8_0 | llm | shuffle | go_then_right | go_to_detected_object>move_robot | (request failed) | 1 | 33.33 |
| qwen3.5:2b-q8_0 | llm | shuffle | go_then_right | go_to_detected_object>move_robot | go_to_detected_object>move_robot | 1 | 33.33 |
| qwen3.5:2b-q8_0 | llm | shuffle | go_then_right | go_to_detected_object>move_robot | go_to_detected_object>stop_robot>move_robot | 1 | 33.33 |
| qwen3.5:2b-q8_0 | llm | shuffle | look_backpack_left | look_around>go_to_detected_object>move_robot | look_around>go_to_detected_object>move_robot | 3 | 100.00 |
| qwen3.5:2b-q8_0 | llm | shuffle | look_then_person | look_around>go_to_detected_object | look_around>go_to_detected_object | 2 | 66.67 |
| qwen3.5:2b-q8_0 | llm | shuffle | look_then_person | look_around>go_to_detected_object | look_around>go_to_detected_object>stop_robot | 1 | 33.33 |
| qwen3.5:2b-q8_0 | llm | shuffle | person_then_stop | go_to_detected_object>stop_robot | go_to_detected_object>stop_robot | 2 | 66.67 |
| qwen3.5:2b-q8_0 | llm | shuffle | person_then_stop | go_to_detected_object>stop_robot | (request failed) | 1 | 33.33 |
| qwen3.5:2b-q8_0 | llm | shuffle | battery_and_look | get_battery_state>look_around | get_battery_state | 3 | 100.00 |
| qwen3.5:2b-q8_0 | llm | shuffle | go_then_right | go_to_detected_object>move_robot | go_to_detected_object>move_robot | 3 | 100.00 |
| qwen3.5:2b-q8_0 | llm | shuffle | look_backpack_left | look_around>go_to_detected_object>move_robot | look_around>go_to_detected_object>move_robot | 3 | 100.00 |
| qwen3.5:2b-q8_0 | llm | shuffle | look_then_person | look_around>go_to_detected_object | look_around>go_to_detected_object | 2 | 66.67 |
| qwen3.5:2b-q8_0 | llm | shuffle | look_then_person | look_around>go_to_detected_object | (request failed) | 1 | 33.33 |
| qwen3.5:2b-q8_0 | llm | shuffle | person_then_stop | go_to_detected_object>stop_robot | go_to_detected_object>stop_robot | 3 | 100.00 |
| qwen3.5:4b-q4_K_M | llm | shuffle | battery_and_look | get_battery_state>look_around | get_battery_state | 2 | 66.67 |
| qwen3.5:4b-q4_K_M | llm | shuffle | battery_and_look | get_battery_state>look_around | (request failed) | 1 | 33.33 |
| qwen3.5:4b-q4_K_M | llm | shuffle | go_then_right | go_to_detected_object>move_robot | go_to_detected_object>move_robot | 3 | 100.00 |
| qwen3.5:4b-q4_K_M | llm | shuffle | look_backpack_left | look_around>go_to_detected_object>move_robot | look_around>go_to_detected_object>move_robot | 3 | 100.00 |
| qwen3.5:4b-q4_K_M | llm | shuffle | look_then_person | look_around>go_to_detected_object | look_around>go_to_detected_object | 3 | 100.00 |
| qwen3.5:4b-q4_K_M | llm | shuffle | person_then_stop | go_to_detected_object>stop_robot | go_to_detected_object | 1 | 33.33 |
| qwen3.5:4b-q4_K_M | llm | shuffle | person_then_stop | go_to_detected_object>stop_robot | go_to_detected_object>stop_robot | 1 | 33.33 |
| qwen3.5:4b-q4_K_M | llm | shuffle | person_then_stop | go_to_detected_object>stop_robot | (request failed) | 1 | 33.33 |
| qwen3.5:4b-q4_K_M | llm | shuffle | battery_and_look | get_battery_state>look_around | get_battery_state | 2 | 66.67 |
| qwen3.5:4b-q4_K_M | llm | shuffle | battery_and_look | get_battery_state>look_around | (request failed) | 1 | 33.33 |
| qwen3.5:4b-q4_K_M | llm | shuffle | go_then_right | go_to_detected_object>move_robot | go_to_detected_object>move_robot | 2 | 66.67 |
| qwen3.5:4b-q4_K_M | llm | shuffle | go_then_right | go_to_detected_object>move_robot | (request failed) | 1 | 33.33 |
| qwen3.5:4b-q4_K_M | llm | shuffle | look_backpack_left | look_around>go_to_detected_object>move_robot | look_around>go_to_detected_object>move_robot | 3 | 100.00 |
| qwen3.5:4b-q4_K_M | llm | shuffle | look_then_person | look_around>go_to_detected_object | (request failed) | 1 | 33.33 |
| qwen3.5:4b-q4_K_M | llm | shuffle | look_then_person | look_around>go_to_detected_object | look_around>go_to_detected_object | 1 | 33.33 |
| qwen3.5:4b-q4_K_M | llm | shuffle | look_then_person | look_around>go_to_detected_object | look_around | 1 | 33.33 |
| qwen3.5:4b-q4_K_M | llm | shuffle | person_then_stop | go_to_detected_object>stop_robot | (request failed) | 2 | 66.67 |
| qwen3.5:4b-q4_K_M | llm | shuffle | person_then_stop | go_to_detected_object>stop_robot | look_around>go_to_detected_object>stop_robot | 1 | 33.33 |
| qwen3.5:4b-q4_K_M | llm | shuffle | battery_and_look | get_battery_state>look_around | get_battery_state | 3 | 100.00 |
| qwen3.5:4b-q4_K_M | llm | shuffle | go_then_right | go_to_detected_object>move_robot | go_to_detected_object>move_robot | 3 | 100.00 |
| qwen3.5:4b-q4_K_M | llm | shuffle | look_backpack_left | look_around>go_to_detected_object>move_robot | (request failed) | 2 | 66.67 |
| qwen3.5:4b-q4_K_M | llm | shuffle | look_backpack_left | look_around>go_to_detected_object>move_robot | look_around>go_to_detected_object>move_robot | 1 | 33.33 |
| qwen3.5:4b-q4_K_M | llm | shuffle | look_then_person | look_around>go_to_detected_object | look_around>go_to_detected_object | 2 | 66.67 |
| qwen3.5:4b-q4_K_M | llm | shuffle | look_then_person | look_around>go_to_detected_object | (request failed) | 1 | 33.33 |
| qwen3.5:4b-q4_K_M | llm | shuffle | person_then_stop | go_to_detected_object>stop_robot | go_to_detected_object | 1 | 33.33 |
| qwen3.5:4b-q4_K_M | llm | shuffle | person_then_stop | go_to_detected_object>stop_robot | go_to_detected_object>stop_robot | 1 | 33.33 |
| qwen3.5:4b-q4_K_M | llm | shuffle | person_then_stop | go_to_detected_object>stop_robot | (request failed) | 1 | 33.33 |
| qwen3.5:4b-q4_K_M | llm | shuffle | battery_and_look | get_battery_state>look_around | (request failed) | 2 | 66.67 |
| qwen3.5:4b-q4_K_M | llm | shuffle | battery_and_look | get_battery_state>look_around | get_battery_state | 1 | 33.33 |
| qwen3.5:4b-q4_K_M | llm | shuffle | go_then_right | go_to_detected_object>move_robot | go_to_detected_object>move_robot | 2 | 66.67 |
| qwen3.5:4b-q4_K_M | llm | shuffle | go_then_right | go_to_detected_object>move_robot | (request failed) | 1 | 33.33 |
| qwen3.5:4b-q4_K_M | llm | shuffle | look_backpack_left | look_around>go_to_detected_object>move_robot | look_around>go_to_detected_object>move_robot | 2 | 66.67 |
| qwen3.5:4b-q4_K_M | llm | shuffle | look_backpack_left | look_around>go_to_detected_object>move_robot | (request failed) | 1 | 33.33 |
| qwen3.5:4b-q4_K_M | llm | shuffle | look_then_person | look_around>go_to_detected_object | look_around>go_to_detected_object | 3 | 100.00 |
| qwen3.5:4b-q4_K_M | llm | shuffle | person_then_stop | go_to_detected_object>stop_robot | go_to_detected_object>stop_robot | 2 | 66.67 |
| qwen3.5:4b-q4_K_M | llm | shuffle | person_then_stop | go_to_detected_object>stop_robot | (request failed) | 1 | 33.33 |
| qwen3.5:4b-q4_K_M | llm | shuffle | battery_and_look | get_battery_state>look_around | (request failed) | 2 | 66.67 |
| qwen3.5:4b-q4_K_M | llm | shuffle | battery_and_look | get_battery_state>look_around | get_battery_state | 1 | 33.33 |
| qwen3.5:4b-q4_K_M | llm | shuffle | go_then_right | go_to_detected_object>move_robot | go_to_detected_object>move_robot | 3 | 100.00 |
| qwen3.5:4b-q4_K_M | llm | shuffle | look_backpack_left | look_around>go_to_detected_object>move_robot | (request failed) | 2 | 66.67 |
| qwen3.5:4b-q4_K_M | llm | shuffle | look_backpack_left | look_around>go_to_detected_object>move_robot | look_around>go_to_detected_object>move_robot | 1 | 33.33 |
| qwen3.5:4b-q4_K_M | llm | shuffle | look_then_person | look_around>go_to_detected_object | look_around>go_to_detected_object | 3 | 100.00 |
| qwen3.5:4b-q4_K_M | llm | shuffle | person_then_stop | go_to_detected_object>stop_robot | go_to_detected_object>stop_robot | 2 | 66.67 |
| qwen3.5:4b-q4_K_M | llm | shuffle | person_then_stop | go_to_detected_object>stop_robot | (request failed) | 1 | 33.33 |
| tev1:0.8b-bf16 | s1 | shuffle | battery_and_look | get_battery_state>look_around | get_battery_state>get_battery_state | 2 | 66.67 |
| tev1:0.8b-bf16 | s1 | shuffle | battery_and_look | get_battery_state>look_around | get_battery_state>get_battery_state>get_battery_state>get_battery_state>get_battery_state | 1 | 33.33 |
| tev1:0.8b-bf16 | s1 | shuffle | go_then_right | go_to_detected_object>move_robot | (none) | 2 | 66.67 |
| tev1:0.8b-bf16 | s1 | shuffle | go_then_right | go_to_detected_object>move_robot | move_robot | 1 | 33.33 |
| tev1:0.8b-bf16 | s1 | shuffle | look_backpack_left | look_around>go_to_detected_object>move_robot | (none) | 3 | 100.00 |
| tev1:0.8b-bf16 | s1 | shuffle | look_then_person | look_around>go_to_detected_object | (none) | 3 | 100.00 |
| tev1:0.8b-bf16 | s1 | shuffle | person_then_stop | go_to_detected_object>stop_robot | (none) | 2 | 66.67 |
| tev1:0.8b-bf16 | s1 | shuffle | person_then_stop | go_to_detected_object>stop_robot | go_to_detected_object>stop_robot | 1 | 33.33 |
| tev1:0.8b-bf16 | s1 | shuffle | battery_and_look | get_battery_state>look_around | get_battery_state>get_battery_state>get_battery_state>get_battery_state>get_battery_state | 3 | 100.00 |
| tev1:0.8b-bf16 | s1 | shuffle | go_then_right | go_to_detected_object>move_robot | move_robot>go_to_detected_object>move_robot | 1 | 33.33 |
| tev1:0.8b-bf16 | s1 | shuffle | go_then_right | go_to_detected_object>move_robot | move_robot>move_robot | 1 | 33.33 |
| tev1:0.8b-bf16 | s1 | shuffle | go_then_right | go_to_detected_object>move_robot | (none) | 1 | 33.33 |
| tev1:0.8b-bf16 | s1 | shuffle | look_backpack_left | look_around>go_to_detected_object>move_robot | move_robot>go_to_detected_object>move_robot | 1 | 33.33 |
| tev1:0.8b-bf16 | s1 | shuffle | look_backpack_left | look_around>go_to_detected_object>move_robot | move_robot>go_to_detected_object | 1 | 33.33 |
| tev1:0.8b-bf16 | s1 | shuffle | look_backpack_left | look_around>go_to_detected_object>move_robot | go_to_detected_object>move_robot | 1 | 33.33 |
| tev1:0.8b-bf16 | s1 | shuffle | look_then_person | look_around>go_to_detected_object | look_around>look_around>look_around>look_around>look_around | 2 | 66.67 |
| tev1:0.8b-bf16 | s1 | shuffle | look_then_person | look_around>go_to_detected_object | (none) | 1 | 33.33 |
| tev1:0.8b-bf16 | s1 | shuffle | person_then_stop | go_to_detected_object>stop_robot | (none) | 2 | 66.67 |
| tev1:0.8b-bf16 | s1 | shuffle | person_then_stop | go_to_detected_object>stop_robot | go_to_detected_object | 1 | 33.33 |
| tev1:0.8b-bf16 | s1 | shuffle | battery_and_look | get_battery_state>look_around | get_battery_state>get_battery_state>get_battery_state>get_battery_state>get_battery_state | 3 | 100.00 |
| tev1:0.8b-bf16 | s1 | shuffle | go_then_right | go_to_detected_object>move_robot | move_robot | 1 | 33.33 |
| tev1:0.8b-bf16 | s1 | shuffle | go_then_right | go_to_detected_object>move_robot | move_robot>go_to_detected_object>move_robot | 1 | 33.33 |
| tev1:0.8b-bf16 | s1 | shuffle | go_then_right | go_to_detected_object>move_robot | move_robot>go_to_detected_object>move_robot>move_robot | 1 | 33.33 |
| tev1:0.8b-bf16 | s1 | shuffle | look_backpack_left | look_around>go_to_detected_object>move_robot | (none) | 1 | 33.33 |
| tev1:0.8b-bf16 | s1 | shuffle | look_backpack_left | look_around>go_to_detected_object>move_robot | go_to_detected_object>move_robot | 1 | 33.33 |
| tev1:0.8b-bf16 | s1 | shuffle | look_backpack_left | look_around>go_to_detected_object>move_robot | move_robot>go_to_detected_object | 1 | 33.33 |
| tev1:0.8b-bf16 | s1 | shuffle | look_then_person | look_around>go_to_detected_object | (none) | 3 | 100.00 |
| tev1:0.8b-bf16 | s1 | shuffle | person_then_stop | go_to_detected_object>stop_robot | (none) | 1 | 33.33 |
| tev1:0.8b-bf16 | s1 | shuffle | person_then_stop | go_to_detected_object>stop_robot | go_to_detected_object | 1 | 33.33 |
| tev1:0.8b-bf16 | s1 | shuffle | person_then_stop | go_to_detected_object>stop_robot | go_to_detected_object>stop_robot | 1 | 33.33 |
| tev1:0.8b-bf16 | s1 | shuffle | battery_and_look | get_battery_state>look_around | get_battery_state>get_battery_state>get_battery_state>get_battery_state>get_battery_state | 3 | 100.00 |
| tev1:0.8b-bf16 | s1 | shuffle | go_then_right | go_to_detected_object>move_robot | move_robot>go_to_detected_object>go_to_detected_object>go_to_detected_object>go_to_detected_object | 2 | 66.67 |
| tev1:0.8b-bf16 | s1 | shuffle | go_then_right | go_to_detected_object>move_robot | move_robot>go_to_detected_object | 1 | 33.33 |
| tev1:0.8b-bf16 | s1 | shuffle | look_backpack_left | look_around>go_to_detected_object>move_robot | move_robot>move_robot | 1 | 33.33 |
| tev1:0.8b-bf16 | s1 | shuffle | look_backpack_left | look_around>go_to_detected_object>move_robot | go_to_detected_object>get_actions>get_actions>get_actions>get_actions | 1 | 33.33 |
| tev1:0.8b-bf16 | s1 | shuffle | look_backpack_left | look_around>go_to_detected_object>move_robot | go_to_detected_object>move_robot | 1 | 33.33 |
| tev1:0.8b-bf16 | s1 | shuffle | look_then_person | look_around>go_to_detected_object | look_around | 1 | 33.33 |
| tev1:0.8b-bf16 | s1 | shuffle | look_then_person | look_around>go_to_detected_object | look_around>look_around>look_around>look_around>look_around | 1 | 33.33 |
| tev1:0.8b-bf16 | s1 | shuffle | look_then_person | look_around>go_to_detected_object | (none) | 1 | 33.33 |
| tev1:0.8b-bf16 | s1 | shuffle | person_then_stop | go_to_detected_object>stop_robot | go_to_detected_object>stop_robot | 2 | 66.67 |
| tev1:0.8b-bf16 | s1 | shuffle | person_then_stop | go_to_detected_object>stop_robot | go_to_detected_object>go_to_detected_object>go_to_detected_object>go_to_detected_object>go_to_detected_object | 1 | 33.33 |
| tev1:0.8b-bf16 | s1 | shuffle | battery_and_look | get_battery_state>look_around | get_battery_state>get_battery_state>get_battery_state>get_battery_state>get_battery_state | 2 | 66.67 |
| tev1:0.8b-bf16 | s1 | shuffle | battery_and_look | get_battery_state>look_around | get_parameters>get_parameters>get_parameters>get_parameters>get_parameters | 1 | 33.33 |
| tev1:0.8b-bf16 | s1 | shuffle | go_then_right | go_to_detected_object>move_robot | connect_to_robot>connect_to_robot>connect_to_robot>connect_to_robot>connect_to_robot | 1 | 33.33 |
| tev1:0.8b-bf16 | s1 | shuffle | go_then_right | go_to_detected_object>move_robot | go_to_detected_object>go_to_detected_object>go_to_detected_object>go_to_detected_object>go_to_detected_object | 1 | 33.33 |
| tev1:0.8b-bf16 | s1 | shuffle | go_then_right | go_to_detected_object>move_robot | move_robot>go_to_detected_object>move_robot>send_action_goal>go_to_detected_object | 1 | 33.33 |
| tev1:0.8b-bf16 | s1 | shuffle | look_backpack_left | look_around>go_to_detected_object>move_robot | get_topic_details>get_topic_details>get_topic_details>get_topic_details>get_topic_details | 1 | 33.33 |
| tev1:0.8b-bf16 | s1 | shuffle | look_backpack_left | look_around>go_to_detected_object>move_robot | send_action_goal>go_to_detected_object>send_action_goal>send_action_goal>send_action_goal | 1 | 33.33 |
| tev1:0.8b-bf16 | s1 | shuffle | look_backpack_left | look_around>go_to_detected_object>move_robot | get_action_status>get_action_status>get_action_status>get_action_status>get_action_status | 1 | 33.33 |
| tev1:0.8b-bf16 | s1 | shuffle | look_then_person | look_around>go_to_detected_object | get_battery_state>get_battery_state>get_battery_state>get_battery_state>get_battery_state | 1 | 33.33 |
| tev1:0.8b-bf16 | s1 | shuffle | look_then_person | look_around>go_to_detected_object | connect_to_robot>connect_to_robot>connect_to_robot>connect_to_robot>connect_to_robot | 1 | 33.33 |
| tev1:0.8b-bf16 | s1 | shuffle | look_then_person | look_around>go_to_detected_object | get_parameter>get_parameter>get_parameter>get_parameter>get_parameter | 1 | 33.33 |
| tev1:0.8b-bf16 | s1 | shuffle | person_then_stop | go_to_detected_object>stop_robot | get_service_type>get_service_type>get_service_type>get_service_type>get_service_type | 1 | 33.33 |
| tev1:0.8b-bf16 | s1 | shuffle | person_then_stop | go_to_detected_object>stop_robot | go_to_detected_object>stop_robot>stop_robot>stop_robot>stop_robot | 1 | 33.33 |
| tev1:0.8b-bf16 | s1 | shuffle | person_then_stop | go_to_detected_object>stop_robot | move_robot>move_robot>move_robot>move_robot>move_robot | 1 | 33.33 |
| tev1:4b-q4_K_M | s1 | shuffle | battery_and_look | get_battery_state>look_around | get_battery_state | 3 | 100.00 |
| tev1:4b-q4_K_M | s1 | shuffle | go_then_right | go_to_detected_object>move_robot | go_to_detected_object>move_robot | 3 | 100.00 |
| tev1:4b-q4_K_M | s1 | shuffle | look_backpack_left | look_around>go_to_detected_object>move_robot | go_to_detected_object>move_robot | 3 | 100.00 |
| tev1:4b-q4_K_M | s1 | shuffle | look_then_person | look_around>go_to_detected_object | go_to_detected_object | 3 | 100.00 |
| tev1:4b-q4_K_M | s1 | shuffle | person_then_stop | go_to_detected_object>stop_robot | go_to_detected_object>stop_robot | 3 | 100.00 |
| tev1:4b-q4_K_M | s1 | shuffle | battery_and_look | get_battery_state>look_around | get_battery_state | 2 | 66.67 |
| tev1:4b-q4_K_M | s1 | shuffle | battery_and_look | get_battery_state>look_around | get_battery_state>get_battery_state | 1 | 33.33 |
| tev1:4b-q4_K_M | s1 | shuffle | go_then_right | go_to_detected_object>move_robot | go_to_detected_object>move_robot | 3 | 100.00 |
| tev1:4b-q4_K_M | s1 | shuffle | look_backpack_left | look_around>go_to_detected_object>move_robot | go_to_detected_object>move_robot | 3 | 100.00 |
| tev1:4b-q4_K_M | s1 | shuffle | look_then_person | look_around>go_to_detected_object | look_around>go_to_detected_object | 1 | 33.33 |
| tev1:4b-q4_K_M | s1 | shuffle | look_then_person | look_around>go_to_detected_object | go_to_detected_object | 1 | 33.33 |
| tev1:4b-q4_K_M | s1 | shuffle | look_then_person | look_around>go_to_detected_object | go_to_detected_object>look_around | 1 | 33.33 |
| tev1:4b-q4_K_M | s1 | shuffle | person_then_stop | go_to_detected_object>stop_robot | go_to_detected_object>stop_robot | 3 | 100.00 |
| tev1:4b-q4_K_M | s1 | shuffle | battery_and_look | get_battery_state>look_around | get_battery_state>get_battery_state | 3 | 100.00 |
| tev1:4b-q4_K_M | s1 | shuffle | go_then_right | go_to_detected_object>move_robot | go_to_detected_object>move_robot | 3 | 100.00 |
| tev1:4b-q4_K_M | s1 | shuffle | look_backpack_left | look_around>go_to_detected_object>move_robot | go_to_detected_object>move_robot | 3 | 100.00 |
| tev1:4b-q4_K_M | s1 | shuffle | look_then_person | look_around>go_to_detected_object | look_around>go_to_detected_object | 3 | 100.00 |
| tev1:4b-q4_K_M | s1 | shuffle | person_then_stop | go_to_detected_object>stop_robot | go_to_detected_object>stop_robot | 3 | 100.00 |
| tev1:4b-q4_K_M | s1 | shuffle | battery_and_look | get_battery_state>look_around | get_battery_state>get_battery_state | 2 | 66.67 |
| tev1:4b-q4_K_M | s1 | shuffle | battery_and_look | get_battery_state>look_around | get_battery_state | 1 | 33.33 |
| tev1:4b-q4_K_M | s1 | shuffle | go_then_right | go_to_detected_object>move_robot | move_robot>go_to_detected_object>move_robot | 2 | 66.67 |
| tev1:4b-q4_K_M | s1 | shuffle | go_then_right | go_to_detected_object>move_robot | go_to_detected_object>move_robot | 1 | 33.33 |
| tev1:4b-q4_K_M | s1 | shuffle | look_backpack_left | look_around>go_to_detected_object>move_robot | go_to_detected_object>move_robot | 3 | 100.00 |
| tev1:4b-q4_K_M | s1 | shuffle | look_then_person | look_around>go_to_detected_object | go_to_detected_object | 2 | 66.67 |
| tev1:4b-q4_K_M | s1 | shuffle | look_then_person | look_around>go_to_detected_object | look_around>go_to_detected_object | 1 | 33.33 |
| tev1:4b-q4_K_M | s1 | shuffle | person_then_stop | go_to_detected_object>stop_robot | go_to_detected_object>stop_robot | 3 | 100.00 |
| tev1:4b-q4_K_M | s1 | shuffle | battery_and_look | get_battery_state>look_around | get_battery_state>get_battery_state | 3 | 100.00 |
| tev1:4b-q4_K_M | s1 | shuffle | go_then_right | go_to_detected_object>move_robot | go_to_detected_object>move_robot | 2 | 66.67 |
| tev1:4b-q4_K_M | s1 | shuffle | go_then_right | go_to_detected_object>move_robot | move_robot>go_to_detected_object>move_robot | 1 | 33.33 |
| tev1:4b-q4_K_M | s1 | shuffle | look_backpack_left | look_around>go_to_detected_object>move_robot | go_to_detected_object>move_robot | 3 | 100.00 |
| tev1:4b-q4_K_M | s1 | shuffle | look_then_person | look_around>go_to_detected_object | look_around>go_to_detected_object | 2 | 66.67 |
| tev1:4b-q4_K_M | s1 | shuffle | look_then_person | look_around>go_to_detected_object | go_to_detected_object>look_around | 1 | 33.33 |
| tev1:4b-q4_K_M | s1 | shuffle | person_then_stop | go_to_detected_object>stop_robot | go_to_detected_object>stop_robot | 2 | 66.67 |
| tev1:4b-q4_K_M | s1 | shuffle | person_then_stop | go_to_detected_object>stop_robot | stop_robot | 1 | 33.33 |

## Board load (per request, with the idle baseline)

| model | backend | query | ram_used_mb_mean | ram_used_mb_baseline | cpu_load_pct_mean | gr3d_load_pct_mean | power_vdd_in_mw_mean | power_above_baseline_mw | energy_mj_per_request | temp_tj_c_max | tegrastats_samples_per_request |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| granite4:350m | llm | battery_and_look | 6174.9 | 4285.5 | 58.17 | 53.00 | 11753 | 4889 | 19068 | 67.4 | 3.0 |
| granite4:350m | llm | go_then_right | 5854.2 | 4285.5 | 61.11 | 46.78 | 12266 | 5403 | 32520 | 65.7 | 4.3 |
| granite4:350m | llm | look_backpack_left | 4815.8 | 4285.5 | 60.94 | 66.09 | 12548 | 5684 | 38414 | 66.7 | 5.0 |
| granite4:350m | llm | look_then_person | 5732.4 | 4285.5 | 57.44 | 56.12 | 10346 | 3482 | 21816 | 61.4 | 4.3 |
| granite4:350m | llm | person_then_stop | 6028.7 | 4285.5 | 59.60 | 63.83 | 12550 | 5686 | 27247 | 63.5 | 4.0 |
| granite4:350m | llm | battery_and_look | 6144.9 | 4285.5 | 54.33 | 52.00 | 11751 | 4887 | 15171 | 66.8 | 3.3 |
| granite4:350m | llm | go_then_right | 5909.0 | 4285.5 | 60.36 | 52.47 | 12344 | 5480 | 32980 | 60.4 | 4.3 |
| granite4:350m | llm | look_backpack_left | 6649.6 | 4285.5 | 61.06 | 57.93 | 12081 | 5217 | 38891 | 65.0 | 5.3 |
| granite4:350m | llm | look_then_person | 4779.5 | 4285.5 | 57.02 | 56.95 | 11372 | 4508 | 27317 | 66.8 | 4.7 |
| granite4:350m | llm | person_then_stop | 5172.2 | 4285.5 | 57.99 | 58.58 | 11230 | 4366 | 24195 | 66.7 | 4.0 |
| granite4:350m | llm | battery_and_look | 5309.1 | 4285.5 | 53.49 | 25.76 | 8648 | 1784 | 13029 | 67.8 | 8.7 |
| granite4:350m | llm | go_then_right | 5198.3 | 4285.5 | 58.90 | 55.83 | 10788 | 3925 | 26366 | 66.2 | 4.3 |
| granite4:350m | llm | look_backpack_left | 5049.9 | 4285.5 | 60.04 | 48.90 | 11266 | 4402 | 36834 | 67.6 | 5.3 |
| granite4:350m | llm | look_then_person | 6005.6 | 4285.5 | 58.68 | 65.17 | 10438 | 3574 | 25821 | 65.1 | 4.0 |
| granite4:350m | llm | person_then_stop | 6317.2 | 4285.5 | 58.80 | 61.83 | 12266 | 5402 | 30744 | 64.9 | 4.7 |
| granite4:350m | llm | battery_and_look | 5152.5 | 4285.5 | 52.54 | 54.03 | 12712 | 5848 | 23406 | 67.7 | 3.3 |
| granite4:350m | llm | go_then_right | 5742.7 | 4285.5 | 56.88 | 52.77 | 12834 | 5970 | 33507 | 62.0 | 4.7 |
| granite4:350m | llm | look_backpack_left | 4890.0 | 4285.5 | 58.71 | 58.59 | 12743 | 5880 | 41495 | 68.0 | 5.0 |
| granite4:350m | llm | look_then_person | 5455.7 | 4285.5 | 57.87 | 55.87 | 13348 | 6484 | 38287 | 67.3 | 5.0 |
| granite4:350m | llm | person_then_stop | 6795.5 | 4285.5 | 58.40 | 49.33 | 12875 | 6011 | 38057 | 66.4 | 5.0 |
| granite4:350m | llm | battery_and_look | 5487.9 | 4285.5 | 51.87 | 44.22 | 12017 | 5153 | 26495 | 68.2 | 4.7 |
| granite4:350m | llm | go_then_right | 5356.3 | 4285.5 | 57.34 | 54.92 | 12165 | 5301 | 61584 | 64.3 | 5.3 |
| granite4:350m | llm | look_backpack_left | 5503.9 | 4285.5 | 58.58 | 65.22 | 12796 | 5932 | 49647 | 66.3 | 6.0 |
| granite4:350m | llm | look_then_person | 5370.9 | 4285.5 | 56.76 | 53.86 | 12784 | 5920 | 45702 | 68.2 | 5.7 |
| granite4:350m | llm | person_then_stop | 5484.6 | 4285.5 | 56.97 | 48.95 | 12433 | 5569 | 38100 | 64.7 | 5.0 |
| granite4:3b | llm | battery_and_look | 5109.1 | 5892.0 | 27.14 | 54.11 | 12436 | 5714 | 97495 | 73.1 | 21.0 |
| granite4:3b | llm | go_then_right | 5481.9 | 5892.0 | 29.69 | 72.55 | 14497 | 7776 | 94461 | 74.2 | 8.3 |
| granite4:3b | llm | look_backpack_left | 4995.6 | 5892.0 | 30.16 | 75.48 | 15412 | 8690 | 116690 | 74.5 | 9.7 |
| granite4:3b | llm | look_then_person | 6293.7 | 5892.0 | 30.06 | 72.19 | 15147 | 8426 | 121456 | 68.2 | 10.0 |
| granite4:3b | llm | person_then_stop | 4607.7 | 5892.0 | 22.13 | 27.97 | 7303 | 581 | 43524 | 67.1 | 16.3 |
| granite4:3b | llm | battery_and_look | 5046.5 | 5892.0 | 26.58 | 55.66 | 12778 | 6057 | 117605 | 74.6 | 22.7 |
| granite4:3b | llm | go_then_right | 5486.9 | 5892.0 | 27.01 | 69.43 | 13737 | 7015 | 80007 | 65.9 | 8.0 |
| granite4:3b | llm | look_backpack_left | 5342.1 | 5892.0 | 30.41 | 73.84 | 13615 | 6893 | 110909 | 72.6 | 10.0 |
| granite4:3b | llm | look_then_person | 4912.8 | 5892.0 | 28.87 | 70.65 | 13006 | 6284 | 92944 | 74.6 | 9.0 |
| granite4:3b | llm | person_then_stop | 6383.5 | 5892.0 | 31.49 | 72.93 | 13375 | 6654 | 66527 | 73.9 | 6.7 |
| granite4:3b | llm | battery_and_look | 4064.0 | 5892.0 | 23.89 | 34.80 | 9585 | 2864 | 127005 | 71.5 | 19.3 |
| granite4:3b | llm | go_then_right | 6000.9 | 5892.0 | 27.70 | 73.71 | 14702 | 7980 | 109106 | 73.4 | 9.0 |
| granite4:3b | llm | look_backpack_left | 5637.8 | 5892.0 | 30.73 | 74.51 | 16258 | 9536 | 194087 | 74.7 | 13.7 |
| granite4:3b | llm | look_then_person | 5857.4 | 5892.0 | 28.86 | 78.39 | 15975 | 9253 | 157190 | 72.2 | 12.0 |
| granite4:3b | llm | person_then_stop | 5565.8 | 5892.0 | 25.10 | 74.08 | 14538 | 7816 | 93337 | 72.6 | 8.7 |
| granite4:3b | llm | battery_and_look | 4848.9 | 5892.0 | 21.17 | 79.99 | 15121 | 8400 | 115601 | 74.1 | 9.0 |
| granite4:3b | llm | go_then_right | 6311.9 | 5892.0 | 22.96 | 76.67 | 13841 | 7119 | 130064 | 69.4 | 11.7 |
| granite4:3b | llm | look_backpack_left | 5828.2 | 5892.0 | 36.04 | 80.45 | 16703 | 9981 | 230081 | 74.6 | 15.0 |
| granite4:3b | llm | look_then_person | 5642.5 | 5892.0 | 25.72 | 75.45 | 14584 | 7862 | 174290 | 74.5 | 14.3 |
| granite4:3b | llm | person_then_stop | 5971.7 | 5892.0 | 23.19 | 75.14 | 14099 | 7378 | 135060 | 73.8 | 11.3 |
| granite4:3b | llm | battery_and_look | 5725.9 | 5892.0 | 20.87 | 77.52 | 14691 | 7970 | 150689 | 74.6 | 12.3 |
| granite4:3b | llm | go_then_right | 6536.3 | 5892.0 | 19.79 | 53.36 | 10929 | 4207 | 161899 | 69.8 | 12.7 |
| granite4:3b | llm | look_backpack_left | 5884.0 | 5892.0 | 24.52 | 83.43 | 15741 | 9020 | 219107 | 74.5 | 15.7 |
| granite4:3b | llm | look_then_person | 6691.4 | 5892.0 | 22.64 | 80.47 | 15309 | 8587 | 183452 | 74.6 | 13.7 |
| granite4:3b | llm | person_then_stop | 5133.5 | 5892.0 | 30.01 | 52.14 | 11635 | 4913 | 175785 | 70.8 | 9.7 |
| lfm2.5-thinking:1.2b | llm | battery_and_look | 4992.3 | 3404.9 | 58.80 | 85.06 | 18115 | 14268 | 248051 | 73.9 | 14.7 |
| lfm2.5-thinking:1.2b | llm | go_then_right | 3742.4 | 3404.9 | 61.01 | 90.48 | 19627 | 15781 | 767042 | 74.3 | 40.3 |
| lfm2.5-thinking:1.2b | llm | look_backpack_left | 4843.5 | 3404.9 | 60.13 | 88.84 | 18897 | 15051 | 608199 | 74.3 | 33.7 |
| lfm2.5-thinking:1.2b | llm | look_then_person | 3727.4 | 3404.9 | 60.57 | 89.38 | 19130 | 15284 | 603737 | 74.5 | 33.7 |
| lfm2.5-thinking:1.2b | llm | person_then_stop | 3933.5 | 3404.9 | 59.18 | 89.10 | 19520 | 15674 | 569497 | 74.3 | 31.3 |
| lfm2.5-thinking:1.2b | llm | battery_and_look | 4985.7 | 3404.9 | 49.02 | 70.24 | 16028 | 12182 | 106280 | 73.1 | 8.7 |
| lfm2.5-thinking:1.2b | llm | go_then_right | 3822.0 | 3404.9 | 58.92 | 88.52 | 19330 | 15483 | 527519 | 74.2 | 29.3 |
| lfm2.5-thinking:1.2b | llm | look_backpack_left | 4450.9 | 3404.9 | 61.24 | 90.92 | 19633 | 15787 | 875578 | 74.2 | 45.7 |
| lfm2.5-thinking:1.2b | llm | look_then_person | 4835.0 | 3404.9 | 58.24 | 84.86 | 18358 | 14512 | 477683 | 74.2 | 28.0 |
| lfm2.5-thinking:1.2b | llm | person_then_stop | 4192.0 | 3404.9 | 55.99 | 83.33 | 18439 | 14593 | 305231 | 74.1 | 18.7 |
| lfm2.5-thinking:1.2b | llm | battery_and_look | 5278.9 | 3404.9 | 47.50 | 75.35 | 16422 | 12576 | 126830 | 73.4 | 9.7 |
| lfm2.5-thinking:1.2b | llm | go_then_right | 4184.7 | 3404.9 | 60.62 | 90.65 | 19347 | 15501 | 660073 | 74.3 | 35.7 |
| lfm2.5-thinking:1.2b | llm | look_backpack_left | 4016.7 | 3404.9 | 56.96 | 85.42 | 18784 | 14938 | 431305 | 74.1 | 24.3 |
| lfm2.5-thinking:1.2b | llm | look_then_person | 3871.7 | 3404.9 | 58.91 | 88.51 | 19257 | 15411 | 598408 | 74.3 | 33.3 |
| lfm2.5-thinking:1.2b | llm | person_then_stop | 4168.5 | 3404.9 | 56.45 | 84.80 | 18272 | 14425 | 403711 | 74.0 | 24.3 |
| lfm2.5-thinking:1.2b | llm | battery_and_look | 5078.2 | 3404.9 | 44.81 | 77.83 | 16331 | 12485 | 141315 | 73.2 | 10.3 |
| lfm2.5-thinking:1.2b | llm | go_then_right | 3718.0 | 3404.9 | 57.00 | 88.67 | 18949 | 15103 | 593925 | 74.3 | 33.7 |
| lfm2.5-thinking:1.2b | llm | look_backpack_left | 4792.4 | 3404.9 | 56.91 | 88.56 | 18837 | 14991 | 572154 | 74.4 | 31.7 |
| lfm2.5-thinking:1.2b | llm | look_then_person | 4387.1 | 3404.9 | 57.35 | 87.95 | 18775 | 14928 | 465955 | 74.4 | 26.0 |
| lfm2.5-thinking:1.2b | llm | person_then_stop | 4579.4 | 3404.9 | 56.29 | 88.02 | 18961 | 15115 | 463314 | 74.2 | 26.0 |
| lfm2.5-thinking:1.2b | llm | battery_and_look | 4390.2 | 3404.9 | 41.17 | 74.83 | 15345 | 11499 | 126597 | 73.3 | 10.3 |
| lfm2.5-thinking:1.2b | llm | go_then_right | 4125.0 | 3404.9 | 56.39 | 88.67 | 18864 | 15018 | 597999 | 74.3 | 33.0 |
| lfm2.5-thinking:1.2b | llm | look_backpack_left | 4454.4 | 3404.9 | 54.29 | 86.84 | 17944 | 14097 | 469599 | 74.3 | 27.3 |
| lfm2.5-thinking:1.2b | llm | look_then_person | 5312.7 | 3404.9 | 56.16 | 89.31 | 19231 | 15384 | 621041 | 74.3 | 33.3 |
| lfm2.5-thinking:1.2b | llm | person_then_stop | 3440.9 | 3404.9 | 56.61 | 86.11 | 18589 | 14743 | 480649 | 74.1 | 26.7 |
| nemotron-3-nano:4b | llm | battery_and_look | 5921.1 | 6163.3 | 25.22 | 53.58 | 12968 | 9042 | 224776 | 76.0 | 14.0 |
| nemotron-3-nano:4b | llm | go_then_right | 5189.8 | 6163.3 | 21.20 | 27.70 | 8874 | 4949 | 344914 | 76.0 | 49.7 |
| nemotron-3-nano:4b | llm | look_backpack_left | 5830.2 | 6163.3 | 25.53 | 47.41 | 12194 | 8268 | 2529348 | 74.3 | 113.3 |
| nemotron-3-nano:4b | llm | look_then_person | 5376.9 | 6163.3 | 30.53 | 70.76 | 15755 | 11829 | 692694 | 78.8 | 53.0 |
| nemotron-3-nano:4b | llm | person_then_stop | 5578.4 | 6163.3 | 28.41 | 66.92 | 14849 | 10924 | 251171 | 74.6 | 32.0 |
| nemotron-3-nano:4b | llm | battery_and_look | 6303.6 | 6163.3 | 21.94 | 43.98 | 11720 | 7794 | 217075 | 75.8 | 12.0 |
| nemotron-3-nano:4b | llm | go_then_right | 5689.5 | 6163.3 | 28.36 | 65.79 | 14921 | 10995 | 272925 | 74.2 | 31.3 |
| nemotron-3-nano:4b | llm | look_backpack_left | 5885.8 | 6163.3 | 24.96 | 45.49 | 11940 | 8014 | 367171 | 79.0 | 77.7 |
| nemotron-3-nano:4b | llm | look_then_person | 5106.2 | 6163.3 | 29.88 | 71.99 | 15790 | 11865 | 974172 | 74.5 | 67.3 |
| nemotron-3-nano:4b | llm | person_then_stop | 5393.6 | 6163.3 | 29.50 | 64.88 | 15258 | 11332 | 229467 | 77.6 | 47.0 |
| nemotron-3-nano:4b | llm | battery_and_look | 5533.2 | 6163.3 | 24.46 | 61.61 | 14407 | 10481 | 169102 | 75.5 | 25.7 |
| nemotron-3-nano:4b | llm | go_then_right | 6057.3 | 6163.3 | 28.39 | 60.55 | 14362 | 10436 | 1949975 | 76.6 | 70.7 |
| nemotron-3-nano:4b | llm | look_backpack_left | 6053.6 | 6163.3 | 34.67 | 89.96 | 19450 | 15525 | 996913 | 77.4 | 82.3 |
| nemotron-3-nano:4b | llm | look_then_person | 6250.1 | 6163.3 | 32.28 | 84.19 | 18744 | 14819 | 595984 | 76.3 | 33.3 |
| nemotron-3-nano:4b | llm | person_then_stop | 5151.7 | 6163.3 | 31.10 | 75.73 | 16448 | 12523 | 810386 | 76.2 | 61.0 |
| nemotron-3-nano:4b | llm | battery_and_look | 5537.2 | 6163.3 | 23.30 | 80.11 | 16736 | 12810 | 266502 | 70.8 | 17.3 |
| nemotron-3-nano:4b | llm | go_then_right | 6002.4 | 6163.3 | 27.07 | 61.43 | 14702 | 10777 | 1601757 | 79.3 | 58.3 |
| nemotron-3-nano:4b | llm | look_backpack_left | 5049.9 | 6163.3 | 30.39 | 73.22 | 16724 | 12798 | 1981385 | 77.2 | 136.3 |
| nemotron-3-nano:4b | llm | look_then_person | 5337.7 | 6163.3 | 26.64 | 73.42 | 15711 | 11785 | 467204 | 76.8 | 43.7 |
| nemotron-3-nano:4b | llm | person_then_stop | 6406.4 | 6163.3 | 28.34 | 86.53 | 18547 | 14622 | 539998 | 77.3 | 30.7 |
| nemotron-3-nano:4b | llm | battery_and_look | 5899.2 | 6163.3 | 25.31 | 59.30 | 14042 | 10116 | 1370245 | 77.3 | 53.0 |
| nemotron-3-nano:4b | llm | go_then_right | 6527.5 | 6163.3 | 14.38 | 2.00 | 4557 | 631 |  | 73.2 | 19.7 |
| nemotron-3-nano:4b | llm | look_backpack_left | 5439.7 | 6163.3 | 27.05 | 75.58 | 16432 | 12507 | 662345 | 77.0 | 55.0 |
| nemotron-3-nano:4b | llm | look_then_person | 5919.1 | 6163.3 | 30.86 | 90.72 | 19030 | 15105 | 1585629 | 75.1 | 84.0 |
| nemotron-3-nano:4b | llm | person_then_stop | 5762.5 | 6163.3 | 26.41 | 62.80 | 14723 | 10798 | 2045880 | 76.2 | 73.3 |
| qwen3.5:0.8b-bf16 | llm | battery_and_look | 4332.6 | 4689.0 | 30.06 | 55.50 | 11200 | 7318 | 254137 | 74.3 | 34.7 |
| qwen3.5:0.8b-bf16 | llm | go_then_right | 4982.5 | 4689.0 | 34.23 | 68.87 | 13256 | 9374 | 354606 | 74.2 | 28.0 |
| qwen3.5:0.8b-bf16 | llm | look_backpack_left | 5871.9 | 4689.0 | 33.88 | 68.38 | 13981 | 10099 | 469743 | 74.3 | 35.7 |
| qwen3.5:0.8b-bf16 | llm | look_then_person | 4870.8 | 4689.0 | 34.16 | 72.28 | 12528 | 8647 | 444509 | 74.5 | 37.0 |
| qwen3.5:0.8b-bf16 | llm | person_then_stop | 5689.3 | 4689.0 | 33.03 | 69.76 | 13458 | 9577 | 341962 | 74.1 | 27.3 |
| qwen3.5:0.8b-bf16 | llm | battery_and_look | 5584.2 | 4689.0 | 32.70 | 66.90 | 12634 | 8752 | 251172 | 73.9 | 22.0 |
| qwen3.5:0.8b-bf16 | llm | go_then_right | 6099.9 | 4689.0 | 32.08 | 63.65 | 12947 | 9065 | 827475 | 74.3 | 65.0 |
| qwen3.5:0.8b-bf16 | llm | look_backpack_left | 5531.8 | 4689.0 | 32.61 | 64.25 | 12517 | 8635 | 682700 | 74.0 | 66.0 |
| qwen3.5:0.8b-bf16 | llm | look_then_person | 5844.5 | 4689.0 | 33.95 | 69.23 | 13480 | 9598 | 378386 | 74.2 | 29.7 |
| qwen3.5:0.8b-bf16 | llm | person_then_stop | 5584.8 | 4689.0 | 32.45 | 66.48 | 12916 | 9035 | 277460 | 74.0 | 23.7 |
| qwen3.5:0.8b-bf16 | llm | battery_and_look | 5575.5 | 4689.0 | 32.97 | 69.74 | 13285 | 9404 | 296961 | 74.0 | 24.7 |
| qwen3.5:0.8b-bf16 | llm | go_then_right | 6384.2 | 4689.0 | 30.42 | 56.64 | 12079 | 8198 | 462360 | 74.2 | 44.7 |
| qwen3.5:0.8b-bf16 | llm | look_backpack_left | 4705.1 | 4689.0 | 32.30 | 65.65 | 12872 | 8991 | 562479 | 74.2 | 56.0 |
| qwen3.5:0.8b-bf16 | llm | look_then_person | 5388.7 | 4689.0 | 31.28 | 57.85 | 12297 | 8415 | 463857 | 74.2 | 49.3 |
| qwen3.5:0.8b-bf16 | llm | person_then_stop | 5426.8 | 4689.0 | 27.30 | 45.05 | 10084 | 6202 | 457798 | 74.1 | 28.7 |
| qwen3.5:0.8b-bf16 | llm | battery_and_look | 5746.7 | 4689.0 | 32.37 | 72.60 | 13287 | 9406 | 302373 | 74.5 | 24.7 |
| qwen3.5:0.8b-bf16 | llm | go_then_right | 5815.0 | 4689.0 | 34.11 | 75.23 | 14236 | 10354 | 1069664 | 74.5 | 77.0 |
| qwen3.5:0.8b-bf16 | llm | look_backpack_left | 4636.8 | 4689.0 | 33.84 | 67.34 | 14019 | 10137 | 470236 | 74.2 | 34.3 |
| qwen3.5:0.8b-bf16 | llm | look_then_person | 5374.6 | 4689.0 | 32.96 | 69.41 | 13656 | 9774 | 406756 | 74.2 | 31.0 |
| qwen3.5:0.8b-bf16 | llm | person_then_stop | 5139.1 | 4689.0 | 33.18 | 74.72 | 13155 | 9273 | 403015 | 74.3 | 32.0 |
| qwen3.5:0.8b-bf16 | llm | battery_and_look | 5270.7 | 4689.0 | 33.30 | 74.16 | 13744 | 9862 | 377007 | 74.4 | 28.7 |
| qwen3.5:0.8b-bf16 | llm | go_then_right | 5305.4 | 4689.0 | 32.99 | 69.64 | 13674 | 9793 | 604138 | 73.4 | 46.3 |
| qwen3.5:0.8b-bf16 | llm | look_backpack_left | 5483.4 | 4689.0 | 33.48 | 73.91 | 14214 | 10332 | 597163 | 72.5 | 43.0 |
| qwen3.5:0.8b-bf16 | llm | look_then_person | 5409.0 | 4689.0 | 26.80 | 46.66 | 10599 | 6717 | 479649 | 74.5 | 29.0 |
| qwen3.5:0.8b-bf16 | llm | person_then_stop | 4985.0 | 4689.0 | 33.68 | 71.35 | 13920 | 10038 | 698401 | 74.1 | 51.3 |
| qwen3.5:2b-q8_0 | llm | battery_and_look | 6378.4 | 5938.1 | 34.05 | 65.76 | 14005 | 10089 | 238681 | 74.5 | 19.3 |
| qwen3.5:2b-q8_0 | llm | go_then_right | 5431.5 | 5938.1 | 30.82 | 54.26 | 12754 | 8838 | 211802 | 74.2 | 32.3 |
| qwen3.5:2b-q8_0 | llm | look_backpack_left | 6493.1 | 5938.1 | 35.16 | 73.65 | 14784 | 10868 | 358698 | 73.6 | 26.0 |
| qwen3.5:2b-q8_0 | llm | look_then_person | 6176.6 | 5938.1 | 34.63 | 66.53 | 16085 | 12169 | 313364 | 74.7 | 21.3 |
| qwen3.5:2b-q8_0 | llm | person_then_stop | 5066.4 | 5938.1 | 30.18 | 46.38 | 13039 | 9123 | 201021 | 74.3 | 32.7 |
| qwen3.5:2b-q8_0 | llm | battery_and_look | 6014.8 | 5938.1 | 26.68 | 42.42 | 11135 | 7219 | 206137 | 73.1 | 15.3 |
| qwen3.5:2b-q8_0 | llm | go_then_right | 5644.5 | 5938.1 | 34.43 | 69.42 | 15205 | 11289 | 295355 | 74.2 | 21.0 |
| qwen3.5:2b-q8_0 | llm | look_backpack_left | 5788.5 | 5938.1 | 36.62 | 75.83 | 16056 | 12140 | 550350 | 74.6 | 35.3 |
| qwen3.5:2b-q8_0 | llm | look_then_person | 6144.9 | 5938.1 | 28.10 | 45.89 | 11681 | 7764 | 350863 | 74.4 | 20.7 |
| qwen3.5:2b-q8_0 | llm | person_then_stop | 5500.9 | 5938.1 | 30.08 | 53.88 | 12544 | 8627 | 200991 | 74.2 | 32.3 |
| qwen3.5:2b-q8_0 | llm | battery_and_look | 6002.3 | 5938.1 | 31.99 | 70.14 | 12629 | 8713 | 195613 | 74.1 | 17.3 |
| qwen3.5:2b-q8_0 | llm | go_then_right | 5306.7 | 5938.1 | 31.94 | 55.68 | 12815 | 8898 | 399645 | 74.1 | 46.0 |
| qwen3.5:2b-q8_0 | llm | look_backpack_left | 5911.5 | 5938.1 | 35.52 | 70.75 | 15080 | 11164 | 387504 | 71.5 | 27.3 |
| qwen3.5:2b-q8_0 | llm | look_then_person | 5930.1 | 5938.1 | 34.47 | 71.43 | 15377 | 11461 | 402456 | 74.4 | 28.3 |
| qwen3.5:2b-q8_0 | llm | person_then_stop | 6286.3 | 5938.1 | 34.93 | 71.86 | 15062 | 11146 | 502151 | 74.8 | 34.3 |
| qwen3.5:2b-q8_0 | llm | battery_and_look | 6676.2 | 5938.1 | 30.35 | 72.35 | 16223 | 12306 | 200279 | 74.0 | 13.7 |
| qwen3.5:2b-q8_0 | llm | go_then_right | 5610.3 | 5938.1 | 25.18 | 34.72 | 9752 | 5836 | 645339 | 74.5 | 50.3 |
| qwen3.5:2b-q8_0 | llm | look_backpack_left | 5969.8 | 5938.1 | 34.81 | 74.92 | 15177 | 11261 | 508454 | 68.4 | 34.7 |
| qwen3.5:2b-q8_0 | llm | look_then_person | 5873.5 | 5938.1 | 33.67 | 66.24 | 15863 | 11947 | 468497 | 74.6 | 32.0 |
| qwen3.5:2b-q8_0 | llm | person_then_stop | 6082.6 | 5938.1 | 27.94 | 48.57 | 11703 | 7787 | 551435 | 74.5 | 29.0 |
| qwen3.5:2b-q8_0 | llm | battery_and_look | 5857.3 | 5938.1 | 28.41 | 68.55 | 14648 | 10731 | 194276 | 74.2 | 15.3 |
| qwen3.5:2b-q8_0 | llm | go_then_right | 6213.9 | 5938.1 | 33.79 | 73.03 | 15654 | 11738 | 482246 | 74.5 | 32.7 |
| qwen3.5:2b-q8_0 | llm | look_backpack_left | 5998.5 | 5938.1 | 33.89 | 68.01 | 14951 | 11034 | 510650 | 73.0 | 36.0 |
| qwen3.5:2b-q8_0 | llm | look_then_person | 6013.3 | 5938.1 | 26.39 | 48.03 | 10822 | 6906 | 339339 | 70.5 | 21.3 |
| qwen3.5:2b-q8_0 | llm | person_then_stop | 5416.2 | 5938.1 | 34.46 | 72.06 | 15689 | 11773 | 491007 | 74.6 | 32.7 |
| qwen3.5:4b-q4_K_M | llm | battery_and_look | 5873.9 | 1749.0 | 19.44 | 29.46 | 8842 | 4855 | 180684 | 71.8 | 34.0 |
| qwen3.5:4b-q4_K_M | llm | go_then_right | 5977.3 | 1749.0 | 25.09 | 61.99 | 13944 | 9957 | 550266 | 74.6 | 56.3 |
| qwen3.5:4b-q4_K_M | llm | look_backpack_left | 5929.6 | 1749.0 | 25.05 | 63.99 | 14594 | 10606 | 511431 | 73.5 | 54.3 |
| qwen3.5:4b-q4_K_M | llm | look_then_person | 6377.0 | 1749.0 | 26.73 | 78.85 | 17123 | 13136 | 527843 | 74.8 | 32.3 |
| qwen3.5:4b-q4_K_M | llm | person_then_stop | 6452.0 | 1749.0 | 22.72 | 47.95 | 11138 | 7150 | 338824 | 74.7 | 21.0 |
| qwen3.5:4b-q4_K_M | llm | battery_and_look | 5818.1 | 1749.0 | 19.09 | 35.98 | 8970 | 4983 | 163422 | 71.1 | 32.3 |
| qwen3.5:4b-q4_K_M | llm | go_then_right | 5424.9 | 1749.0 | 18.37 | 18.44 | 6587 | 2599 | 182498 | 72.1 | 56.7 |
| qwen3.5:4b-q4_K_M | llm | look_backpack_left | 6076.0 | 1749.0 | 25.08 | 59.03 | 13693 | 9705 | 494155 | 74.8 | 54.7 |
| qwen3.5:4b-q4_K_M | llm | look_then_person | 6658.1 | 1749.0 | 22.39 | 46.62 | 11602 | 7615 | 335805 | 70.0 | 20.0 |
| qwen3.5:4b-q4_K_M | llm | person_then_stop | 5946.5 | 1749.0 | 16.77 | 14.37 | 6146 | 2158 | 414614 | 70.1 | 40.3 |
| qwen3.5:4b-q4_K_M | llm | battery_and_look | 5351.2 | 1749.0 | 21.19 | 42.56 | 10386 | 6398 | 200957 | 72.3 | 55.3 |
| qwen3.5:4b-q4_K_M | llm | go_then_right | 5941.0 | 1749.0 | 25.08 | 68.05 | 13988 | 10000 | 547892 | 74.5 | 59.0 |
| qwen3.5:4b-q4_K_M | llm | look_backpack_left | 5937.9 | 1749.0 | 20.23 | 35.27 | 9894 | 5906 | 439368 | 74.2 | 44.3 |
| qwen3.5:4b-q4_K_M | llm | look_then_person | 6384.5 | 1749.0 | 26.23 | 77.63 | 16761 | 12773 | 569974 | 74.5 | 31.7 |
| qwen3.5:4b-q4_K_M | llm | person_then_stop | 6027.6 | 1749.0 | 21.14 | 38.06 | 10295 | 6307 | 676767 | 74.6 | 55.7 |
| qwen3.5:4b-q4_K_M | llm | battery_and_look | 6288.6 | 1749.0 | 15.60 | 9.20 | 5428 | 1440 | 203960 | 70.6 | 130.3 |
| qwen3.5:4b-q4_K_M | llm | go_then_right | 4758.6 | 1749.0 | 21.29 | 25.83 | 8063 | 4075 | 406165 | 74.2 | 64.3 |
| qwen3.5:4b-q4_K_M | llm | look_backpack_left | 6063.4 | 1749.0 | 20.40 | 39.81 | 10225 | 6238 | 590874 | 74.5 | 51.3 |
| qwen3.5:4b-q4_K_M | llm | look_then_person | 5946.9 | 1749.0 | 24.14 | 67.32 | 14722 | 10734 | 605339 | 71.6 | 58.7 |
| qwen3.5:4b-q4_K_M | llm | person_then_stop | 6506.5 | 1749.0 | 22.21 | 50.15 | 12140 | 8152 | 714913 | 74.7 | 35.3 |
| qwen3.5:4b-q4_K_M | llm | battery_and_look | 6400.2 | 1749.0 | 17.23 | 25.39 | 7843 | 3855 | 355043 | 73.8 | 17.0 |
| qwen3.5:4b-q4_K_M | llm | go_then_right | 6107.1 | 1749.0 | 24.40 | 70.20 | 14647 | 10659 | 858810 | 74.6 | 79.3 |
| qwen3.5:4b-q4_K_M | llm | look_backpack_left | 4756.3 | 1749.0 | 22.28 | 24.13 | 8597 | 4610 | 716151 | 67.4 | 17.3 |
| qwen3.5:4b-q4_K_M | llm | look_then_person | 6368.1 | 1749.0 | 25.01 | 81.43 | 16331 | 12343 | 702981 | 74.7 | 44.7 |
| qwen3.5:4b-q4_K_M | llm | person_then_stop | 5205.6 | 1749.0 | 22.20 | 39.39 | 10362 | 6375 | 526007 | 73.9 | 44.7 |
| tev1:0.8b-bf16 | s1 | battery_and_look | 5360.9 | 5295.7 | 38.02 | 56.00 | 11001 | 4553 | 14565 | 72.8 | 3.0 |
| tev1:0.8b-bf16 | s1 | go_then_right | 5336.7 | 5295.7 | 37.63 | 33.44 | 9063 | 2616 | 5212 | 70.7 | 3.0 |
| tev1:0.8b-bf16 | s1 | look_backpack_left | 5360.0 | 5295.7 | 37.67 | 32.00 | 6912 | 465 | 2470 | 71.2 | 2.7 |
| tev1:0.8b-bf16 | s1 | look_then_person | 5330.3 | 5295.7 | 36.23 | 60.11 | 5848 | -600 | 2148 | 69.9 | 2.3 |
| tev1:0.8b-bf16 | s1 | person_then_stop | 5343.3 | 5295.7 | 37.81 | 28.11 | 7423 | 976 | 5381 | 71.8 | 2.3 |
| tev1:0.8b-bf16 | s1 | battery_and_look | 5365.9 | 5295.7 | 38.05 | 76.82 | 15011 | 8564 | 36376 | 73.5 | 4.3 |
| tev1:0.8b-bf16 | s1 | go_then_right | 5337.3 | 5295.7 | 39.78 | 60.83 | 10126 | 3678 | 15013 | 72.2 | 3.3 |
| tev1:0.8b-bf16 | s1 | look_backpack_left | 5353.2 | 5295.7 | 37.97 | 70.56 | 13520 | 7072 | 24597 | 72.8 | 3.7 |
| tev1:0.8b-bf16 | s1 | look_then_person | 5360.2 | 5295.7 | 38.32 | 44.58 | 10887 | 4440 | 21631 | 73.4 | 3.7 |
| tev1:0.8b-bf16 | s1 | person_then_stop | 5345.2 | 5295.7 | 38.11 | 32.83 | 7686 | 1238 | 5844 | 71.1 | 2.7 |
| tev1:0.8b-bf16 | s1 | battery_and_look | 5369.1 | 5295.7 | 37.48 | 69.11 | 14162 | 7715 | 47485 | 74.4 | 5.7 |
| tev1:0.8b-bf16 | s1 | go_then_right | 5347.5 | 5295.7 | 38.36 | 69.36 | 14226 | 7778 | 37260 | 74.5 | 4.3 |
| tev1:0.8b-bf16 | s1 | look_backpack_left | 5341.1 | 5295.7 | 35.29 | 57.83 | 11806 | 5358 | 19819 | 73.2 | 3.0 |
| tev1:0.8b-bf16 | s1 | look_then_person | 5343.9 | 5295.7 | 35.76 | 28.67 | 6999 | 551 | 4660 | 71.2 | 3.0 |
| tev1:0.8b-bf16 | s1 | person_then_stop | 5352.1 | 5295.7 | 38.38 | 60.97 | 11812 | 5365 | 16916 | 73.4 | 3.0 |
| tev1:0.8b-bf16 | s1 | battery_and_look | 5364.1 | 5295.7 | 38.19 | 83.21 | 17266 | 10819 | 98089 | 74.5 | 7.0 |
| tev1:0.8b-bf16 | s1 | go_then_right | 5341.1 | 5295.7 | 38.23 | 70.76 | 16736 | 10289 | 96558 | 72.8 | 7.7 |
| tev1:0.8b-bf16 | s1 | look_backpack_left | 5351.9 | 5295.7 | 36.91 | 72.61 | 13847 | 7400 | 59987 | 74.7 | 6.0 |
| tev1:0.8b-bf16 | s1 | look_then_person | 5350.2 | 5295.7 | 37.22 | 52.57 | 12696 | 6248 | 44143 | 73.8 | 5.0 |
| tev1:0.8b-bf16 | s1 | person_then_stop | 5356.4 | 5295.7 | 38.53 | 77.64 | 14182 | 7735 | 64858 | 74.3 | 6.3 |
| tev1:0.8b-bf16 | s1 | battery_and_look | 5348.9 | 5295.7 | 37.10 | 71.48 | 17885 | 11437 | 137116 | 74.8 | 9.7 |
| tev1:0.8b-bf16 | s1 | go_then_right | 5345.7 | 5295.7 | 37.43 | 79.22 | 16035 | 9587 | 133921 | 74.7 | 10.0 |
| tev1:0.8b-bf16 | s1 | look_backpack_left | 5355.6 | 5295.7 | 37.26 | 77.61 | 16630 | 10182 | 135268 | 74.5 | 10.0 |
| tev1:0.8b-bf16 | s1 | look_then_person | 5370.3 | 5295.7 | 37.61 | 79.45 | 16778 | 10331 | 127780 | 74.6 | 9.7 |
| tev1:0.8b-bf16 | s1 | person_then_stop | 5331.2 | 5295.7 | 37.37 | 79.26 | 15884 | 9436 | 131932 | 74.5 | 10.7 |
| tev1:4b-q4_K_M | s1 | battery_and_look | 7083.2 | 3271.1 | 47.58 | 65.60 | 10734 | 4363 | 32972 | 73.8 | 5.0 |
| tev1:4b-q4_K_M | s1 | go_then_right | 7027.8 | 3271.1 | 50.71 | 66.56 | 12605 | 6234 | 81410 | 74.2 | 8.7 |
| tev1:4b-q4_K_M | s1 | look_backpack_left | 7083.9 | 3271.1 | 51.58 | 67.75 | 14313 | 7942 | 93369 | 74.4 | 8.3 |
| tev1:4b-q4_K_M | s1 | look_then_person | 7023.5 | 3271.1 | 51.85 | 63.72 | 12388 | 6017 | 53339 | 74.0 | 6.0 |
| tev1:4b-q4_K_M | s1 | person_then_stop | 7034.2 | 3271.1 | 51.51 | 73.74 | 12751 | 6380 | 71866 | 73.8 | 7.0 |
| tev1:4b-q4_K_M | s1 | battery_and_look | 7085.1 | 3271.1 | 50.40 | 74.66 | 11932 | 5561 | 60292 | 73.6 | 7.0 |
| tev1:4b-q4_K_M | s1 | go_then_right | 7028.4 | 3271.1 | 54.08 | 69.52 | 13133 | 6762 | 108133 | 74.1 | 10.7 |
| tev1:4b-q4_K_M | s1 | look_backpack_left | 7055.4 | 3271.1 | 56.32 | 65.52 | 12394 | 6024 | 105384 | 74.3 | 10.3 |
| tev1:4b-q4_K_M | s1 | look_then_person | 7081.9 | 3271.1 | 51.75 | 68.43 | 12670 | 6299 | 86583 | 74.3 | 8.3 |
| tev1:4b-q4_K_M | s1 | person_then_stop | 7051.2 | 3271.1 | 50.11 | 54.77 | 12428 | 6057 | 91865 | 73.5 | 9.7 |
| tev1:4b-q4_K_M | s1 | battery_and_look | 7098.9 | 3271.1 | 50.58 | 76.93 | 13232 | 6861 | 120701 | 74.2 | 11.3 |
| tev1:4b-q4_K_M | s1 | go_then_right | 7049.0 | 3271.1 | 52.13 | 69.95 | 14314 | 7943 | 157334 | 74.2 | 13.0 |
| tev1:4b-q4_K_M | s1 | look_backpack_left | 7045.2 | 3271.1 | 48.94 | 79.95 | 12818 | 6447 | 140082 | 74.3 | 13.0 |
| tev1:4b-q4_K_M | s1 | look_then_person | 7033.4 | 3271.1 | 51.23 | 76.64 | 12677 | 6306 | 130288 | 74.2 | 11.7 |
| tev1:4b-q4_K_M | s1 | person_then_stop | 7045.6 | 3271.1 | 49.49 | 70.09 | 13712 | 7341 | 139701 | 74.5 | 11.7 |
| tev1:4b-q4_K_M | s1 | battery_and_look | 7093.8 | 3271.1 | 51.07 | 76.47 | 13861 | 7490 | 200270 | 74.6 | 15.7 |
| tev1:4b-q4_K_M | s1 | go_then_right | 7025.2 | 3271.1 | 52.09 | 77.09 | 14632 | 8262 | 316424 | 74.7 | 24.0 |
| tev1:4b-q4_K_M | s1 | look_backpack_left | 7083.3 | 3271.1 | 49.64 | 79.50 | 12712 | 6341 | 226479 | 74.4 | 20.0 |
| tev1:4b-q4_K_M | s1 | look_then_person | 7061.5 | 3271.1 | 49.57 | 69.99 | 13407 | 7036 | 181322 | 74.3 | 15.7 |
| tev1:4b-q4_K_M | s1 | person_then_stop | 7063.8 | 3271.1 | 53.99 | 77.79 | 13438 | 7067 | 227292 | 74.6 | 19.0 |
| tev1:4b-q4_K_M | s1 | battery_and_look | 7060.6 | 3271.1 | 49.30 | 83.13 | 13527 | 7156 | 290367 | 74.5 | 23.0 |
| tev1:4b-q4_K_M | s1 | go_then_right | 7044.8 | 3271.1 | 51.39 | 82.87 | 13717 | 7346 | 355937 | 74.5 | 27.7 |
| tev1:4b-q4_K_M | s1 | look_backpack_left | 7062.0 | 3271.1 | 51.97 | 79.58 | 14262 | 7891 | 335014 | 74.4 | 25.3 |
| tev1:4b-q4_K_M | s1 | look_then_person | 7105.3 | 3271.1 | 49.47 | 78.99 | 13120 | 6749 | 299182 | 74.5 | 25.0 |
| tev1:4b-q4_K_M | s1 | person_then_stop | 7015.2 | 3271.1 | 49.80 | 82.33 | 14077 | 7706 | 276357 | 74.4 | 21.3 |


Energy is `mean VDD_IN power x decision time` (the plan without loading the model; a failed request has no energy): an estimate for the whole board, not for Ollama alone. With the 1 s sampling, requests shorter than about 2 s are averaged over one or two samples.
