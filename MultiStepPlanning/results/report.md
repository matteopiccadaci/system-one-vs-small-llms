# Planning benchmark report

7 run(s).

Every request asks for two or three tools in a row; nothing is run. `expected_tool` is the plan expected and `selected_tool` the plan the model made (`a>b`: a, then b; `a+b`: either tool is right for that step); `pass` means exactly the expected steps, in order (unless the query has none), with the right arguments. `first_ok_percentage`: plans whose first step is right; `steps_made_mean`: steps the model planned.

## Runs

| run | backend | model | digest | ollama | tools | order | sets | queries | max steps | ollama options | n | completed | tegrastats | note |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 20261109-085242_s1_tev1-0.8b-bf16 | s1 | tev1:0.8b-bf16 | e3e061c8b4e6 | 0.40.6 | 042895ddb003721a | shuffle | 5 | 8 | 5 | {} | 3 | True | recording | multistep tev1:0.8b-bf16 |
| 20261109-091429_s1_tev1-4b-q4_K_M | s1 | tev1:4b-q4_K_M | 608e3a13eec3 | 0.40.6 | 042895ddb003721a | shuffle | 5 | 8 | 5 | {} | 3 | True | recording | multistep tev1:4b-q4_K_M |
| 20261109-094500_llm_granite4-350m | llm | granite4:350m | 5eee845b49c4 | 0.40.6 | 042895ddb003721a | shuffle | 5 | 8 | 5 | {"num_ctx": 8192} | 3 | True | recording | multistep granite4:350m |
| 20261109-100418_llm_granite4-3b | llm | granite4:3b | 89962fcc7523 | 0.40.6 | 042895ddb003721a | shuffle | 5 | 8 | 5 | {"num_ctx": 8192} | 3 | True | recording | multistep granite4:3b |
| 20261109-104203_llm_qwen3.5-0.8b-bf16 | llm | qwen3.5:0.8b-bf16 | 53aad6f8ef31 | 0.40.6 | 042895ddb003721a | shuffle | 5 | 8 | 5 | {"num_ctx": 8192} | 3 | True | recording | multistep qwen3.5:0.8b-bf16 |
| 20261109-120605_llm_qwen3.5-2b-q8_0 | llm | qwen3.5:2b-q8_0 | 0689d44085e0 | 0.40.6 | 042895ddb003721a | shuffle | 5 | 8 | 5 | {"num_ctx": 8192} | 3 | True | recording | multistep qwen3.5:2b-q8_0 |
| 20261109-132024_llm_qwen3.5-4b-q4_K_M | llm | qwen3.5:4b-q4_K_M | d8b0f5e9760c | 0.40.6 | 042895ddb003721a | shuffle | 5 | 8 | 5 | {"num_ctx": 8192} | 3 | False | recording | multistep qwen3.5:4b-q4_K_M |

## Sweep over the number of tools

| model | backend | tool_order | tool_set | tools_count | n | failed | configurations | pass_percentage | pass_ci95_low | pass_ci95_high | first_ok_percentage | steps_made_mean | decision_ms_mean | selection_input_tokens_mean | ctx_fill_max | energy_mj_per_request |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| granite4:350m | llm | shuffle | L1 | 7 | 24 | 0 | 24 | 66.67 | 46.71 | 82.03 | 87.50 | 2.00 | 2032.39 | 910.1 | 0.112 | 19069 |
| granite4:350m | llm | shuffle | L2 | 10 | 23 | 1 | 23 | 60.87 | 40.79 | 77.84 | 82.61 | 2.09 | 2196.23 | 1035.1 | 0.127 | 21247 |
| granite4:350m | llm | shuffle | L3 | 18 | 24 | 0 | 24 | 50.00 | 31.43 | 68.57 | 75.00 | 2.04 | 2251.62 | 1656.1 | 0.203 | 21786 |
| granite4:350m | llm | shuffle | L4 | 25 | 24 | 0 | 24 | 58.33 | 38.83 | 75.53 | 70.83 | 1.96 | 2629.04 | 3297.1 | 0.403 | 28770 |
| granite4:350m | llm | shuffle | all | 36 | 24 | 0 | 24 | 29.17 | 14.91 | 49.17 | 62.50 | 1.79 | 2991.00 | 4462.1 | 0.545 | 32884 |
| granite4:3b | llm | shuffle | L1 | 7 | 22 | 2 | 22 | 95.45 | 78.20 | 99.19 | 95.45 | 2.32 | 8376.24 | 910.3 | 0.112 | 124239 |
| granite4:3b | llm | shuffle | L2 | 10 | 22 | 2 | 22 | 90.91 | 72.18 | 97.47 | 100.00 | 2.36 | 8764.62 | 1035.1 | 0.127 | 136056 |
| granite4:3b | llm | shuffle | L3 | 18 | 21 | 3 | 21 | 95.24 | 77.33 | 99.15 | 100.00 | 2.24 | 8959.81 | 1656.1 | 0.203 | 137001 |
| granite4:3b | llm | shuffle | L4 | 25 | 24 | 0 | 24 | 79.17 | 59.53 | 90.76 | 95.83 | 2.12 | 11059.44 | 3297.1 | 0.403 | 170471 |
| granite4:3b | llm | shuffle | all | 36 | 24 | 0 | 24 | 83.33 | 64.15 | 93.32 | 100.00 | 2.12 | 12970.44 | 4462.1 | 0.545 | 203514 |
| qwen3.5:0.8b-bf16 | llm | shuffle | L1 | 7 | 23 | 1 | 23 | 73.91 | 53.53 | 87.45 | 86.96 | 2.74 | 31578.84 | 1125.2 | 0.138 | 409866 |
| qwen3.5:0.8b-bf16 | llm | shuffle | L2 | 10 | 21 | 3 | 21 | 71.43 | 50.04 | 86.19 | 85.71 | 2.57 | 34210.90 | 1281.3 | 0.157 | 463703 |
| qwen3.5:0.8b-bf16 | llm | shuffle | L3 | 18 | 24 | 0 | 24 | 75.00 | 55.10 | 88.00 | 79.17 | 2.54 | 33812.01 | 2038.1 | 0.249 | 457589 |
| qwen3.5:0.8b-bf16 | llm | shuffle | L4 | 25 | 24 | 0 | 24 | 62.50 | 42.71 | 78.84 | 87.50 | 2.58 | 31351.62 | 3936.1 | 0.481 | 408141 |
| qwen3.5:0.8b-bf16 | llm | shuffle | all | 36 | 22 | 2 | 22 | 59.09 | 38.73 | 76.74 | 77.27 | 2.73 | 36577.78 | 5336.1 | 0.652 | 500080 |
| qwen3.5:2b-q8_0 | llm | shuffle | L1 | 7 | 24 | 0 | 24 | 79.17 | 59.53 | 90.76 | 95.83 | 2.21 | 24158.40 | 1125.1 | 0.138 | 357777 |
| qwen3.5:2b-q8_0 | llm | shuffle | L2 | 10 | 23 | 1 | 23 | 86.96 | 67.87 | 95.46 | 100.00 | 2.09 | 21591.07 | 1281.0 | 0.157 | 329906 |
| qwen3.5:2b-q8_0 | llm | shuffle | L3 | 18 | 22 | 2 | 22 | 77.27 | 56.56 | 89.88 | 95.45 | 2.09 | 21799.60 | 2038.0 | 0.249 | 330873 |
| qwen3.5:2b-q8_0 | llm | shuffle | L4 | 25 | 21 | 3 | 21 | 85.71 | 65.36 | 95.02 | 95.24 | 2.24 | 26625.24 | 3936.1 | 0.481 | 390185 |
| qwen3.5:2b-q8_0 | llm | shuffle | all | 36 | 22 | 2 | 22 | 72.73 | 51.85 | 86.85 | 90.91 | 2.32 | 34848.09 | 5336.4 | 0.652 | 546642 |
| qwen3.5:4b-q4_K_M | llm | shuffle | L1 | 7 | 17 | 6 | 17 | 70.59 | 46.87 | 86.72 | 94.12 | 2.12 | 30315.11 | 1125.1 | 0.138 | 408848 |
| qwen3.5:4b-q4_K_M | llm | shuffle | L2 | 10 | 15 | 6 | 15 | 66.67 | 41.71 | 84.82 | 93.33 | 2.13 | 35577.61 | 1281.0 | 0.157 | 523612 |
| qwen3.5:4b-q4_K_M | llm | shuffle | L3 | 18 | 13 | 5 | 13 | 76.92 | 49.74 | 91.82 | 92.31 | 2.31 | 31479.68 | 2038.6 | 0.249 | 472052 |
| qwen3.5:4b-q4_K_M | llm | shuffle | L4 | 25 | 17 | 6 | 17 | 82.35 | 58.97 | 93.81 | 94.12 | 2.24 | 40258.38 | 3936.0 | 0.481 | 591563 |
| qwen3.5:4b-q4_K_M | llm | shuffle | all | 36 | 15 | 4 | 15 | 73.33 | 48.05 | 89.10 | 93.33 | 2.13 | 38842.16 | 5337.0 | 0.652 | 495361 |
| tev1:0.8b-bf16 | s1 | shuffle | L1 | 7 | 24 | 0 | 24 | 12.50 | 4.34 | 31.00 | 45.83 | 2.71 | 1392.20 | 518.1 |  | 13468 |
| tev1:0.8b-bf16 | s1 | shuffle | L2 | 10 | 24 | 0 | 24 | 8.33 | 2.32 | 25.85 | 50.00 | 3.04 | 1642.50 | 620.1 |  | 16479 |
| tev1:0.8b-bf16 | s1 | shuffle | L3 | 18 | 24 | 0 | 24 | 12.50 | 4.34 | 31.00 | 41.67 | 2.67 | 2013.14 | 980.1 |  | 21633 |
| tev1:0.8b-bf16 | s1 | shuffle | L4 | 25 | 24 | 0 | 24 | 16.67 | 6.68 | 35.85 | 54.17 | 3.21 | 3800.41 | 1759.1 |  | 47064 |
| tev1:0.8b-bf16 | s1 | shuffle | all | 36 | 24 | 0 | 24 | 0.00 | 0.00 | 13.80 | 37.50 | 5.00 | 6991.12 | 2435.1 |  | 103054 |
| tev1:4b-q4_K_M | s1 | shuffle | L1 | 7 | 24 | 0 | 24 | 41.67 | 24.47 | 61.17 | 54.17 | 1.88 | 4063.63 | 518.1 |  | 44648 |
| tev1:4b-q4_K_M | s1 | shuffle | L2 | 10 | 24 | 0 | 24 | 50.00 | 31.43 | 68.57 | 62.50 | 1.96 | 4699.52 | 620.1 |  | 53301 |
| tev1:4b-q4_K_M | s1 | shuffle | L3 | 18 | 24 | 0 | 24 | 37.50 | 21.16 | 57.29 | 50.00 | 2.04 | 7074.96 | 980.1 |  | 83894 |
| tev1:4b-q4_K_M | s1 | shuffle | L4 | 25 | 24 | 0 | 24 | 25.00 | 12.00 | 44.90 | 37.50 | 2.12 | 12192.10 | 1759.1 |  | 158792 |
| tev1:4b-q4_K_M | s1 | shuffle | all | 36 | 24 | 0 | 24 | 29.17 | 14.91 | 49.17 | 41.67 | 2.17 | 16771.56 | 2435.1 |  | 222875 |


`decision_ms_mean` is the plan without the time Ollama spent loading the model (see *Tool choice and decision time*); the whole latency is in sweep_summary.csv (`latency_ms_mean`). All the queries of a tool set are pooled. The interval treats the requests as independent: `configurations` (distinct query x tool list x order) says how many independent observations there really are. `selection_input_tokens_mean` is the prompt of the first model call of a plan; `ctx_fill_max` close to 1 means that prompt may have been cut.

## How the requests went wrong

| model | backend | tool_order | tool_set | tools_count | error_class | count | percentage |
| --- | --- | --- | --- | --- | --- | --- | --- |
| granite4:350m | llm | shuffle | L1 | 7 | ok | 16 | 66.67 |
| granite4:350m | llm | shuffle | L1 | 7 | too_short | 4 | 16.67 |
| granite4:350m | llm | shuffle | L1 | 7 | wrong_tool | 3 | 12.50 |
| granite4:350m | llm | shuffle | L1 | 7 | wrong_order | 1 | 4.17 |
| granite4:350m | llm | shuffle | L2 | 10 | ok | 14 | 58.33 |
| granite4:350m | llm | shuffle | L2 | 10 | wrong_tool | 5 | 20.83 |
| granite4:350m | llm | shuffle | L2 | 10 | too_short | 2 | 8.33 |
| granite4:350m | llm | shuffle | L2 | 10 | wrong_args | 2 | 8.33 |
| granite4:350m | llm | shuffle | L2 | 10 | request_failed | 1 | 4.17 |
| granite4:350m | llm | shuffle | L3 | 18 | ok | 12 | 50.00 |
| granite4:350m | llm | shuffle | L3 | 18 | wrong_tool | 6 | 25.00 |
| granite4:350m | llm | shuffle | L3 | 18 | too_short | 5 | 20.83 |
| granite4:350m | llm | shuffle | L3 | 18 | wrong_args | 1 | 4.17 |
| granite4:350m | llm | shuffle | L4 | 25 | ok | 14 | 58.33 |
| granite4:350m | llm | shuffle | L4 | 25 | wrong_tool | 7 | 29.17 |
| granite4:350m | llm | shuffle | L4 | 25 | too_short | 3 | 12.50 |
| granite4:350m | llm | shuffle | all | 36 | wrong_tool | 10 | 41.67 |
| granite4:350m | llm | shuffle | all | 36 | ok | 7 | 29.17 |
| granite4:350m | llm | shuffle | all | 36 | too_short | 7 | 29.17 |
| granite4:3b | llm | shuffle | L1 | 7 | ok | 21 | 87.50 |
| granite4:3b | llm | shuffle | L1 | 7 | request_failed | 2 | 8.33 |
| granite4:3b | llm | shuffle | L1 | 7 | wrong_order | 1 | 4.17 |
| granite4:3b | llm | shuffle | L2 | 10 | ok | 20 | 83.33 |
| granite4:3b | llm | shuffle | L2 | 10 | too_long | 2 | 8.33 |
| granite4:3b | llm | shuffle | L2 | 10 | request_failed | 2 | 8.33 |
| granite4:3b | llm | shuffle | L3 | 18 | ok | 20 | 83.33 |
| granite4:3b | llm | shuffle | L3 | 18 | request_failed | 3 | 12.50 |
| granite4:3b | llm | shuffle | L3 | 18 | too_short | 1 | 4.17 |
| granite4:3b | llm | shuffle | L4 | 25 | ok | 19 | 79.17 |
| granite4:3b | llm | shuffle | L4 | 25 | too_short | 3 | 12.50 |
| granite4:3b | llm | shuffle | L4 | 25 | wrong_tool | 1 | 4.17 |
| granite4:3b | llm | shuffle | L4 | 25 | wrong_order | 1 | 4.17 |
| granite4:3b | llm | shuffle | all | 36 | ok | 20 | 83.33 |
| granite4:3b | llm | shuffle | all | 36 | too_short | 3 | 12.50 |
| granite4:3b | llm | shuffle | all | 36 | wrong_args | 1 | 4.17 |
| qwen3.5:0.8b-bf16 | llm | shuffle | L1 | 7 | ok | 17 | 70.83 |
| qwen3.5:0.8b-bf16 | llm | shuffle | L1 | 7 | wrong_tool | 2 | 8.33 |
| qwen3.5:0.8b-bf16 | llm | shuffle | L1 | 7 | too_long | 2 | 8.33 |
| qwen3.5:0.8b-bf16 | llm | shuffle | L1 | 7 | wrong_order | 2 | 8.33 |
| qwen3.5:0.8b-bf16 | llm | shuffle | L1 | 7 | request_failed | 1 | 4.17 |
| qwen3.5:0.8b-bf16 | llm | shuffle | L2 | 10 | ok | 15 | 62.50 |
| qwen3.5:0.8b-bf16 | llm | shuffle | L2 | 10 | request_failed | 3 | 12.50 |
| qwen3.5:0.8b-bf16 | llm | shuffle | L2 | 10 | wrong_tool | 2 | 8.33 |
| qwen3.5:0.8b-bf16 | llm | shuffle | L2 | 10 | wrong_order | 2 | 8.33 |
| qwen3.5:0.8b-bf16 | llm | shuffle | L2 | 10 | too_short | 1 | 4.17 |
| qwen3.5:0.8b-bf16 | llm | shuffle | L2 | 10 | too_long | 1 | 4.17 |
| qwen3.5:0.8b-bf16 | llm | shuffle | L3 | 18 | ok | 18 | 75.00 |
| qwen3.5:0.8b-bf16 | llm | shuffle | L3 | 18 | wrong_order | 3 | 12.50 |
| qwen3.5:0.8b-bf16 | llm | shuffle | L3 | 18 | wrong_tool | 2 | 8.33 |
| qwen3.5:0.8b-bf16 | llm | shuffle | L3 | 18 | too_long | 1 | 4.17 |
| qwen3.5:0.8b-bf16 | llm | shuffle | L4 | 25 | ok | 15 | 62.50 |
| qwen3.5:0.8b-bf16 | llm | shuffle | L4 | 25 | wrong_order | 4 | 16.67 |
| qwen3.5:0.8b-bf16 | llm | shuffle | L4 | 25 | wrong_tool | 3 | 12.50 |
| qwen3.5:0.8b-bf16 | llm | shuffle | L4 | 25 | too_short | 1 | 4.17 |
| qwen3.5:0.8b-bf16 | llm | shuffle | L4 | 25 | too_long | 1 | 4.17 |
| qwen3.5:0.8b-bf16 | llm | shuffle | all | 36 | ok | 13 | 54.17 |
| qwen3.5:0.8b-bf16 | llm | shuffle | all | 36 | wrong_tool | 4 | 16.67 |
| qwen3.5:0.8b-bf16 | llm | shuffle | all | 36 | wrong_order | 4 | 16.67 |
| qwen3.5:0.8b-bf16 | llm | shuffle | all | 36 | request_failed | 2 | 8.33 |
| qwen3.5:0.8b-bf16 | llm | shuffle | all | 36 | too_short | 1 | 4.17 |
| qwen3.5:2b-q8_0 | llm | shuffle | L1 | 7 | ok | 19 | 79.17 |
| qwen3.5:2b-q8_0 | llm | shuffle | L1 | 7 | too_short | 3 | 12.50 |
| qwen3.5:2b-q8_0 | llm | shuffle | L1 | 7 | too_long | 1 | 4.17 |
| qwen3.5:2b-q8_0 | llm | shuffle | L1 | 7 | wrong_order | 1 | 4.17 |
| qwen3.5:2b-q8_0 | llm | shuffle | L2 | 10 | ok | 20 | 83.33 |
| qwen3.5:2b-q8_0 | llm | shuffle | L2 | 10 | too_short | 3 | 12.50 |
| qwen3.5:2b-q8_0 | llm | shuffle | L2 | 10 | request_failed | 1 | 4.17 |
| qwen3.5:2b-q8_0 | llm | shuffle | L3 | 18 | ok | 17 | 70.83 |
| qwen3.5:2b-q8_0 | llm | shuffle | L3 | 18 | too_short | 4 | 16.67 |
| qwen3.5:2b-q8_0 | llm | shuffle | L3 | 18 | request_failed | 2 | 8.33 |
| qwen3.5:2b-q8_0 | llm | shuffle | L3 | 18 | wrong_order | 1 | 4.17 |
| qwen3.5:2b-q8_0 | llm | shuffle | L4 | 25 | ok | 18 | 75.00 |
| qwen3.5:2b-q8_0 | llm | shuffle | L4 | 25 | request_failed | 3 | 12.50 |
| qwen3.5:2b-q8_0 | llm | shuffle | L4 | 25 | too_short | 2 | 8.33 |
| qwen3.5:2b-q8_0 | llm | shuffle | L4 | 25 | wrong_order | 1 | 4.17 |
| qwen3.5:2b-q8_0 | llm | shuffle | all | 36 | ok | 16 | 66.67 |
| qwen3.5:2b-q8_0 | llm | shuffle | all | 36 | too_short | 3 | 12.50 |
| qwen3.5:2b-q8_0 | llm | shuffle | all | 36 | wrong_order | 2 | 8.33 |
| qwen3.5:2b-q8_0 | llm | shuffle | all | 36 | request_failed | 2 | 8.33 |
| qwen3.5:2b-q8_0 | llm | shuffle | all | 36 | too_long | 1 | 4.17 |
| qwen3.5:4b-q4_K_M | llm | shuffle | L1 | 7 | ok | 12 | 52.17 |
| qwen3.5:4b-q4_K_M | llm | shuffle | L1 | 7 | request_failed | 6 | 26.09 |
| qwen3.5:4b-q4_K_M | llm | shuffle | L1 | 7 | too_short | 4 | 17.39 |
| qwen3.5:4b-q4_K_M | llm | shuffle | L1 | 7 | wrong_order | 1 | 4.35 |
| qwen3.5:4b-q4_K_M | llm | shuffle | L2 | 10 | ok | 10 | 47.62 |
| qwen3.5:4b-q4_K_M | llm | shuffle | L2 | 10 | request_failed | 6 | 28.57 |
| qwen3.5:4b-q4_K_M | llm | shuffle | L2 | 10 | too_short | 3 | 14.29 |
| qwen3.5:4b-q4_K_M | llm | shuffle | L2 | 10 | wrong_order | 2 | 9.52 |
| qwen3.5:4b-q4_K_M | llm | shuffle | L3 | 18 | ok | 10 | 55.56 |
| qwen3.5:4b-q4_K_M | llm | shuffle | L3 | 18 | request_failed | 5 | 27.78 |
| qwen3.5:4b-q4_K_M | llm | shuffle | L3 | 18 | too_short | 2 | 11.11 |
| qwen3.5:4b-q4_K_M | llm | shuffle | L3 | 18 | wrong_order | 1 | 5.56 |
| qwen3.5:4b-q4_K_M | llm | shuffle | L4 | 25 | ok | 14 | 60.87 |
| qwen3.5:4b-q4_K_M | llm | shuffle | L4 | 25 | request_failed | 6 | 26.09 |
| qwen3.5:4b-q4_K_M | llm | shuffle | L4 | 25 | too_short | 2 | 8.70 |
| qwen3.5:4b-q4_K_M | llm | shuffle | L4 | 25 | wrong_order | 1 | 4.35 |
| qwen3.5:4b-q4_K_M | llm | shuffle | all | 36 | ok | 11 | 57.89 |
| qwen3.5:4b-q4_K_M | llm | shuffle | all | 36 | request_failed | 4 | 21.05 |
| qwen3.5:4b-q4_K_M | llm | shuffle | all | 36 | too_short | 3 | 15.79 |
| qwen3.5:4b-q4_K_M | llm | shuffle | all | 36 | wrong_tool | 1 | 5.26 |
| tev1:0.8b-bf16 | s1 | shuffle | L1 | 7 | wrong_tool | 13 | 54.17 |
| tev1:0.8b-bf16 | s1 | shuffle | L1 | 7 | no_tool | 5 | 20.83 |
| tev1:0.8b-bf16 | s1 | shuffle | L1 | 7 | ok | 3 | 12.50 |
| tev1:0.8b-bf16 | s1 | shuffle | L1 | 7 | wrong_order | 2 | 8.33 |
| tev1:0.8b-bf16 | s1 | shuffle | L1 | 7 | too_long | 1 | 4.17 |
| tev1:0.8b-bf16 | s1 | shuffle | L2 | 10 | wrong_tool | 14 | 58.33 |
| tev1:0.8b-bf16 | s1 | shuffle | L2 | 10 | no_tool | 5 | 20.83 |
| tev1:0.8b-bf16 | s1 | shuffle | L2 | 10 | ok | 2 | 8.33 |
| tev1:0.8b-bf16 | s1 | shuffle | L2 | 10 | wrong_order | 1 | 4.17 |
| tev1:0.8b-bf16 | s1 | shuffle | L2 | 10 | too_short | 1 | 4.17 |
| tev1:0.8b-bf16 | s1 | shuffle | L2 | 10 | too_long | 1 | 4.17 |
| tev1:0.8b-bf16 | s1 | shuffle | L3 | 18 | wrong_tool | 13 | 54.17 |
| tev1:0.8b-bf16 | s1 | shuffle | L3 | 18 | no_tool | 6 | 25.00 |
| tev1:0.8b-bf16 | s1 | shuffle | L3 | 18 | ok | 3 | 12.50 |
| tev1:0.8b-bf16 | s1 | shuffle | L3 | 18 | too_short | 1 | 4.17 |
| tev1:0.8b-bf16 | s1 | shuffle | L3 | 18 | wrong_order | 1 | 4.17 |
| tev1:0.8b-bf16 | s1 | shuffle | L4 | 25 | wrong_tool | 13 | 54.17 |
| tev1:0.8b-bf16 | s1 | shuffle | L4 | 25 | ok | 4 | 16.67 |
| tev1:0.8b-bf16 | s1 | shuffle | L4 | 25 | no_tool | 3 | 12.50 |
| tev1:0.8b-bf16 | s1 | shuffle | L4 | 25 | wrong_order | 2 | 8.33 |
| tev1:0.8b-bf16 | s1 | shuffle | L4 | 25 | too_short | 1 | 4.17 |
| tev1:0.8b-bf16 | s1 | shuffle | L4 | 25 | too_long | 1 | 4.17 |
| tev1:0.8b-bf16 | s1 | shuffle | all | 36 | wrong_tool | 19 | 79.17 |
| tev1:0.8b-bf16 | s1 | shuffle | all | 36 | too_long | 4 | 16.67 |
| tev1:0.8b-bf16 | s1 | shuffle | all | 36 | wrong_order | 1 | 4.17 |
| tev1:4b-q4_K_M | s1 | shuffle | L1 | 7 | ok | 10 | 41.67 |
| tev1:4b-q4_K_M | s1 | shuffle | L1 | 7 | wrong_tool | 6 | 25.00 |
| tev1:4b-q4_K_M | s1 | shuffle | L1 | 7 | too_short | 3 | 12.50 |
| tev1:4b-q4_K_M | s1 | shuffle | L1 | 7 | wrong_args | 3 | 12.50 |
| tev1:4b-q4_K_M | s1 | shuffle | L1 | 7 | wrong_order | 2 | 8.33 |
| tev1:4b-q4_K_M | s1 | shuffle | L2 | 10 | ok | 12 | 50.00 |
| tev1:4b-q4_K_M | s1 | shuffle | L2 | 10 | wrong_tool | 6 | 25.00 |
| tev1:4b-q4_K_M | s1 | shuffle | L2 | 10 | wrong_args | 3 | 12.50 |
| tev1:4b-q4_K_M | s1 | shuffle | L2 | 10 | too_short | 2 | 8.33 |
| tev1:4b-q4_K_M | s1 | shuffle | L2 | 10 | wrong_order | 1 | 4.17 |
| tev1:4b-q4_K_M | s1 | shuffle | L3 | 18 | ok | 9 | 37.50 |
| tev1:4b-q4_K_M | s1 | shuffle | L3 | 18 | wrong_tool | 7 | 29.17 |
| tev1:4b-q4_K_M | s1 | shuffle | L3 | 18 | wrong_order | 4 | 16.67 |
| tev1:4b-q4_K_M | s1 | shuffle | L3 | 18 | wrong_args | 3 | 12.50 |
| tev1:4b-q4_K_M | s1 | shuffle | L3 | 18 | too_short | 1 | 4.17 |
| tev1:4b-q4_K_M | s1 | shuffle | L4 | 25 | wrong_tool | 8 | 33.33 |
| tev1:4b-q4_K_M | s1 | shuffle | L4 | 25 | wrong_order | 6 | 25.00 |
| tev1:4b-q4_K_M | s1 | shuffle | L4 | 25 | ok | 6 | 25.00 |
| tev1:4b-q4_K_M | s1 | shuffle | L4 | 25 | wrong_args | 3 | 12.50 |
| tev1:4b-q4_K_M | s1 | shuffle | L4 | 25 | too_short | 1 | 4.17 |
| tev1:4b-q4_K_M | s1 | shuffle | all | 36 | wrong_tool | 9 | 37.50 |
| tev1:4b-q4_K_M | s1 | shuffle | all | 36 | ok | 7 | 29.17 |
| tev1:4b-q4_K_M | s1 | shuffle | all | 36 | wrong_order | 5 | 20.83 |
| tev1:4b-q4_K_M | s1 | shuffle | all | 36 | wrong_args | 3 | 12.50 |


## Tool choice and decision time

Pass rates, their intervals and the times are over the requests that got an answer (`n`): a failed request (Ollama crashed or timed out) is not a wrong choice, and is counted in `failed`. Decision time is the whole plan (every model call, System One's arguments included) without the time Ollama spent loading the model (`load_s`, after a crash), and without the failed requests; the tools are mocks, so nothing else is in it. The whole latency is still in pass_summary.csv (`latency_ms_*`). `input_tokens_mean` adds up the prompts of all the calls.

| model | backend | query | tool_set | tools_count | n | failed | pass_percentage | pass_ci95_low | pass_ci95_high | first_ok_percentage | steps_made_mean | decision_ms_mean | decision_ms_median | decision_ms_p95 | input_tokens_mean | errors |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| granite4:350m | llm | battery_and_look | L1 | 7 | 3 | 0 | 0.00 | 0.00 | 56.15 | 100.00 | 1.00 | 1241.65 | 1204.49 | 1319.10 | 1867.0 | 0 |
| granite4:350m | llm | battery_then_forward | L1 | 7 | 3 | 0 | 100.00 | 43.85 | 100.00 | 100.00 | 2.00 | 1875.38 | 1888.87 | 1941.31 | 1904.3 | 0 |
| granite4:350m | llm | go_then_right | L1 | 7 | 3 | 0 | 33.33 | 6.15 | 79.23 | 33.33 | 1.33 | 1665.43 | 1657.01 | 1930.54 | 1890.0 | 0 |
| granite4:350m | llm | left_then_right | L1 | 7 | 3 | 0 | 66.67 | 20.77 | 93.85 | 100.00 | 1.67 | 1684.30 | 1824.31 | 1845.05 | 2210.3 | 0 |
| granite4:350m | llm | look_backpack_left | L1 | 7 | 3 | 0 | 66.67 | 20.77 | 93.85 | 100.00 | 2.67 | 2563.08 | 2439.38 | 3192.69 | 3074.7 | 0 |
| granite4:350m | llm | look_then_person | L1 | 7 | 3 | 0 | 66.67 | 20.77 | 93.85 | 66.67 | 2.33 | 2187.58 | 2118.53 | 2772.41 | 2359.0 | 0 |
| granite4:350m | llm | person_then_stop | L1 | 7 | 3 | 0 | 100.00 | 43.85 | 100.00 | 100.00 | 2.00 | 1734.43 | 1620.72 | 2039.34 | 2920.0 | 0 |
| granite4:350m | llm | topics_nodes_battery | L1 | 7 | 3 | 0 | 100.00 | 43.85 | 100.00 | 100.00 | 3.00 | 3307.31 | 3318.69 | 3409.68 | 2058.0 | 0 |
| granite4:350m | llm | battery_and_look | L2 | 10 | 2 | 1 | 0.00 | 0.00 | 65.76 | 100.00 | 1.00 | 1234.79 | 1234.79 | 1245.74 | 2117.0 | 1 |
| granite4:350m | llm | battery_then_forward | L2 | 10 | 3 | 0 | 100.00 | 43.85 | 100.00 | 100.00 | 2.00 | 2028.84 | 2003.69 | 2158.61 | 2155.3 | 0 |
| granite4:350m | llm | go_then_right | L2 | 10 | 3 | 0 | 33.33 | 6.15 | 79.23 | 33.33 | 1.67 | 1854.82 | 1887.46 | 1981.26 | 2158.3 | 0 |
| granite4:350m | llm | left_then_right | L2 | 10 | 3 | 0 | 100.00 | 43.85 | 100.00 | 100.00 | 2.00 | 1883.04 | 1885.42 | 1897.46 | 2516.0 | 0 |
| granite4:350m | llm | look_backpack_left | L2 | 10 | 3 | 0 | 0.00 | 0.00 | 56.15 | 100.00 | 2.67 | 2617.34 | 2649.38 | 3080.31 | 4251.0 | 0 |
| granite4:350m | llm | look_then_person | L2 | 10 | 3 | 0 | 100.00 | 43.85 | 100.00 | 100.00 | 2.00 | 2230.40 | 2201.78 | 2490.44 | 3401.7 | 0 |
| granite4:350m | llm | person_then_stop | L2 | 10 | 3 | 0 | 33.33 | 6.15 | 79.23 | 33.33 | 2.00 | 2023.87 | 1923.60 | 2495.66 | 3290.3 | 0 |
| granite4:350m | llm | topics_nodes_battery | L2 | 10 | 3 | 0 | 100.00 | 43.85 | 100.00 | 100.00 | 3.00 | 3376.23 | 3380.40 | 3512.09 | 2308.0 | 0 |
| granite4:350m | llm | battery_and_look | L3 | 18 | 3 | 0 | 0.00 | 0.00 | 56.15 | 100.00 | 1.00 | 1248.30 | 1270.61 | 1296.16 | 3362.0 | 0 |
| granite4:350m | llm | battery_then_forward | L3 | 18 | 3 | 0 | 100.00 | 43.85 | 100.00 | 100.00 | 2.00 | 2082.84 | 2013.94 | 2419.61 | 3398.7 | 0 |
| granite4:350m | llm | go_then_right | L3 | 18 | 3 | 0 | 66.67 | 20.77 | 93.85 | 100.00 | 2.00 | 2244.68 | 2269.63 | 2585.95 | 3440.7 | 0 |
| granite4:350m | llm | left_then_right | L3 | 18 | 3 | 0 | 66.67 | 20.77 | 93.85 | 100.00 | 1.67 | 1953.28 | 2075.33 | 2343.72 | 3955.7 | 0 |
| granite4:350m | llm | look_backpack_left | L3 | 18 | 3 | 0 | 33.33 | 6.15 | 79.23 | 33.33 | 2.33 | 2469.96 | 2561.00 | 3080.67 | 5816.3 | 0 |
| granite4:350m | llm | look_then_person | L3 | 18 | 3 | 0 | 0.00 | 0.00 | 56.15 | 0.00 | 2.67 | 2435.66 | 2194.86 | 2933.80 | 6341.0 | 0 |
| granite4:350m | llm | person_then_stop | L3 | 18 | 3 | 0 | 33.33 | 6.15 | 79.23 | 66.67 | 1.67 | 1963.62 | 1978.22 | 2388.66 | 3989.3 | 0 |
| granite4:350m | llm | topics_nodes_battery | L3 | 18 | 3 | 0 | 100.00 | 43.85 | 100.00 | 100.00 | 3.00 | 3614.59 | 3644.76 | 3651.94 | 3550.0 | 0 |
| granite4:350m | llm | battery_and_look | L4 | 25 | 3 | 0 | 0.00 | 0.00 | 56.15 | 100.00 | 1.00 | 1682.25 | 1689.95 | 1694.65 | 6641.0 | 0 |
| granite4:350m | llm | battery_then_forward | L4 | 25 | 3 | 0 | 100.00 | 43.85 | 100.00 | 100.00 | 2.00 | 2572.00 | 2483.36 | 2884.39 | 8911.0 | 0 |
| granite4:350m | llm | go_then_right | L4 | 25 | 3 | 0 | 33.33 | 6.15 | 79.23 | 33.33 | 1.33 | 2366.16 | 2168.77 | 2994.15 | 7797.0 | 0 |
| granite4:350m | llm | left_then_right | L4 | 25 | 3 | 0 | 100.00 | 43.85 | 100.00 | 100.00 | 2.00 | 2155.80 | 2157.38 | 2321.35 | 6676.7 | 0 |
| granite4:350m | llm | look_backpack_left | L4 | 25 | 3 | 0 | 0.00 | 0.00 | 56.15 | 0.00 | 2.67 | 2970.38 | 3317.12 | 3346.89 | 12422.7 | 0 |
| granite4:350m | llm | look_then_person | L4 | 25 | 3 | 0 | 66.67 | 20.77 | 93.85 | 66.67 | 2.00 | 2906.84 | 3095.49 | 3189.59 | 10131.7 | 0 |
| granite4:350m | llm | person_then_stop | L4 | 25 | 3 | 0 | 66.67 | 20.77 | 93.85 | 66.67 | 1.67 | 2606.03 | 2711.74 | 3261.44 | 7822.0 | 0 |
| granite4:350m | llm | topics_nodes_battery | L4 | 25 | 3 | 0 | 100.00 | 43.85 | 100.00 | 100.00 | 3.00 | 3772.82 | 3866.35 | 3904.80 | 6832.0 | 0 |
| granite4:350m | llm | battery_and_look | all | 36 | 3 | 0 | 0.00 | 0.00 | 56.15 | 100.00 | 1.00 | 2049.01 | 2039.64 | 2094.99 | 8972.0 | 0 |
| granite4:350m | llm | battery_then_forward | all | 36 | 3 | 0 | 100.00 | 43.85 | 100.00 | 100.00 | 2.00 | 2910.75 | 2995.80 | 3128.90 | 12022.0 | 0 |
| granite4:350m | llm | go_then_right | all | 36 | 3 | 0 | 33.33 | 6.15 | 79.23 | 33.33 | 1.33 | 2678.70 | 2443.85 | 3409.59 | 9000.3 | 0 |
| granite4:350m | llm | left_then_right | all | 36 | 3 | 0 | 66.67 | 20.77 | 93.85 | 100.00 | 1.67 | 2790.85 | 2612.23 | 3162.53 | 9002.3 | 0 |
| granite4:350m | llm | look_backpack_left | all | 36 | 3 | 0 | 0.00 | 0.00 | 56.15 | 0.00 | 2.67 | 3714.42 | 4104.28 | 4185.56 | 16637.3 | 0 |
| granite4:350m | llm | look_then_person | all | 36 | 3 | 0 | 0.00 | 0.00 | 56.15 | 0.00 | 2.00 | 2833.13 | 2851.71 | 2969.86 | 13554.0 | 0 |
| granite4:350m | llm | person_then_stop | all | 36 | 3 | 0 | 0.00 | 0.00 | 56.15 | 66.67 | 1.00 | 2491.81 | 2567.22 | 2588.22 | 8995.7 | 0 |
| granite4:350m | llm | topics_nodes_battery | all | 36 | 3 | 0 | 33.33 | 6.15 | 79.23 | 100.00 | 2.67 | 4459.36 | 4217.16 | 5693.85 | 9139.0 | 0 |
| granite4:3b | llm | battery_and_look | L1 | 7 | 3 | 0 | 100.00 | 43.85 | 100.00 | 100.00 | 2.00 | 8455.32 | 8330.43 | 9225.58 | 2927.0 | 0 |
| granite4:3b | llm | battery_then_forward | L1 | 7 | 3 | 0 | 100.00 | 43.85 | 100.00 | 100.00 | 2.00 | 5584.43 | 5541.53 | 5735.62 | 2545.7 | 0 |
| granite4:3b | llm | go_then_right | L1 | 7 | 2 | 1 | 100.00 | 34.24 | 100.00 | 100.00 | 2.00 | 6145.44 | 6145.44 | 7169.39 | 2931.0 | 1 |
| granite4:3b | llm | left_then_right | L1 | 7 | 2 | 1 | 100.00 | 34.24 | 100.00 | 100.00 | 2.00 | 5677.40 | 5677.40 | 5731.79 | 1904.0 | 1 |
| granite4:3b | llm | look_backpack_left | L1 | 7 | 3 | 0 | 100.00 | 43.85 | 100.00 | 100.00 | 3.00 | 9191.31 | 9188.94 | 9233.16 | 4190.3 | 0 |
| granite4:3b | llm | look_then_person | L1 | 7 | 3 | 0 | 100.00 | 43.85 | 100.00 | 100.00 | 2.00 | 8683.18 | 8746.35 | 9216.09 | 3028.0 | 0 |
| granite4:3b | llm | person_then_stop | L1 | 7 | 3 | 0 | 66.67 | 20.77 | 93.85 | 66.67 | 2.33 | 5917.59 | 5447.04 | 6948.21 | 3000.7 | 0 |
| granite4:3b | llm | topics_nodes_battery | L1 | 7 | 3 | 0 | 100.00 | 43.85 | 100.00 | 100.00 | 3.00 | 15712.05 | 14460.24 | 18534.19 | 4229.0 | 0 |
| granite4:3b | llm | battery_and_look | L2 | 10 | 3 | 0 | 100.00 | 43.85 | 100.00 | 100.00 | 2.00 | 9267.05 | 9040.21 | 10177.80 | 3304.0 | 0 |
| granite4:3b | llm | battery_then_forward | L2 | 10 | 2 | 1 | 100.00 | 34.24 | 100.00 | 100.00 | 2.00 | 6135.39 | 6135.39 | 6361.03 | 3241.0 | 1 |
| granite4:3b | llm | go_then_right | L2 | 10 | 3 | 0 | 100.00 | 43.85 | 100.00 | 100.00 | 2.00 | 6729.21 | 6976.01 | 7187.82 | 2932.7 | 0 |
| granite4:3b | llm | left_then_right | L2 | 10 | 3 | 0 | 100.00 | 43.85 | 100.00 | 100.00 | 2.00 | 5467.98 | 5412.30 | 6060.67 | 2876.7 | 0 |
| granite4:3b | llm | look_backpack_left | L2 | 10 | 3 | 0 | 100.00 | 43.85 | 100.00 | 100.00 | 3.00 | 10576.71 | 9890.22 | 13031.18 | 4688.7 | 0 |
| granite4:3b | llm | look_then_person | L2 | 10 | 2 | 1 | 50.00 | 9.45 | 90.55 | 100.00 | 2.50 | 10377.83 | 10377.83 | 10534.14 | 4038.5 | 1 |
| granite4:3b | llm | person_then_stop | L2 | 10 | 3 | 0 | 66.67 | 20.77 | 93.85 | 100.00 | 2.33 | 5895.92 | 6048.46 | 6748.33 | 3313.7 | 0 |
| granite4:3b | llm | topics_nodes_battery | L2 | 10 | 3 | 0 | 100.00 | 43.85 | 100.00 | 100.00 | 3.00 | 15328.20 | 15894.21 | 17262.65 | 4729.0 | 0 |
| granite4:3b | llm | battery_and_look | L3 | 18 | 2 | 1 | 50.00 | 9.45 | 90.55 | 100.00 | 1.50 | 7861.25 | 7861.25 | 9857.13 | 4262.5 | 1 |
| granite4:3b | llm | battery_then_forward | L3 | 18 | 2 | 1 | 100.00 | 34.24 | 100.00 | 100.00 | 2.00 | 6881.91 | 6881.91 | 7071.26 | 5107.0 | 1 |
| granite4:3b | llm | go_then_right | L3 | 18 | 3 | 0 | 100.00 | 43.85 | 100.00 | 100.00 | 2.00 | 6768.69 | 6752.51 | 7538.03 | 5169.0 | 0 |
| granite4:3b | llm | left_then_right | L3 | 18 | 3 | 0 | 100.00 | 43.85 | 100.00 | 100.00 | 2.00 | 6199.61 | 6325.60 | 6370.20 | 4532.7 | 0 |
| granite4:3b | llm | look_backpack_left | L3 | 18 | 3 | 0 | 100.00 | 43.85 | 100.00 | 100.00 | 3.00 | 10833.51 | 11091.74 | 11521.86 | 7172.0 | 0 |
| granite4:3b | llm | look_then_person | L3 | 18 | 2 | 1 | 100.00 | 34.24 | 100.00 | 100.00 | 2.00 | 9973.09 | 9973.09 | 10999.97 | 5266.0 | 1 |
| granite4:3b | llm | person_then_stop | L3 | 18 | 3 | 0 | 100.00 | 43.85 | 100.00 | 100.00 | 2.00 | 6468.69 | 6143.98 | 7395.65 | 5154.0 | 0 |
| granite4:3b | llm | topics_nodes_battery | L3 | 18 | 3 | 0 | 100.00 | 43.85 | 100.00 | 100.00 | 3.00 | 15970.70 | 15842.09 | 16962.64 | 7213.0 | 0 |
| granite4:3b | llm | battery_and_look | L4 | 25 | 3 | 0 | 0.00 | 0.00 | 56.15 | 100.00 | 1.00 | 7789.39 | 7544.23 | 8310.82 | 6641.0 | 0 |
| granite4:3b | llm | battery_then_forward | L4 | 25 | 3 | 0 | 100.00 | 43.85 | 100.00 | 100.00 | 2.00 | 9515.83 | 9495.23 | 9869.48 | 10031.0 | 0 |
| granite4:3b | llm | go_then_right | L4 | 25 | 3 | 0 | 100.00 | 43.85 | 100.00 | 100.00 | 2.00 | 8628.28 | 8515.47 | 8945.81 | 10092.0 | 0 |
| granite4:3b | llm | left_then_right | L4 | 25 | 3 | 0 | 100.00 | 43.85 | 100.00 | 100.00 | 2.00 | 8733.88 | 8771.37 | 8863.70 | 8910.0 | 0 |
| granite4:3b | llm | look_backpack_left | L4 | 25 | 3 | 0 | 66.67 | 20.77 | 93.85 | 100.00 | 2.67 | 13416.56 | 12971.42 | 16499.71 | 12556.0 | 0 |
| granite4:3b | llm | look_then_person | L4 | 25 | 3 | 0 | 100.00 | 43.85 | 100.00 | 100.00 | 2.00 | 12957.76 | 12186.47 | 14943.62 | 10184.3 | 0 |
| granite4:3b | llm | person_then_stop | L4 | 25 | 3 | 0 | 66.67 | 20.77 | 93.85 | 66.67 | 2.33 | 8631.45 | 8586.61 | 9036.20 | 11223.7 | 0 |
| granite4:3b | llm | topics_nodes_battery | L4 | 25 | 3 | 0 | 100.00 | 43.85 | 100.00 | 100.00 | 3.00 | 18802.36 | 18578.40 | 19319.56 | 13777.0 | 0 |
| granite4:3b | llm | battery_and_look | all | 36 | 3 | 0 | 0.00 | 0.00 | 56.15 | 100.00 | 1.00 | 9642.01 | 9662.83 | 9801.61 | 8971.0 | 0 |
| granite4:3b | llm | battery_then_forward | all | 36 | 3 | 0 | 100.00 | 43.85 | 100.00 | 100.00 | 2.00 | 11363.50 | 11452.88 | 11702.06 | 13524.0 | 0 |
| granite4:3b | llm | go_then_right | all | 36 | 3 | 0 | 100.00 | 43.85 | 100.00 | 100.00 | 2.00 | 11236.37 | 10539.42 | 12688.57 | 12077.3 | 0 |
| granite4:3b | llm | left_then_right | all | 36 | 3 | 0 | 100.00 | 43.85 | 100.00 | 100.00 | 2.00 | 10634.98 | 10533.80 | 10921.64 | 12016.7 | 0 |
| granite4:3b | llm | look_backpack_left | all | 36 | 3 | 0 | 100.00 | 43.85 | 100.00 | 100.00 | 3.00 | 14317.50 | 14430.05 | 15275.32 | 18396.7 | 0 |
| granite4:3b | llm | look_then_person | all | 36 | 3 | 0 | 66.67 | 20.77 | 93.85 | 100.00 | 2.00 | 13620.79 | 13361.11 | 14926.94 | 13674.7 | 0 |
| granite4:3b | llm | person_then_stop | all | 36 | 3 | 0 | 100.00 | 43.85 | 100.00 | 100.00 | 2.00 | 10984.42 | 11443.12 | 11460.34 | 12062.7 | 0 |
| granite4:3b | llm | topics_nodes_battery | all | 36 | 3 | 0 | 100.00 | 43.85 | 100.00 | 100.00 | 3.00 | 21963.93 | 21450.10 | 23408.77 | 18437.0 | 0 |
| qwen3.5:0.8b-bf16 | llm | battery_and_look | L1 | 7 | 3 | 0 | 100.00 | 43.85 | 100.00 | 100.00 | 2.00 | 24094.45 | 22695.55 | 27424.23 | 2531.3 | 0 |
| qwen3.5:0.8b-bf16 | llm | battery_then_forward | L1 | 7 | 3 | 0 | 100.00 | 43.85 | 100.00 | 100.00 | 2.00 | 19121.09 | 15387.44 | 26791.48 | 3359.3 | 0 |
| qwen3.5:0.8b-bf16 | llm | go_then_right | L1 | 7 | 2 | 1 | 0.00 | 0.00 | 65.76 | 50.00 | 3.00 | 49338.82 | 49338.82 | 69468.72 | 6396.0 | 1 |
| qwen3.5:0.8b-bf16 | llm | left_then_right | L1 | 7 | 3 | 0 | 100.00 | 43.85 | 100.00 | 100.00 | 2.00 | 32943.72 | 32304.57 | 45232.77 | 4337.7 | 0 |
| qwen3.5:0.8b-bf16 | llm | look_backpack_left | L1 | 7 | 3 | 0 | 66.67 | 20.77 | 93.85 | 100.00 | 3.67 | 35314.62 | 31395.82 | 53075.05 | 7073.0 | 0 |
| qwen3.5:0.8b-bf16 | llm | look_then_person | L1 | 7 | 3 | 0 | 33.33 | 6.15 | 79.23 | 66.67 | 4.00 | 45012.51 | 47975.59 | 48087.87 | 7582.7 | 0 |
| qwen3.5:0.8b-bf16 | llm | person_then_stop | L1 | 7 | 3 | 0 | 66.67 | 20.77 | 93.85 | 66.67 | 2.33 | 26060.32 | 29891.37 | 31553.90 | 4529.0 | 0 |
| qwen3.5:0.8b-bf16 | llm | topics_nodes_battery | L1 | 7 | 3 | 0 | 100.00 | 43.85 | 100.00 | 100.00 | 3.00 | 26665.18 | 26404.49 | 27189.71 | 2580.3 | 0 |
| qwen3.5:0.8b-bf16 | llm | battery_and_look | L2 | 10 | 2 | 1 | 100.00 | 34.24 | 100.00 | 100.00 | 2.00 | 23260.98 | 23260.98 | 23298.32 | 2846.5 | 1 |
| qwen3.5:0.8b-bf16 | llm | battery_then_forward | L2 | 10 | 2 | 1 | 100.00 | 34.24 | 100.00 | 100.00 | 2.00 | 21671.93 | 21671.93 | 23481.44 | 4357.5 | 1 |
| qwen3.5:0.8b-bf16 | llm | go_then_right | L2 | 10 | 3 | 0 | 0.00 | 0.00 | 56.15 | 33.33 | 2.67 | 25204.10 | 23474.87 | 31495.46 | 5086.3 | 0 |
| qwen3.5:0.8b-bf16 | llm | left_then_right | L2 | 10 | 3 | 0 | 66.67 | 20.77 | 93.85 | 66.67 | 3.00 | 61753.49 | 19968.56 | 147909.39 | 8364.7 | 0 |
| qwen3.5:0.8b-bf16 | llm | look_backpack_left | L2 | 10 | 3 | 0 | 66.67 | 20.77 | 93.85 | 100.00 | 3.67 | 45422.35 | 32529.31 | 72494.15 | 8156.3 | 0 |
| qwen3.5:0.8b-bf16 | llm | look_then_person | L2 | 10 | 3 | 0 | 100.00 | 43.85 | 100.00 | 100.00 | 2.00 | 29022.30 | 30948.48 | 32006.72 | 4606.7 | 0 |
| qwen3.5:0.8b-bf16 | llm | person_then_stop | L2 | 10 | 2 | 1 | 50.00 | 9.45 | 90.55 | 100.00 | 1.50 | 24855.04 | 24855.04 | 27067.54 | 3666.5 | 1 |
| qwen3.5:0.8b-bf16 | llm | topics_nodes_battery | L2 | 10 | 3 | 0 | 100.00 | 43.85 | 100.00 | 100.00 | 3.00 | 31548.80 | 31601.06 | 34273.33 | 2902.3 | 0 |
| qwen3.5:0.8b-bf16 | llm | battery_and_look | L3 | 18 | 3 | 0 | 100.00 | 43.85 | 100.00 | 100.00 | 2.00 | 26772.94 | 22557.75 | 36262.29 | 5131.3 | 0 |
| qwen3.5:0.8b-bf16 | llm | battery_then_forward | L3 | 18 | 3 | 0 | 100.00 | 43.85 | 100.00 | 100.00 | 2.00 | 19563.97 | 19917.91 | 22902.88 | 5799.7 | 0 |
| qwen3.5:0.8b-bf16 | llm | go_then_right | L3 | 18 | 3 | 0 | 0.00 | 0.00 | 56.15 | 0.00 | 3.33 | 47888.95 | 31834.82 | 84561.51 | 11232.7 | 0 |
| qwen3.5:0.8b-bf16 | llm | left_then_right | L3 | 18 | 3 | 0 | 100.00 | 43.85 | 100.00 | 100.00 | 2.00 | 26324.93 | 21133.31 | 39487.73 | 6906.0 | 0 |
| qwen3.5:0.8b-bf16 | llm | look_backpack_left | L3 | 18 | 3 | 0 | 66.67 | 20.77 | 93.85 | 100.00 | 3.33 | 43018.07 | 38508.71 | 60321.72 | 10760.0 | 0 |
| qwen3.5:0.8b-bf16 | llm | look_then_person | L3 | 18 | 3 | 0 | 100.00 | 43.85 | 100.00 | 100.00 | 2.00 | 31129.18 | 26635.14 | 45209.86 | 6901.3 | 0 |
| qwen3.5:0.8b-bf16 | llm | person_then_stop | L3 | 18 | 3 | 0 | 33.33 | 6.15 | 79.23 | 33.33 | 2.67 | 47891.46 | 42359.52 | 70360.10 | 9157.3 | 0 |
| qwen3.5:0.8b-bf16 | llm | topics_nodes_battery | L3 | 18 | 3 | 0 | 100.00 | 43.85 | 100.00 | 100.00 | 3.00 | 27906.58 | 27723.88 | 29372.91 | 5958.3 | 0 |
| qwen3.5:0.8b-bf16 | llm | battery_and_look | L4 | 25 | 3 | 0 | 66.67 | 20.77 | 93.85 | 100.00 | 1.67 | 20030.31 | 20784.06 | 23346.87 | 8099.7 | 0 |
| qwen3.5:0.8b-bf16 | llm | battery_then_forward | L4 | 25 | 3 | 0 | 100.00 | 43.85 | 100.00 | 100.00 | 2.00 | 17472.80 | 17193.73 | 18408.04 | 12175.7 | 0 |
| qwen3.5:0.8b-bf16 | llm | go_then_right | L4 | 25 | 3 | 0 | 33.33 | 6.15 | 79.23 | 33.33 | 2.67 | 30114.84 | 34452.74 | 35371.34 | 15473.3 | 0 |
| qwen3.5:0.8b-bf16 | llm | left_then_right | L4 | 25 | 3 | 0 | 100.00 | 43.85 | 100.00 | 100.00 | 2.00 | 24368.90 | 20820.09 | 31557.14 | 12472.3 | 0 |
| qwen3.5:0.8b-bf16 | llm | look_backpack_left | L4 | 25 | 3 | 0 | 0.00 | 0.00 | 56.15 | 100.00 | 4.00 | 60832.35 | 42284.35 | 109890.76 | 22163.0 | 0 |
| qwen3.5:0.8b-bf16 | llm | look_then_person | L4 | 25 | 3 | 0 | 66.67 | 20.77 | 93.85 | 100.00 | 3.00 | 44484.80 | 35579.52 | 74476.00 | 17621.7 | 0 |
| qwen3.5:0.8b-bf16 | llm | person_then_stop | L4 | 25 | 3 | 0 | 33.33 | 6.15 | 79.23 | 66.67 | 2.33 | 21615.14 | 23067.58 | 24798.97 | 13836.7 | 0 |
| qwen3.5:0.8b-bf16 | llm | topics_nodes_battery | L4 | 25 | 3 | 0 | 100.00 | 43.85 | 100.00 | 100.00 | 3.00 | 31893.85 | 29815.84 | 38139.45 | 8191.7 | 0 |
| qwen3.5:0.8b-bf16 | llm | battery_and_look | all | 36 | 3 | 0 | 0.00 | 0.00 | 56.15 | 100.00 | 2.67 | 34149.50 | 28849.32 | 58005.65 | 21055.0 | 0 |
| qwen3.5:0.8b-bf16 | llm | battery_then_forward | all | 36 | 3 | 0 | 100.00 | 43.85 | 100.00 | 100.00 | 2.00 | 20757.13 | 20836.90 | 26678.59 | 16413.3 | 0 |
| qwen3.5:0.8b-bf16 | llm | go_then_right | all | 36 | 3 | 0 | 0.00 | 0.00 | 56.15 | 0.00 | 3.00 | 38029.12 | 40556.30 | 43456.13 | 22646.3 | 0 |
| qwen3.5:0.8b-bf16 | llm | left_then_right | all | 36 | 3 | 0 | 66.67 | 20.77 | 93.85 | 66.67 | 2.67 | 40298.09 | 29039.78 | 66559.71 | 19061.0 | 0 |
| qwen3.5:0.8b-bf16 | llm | look_backpack_left | all | 36 | 3 | 0 | 66.67 | 20.77 | 93.85 | 100.00 | 3.67 | 51416.88 | 39042.55 | 85969.25 | 27296.7 | 0 |
| qwen3.5:0.8b-bf16 | llm | look_then_person | all | 36 | 2 | 1 | 100.00 | 34.24 | 100.00 | 100.00 | 2.00 | 32872.50 | 32872.50 | 37579.50 | 16658.5 | 1 |
| qwen3.5:0.8b-bf16 | llm | person_then_stop | all | 36 | 2 | 1 | 50.00 | 9.45 | 90.55 | 50.00 | 2.50 | 42727.03 | 42727.03 | 48657.10 | 19965.5 | 1 |
| qwen3.5:0.8b-bf16 | llm | topics_nodes_battery | all | 36 | 3 | 0 | 100.00 | 43.85 | 100.00 | 100.00 | 3.00 | 33186.64 | 28532.65 | 43377.63 | 11108.3 | 0 |
| qwen3.5:2b-q8_0 | llm | battery_and_look | L1 | 7 | 3 | 0 | 0.00 | 0.00 | 56.15 | 100.00 | 1.00 | 15562.86 | 11063.14 | 24766.63 | 2393.7 | 0 |
| qwen3.5:2b-q8_0 | llm | battery_then_forward | L1 | 7 | 3 | 0 | 100.00 | 43.85 | 100.00 | 100.00 | 2.00 | 13604.78 | 11953.84 | 17164.97 | 3312.7 | 0 |
| qwen3.5:2b-q8_0 | llm | go_then_right | L1 | 7 | 3 | 0 | 66.67 | 20.77 | 93.85 | 66.67 | 2.33 | 29380.35 | 23998.98 | 44490.70 | 4856.0 | 0 |
| qwen3.5:2b-q8_0 | llm | left_then_right | L1 | 7 | 3 | 0 | 100.00 | 43.85 | 100.00 | 100.00 | 2.00 | 32394.47 | 32636.92 | 38833.56 | 3927.3 | 0 |
| qwen3.5:2b-q8_0 | llm | look_backpack_left | L1 | 7 | 3 | 0 | 66.67 | 20.77 | 93.85 | 100.00 | 3.33 | 34236.67 | 35973.95 | 37448.79 | 6427.7 | 0 |
| qwen3.5:2b-q8_0 | llm | look_then_person | L1 | 7 | 3 | 0 | 100.00 | 43.85 | 100.00 | 100.00 | 2.00 | 21139.15 | 19936.24 | 23674.57 | 3521.7 | 0 |
| qwen3.5:2b-q8_0 | llm | person_then_stop | L1 | 7 | 3 | 0 | 100.00 | 43.85 | 100.00 | 100.00 | 2.00 | 20249.50 | 20621.70 | 20712.56 | 3995.0 | 0 |
| qwen3.5:2b-q8_0 | llm | topics_nodes_battery | L1 | 7 | 3 | 0 | 100.00 | 43.85 | 100.00 | 100.00 | 3.00 | 26699.47 | 26970.44 | 29073.22 | 2570.7 | 0 |
| qwen3.5:2b-q8_0 | llm | battery_and_look | L2 | 10 | 3 | 0 | 0.00 | 0.00 | 56.15 | 100.00 | 1.00 | 9593.06 | 10063.92 | 10202.32 | 2665.3 | 0 |
| qwen3.5:2b-q8_0 | llm | battery_then_forward | L2 | 10 | 3 | 0 | 100.00 | 43.85 | 100.00 | 100.00 | 2.00 | 18049.21 | 18378.38 | 21599.09 | 4309.3 | 0 |
| qwen3.5:2b-q8_0 | llm | go_then_right | L2 | 10 | 3 | 0 | 100.00 | 43.85 | 100.00 | 100.00 | 2.00 | 33938.36 | 25019.01 | 56984.40 | 4822.0 | 0 |
| qwen3.5:2b-q8_0 | llm | left_then_right | L2 | 10 | 3 | 0 | 100.00 | 43.85 | 100.00 | 100.00 | 2.00 | 18834.04 | 19057.71 | 21521.36 | 3352.7 | 0 |
| qwen3.5:2b-q8_0 | llm | look_backpack_left | L2 | 10 | 3 | 0 | 100.00 | 43.85 | 100.00 | 100.00 | 3.00 | 26157.30 | 24560.65 | 30097.41 | 6300.3 | 0 |
| qwen3.5:2b-q8_0 | llm | look_then_person | L2 | 10 | 3 | 0 | 100.00 | 43.85 | 100.00 | 100.00 | 2.00 | 20754.80 | 20047.89 | 22876.54 | 4418.3 | 0 |
| qwen3.5:2b-q8_0 | llm | person_then_stop | L2 | 10 | 3 | 0 | 100.00 | 43.85 | 100.00 | 100.00 | 2.00 | 21988.32 | 22329.31 | 27599.80 | 4515.0 | 0 |
| qwen3.5:2b-q8_0 | llm | topics_nodes_battery | L2 | 10 | 2 | 1 | 100.00 | 34.24 | 100.00 | 100.00 | 3.00 | 24324.67 | 24324.67 | 25364.63 | 2886.5 | 1 |
| qwen3.5:2b-q8_0 | llm | battery_and_look | L3 | 18 | 3 | 0 | 0.00 | 0.00 | 56.15 | 100.00 | 1.00 | 11702.36 | 10850.60 | 14842.60 | 4196.0 | 0 |
| qwen3.5:2b-q8_0 | llm | battery_then_forward | L3 | 18 | 3 | 0 | 100.00 | 43.85 | 100.00 | 100.00 | 2.00 | 17826.00 | 15070.74 | 24676.77 | 6582.0 | 0 |
| qwen3.5:2b-q8_0 | llm | go_then_right | L3 | 18 | 3 | 0 | 66.67 | 20.77 | 93.85 | 66.67 | 2.33 | 20069.04 | 20449.93 | 24320.33 | 7527.0 | 0 |
| qwen3.5:2b-q8_0 | llm | left_then_right | L3 | 18 | 2 | 1 | 100.00 | 34.24 | 100.00 | 100.00 | 2.00 | 16907.55 | 16907.55 | 20875.18 | 5494.5 | 1 |
| qwen3.5:2b-q8_0 | llm | look_backpack_left | L3 | 18 | 2 | 1 | 100.00 | 34.24 | 100.00 | 100.00 | 3.00 | 31944.44 | 31944.44 | 36454.83 | 9524.0 | 1 |
| qwen3.5:2b-q8_0 | llm | look_then_person | L3 | 18 | 3 | 0 | 66.67 | 20.77 | 93.85 | 100.00 | 1.67 | 32224.49 | 28171.43 | 43856.74 | 6045.0 | 0 |
| qwen3.5:2b-q8_0 | llm | person_then_stop | L3 | 18 | 3 | 0 | 100.00 | 43.85 | 100.00 | 100.00 | 2.00 | 20027.87 | 20948.96 | 22180.36 | 6694.7 | 0 |
| qwen3.5:2b-q8_0 | llm | topics_nodes_battery | L3 | 18 | 3 | 0 | 100.00 | 43.85 | 100.00 | 100.00 | 3.00 | 25445.95 | 24601.14 | 28447.92 | 4410.0 | 0 |
| qwen3.5:2b-q8_0 | llm | battery_and_look | L4 | 25 | 2 | 1 | 0.00 | 0.00 | 65.76 | 100.00 | 1.00 | 13682.37 | 13682.37 | 13685.20 | 7980.0 | 1 |
| qwen3.5:2b-q8_0 | llm | battery_then_forward | L4 | 25 | 3 | 0 | 100.00 | 43.85 | 100.00 | 100.00 | 2.00 | 17500.88 | 17973.65 | 19859.51 | 12178.7 | 0 |
| qwen3.5:2b-q8_0 | llm | go_then_right | L4 | 25 | 2 | 1 | 50.00 | 9.45 | 90.55 | 50.00 | 2.50 | 27024.44 | 27024.44 | 35006.68 | 14725.0 | 1 |
| qwen3.5:2b-q8_0 | llm | left_then_right | L4 | 25 | 3 | 0 | 100.00 | 43.85 | 100.00 | 100.00 | 2.00 | 29039.78 | 25088.10 | 40813.86 | 12663.7 | 0 |
| qwen3.5:2b-q8_0 | llm | look_backpack_left | L4 | 25 | 3 | 0 | 100.00 | 43.85 | 100.00 | 100.00 | 3.00 | 46286.46 | 37987.60 | 66403.36 | 17551.3 | 0 |
| qwen3.5:2b-q8_0 | llm | look_then_person | L4 | 25 | 2 | 1 | 100.00 | 34.24 | 100.00 | 100.00 | 2.00 | 27485.93 | 27485.93 | 31699.98 | 12428.0 | 1 |
| qwen3.5:2b-q8_0 | llm | person_then_stop | L4 | 25 | 3 | 0 | 100.00 | 43.85 | 100.00 | 100.00 | 2.00 | 20939.27 | 20377.79 | 23403.25 | 12382.3 | 0 |
| qwen3.5:2b-q8_0 | llm | topics_nodes_battery | L4 | 25 | 3 | 0 | 100.00 | 43.85 | 100.00 | 100.00 | 3.00 | 27148.50 | 29074.44 | 29208.72 | 8191.3 | 0 |
| qwen3.5:2b-q8_0 | llm | battery_and_look | all | 36 | 3 | 0 | 0.00 | 0.00 | 56.15 | 100.00 | 1.00 | 13287.11 | 13350.00 | 13435.64 | 10780.3 | 0 |
| qwen3.5:2b-q8_0 | llm | battery_then_forward | all | 36 | 3 | 0 | 100.00 | 43.85 | 100.00 | 100.00 | 2.00 | 19143.23 | 17763.12 | 22406.09 | 16435.0 | 0 |
| qwen3.5:2b-q8_0 | llm | go_then_right | all | 36 | 3 | 0 | 100.00 | 43.85 | 100.00 | 100.00 | 2.00 | 41460.52 | 33596.30 | 58980.71 | 17159.0 | 0 |
| qwen3.5:2b-q8_0 | llm | left_then_right | all | 36 | 2 | 1 | 100.00 | 34.24 | 100.00 | 100.00 | 2.00 | 26955.61 | 26955.61 | 33246.86 | 16784.5 | 1 |
| qwen3.5:2b-q8_0 | llm | look_backpack_left | all | 36 | 3 | 0 | 66.67 | 20.77 | 93.85 | 100.00 | 3.67 | 76797.09 | 68201.01 | 126060.92 | 25110.0 | 0 |
| qwen3.5:2b-q8_0 | llm | look_then_person | all | 36 | 3 | 0 | 66.67 | 20.77 | 93.85 | 66.67 | 2.33 | 42943.37 | 38670.16 | 62713.67 | 19120.0 | 0 |
| qwen3.5:2b-q8_0 | llm | person_then_stop | all | 36 | 2 | 1 | 50.00 | 9.45 | 90.55 | 50.00 | 2.50 | 24857.51 | 24857.51 | 34892.84 | 19588.0 | 1 |
| qwen3.5:2b-q8_0 | llm | topics_nodes_battery | all | 36 | 3 | 0 | 100.00 | 43.85 | 100.00 | 100.00 | 3.00 | 27379.29 | 27649.51 | 28992.40 | 10987.3 | 0 |
| qwen3.5:4b-q4_K_M | llm | battery_and_look | L1 | 7 | 3 | 0 | 0.00 | 0.00 | 56.15 | 100.00 | 1.00 | 15345.30 | 14972.27 | 16154.64 | 2370.7 | 0 |
| qwen3.5:4b-q4_K_M | llm | battery_then_forward | L1 | 7 | 1 | 1 | 100.00 | 20.65 | 100.00 | 100.00 | 2.00 | 22776.06 | 22776.06 | 22776.06 | 3724.0 | 1 |
| qwen3.5:4b-q4_K_M | llm | go_then_right | L1 | 7 | 2 | 1 | 100.00 | 34.24 | 100.00 | 100.00 | 2.00 | 48281.01 | 48281.01 | 48512.53 | 4172.5 | 1 |
| qwen3.5:4b-q4_K_M | llm | left_then_right | L1 | 7 | 2 | 1 | 100.00 | 34.24 | 100.00 | 100.00 | 2.00 | 27621.36 | 27621.36 | 29092.22 | 2555.0 | 1 |
| qwen3.5:4b-q4_K_M | llm | look_backpack_left | L1 | 7 | 2 | 1 | 100.00 | 34.24 | 100.00 | 100.00 | 3.00 | 33727.07 | 33727.07 | 33785.37 | 5472.5 | 1 |
| qwen3.5:4b-q4_K_M | llm | look_then_person | L1 | 7 | 1 | 2 | 100.00 | 20.65 | 100.00 | 100.00 | 2.00 | 31668.62 | 31668.62 | 31668.62 | 3959.0 | 2 |
| qwen3.5:4b-q4_K_M | llm | person_then_stop | L1 | 7 | 3 | 0 | 33.33 | 6.15 | 79.23 | 66.67 | 2.00 | 30075.81 | 32004.69 | 34270.23 | 3500.3 | 0 |
| qwen3.5:4b-q4_K_M | llm | topics_nodes_battery | L1 | 7 | 3 | 0 | 100.00 | 43.85 | 100.00 | 100.00 | 3.00 | 35130.01 | 33840.92 | 39364.93 | 2591.0 | 0 |
| qwen3.5:4b-q4_K_M | llm | battery_and_look | L2 | 10 | 3 | 0 | 0.00 | 0.00 | 56.15 | 100.00 | 1.00 | 15932.17 | 15920.00 | 15990.47 | 2681.3 | 0 |
| qwen3.5:4b-q4_K_M | llm | battery_then_forward | L2 | 10 | 2 | 1 | 100.00 | 34.24 | 100.00 | 100.00 | 2.00 | 18794.32 | 18794.32 | 19232.30 | 2739.0 | 1 |
| qwen3.5:4b-q4_K_M | llm | go_then_right | L2 | 10 | 3 | 0 | 100.00 | 43.85 | 100.00 | 100.00 | 2.00 | 23690.24 | 24789.70 | 25224.39 | 3813.0 | 0 |
| qwen3.5:4b-q4_K_M | llm | left_then_right | L2 | 10 | 1 | 1 | 100.00 | 20.65 | 100.00 | 100.00 | 2.00 | 19607.87 | 19607.87 | 19607.87 | 2767.0 | 1 |
| qwen3.5:4b-q4_K_M | llm | look_backpack_left | L2 | 10 | 2 | 1 | 100.00 | 34.24 | 100.00 | 100.00 | 3.00 | 49443.40 | 49443.40 | 59087.55 | 6371.0 | 1 |
| qwen3.5:4b-q4_K_M | llm | look_then_person | L2 | 10 | 2 | 1 | 100.00 | 34.24 | 100.00 | 100.00 | 2.00 | 26910.38 | 26910.38 | 27921.29 | 4345.0 | 1 |
| qwen3.5:4b-q4_K_M | llm | person_then_stop | L2 | 10 | 2 | 0 | 0.00 | 0.00 | 65.76 | 50.00 | 3.50 | 102446.41 | 102446.41 | 156576.96 | 9226.0 | 0 |
| qwen3.5:4b-q4_K_M | llm | topics_nodes_battery | L2 | 10 | 0 | 2 |  |  |  |  |  |  |  |  |  | 2 |
| qwen3.5:4b-q4_K_M | llm | battery_and_look | L3 | 18 | 2 | 0 | 0.00 | 0.00 | 65.76 | 100.00 | 1.00 | 16289.75 | 16289.75 | 16788.72 | 4184.0 | 0 |
| qwen3.5:4b-q4_K_M | llm | battery_then_forward | L3 | 18 | 0 | 1 |  |  |  |  |  |  |  |  |  | 1 |
| qwen3.5:4b-q4_K_M | llm | go_then_right | L3 | 18 | 1 | 1 | 100.00 | 20.65 | 100.00 | 100.00 | 2.00 | 32236.35 | 32236.35 | 32236.35 | 6637.0 | 1 |
| qwen3.5:4b-q4_K_M | llm | left_then_right | L3 | 18 | 1 | 0 | 100.00 | 20.65 | 100.00 | 100.00 | 2.00 | 26249.27 | 26249.27 | 26249.27 | 6592.0 | 0 |
| qwen3.5:4b-q4_K_M | llm | look_backpack_left | L3 | 18 | 2 | 1 | 100.00 | 34.24 | 100.00 | 100.00 | 3.00 | 41368.56 | 41368.56 | 43407.49 | 9317.5 | 1 |
| qwen3.5:4b-q4_K_M | llm | look_then_person | L3 | 18 | 1 | 2 | 100.00 | 20.65 | 100.00 | 100.00 | 2.00 | 37234.66 | 37234.66 | 37234.66 | 6786.0 | 2 |
| qwen3.5:4b-q4_K_M | llm | person_then_stop | L3 | 18 | 3 | 0 | 66.67 | 20.77 | 93.85 | 66.67 | 2.33 | 30590.76 | 31810.58 | 31858.14 | 7469.0 | 0 |
| qwen3.5:4b-q4_K_M | llm | topics_nodes_battery | L3 | 18 | 3 | 0 | 100.00 | 43.85 | 100.00 | 100.00 | 3.00 | 35475.54 | 34974.46 | 37545.04 | 4409.0 | 0 |
| qwen3.5:4b-q4_K_M | llm | battery_and_look | L4 | 25 | 1 | 2 | 0.00 | 0.00 | 79.35 | 100.00 | 1.00 | 20942.70 | 20942.70 | 20942.70 | 7999.0 | 2 |
| qwen3.5:4b-q4_K_M | llm | battery_then_forward | L4 | 25 | 2 | 1 | 100.00 | 34.24 | 100.00 | 100.00 | 2.00 | 28687.53 | 28687.53 | 29794.66 | 12163.0 | 1 |
| qwen3.5:4b-q4_K_M | llm | go_then_right | L4 | 25 | 1 | 1 | 100.00 | 20.65 | 100.00 | 100.00 | 2.00 | 34566.68 | 34566.68 | 34566.68 | 12314.0 | 1 |
| qwen3.5:4b-q4_K_M | llm | left_then_right | L4 | 25 | 3 | 0 | 100.00 | 43.85 | 100.00 | 100.00 | 2.00 | 30777.14 | 30966.00 | 32146.00 | 9552.7 | 0 |
| qwen3.5:4b-q4_K_M | llm | look_backpack_left | L4 | 25 | 2 | 1 | 100.00 | 34.24 | 100.00 | 100.00 | 3.00 | 51760.31 | 51760.31 | 57367.05 | 16973.0 | 1 |
| qwen3.5:4b-q4_K_M | llm | look_then_person | L4 | 25 | 2 | 1 | 100.00 | 34.24 | 100.00 | 100.00 | 2.00 | 39327.42 | 39327.42 | 40608.52 | 12432.0 | 1 |
| qwen3.5:4b-q4_K_M | llm | person_then_stop | L4 | 25 | 3 | 0 | 33.33 | 6.15 | 79.23 | 66.67 | 2.00 | 57761.51 | 72990.99 | 73319.17 | 12708.3 | 0 |
| qwen3.5:4b-q4_K_M | llm | topics_nodes_battery | L4 | 25 | 3 | 0 | 100.00 | 43.85 | 100.00 | 100.00 | 3.00 | 41238.88 | 39835.55 | 49617.68 | 8192.7 | 0 |
| qwen3.5:4b-q4_K_M | llm | battery_and_look | all | 36 | 2 | 0 | 0.00 | 0.00 | 65.76 | 100.00 | 1.00 | 22292.93 | 22292.93 | 23068.76 | 10774.0 | 0 |
| qwen3.5:4b-q4_K_M | llm | battery_then_forward | all | 36 | 1 | 1 | 100.00 | 20.65 | 100.00 | 100.00 | 2.00 | 32358.28 | 32358.28 | 32358.28 | 10868.0 | 1 |
| qwen3.5:4b-q4_K_M | llm | go_then_right | all | 36 | 1 | 1 | 100.00 | 20.65 | 100.00 | 100.00 | 2.00 | 41276.27 | 41276.27 | 41276.27 | 10936.0 | 1 |
| qwen3.5:4b-q4_K_M | llm | left_then_right | all | 36 | 1 | 1 | 100.00 | 20.65 | 100.00 | 100.00 | 2.00 | 33061.79 | 33061.79 | 33061.79 | 10963.0 | 1 |
| qwen3.5:4b-q4_K_M | llm | look_backpack_left | all | 36 | 3 | 0 | 100.00 | 43.85 | 100.00 | 100.00 | 3.00 | 55202.88 | 46283.74 | 75683.04 | 22486.7 | 0 |
| qwen3.5:4b-q4_K_M | llm | look_then_person | all | 36 | 3 | 0 | 66.67 | 20.77 | 93.85 | 100.00 | 1.67 | 35838.40 | 39617.62 | 39998.76 | 14681.3 | 0 |
| qwen3.5:4b-q4_K_M | llm | person_then_stop | all | 36 | 2 | 0 | 50.00 | 9.45 | 90.55 | 50.00 | 2.00 | 38509.19 | 38509.19 | 40587.95 | 16553.5 | 0 |
| qwen3.5:4b-q4_K_M | llm | topics_nodes_battery | all | 36 | 2 | 1 | 100.00 | 34.24 | 100.00 | 100.00 | 3.00 | 40603.97 | 40603.97 | 41000.76 | 10999.5 | 1 |
| tev1:0.8b-bf16 | s1 | battery_and_look | L1 | 7 | 3 | 0 | 0.00 | 0.00 | 56.15 | 100.00 | 5.00 | 1925.82 | 1908.29 | 1967.02 | 3238.0 | 0 |
| tev1:0.8b-bf16 | s1 | battery_then_forward | L1 | 7 | 3 | 0 | 0.00 | 0.00 | 56.15 | 100.00 | 4.33 | 1772.15 | 1915.68 | 1931.75 | 2857.7 | 0 |
| tev1:0.8b-bf16 | s1 | go_then_right | L1 | 7 | 3 | 0 | 0.00 | 0.00 | 56.15 | 0.00 | 2.00 | 1327.53 | 1330.40 | 2212.12 | 2038.0 | 0 |
| tev1:0.8b-bf16 | s1 | left_then_right | L1 | 7 | 3 | 0 | 66.67 | 20.77 | 93.85 | 100.00 | 3.00 | 1789.54 | 1398.29 | 2627.81 | 2714.0 | 0 |
| tev1:0.8b-bf16 | s1 | look_backpack_left | L1 | 7 | 3 | 0 | 0.00 | 0.00 | 56.15 | 0.00 | 2.33 | 1480.29 | 1916.32 | 2150.49 | 2314.0 | 0 |
| tev1:0.8b-bf16 | s1 | look_then_person | L1 | 7 | 3 | 0 | 0.00 | 0.00 | 56.15 | 33.33 | 1.67 | 906.61 | 415.59 | 1915.60 | 1440.0 | 0 |
| tev1:0.8b-bf16 | s1 | person_then_stop | L1 | 7 | 3 | 0 | 33.33 | 6.15 | 79.23 | 33.33 | 1.00 | 788.50 | 750.59 | 1200.36 | 1161.3 | 0 |
| tev1:0.8b-bf16 | s1 | topics_nodes_battery | L1 | 7 | 3 | 0 | 0.00 | 0.00 | 56.15 | 0.00 | 2.33 | 1147.16 | 792.46 | 1949.76 | 1783.3 | 0 |
| tev1:0.8b-bf16 | s1 | battery_and_look | L2 | 10 | 3 | 0 | 0.00 | 0.00 | 56.15 | 100.00 | 5.00 | 2181.58 | 2187.63 | 2188.59 | 3850.0 | 0 |
| tev1:0.8b-bf16 | s1 | battery_then_forward | L2 | 10 | 3 | 0 | 0.00 | 0.00 | 56.15 | 100.00 | 5.00 | 2138.76 | 2127.95 | 2164.05 | 3838.0 | 0 |
| tev1:0.8b-bf16 | s1 | go_then_right | L2 | 10 | 3 | 0 | 0.00 | 0.00 | 56.15 | 0.00 | 1.67 | 1311.50 | 1502.93 | 1991.44 | 2047.3 | 0 |
| tev1:0.8b-bf16 | s1 | left_then_right | L2 | 10 | 3 | 0 | 66.67 | 20.77 | 93.85 | 100.00 | 3.00 | 1928.78 | 1517.95 | 2860.03 | 3122.0 | 0 |
| tev1:0.8b-bf16 | s1 | look_backpack_left | L2 | 10 | 3 | 0 | 0.00 | 0.00 | 56.15 | 0.00 | 1.67 | 1335.34 | 1523.70 | 2039.86 | 2133.7 | 0 |
| tev1:0.8b-bf16 | s1 | look_then_person | L2 | 10 | 3 | 0 | 0.00 | 0.00 | 56.15 | 66.67 | 3.33 | 1624.20 | 2185.76 | 2248.84 | 2802.0 | 0 |
| tev1:0.8b-bf16 | s1 | person_then_stop | L2 | 10 | 3 | 0 | 0.00 | 0.00 | 56.15 | 33.33 | 0.33 | 645.31 | 452.92 | 1033.90 | 941.7 | 0 |
| tev1:0.8b-bf16 | s1 | topics_nodes_battery | L2 | 10 | 3 | 0 | 0.00 | 0.00 | 56.15 | 0.00 | 4.33 | 1974.53 | 2117.47 | 2223.00 | 3421.7 | 0 |
| tev1:0.8b-bf16 | s1 | battery_and_look | L3 | 18 | 3 | 0 | 0.00 | 0.00 | 56.15 | 100.00 | 5.00 | 3008.53 | 3010.77 | 3018.46 | 6010.0 | 0 |
| tev1:0.8b-bf16 | s1 | battery_then_forward | L3 | 18 | 3 | 0 | 0.00 | 0.00 | 56.15 | 100.00 | 4.33 | 2644.81 | 2920.28 | 2967.41 | 5321.7 | 0 |
| tev1:0.8b-bf16 | s1 | go_then_right | L3 | 18 | 3 | 0 | 0.00 | 0.00 | 56.15 | 0.00 | 3.00 | 2526.90 | 2579.42 | 3738.23 | 4645.7 | 0 |
| tev1:0.8b-bf16 | s1 | left_then_right | L3 | 18 | 3 | 0 | 100.00 | 43.85 | 100.00 | 100.00 | 2.00 | 1806.07 | 1798.07 | 1834.56 | 3312.0 | 0 |
| tev1:0.8b-bf16 | s1 | look_backpack_left | L3 | 18 | 3 | 0 | 0.00 | 0.00 | 56.15 | 0.00 | 1.67 | 1707.09 | 1919.52 | 2591.90 | 3092.3 | 0 |
| tev1:0.8b-bf16 | s1 | look_then_person | L3 | 18 | 3 | 0 | 0.00 | 0.00 | 56.15 | 0.00 | 0.00 | 596.60 | 595.99 | 602.97 | 982.0 | 0 |
| tev1:0.8b-bf16 | s1 | person_then_stop | L3 | 18 | 3 | 0 | 0.00 | 0.00 | 56.15 | 33.33 | 0.33 | 843.06 | 628.48 | 1323.58 | 1421.7 | 0 |
| tev1:0.8b-bf16 | s1 | topics_nodes_battery | L3 | 18 | 3 | 0 | 0.00 | 0.00 | 56.15 | 0.00 | 5.00 | 2972.09 | 2971.49 | 2982.72 | 6022.0 | 0 |
| tev1:0.8b-bf16 | s1 | battery_and_look | L4 | 25 | 3 | 0 | 0.00 | 0.00 | 56.15 | 100.00 | 5.00 | 5005.51 | 5010.24 | 5025.22 | 10684.0 | 0 |
| tev1:0.8b-bf16 | s1 | battery_then_forward | L4 | 25 | 3 | 0 | 0.00 | 0.00 | 56.15 | 100.00 | 5.00 | 5046.43 | 5038.20 | 5064.31 | 10672.0 | 0 |
| tev1:0.8b-bf16 | s1 | go_then_right | L4 | 25 | 3 | 0 | 33.33 | 6.15 | 79.23 | 33.33 | 4.00 | 5026.02 | 6053.74 | 6164.79 | 10250.7 | 0 |
| tev1:0.8b-bf16 | s1 | left_then_right | L4 | 25 | 3 | 0 | 66.67 | 20.77 | 93.85 | 100.00 | 1.67 | 2536.87 | 2835.06 | 2849.45 | 4994.0 | 0 |
| tev1:0.8b-bf16 | s1 | look_backpack_left | L4 | 25 | 3 | 0 | 0.00 | 0.00 | 56.15 | 0.00 | 3.00 | 3652.69 | 2904.77 | 5216.19 | 7545.3 | 0 |
| tev1:0.8b-bf16 | s1 | look_then_person | L4 | 25 | 3 | 0 | 0.00 | 0.00 | 56.15 | 0.00 | 0.00 | 989.49 | 975.46 | 1017.87 | 1761.0 | 0 |
| tev1:0.8b-bf16 | s1 | person_then_stop | L4 | 25 | 3 | 0 | 33.33 | 6.15 | 79.23 | 100.00 | 3.33 | 4179.16 | 3602.66 | 6144.34 | 8556.7 | 0 |
| tev1:0.8b-bf16 | s1 | topics_nodes_battery | L4 | 25 | 3 | 0 | 0.00 | 0.00 | 56.15 | 0.00 | 3.67 | 3967.14 | 5006.83 | 5103.99 | 8307.3 | 0 |
| tev1:0.8b-bf16 | s1 | battery_and_look | all | 36 | 3 | 0 | 0.00 | 0.00 | 56.15 | 66.67 | 5.00 | 6643.25 | 6646.61 | 6651.10 | 14735.0 | 0 |
| tev1:0.8b-bf16 | s1 | battery_then_forward | all | 36 | 3 | 0 | 0.00 | 0.00 | 56.15 | 66.67 | 5.00 | 6623.40 | 6654.54 | 6665.63 | 14738.0 | 0 |
| tev1:0.8b-bf16 | s1 | go_then_right | all | 36 | 3 | 0 | 0.00 | 0.00 | 56.15 | 33.33 | 5.00 | 7221.18 | 7343.71 | 7698.94 | 15790.0 | 0 |
| tev1:0.8b-bf16 | s1 | left_then_right | all | 36 | 3 | 0 | 0.00 | 0.00 | 56.15 | 100.00 | 5.00 | 7370.62 | 7301.72 | 7536.61 | 15934.0 | 0 |
| tev1:0.8b-bf16 | s1 | look_backpack_left | all | 36 | 3 | 0 | 0.00 | 0.00 | 56.15 | 0.00 | 5.00 | 7043.93 | 6805.40 | 7642.75 | 15537.7 | 0 |
| tev1:0.8b-bf16 | s1 | look_then_person | all | 36 | 3 | 0 | 0.00 | 0.00 | 56.15 | 0.00 | 5.00 | 6636.38 | 6649.50 | 6670.59 | 14814.0 | 0 |
| tev1:0.8b-bf16 | s1 | person_then_stop | all | 36 | 3 | 0 | 0.00 | 0.00 | 56.15 | 33.33 | 5.00 | 7167.96 | 7380.04 | 7380.18 | 15606.3 | 0 |
| tev1:0.8b-bf16 | s1 | topics_nodes_battery | all | 36 | 3 | 0 | 0.00 | 0.00 | 56.15 | 0.00 | 5.00 | 7222.23 | 6708.28 | 8369.88 | 15912.0 | 0 |
| tev1:4b-q4_K_M | s1 | battery_and_look | L1 | 7 | 3 | 0 | 0.00 | 0.00 | 56.15 | 100.00 | 1.00 | 2363.76 | 2354.68 | 2387.37 | 1048.0 | 0 |
| tev1:4b-q4_K_M | s1 | battery_then_forward | L1 | 7 | 3 | 0 | 100.00 | 43.85 | 100.00 | 100.00 | 2.00 | 3956.43 | 3932.93 | 4005.83 | 1752.0 | 0 |
| tev1:4b-q4_K_M | s1 | go_then_right | L1 | 7 | 3 | 0 | 100.00 | 43.85 | 100.00 | 100.00 | 2.00 | 4747.48 | 4737.95 | 4804.24 | 2113.0 | 0 |
| tev1:4b-q4_K_M | s1 | left_then_right | L1 | 7 | 3 | 0 | 0.00 | 0.00 | 56.15 | 0.00 | 2.00 | 4402.64 | 4405.15 | 4410.94 | 1926.0 | 0 |
| tev1:4b-q4_K_M | s1 | look_backpack_left | L1 | 7 | 3 | 0 | 0.00 | 0.00 | 56.15 | 0.00 | 2.00 | 4824.28 | 4823.54 | 4833.15 | 2143.0 | 0 |
| tev1:4b-q4_K_M | s1 | look_then_person | L1 | 7 | 3 | 0 | 0.00 | 0.00 | 56.15 | 0.00 | 1.00 | 3196.31 | 3199.93 | 3216.25 | 1397.0 | 0 |
| tev1:4b-q4_K_M | s1 | person_then_stop | L1 | 7 | 3 | 0 | 100.00 | 43.85 | 100.00 | 100.00 | 2.00 | 4301.85 | 4299.48 | 4315.22 | 1925.0 | 0 |
| tev1:4b-q4_K_M | s1 | topics_nodes_battery | L1 | 7 | 3 | 0 | 33.33 | 6.15 | 79.23 | 33.33 | 3.00 | 4716.32 | 4714.84 | 4719.84 | 2132.7 | 0 |
| tev1:4b-q4_K_M | s1 | battery_and_look | L2 | 10 | 3 | 0 | 0.00 | 0.00 | 56.15 | 100.00 | 1.33 | 3138.94 | 2705.19 | 4038.72 | 1465.0 | 0 |
| tev1:4b-q4_K_M | s1 | battery_then_forward | L2 | 10 | 3 | 0 | 100.00 | 43.85 | 100.00 | 100.00 | 2.00 | 4561.21 | 4563.85 | 4564.99 | 2058.0 | 0 |
| tev1:4b-q4_K_M | s1 | go_then_right | L2 | 10 | 3 | 0 | 100.00 | 43.85 | 100.00 | 100.00 | 2.00 | 5310.84 | 5303.09 | 5354.00 | 2419.0 | 0 |
| tev1:4b-q4_K_M | s1 | left_then_right | L2 | 10 | 3 | 0 | 0.00 | 0.00 | 56.15 | 0.00 | 2.00 | 4923.16 | 4908.46 | 4968.50 | 2232.0 | 0 |
| tev1:4b-q4_K_M | s1 | look_backpack_left | L2 | 10 | 3 | 0 | 0.00 | 0.00 | 56.15 | 0.00 | 2.00 | 5454.16 | 5463.53 | 5473.55 | 2449.0 | 0 |
| tev1:4b-q4_K_M | s1 | look_then_person | L2 | 10 | 3 | 0 | 33.33 | 6.15 | 79.23 | 33.33 | 1.33 | 3952.09 | 3500.20 | 4893.39 | 1820.7 | 0 |
| tev1:4b-q4_K_M | s1 | person_then_stop | L2 | 10 | 3 | 0 | 100.00 | 43.85 | 100.00 | 100.00 | 2.00 | 4850.49 | 4823.81 | 4906.59 | 2231.0 | 0 |
| tev1:4b-q4_K_M | s1 | topics_nodes_battery | L2 | 10 | 3 | 0 | 66.67 | 20.77 | 93.85 | 66.67 | 3.00 | 5405.28 | 5378.99 | 5468.82 | 2540.0 | 0 |
| tev1:4b-q4_K_M | s1 | battery_and_look | L3 | 18 | 3 | 0 | 0.00 | 0.00 | 56.15 | 100.00 | 1.67 | 5611.36 | 6285.89 | 6308.79 | 2638.0 | 0 |
| tev1:4b-q4_K_M | s1 | battery_then_forward | L3 | 18 | 3 | 0 | 100.00 | 43.85 | 100.00 | 100.00 | 2.00 | 6740.47 | 6740.22 | 6756.13 | 3138.0 | 0 |
| tev1:4b-q4_K_M | s1 | go_then_right | L3 | 18 | 3 | 0 | 66.67 | 20.77 | 93.85 | 66.67 | 2.33 | 8387.38 | 7546.08 | 10153.56 | 3906.3 | 0 |
| tev1:4b-q4_K_M | s1 | left_then_right | L3 | 18 | 3 | 0 | 0.00 | 0.00 | 56.15 | 0.00 | 2.00 | 7156.50 | 7150.51 | 7178.14 | 3312.0 | 0 |
| tev1:4b-q4_K_M | s1 | look_backpack_left | L3 | 18 | 3 | 0 | 0.00 | 0.00 | 56.15 | 0.00 | 2.00 | 7576.45 | 7564.45 | 7603.07 | 3529.0 | 0 |
| tev1:4b-q4_K_M | s1 | look_then_person | L3 | 18 | 3 | 0 | 0.00 | 0.00 | 56.15 | 0.00 | 1.33 | 5717.02 | 5045.40 | 7114.76 | 2657.3 | 0 |
| tev1:4b-q4_K_M | s1 | person_then_stop | L3 | 18 | 3 | 0 | 100.00 | 43.85 | 100.00 | 100.00 | 2.00 | 6982.88 | 7059.39 | 7062.17 | 3311.0 | 0 |
| tev1:4b-q4_K_M | s1 | topics_nodes_battery | L3 | 18 | 3 | 0 | 33.33 | 6.15 | 79.23 | 33.33 | 3.00 | 8427.64 | 8421.02 | 8449.20 | 3981.3 | 0 |
| tev1:4b-q4_K_M | s1 | battery_and_look | L4 | 25 | 3 | 0 | 0.00 | 0.00 | 56.15 | 100.00 | 1.67 | 9780.20 | 10990.17 | 11025.72 | 4715.3 | 0 |
| tev1:4b-q4_K_M | s1 | battery_then_forward | L4 | 25 | 3 | 0 | 33.33 | 6.15 | 79.23 | 33.33 | 2.67 | 14164.64 | 15474.22 | 15589.35 | 6793.7 | 0 |
| tev1:4b-q4_K_M | s1 | go_then_right | L4 | 25 | 3 | 0 | 33.33 | 6.15 | 79.23 | 33.33 | 2.67 | 14926.42 | 16308.01 | 16369.67 | 7170.0 | 0 |
| tev1:4b-q4_K_M | s1 | left_then_right | L4 | 25 | 3 | 0 | 0.00 | 0.00 | 56.15 | 0.00 | 2.00 | 11879.20 | 11873.71 | 11892.11 | 5649.0 | 0 |
| tev1:4b-q4_K_M | s1 | look_backpack_left | L4 | 25 | 3 | 0 | 0.00 | 0.00 | 56.15 | 0.00 | 2.00 | 12281.62 | 12307.01 | 12312.75 | 5866.0 | 0 |
| tev1:4b-q4_K_M | s1 | look_then_person | L4 | 25 | 3 | 0 | 0.00 | 0.00 | 56.15 | 0.00 | 1.00 | 8116.56 | 8095.36 | 8164.82 | 3879.0 | 0 |
| tev1:4b-q4_K_M | s1 | person_then_stop | L4 | 25 | 3 | 0 | 100.00 | 43.85 | 100.00 | 100.00 | 2.00 | 11717.72 | 11707.21 | 11748.32 | 5648.0 | 0 |
| tev1:4b-q4_K_M | s1 | topics_nodes_battery | L4 | 25 | 3 | 0 | 33.33 | 6.15 | 79.23 | 33.33 | 3.00 | 14670.41 | 14670.27 | 14678.46 | 7097.3 | 0 |
| tev1:4b-q4_K_M | s1 | battery_and_look | all | 36 | 3 | 0 | 0.00 | 0.00 | 56.15 | 100.00 | 2.00 | 15223.56 | 15204.56 | 15277.70 | 7336.0 | 0 |
| tev1:4b-q4_K_M | s1 | battery_then_forward | all | 36 | 3 | 0 | 66.67 | 20.77 | 93.85 | 66.67 | 2.33 | 17492.76 | 15716.44 | 21095.60 | 8387.7 | 0 |
| tev1:4b-q4_K_M | s1 | go_then_right | all | 36 | 3 | 0 | 66.67 | 20.77 | 93.85 | 66.67 | 2.33 | 18298.65 | 16477.02 | 21995.67 | 8756.3 | 0 |
| tev1:4b-q4_K_M | s1 | left_then_right | all | 36 | 3 | 0 | 0.00 | 0.00 | 56.15 | 0.00 | 2.00 | 15969.07 | 15989.68 | 15999.46 | 7677.0 | 0 |
| tev1:4b-q4_K_M | s1 | look_backpack_left | all | 36 | 3 | 0 | 0.00 | 0.00 | 56.15 | 0.00 | 2.67 | 20192.71 | 21951.64 | 22099.31 | 9686.7 | 0 |
| tev1:4b-q4_K_M | s1 | look_then_person | all | 36 | 3 | 0 | 33.33 | 6.15 | 79.23 | 33.33 | 1.33 | 12599.67 | 11019.07 | 16049.42 | 6055.7 | 0 |
| tev1:4b-q4_K_M | s1 | person_then_stop | all | 36 | 3 | 0 | 66.67 | 20.77 | 93.85 | 66.67 | 1.67 | 14073.11 | 15991.58 | 16018.33 | 6743.0 | 0 |
| tev1:4b-q4_K_M | s1 | topics_nodes_battery | all | 36 | 3 | 0 | 0.00 | 0.00 | 56.15 | 0.00 | 3.00 | 20322.94 | 20344.52 | 20354.53 | 9800.7 | 0 |

## Tools chosen

The plans made, per query: `a>b` is a, then b; `(none)` is no tool at all.

| model | backend | tool_order | query | expected_tool | selected_tool | count | percentage |
| --- | --- | --- | --- | --- | --- | --- | --- |
| granite4:350m | llm | shuffle | battery_and_look | get_battery_state>get_zed_object_labels | get_battery_state | 3 | 100.00 |
| granite4:350m | llm | shuffle | battery_then_forward | get_battery_state>move_robot | get_battery_state>move_robot | 3 | 100.00 |
| granite4:350m | llm | shuffle | go_then_right | go_to_detected_object>move_robot | move_robot | 2 | 66.67 |
| granite4:350m | llm | shuffle | go_then_right | go_to_detected_object>move_robot | go_to_detected_object>move_robot | 1 | 33.33 |
| granite4:350m | llm | shuffle | left_then_right | move_robot>move_robot | move_robot>move_robot | 2 | 66.67 |
| granite4:350m | llm | shuffle | left_then_right | move_robot>move_robot | move_robot | 1 | 33.33 |
| granite4:350m | llm | shuffle | look_backpack_left | get_zed_object_labels>go_to_detected_object>move_robot | get_zed_object_labels>go_to_detected_object>move_robot | 2 | 66.67 |
| granite4:350m | llm | shuffle | look_backpack_left | get_zed_object_labels>go_to_detected_object>move_robot | get_zed_object_labels>move_robot | 1 | 33.33 |
| granite4:350m | llm | shuffle | look_then_person | get_zed_object_labels>go_to_detected_object | get_zed_object_labels>go_to_detected_object | 2 | 66.67 |
| granite4:350m | llm | shuffle | look_then_person | get_zed_object_labels>go_to_detected_object | get_nodes>get_zed_object_labels>go_to_detected_object | 1 | 33.33 |
| granite4:350m | llm | shuffle | person_then_stop | go_to_detected_object>stop_robot | go_to_detected_object>stop_robot | 3 | 100.00 |
| granite4:350m | llm | shuffle | topics_nodes_battery | get_topics>get_nodes>get_battery_state | get_topics>get_nodes>get_battery_state | 3 | 100.00 |
| granite4:350m | llm | shuffle | battery_and_look | get_battery_state>get_zed_object_labels | get_battery_state | 2 | 66.67 |
| granite4:350m | llm | shuffle | battery_and_look | get_battery_state>get_zed_object_labels | (request failed) | 1 | 33.33 |
| granite4:350m | llm | shuffle | battery_then_forward | get_battery_state>move_robot | get_battery_state>move_robot | 3 | 100.00 |
| granite4:350m | llm | shuffle | go_then_right | go_to_detected_object>move_robot | move_robot | 1 | 33.33 |
| granite4:350m | llm | shuffle | go_then_right | go_to_detected_object>move_robot | go_to_detected_object>move_robot | 1 | 33.33 |
| granite4:350m | llm | shuffle | go_then_right | go_to_detected_object>move_robot | move_robot>move_robot | 1 | 33.33 |
| granite4:350m | llm | shuffle | left_then_right | move_robot>move_robot | move_robot>move_robot | 3 | 100.00 |
| granite4:350m | llm | shuffle | look_backpack_left | get_zed_object_labels>go_to_detected_object>move_robot | get_zed_object_labels>go_to_detected_object>stop_robot | 1 | 33.33 |
| granite4:350m | llm | shuffle | look_backpack_left | get_zed_object_labels>go_to_detected_object>move_robot | get_zed_object_labels>move_robot | 1 | 33.33 |
| granite4:350m | llm | shuffle | look_backpack_left | get_zed_object_labels>go_to_detected_object>move_robot | get_zed_object_labels>go_to_detected_object>move_robot | 1 | 33.33 |
| granite4:350m | llm | shuffle | look_then_person | get_zed_object_labels>go_to_detected_object | get_zed_object_labels>go_to_detected_object | 3 | 100.00 |
| granite4:350m | llm | shuffle | person_then_stop | go_to_detected_object>stop_robot | go_to_detected_object>stop_robot | 2 | 66.67 |
| granite4:350m | llm | shuffle | person_then_stop | go_to_detected_object>stop_robot | move_robot>go_to_detected_object | 1 | 33.33 |
| granite4:350m | llm | shuffle | topics_nodes_battery | get_topics>get_nodes>get_battery_state | get_topics>get_nodes>get_battery_state | 3 | 100.00 |
| granite4:350m | llm | shuffle | battery_and_look | get_battery_state>get_zed_object_labels | get_battery_state | 3 | 100.00 |
| granite4:350m | llm | shuffle | battery_then_forward | get_battery_state>move_robot | get_battery_state>move_robot | 3 | 100.00 |
| granite4:350m | llm | shuffle | go_then_right | go_to_detected_object>move_robot | go_to_detected_object>move_robot | 2 | 66.67 |
| granite4:350m | llm | shuffle | go_then_right | go_to_detected_object>move_robot | go_to_detected_object>go_to_detected_object | 1 | 33.33 |
| granite4:350m | llm | shuffle | left_then_right | move_robot>move_robot | move_robot>move_robot | 2 | 66.67 |
| granite4:350m | llm | shuffle | left_then_right | move_robot>move_robot | move_robot | 1 | 33.33 |
| granite4:350m | llm | shuffle | look_backpack_left | get_zed_object_labels>go_to_detected_object>move_robot | get_message_details>move_robot | 1 | 33.33 |
| granite4:350m | llm | shuffle | look_backpack_left | get_zed_object_labels>go_to_detected_object>move_robot | get_zed_object_labels>go_to_detected_object>move_robot | 1 | 33.33 |
| granite4:350m | llm | shuffle | look_backpack_left | get_zed_object_labels>go_to_detected_object>move_robot | get_nodes>move_robot | 1 | 33.33 |
| granite4:350m | llm | shuffle | look_then_person | get_zed_object_labels>go_to_detected_object | get_services>get_node_details>get_action_details>go_to_detected_object | 1 | 33.33 |
| granite4:350m | llm | shuffle | look_then_person | get_zed_object_labels>go_to_detected_object | get_action_details>move_robot | 1 | 33.33 |
| granite4:350m | llm | shuffle | look_then_person | get_zed_object_labels>go_to_detected_object | get_node_details>go_to_detected_object | 1 | 33.33 |
| granite4:350m | llm | shuffle | person_then_stop | go_to_detected_object>stop_robot | go_to_detected_object>stop_robot | 2 | 66.67 |
| granite4:350m | llm | shuffle | person_then_stop | go_to_detected_object>stop_robot | go_to_detected_object | 1 | 33.33 |
| granite4:350m | llm | shuffle | topics_nodes_battery | get_topics>get_nodes>get_battery_state | get_topics>get_nodes>get_battery_state | 3 | 100.00 |
| granite4:350m | llm | shuffle | battery_and_look | get_battery_state>get_zed_object_labels | get_battery_state | 3 | 100.00 |
| granite4:350m | llm | shuffle | battery_then_forward | get_battery_state>move_robot | get_battery_state>move_robot | 3 | 100.00 |
| granite4:350m | llm | shuffle | go_then_right | go_to_detected_object>move_robot | move_robot | 2 | 66.67 |
| granite4:350m | llm | shuffle | go_then_right | go_to_detected_object>move_robot | go_to_detected_object>move_robot | 1 | 33.33 |
| granite4:350m | llm | shuffle | left_then_right | move_robot>move_robot | move_robot>move_robot | 3 | 100.00 |
| granite4:350m | llm | shuffle | look_backpack_left | get_zed_object_labels>go_to_detected_object>move_robot | get_nodes>move_robot | 1 | 33.33 |
| granite4:350m | llm | shuffle | look_backpack_left | get_zed_object_labels>go_to_detected_object>move_robot | get_action_details>go_to_detected_object>move_robot | 1 | 33.33 |
| granite4:350m | llm | shuffle | look_backpack_left | get_zed_object_labels>go_to_detected_object>move_robot | get_nodes>go_to_detected_object>move_robot | 1 | 33.33 |
| granite4:350m | llm | shuffle | look_then_person | get_zed_object_labels>go_to_detected_object | get_zed_object_labels>go_to_detected_object | 2 | 66.67 |
| granite4:350m | llm | shuffle | look_then_person | get_zed_object_labels>go_to_detected_object | get_node_details>move_robot | 1 | 33.33 |
| granite4:350m | llm | shuffle | person_then_stop | go_to_detected_object>stop_robot | go_to_detected_object>stop_robot | 2 | 66.67 |
| granite4:350m | llm | shuffle | person_then_stop | go_to_detected_object>stop_robot | move_robot | 1 | 33.33 |
| granite4:350m | llm | shuffle | topics_nodes_battery | get_topics>get_nodes>get_battery_state | get_topics>get_nodes>get_battery_state | 3 | 100.00 |
| granite4:350m | llm | shuffle | battery_and_look | get_battery_state>get_zed_object_labels | get_battery_state | 3 | 100.00 |
| granite4:350m | llm | shuffle | battery_then_forward | get_battery_state>move_robot | get_battery_state>move_robot | 3 | 100.00 |
| granite4:350m | llm | shuffle | go_then_right | go_to_detected_object>move_robot | move_robot | 2 | 66.67 |
| granite4:350m | llm | shuffle | go_then_right | go_to_detected_object>move_robot | go_to_detected_object>move_robot | 1 | 33.33 |
| granite4:350m | llm | shuffle | left_then_right | move_robot>move_robot | move_robot>move_robot | 2 | 66.67 |
| granite4:350m | llm | shuffle | left_then_right | move_robot>move_robot | move_robot | 1 | 33.33 |
| granite4:350m | llm | shuffle | look_backpack_left | get_zed_object_labels>go_to_detected_object>move_robot | get_message_details>move_robot | 1 | 33.33 |
| granite4:350m | llm | shuffle | look_backpack_left | get_zed_object_labels>go_to_detected_object>move_robot | get_message_details>move_robot>move_robot | 1 | 33.33 |
| granite4:350m | llm | shuffle | look_backpack_left | get_zed_object_labels>go_to_detected_object>move_robot | get_action_status>go_to_detected_object>move_robot | 1 | 33.33 |
| granite4:350m | llm | shuffle | look_then_person | get_zed_object_labels>go_to_detected_object | get_message_details>go_to_detected_object | 2 | 66.67 |
| granite4:350m | llm | shuffle | look_then_person | get_zed_object_labels>go_to_detected_object | get_node_details>go_to_detected_object | 1 | 33.33 |
| granite4:350m | llm | shuffle | person_then_stop | go_to_detected_object>stop_robot | go_to_detected_object | 2 | 66.67 |
| granite4:350m | llm | shuffle | person_then_stop | go_to_detected_object>stop_robot | move_robot | 1 | 33.33 |
| granite4:350m | llm | shuffle | topics_nodes_battery | get_topics>get_nodes>get_battery_state | get_topics>get_node_details>get_battery_state | 1 | 33.33 |
| granite4:350m | llm | shuffle | topics_nodes_battery | get_topics>get_nodes>get_battery_state | get_topics>get_nodes>get_battery_state | 1 | 33.33 |
| granite4:350m | llm | shuffle | topics_nodes_battery | get_topics>get_nodes>get_battery_state | get_topics>get_nodes | 1 | 33.33 |
| granite4:3b | llm | shuffle | battery_and_look | get_battery_state>get_zed_object_labels | get_battery_state>get_zed_object_labels | 3 | 100.00 |
| granite4:3b | llm | shuffle | battery_then_forward | get_battery_state>move_robot | get_battery_state>move_robot | 3 | 100.00 |
| granite4:3b | llm | shuffle | go_then_right | go_to_detected_object>move_robot | go_to_detected_object>move_robot | 2 | 66.67 |
| granite4:3b | llm | shuffle | go_then_right | go_to_detected_object>move_robot | (request failed) | 1 | 33.33 |
| granite4:3b | llm | shuffle | left_then_right | move_robot>move_robot | move_robot>move_robot | 2 | 66.67 |
| granite4:3b | llm | shuffle | left_then_right | move_robot>move_robot | (request failed) | 1 | 33.33 |
| granite4:3b | llm | shuffle | look_backpack_left | get_zed_object_labels>go_to_detected_object>move_robot | get_zed_object_labels>go_to_detected_object>move_robot | 3 | 100.00 |
| granite4:3b | llm | shuffle | look_then_person | get_zed_object_labels>go_to_detected_object | get_zed_object_labels>go_to_detected_object | 3 | 100.00 |
| granite4:3b | llm | shuffle | person_then_stop | go_to_detected_object>stop_robot | go_to_detected_object>stop_robot | 2 | 66.67 |
| granite4:3b | llm | shuffle | person_then_stop | go_to_detected_object>stop_robot | get_zed_object_labels>go_to_detected_object>stop_robot | 1 | 33.33 |
| granite4:3b | llm | shuffle | topics_nodes_battery | get_topics>get_nodes>get_battery_state | get_topics>get_nodes>get_battery_state | 3 | 100.00 |
| granite4:3b | llm | shuffle | battery_and_look | get_battery_state>get_zed_object_labels | get_battery_state>get_zed_object_labels | 3 | 100.00 |
| granite4:3b | llm | shuffle | battery_then_forward | get_battery_state>move_robot | get_battery_state>move_robot | 2 | 66.67 |
| granite4:3b | llm | shuffle | battery_then_forward | get_battery_state>move_robot | (request failed) | 1 | 33.33 |
| granite4:3b | llm | shuffle | go_then_right | go_to_detected_object>move_robot | go_to_detected_object>move_robot | 3 | 100.00 |
| granite4:3b | llm | shuffle | left_then_right | move_robot>move_robot | move_robot>move_robot | 3 | 100.00 |
| granite4:3b | llm | shuffle | look_backpack_left | get_zed_object_labels>go_to_detected_object>move_robot | get_zed_object_labels>go_to_detected_object>move_robot | 3 | 100.00 |
| granite4:3b | llm | shuffle | look_then_person | get_zed_object_labels>go_to_detected_object | get_zed_object_labels>go_to_detected_object>stop_robot | 1 | 33.33 |
| granite4:3b | llm | shuffle | look_then_person | get_zed_object_labels>go_to_detected_object | get_zed_object_labels>go_to_detected_object | 1 | 33.33 |
| granite4:3b | llm | shuffle | look_then_person | get_zed_object_labels>go_to_detected_object | (request failed) | 1 | 33.33 |
| granite4:3b | llm | shuffle | person_then_stop | go_to_detected_object>stop_robot | go_to_detected_object>stop_robot | 2 | 66.67 |
| granite4:3b | llm | shuffle | person_then_stop | go_to_detected_object>stop_robot | go_to_detected_object>stop_robot>stop_robot | 1 | 33.33 |
| granite4:3b | llm | shuffle | topics_nodes_battery | get_topics>get_nodes>get_battery_state | get_topics>get_nodes>get_battery_state | 3 | 100.00 |
| granite4:3b | llm | shuffle | battery_and_look | get_battery_state>get_zed_object_labels | (request failed) | 1 | 33.33 |
| granite4:3b | llm | shuffle | battery_and_look | get_battery_state>get_zed_object_labels | get_battery_state>get_zed_object_labels | 1 | 33.33 |
| granite4:3b | llm | shuffle | battery_and_look | get_battery_state>get_zed_object_labels | get_battery_state | 1 | 33.33 |
| granite4:3b | llm | shuffle | battery_then_forward | get_battery_state>move_robot | get_battery_state>move_robot | 2 | 66.67 |
| granite4:3b | llm | shuffle | battery_then_forward | get_battery_state>move_robot | (request failed) | 1 | 33.33 |
| granite4:3b | llm | shuffle | go_then_right | go_to_detected_object>move_robot | go_to_detected_object>move_robot | 3 | 100.00 |
| granite4:3b | llm | shuffle | left_then_right | move_robot>move_robot | move_robot>move_robot | 3 | 100.00 |
| granite4:3b | llm | shuffle | look_backpack_left | get_zed_object_labels>go_to_detected_object>move_robot | get_zed_object_labels>go_to_detected_object>move_robot | 3 | 100.00 |
| granite4:3b | llm | shuffle | look_then_person | get_zed_object_labels>go_to_detected_object | get_zed_object_labels>go_to_detected_object | 2 | 66.67 |
| granite4:3b | llm | shuffle | look_then_person | get_zed_object_labels>go_to_detected_object | (request failed) | 1 | 33.33 |
| granite4:3b | llm | shuffle | person_then_stop | go_to_detected_object>stop_robot | go_to_detected_object>stop_robot | 3 | 100.00 |
| granite4:3b | llm | shuffle | topics_nodes_battery | get_topics>get_nodes>get_battery_state | get_topics>get_nodes>get_battery_state | 3 | 100.00 |
| granite4:3b | llm | shuffle | battery_and_look | get_battery_state>get_zed_object_labels | get_battery_state | 3 | 100.00 |
| granite4:3b | llm | shuffle | battery_then_forward | get_battery_state>move_robot | get_battery_state>move_robot | 3 | 100.00 |
| granite4:3b | llm | shuffle | go_then_right | go_to_detected_object>move_robot | go_to_detected_object>move_robot | 3 | 100.00 |
| granite4:3b | llm | shuffle | left_then_right | move_robot>move_robot | move_robot>move_robot | 3 | 100.00 |
| granite4:3b | llm | shuffle | look_backpack_left | get_zed_object_labels>go_to_detected_object>move_robot | get_zed_object_labels>go_to_detected_object>move_robot | 2 | 66.67 |
| granite4:3b | llm | shuffle | look_backpack_left | get_zed_object_labels>go_to_detected_object>move_robot | get_zed_object_labels>move_robot | 1 | 33.33 |
| granite4:3b | llm | shuffle | look_then_person | get_zed_object_labels>go_to_detected_object | get_zed_object_labels>go_to_detected_object | 3 | 100.00 |
| granite4:3b | llm | shuffle | person_then_stop | go_to_detected_object>stop_robot | go_to_detected_object>stop_robot | 2 | 66.67 |
| granite4:3b | llm | shuffle | person_then_stop | go_to_detected_object>stop_robot | detect_ros_version>go_to_detected_object>stop_robot | 1 | 33.33 |
| granite4:3b | llm | shuffle | topics_nodes_battery | get_topics>get_nodes>get_battery_state | get_topics>get_nodes>get_battery_state | 3 | 100.00 |
| granite4:3b | llm | shuffle | battery_and_look | get_battery_state>get_zed_object_labels | get_battery_state | 3 | 100.00 |
| granite4:3b | llm | shuffle | battery_then_forward | get_battery_state>move_robot | get_battery_state>move_robot | 3 | 100.00 |
| granite4:3b | llm | shuffle | go_then_right | go_to_detected_object>move_robot | go_to_detected_object>move_robot | 3 | 100.00 |
| granite4:3b | llm | shuffle | left_then_right | move_robot>move_robot | move_robot>move_robot | 3 | 100.00 |
| granite4:3b | llm | shuffle | look_backpack_left | get_zed_object_labels>go_to_detected_object>move_robot | get_zed_object_labels>go_to_detected_object>move_robot | 3 | 100.00 |
| granite4:3b | llm | shuffle | look_then_person | get_zed_object_labels>go_to_detected_object | get_zed_object_labels>go_to_detected_object | 3 | 100.00 |
| granite4:3b | llm | shuffle | person_then_stop | go_to_detected_object>stop_robot | go_to_detected_object>stop_robot | 3 | 100.00 |
| granite4:3b | llm | shuffle | topics_nodes_battery | get_topics>get_nodes>get_battery_state | get_topics>get_nodes>get_battery_state | 3 | 100.00 |
| qwen3.5:0.8b-bf16 | llm | shuffle | battery_and_look | get_battery_state>get_zed_object_labels | get_battery_state>get_zed_object_labels | 3 | 100.00 |
| qwen3.5:0.8b-bf16 | llm | shuffle | battery_then_forward | get_battery_state>move_robot | get_battery_state>move_robot | 3 | 100.00 |
| qwen3.5:0.8b-bf16 | llm | shuffle | go_then_right | go_to_detected_object>move_robot | go_to_detected_object>get_zed_object_labels>stop_robot | 1 | 33.33 |
| qwen3.5:0.8b-bf16 | llm | shuffle | go_then_right | go_to_detected_object>move_robot | get_zed_object_labels>go_to_detected_object>move_robot | 1 | 33.33 |
| qwen3.5:0.8b-bf16 | llm | shuffle | go_then_right | go_to_detected_object>move_robot | (request failed) | 1 | 33.33 |
| qwen3.5:0.8b-bf16 | llm | shuffle | left_then_right | move_robot>move_robot | move_robot>move_robot | 3 | 100.00 |
| qwen3.5:0.8b-bf16 | llm | shuffle | look_backpack_left | get_zed_object_labels>go_to_detected_object>move_robot | get_zed_object_labels>go_to_detected_object>move_robot | 2 | 66.67 |
| qwen3.5:0.8b-bf16 | llm | shuffle | look_backpack_left | get_zed_object_labels>go_to_detected_object>move_robot | get_zed_object_labels>go_to_detected_object>move_robot>get_zed_object_labels>get_zed_object_labels | 1 | 33.33 |
| qwen3.5:0.8b-bf16 | llm | shuffle | look_then_person | get_zed_object_labels>go_to_detected_object | get_zed_object_labels>go_to_detected_object | 1 | 33.33 |
| qwen3.5:0.8b-bf16 | llm | shuffle | look_then_person | get_zed_object_labels>go_to_detected_object | get_topics>get_zed_object_labels>stop_robot>get_zed_object_labels>get_zed_object_labels | 1 | 33.33 |
| qwen3.5:0.8b-bf16 | llm | shuffle | look_then_person | get_zed_object_labels>go_to_detected_object | get_zed_object_labels>go_to_detected_object>stop_robot>get_nodes>get_nodes | 1 | 33.33 |
| qwen3.5:0.8b-bf16 | llm | shuffle | person_then_stop | go_to_detected_object>stop_robot | go_to_detected_object>stop_robot | 2 | 66.67 |
| qwen3.5:0.8b-bf16 | llm | shuffle | person_then_stop | go_to_detected_object>stop_robot | get_zed_object_labels>go_to_detected_object>stop_robot | 1 | 33.33 |
| qwen3.5:0.8b-bf16 | llm | shuffle | topics_nodes_battery | get_topics>get_nodes>get_battery_state | get_topics>get_nodes>get_battery_state | 3 | 100.00 |
| qwen3.5:0.8b-bf16 | llm | shuffle | battery_and_look | get_battery_state>get_zed_object_labels | get_battery_state>get_zed_object_labels | 2 | 66.67 |
| qwen3.5:0.8b-bf16 | llm | shuffle | battery_and_look | get_battery_state>get_zed_object_labels | (request failed) | 1 | 33.33 |
| qwen3.5:0.8b-bf16 | llm | shuffle | battery_then_forward | get_battery_state>move_robot | get_battery_state>move_robot | 2 | 66.67 |
| qwen3.5:0.8b-bf16 | llm | shuffle | battery_then_forward | get_battery_state>move_robot | (request failed) | 1 | 33.33 |
| qwen3.5:0.8b-bf16 | llm | shuffle | go_then_right | go_to_detected_object>move_robot | get_zed_object_labels>go_to_detected_object | 1 | 33.33 |
| qwen3.5:0.8b-bf16 | llm | shuffle | go_then_right | go_to_detected_object>move_robot | go_to_detected_object>stop_robot | 1 | 33.33 |
| qwen3.5:0.8b-bf16 | llm | shuffle | go_then_right | go_to_detected_object>move_robot | get_zed_object_labels>get_actions>go_to_detected_object>move_robot | 1 | 33.33 |
| qwen3.5:0.8b-bf16 | llm | shuffle | left_then_right | move_robot>move_robot | move_robot>move_robot | 2 | 66.67 |
| qwen3.5:0.8b-bf16 | llm | shuffle | left_then_right | move_robot>move_robot | move_robot>move_robot>move_robot>move_robot>move_robot | 1 | 33.33 |
| qwen3.5:0.8b-bf16 | llm | shuffle | look_backpack_left | get_zed_object_labels>go_to_detected_object>move_robot | get_zed_object_labels>go_to_detected_object>move_robot | 2 | 66.67 |
| qwen3.5:0.8b-bf16 | llm | shuffle | look_backpack_left | get_zed_object_labels>go_to_detected_object>move_robot | get_zed_object_labels>go_to_detected_object>stop_robot>move_robot>stop_robot | 1 | 33.33 |
| qwen3.5:0.8b-bf16 | llm | shuffle | look_then_person | get_zed_object_labels>go_to_detected_object | get_zed_object_labels>go_to_detected_object | 3 | 100.00 |
| qwen3.5:0.8b-bf16 | llm | shuffle | person_then_stop | go_to_detected_object>stop_robot | go_to_detected_object | 1 | 33.33 |
| qwen3.5:0.8b-bf16 | llm | shuffle | person_then_stop | go_to_detected_object>stop_robot | (request failed) | 1 | 33.33 |
| qwen3.5:0.8b-bf16 | llm | shuffle | person_then_stop | go_to_detected_object>stop_robot | go_to_detected_object>stop_robot | 1 | 33.33 |
| qwen3.5:0.8b-bf16 | llm | shuffle | topics_nodes_battery | get_topics>get_nodes>get_battery_state | get_topics>get_nodes>get_battery_state | 3 | 100.00 |
| qwen3.5:0.8b-bf16 | llm | shuffle | battery_and_look | get_battery_state>get_zed_object_labels | get_battery_state>get_zed_object_labels | 3 | 100.00 |
| qwen3.5:0.8b-bf16 | llm | shuffle | battery_then_forward | get_battery_state>move_robot | get_battery_state>move_robot | 3 | 100.00 |
| qwen3.5:0.8b-bf16 | llm | shuffle | go_then_right | go_to_detected_object>move_robot | get_zed_object_labels>go_to_detected_object | 1 | 33.33 |
| qwen3.5:0.8b-bf16 | llm | shuffle | go_then_right | go_to_detected_object>move_robot | get_zed_object_labels>go_to_detected_object>get_action_status>get_actions>get_topics | 1 | 33.33 |
| qwen3.5:0.8b-bf16 | llm | shuffle | go_then_right | go_to_detected_object>move_robot | get_zed_object_labels>go_to_detected_object>move_robot | 1 | 33.33 |
| qwen3.5:0.8b-bf16 | llm | shuffle | left_then_right | move_robot>move_robot | move_robot>move_robot | 3 | 100.00 |
| qwen3.5:0.8b-bf16 | llm | shuffle | look_backpack_left | get_zed_object_labels>go_to_detected_object>move_robot | get_zed_object_labels>go_to_detected_object>move_robot | 2 | 66.67 |
| qwen3.5:0.8b-bf16 | llm | shuffle | look_backpack_left | get_zed_object_labels>go_to_detected_object>move_robot | get_zed_object_labels>go_to_detected_object>move_robot>get_zed_object_labels | 1 | 33.33 |
| qwen3.5:0.8b-bf16 | llm | shuffle | look_then_person | get_zed_object_labels>go_to_detected_object | get_zed_object_labels>go_to_detected_object | 3 | 100.00 |
| qwen3.5:0.8b-bf16 | llm | shuffle | person_then_stop | go_to_detected_object>stop_robot | get_zed_object_labels>go_to_detected_object>stop_robot | 2 | 66.67 |
| qwen3.5:0.8b-bf16 | llm | shuffle | person_then_stop | go_to_detected_object>stop_robot | go_to_detected_object>stop_robot | 1 | 33.33 |
| qwen3.5:0.8b-bf16 | llm | shuffle | topics_nodes_battery | get_topics>get_nodes>get_battery_state | get_topics>get_nodes>get_battery_state | 3 | 100.00 |
| qwen3.5:0.8b-bf16 | llm | shuffle | battery_and_look | get_battery_state>get_zed_object_labels | get_battery_state>get_zed_object_labels | 2 | 66.67 |
| qwen3.5:0.8b-bf16 | llm | shuffle | battery_and_look | get_battery_state>get_zed_object_labels | get_battery_state | 1 | 33.33 |
| qwen3.5:0.8b-bf16 | llm | shuffle | battery_then_forward | get_battery_state>move_robot | get_battery_state>move_robot | 3 | 100.00 |
| qwen3.5:0.8b-bf16 | llm | shuffle | go_then_right | go_to_detected_object>move_robot | get_zed_object_labels>go_to_detected_object>move_robot | 2 | 66.67 |
| qwen3.5:0.8b-bf16 | llm | shuffle | go_then_right | go_to_detected_object>move_robot | go_to_detected_object>move_robot | 1 | 33.33 |
| qwen3.5:0.8b-bf16 | llm | shuffle | left_then_right | move_robot>move_robot | move_robot>move_robot | 3 | 100.00 |
| qwen3.5:0.8b-bf16 | llm | shuffle | look_backpack_left | get_zed_object_labels>go_to_detected_object>move_robot | get_zed_object_labels>go_to_detected_object>cancel_action_goal>move_robot | 1 | 33.33 |
| qwen3.5:0.8b-bf16 | llm | shuffle | look_backpack_left | get_zed_object_labels>go_to_detected_object>move_robot | get_zed_object_labels>publish_for_durations>get_zed_object_labels>get_action_details>go_to_detected_object | 1 | 33.33 |
| qwen3.5:0.8b-bf16 | llm | shuffle | look_backpack_left | get_zed_object_labels>go_to_detected_object>move_robot | get_zed_object_labels>go_to_detected_object>get_action_status | 1 | 33.33 |
| qwen3.5:0.8b-bf16 | llm | shuffle | look_then_person | get_zed_object_labels>go_to_detected_object | get_zed_object_labels>go_to_detected_object | 2 | 66.67 |
| qwen3.5:0.8b-bf16 | llm | shuffle | look_then_person | get_zed_object_labels>go_to_detected_object | get_zed_object_labels>go_to_detected_object>get_actions>stop_robot>get_actions | 1 | 33.33 |
| qwen3.5:0.8b-bf16 | llm | shuffle | person_then_stop | go_to_detected_object>stop_robot | get_zed_object_labels>go_to_detected_object>stop_robot | 1 | 33.33 |
| qwen3.5:0.8b-bf16 | llm | shuffle | person_then_stop | go_to_detected_object>stop_robot | go_to_detected_object>stop_robot | 1 | 33.33 |
| qwen3.5:0.8b-bf16 | llm | shuffle | person_then_stop | go_to_detected_object>stop_robot | go_to_detected_object>cancel_action_goal | 1 | 33.33 |
| qwen3.5:0.8b-bf16 | llm | shuffle | topics_nodes_battery | get_topics>get_nodes>get_battery_state | get_topics>get_nodes>get_battery_state | 3 | 100.00 |
| qwen3.5:0.8b-bf16 | llm | shuffle | battery_and_look | get_battery_state>get_zed_object_labels | get_battery_state>connect_to_robot>get_node_details>get_node_details>get_services | 1 | 33.33 |
| qwen3.5:0.8b-bf16 | llm | shuffle | battery_and_look | get_battery_state>get_zed_object_labels | get_battery_state | 1 | 33.33 |
| qwen3.5:0.8b-bf16 | llm | shuffle | battery_and_look | get_battery_state>get_zed_object_labels | get_battery_state>ping_robot | 1 | 33.33 |
| qwen3.5:0.8b-bf16 | llm | shuffle | battery_then_forward | get_battery_state>move_robot | get_battery_state>move_robot | 3 | 100.00 |
| qwen3.5:0.8b-bf16 | llm | shuffle | go_then_right | go_to_detected_object>move_robot | get_zed_object_labels>go_to_detected_object>move_robot | 2 | 66.67 |
| qwen3.5:0.8b-bf16 | llm | shuffle | go_then_right | go_to_detected_object>move_robot | get_zed_object_labels>go_to_detected_object>stop_robot | 1 | 33.33 |
| qwen3.5:0.8b-bf16 | llm | shuffle | left_then_right | move_robot>move_robot | move_robot>move_robot | 2 | 66.67 |
| qwen3.5:0.8b-bf16 | llm | shuffle | left_then_right | move_robot>move_robot | get_verified_robots_list>connect_to_robot>move_robot>move_robot | 1 | 33.33 |
| qwen3.5:0.8b-bf16 | llm | shuffle | look_backpack_left | get_zed_object_labels>go_to_detected_object>move_robot | get_zed_object_labels>go_to_detected_object>move_robot | 2 | 66.67 |
| qwen3.5:0.8b-bf16 | llm | shuffle | look_backpack_left | get_zed_object_labels>go_to_detected_object>move_robot | get_zed_object_labels>go_to_detected_object>go_to_detected_object>go_to_detected_object>get_zed_object_labels | 1 | 33.33 |
| qwen3.5:0.8b-bf16 | llm | shuffle | look_then_person | get_zed_object_labels>go_to_detected_object | get_zed_object_labels>go_to_detected_object | 2 | 66.67 |
| qwen3.5:0.8b-bf16 | llm | shuffle | look_then_person | get_zed_object_labels>go_to_detected_object | (request failed) | 1 | 33.33 |
| qwen3.5:0.8b-bf16 | llm | shuffle | person_then_stop | go_to_detected_object>stop_robot | go_to_detected_object>stop_robot | 1 | 33.33 |
| qwen3.5:0.8b-bf16 | llm | shuffle | person_then_stop | go_to_detected_object>stop_robot | get_zed_object_labels>go_to_detected_object>stop_robot | 1 | 33.33 |
| qwen3.5:0.8b-bf16 | llm | shuffle | person_then_stop | go_to_detected_object>stop_robot | (request failed) | 1 | 33.33 |
| qwen3.5:0.8b-bf16 | llm | shuffle | topics_nodes_battery | get_topics>get_nodes>get_battery_state | get_topics>get_nodes>get_battery_state | 3 | 100.00 |
| qwen3.5:2b-q8_0 | llm | shuffle | battery_and_look | get_battery_state>get_zed_object_labels | get_battery_state | 3 | 100.00 |
| qwen3.5:2b-q8_0 | llm | shuffle | battery_then_forward | get_battery_state>move_robot | get_battery_state>move_robot | 3 | 100.00 |
| qwen3.5:2b-q8_0 | llm | shuffle | go_then_right | go_to_detected_object>move_robot | go_to_detected_object>move_robot | 2 | 66.67 |
| qwen3.5:2b-q8_0 | llm | shuffle | go_then_right | go_to_detected_object>move_robot | get_zed_object_labels>go_to_detected_object>move_robot | 1 | 33.33 |
| qwen3.5:2b-q8_0 | llm | shuffle | left_then_right | move_robot>move_robot | move_robot>move_robot | 3 | 100.00 |
| qwen3.5:2b-q8_0 | llm | shuffle | look_backpack_left | get_zed_object_labels>go_to_detected_object>move_robot | get_zed_object_labels>go_to_detected_object>move_robot | 2 | 66.67 |
| qwen3.5:2b-q8_0 | llm | shuffle | look_backpack_left | get_zed_object_labels>go_to_detected_object>move_robot | get_zed_object_labels>go_to_detected_object>move_robot>stop_robot | 1 | 33.33 |
| qwen3.5:2b-q8_0 | llm | shuffle | look_then_person | get_zed_object_labels>go_to_detected_object | get_zed_object_labels>go_to_detected_object | 3 | 100.00 |
| qwen3.5:2b-q8_0 | llm | shuffle | person_then_stop | go_to_detected_object>stop_robot | go_to_detected_object>stop_robot | 3 | 100.00 |
| qwen3.5:2b-q8_0 | llm | shuffle | topics_nodes_battery | get_topics>get_nodes>get_battery_state | get_topics>get_nodes>get_battery_state | 3 | 100.00 |
| qwen3.5:2b-q8_0 | llm | shuffle | battery_and_look | get_battery_state>get_zed_object_labels | get_battery_state | 3 | 100.00 |
| qwen3.5:2b-q8_0 | llm | shuffle | battery_then_forward | get_battery_state>move_robot | get_battery_state>move_robot | 3 | 100.00 |
| qwen3.5:2b-q8_0 | llm | shuffle | go_then_right | go_to_detected_object>move_robot | go_to_detected_object>move_robot | 3 | 100.00 |
| qwen3.5:2b-q8_0 | llm | shuffle | left_then_right | move_robot>move_robot | move_robot>move_robot | 3 | 100.00 |
| qwen3.5:2b-q8_0 | llm | shuffle | look_backpack_left | get_zed_object_labels>go_to_detected_object>move_robot | get_zed_object_labels>go_to_detected_object>move_robot | 3 | 100.00 |
| qwen3.5:2b-q8_0 | llm | shuffle | look_then_person | get_zed_object_labels>go_to_detected_object | get_zed_object_labels>go_to_detected_object | 3 | 100.00 |
| qwen3.5:2b-q8_0 | llm | shuffle | person_then_stop | go_to_detected_object>stop_robot | go_to_detected_object>stop_robot | 3 | 100.00 |
| qwen3.5:2b-q8_0 | llm | shuffle | topics_nodes_battery | get_topics>get_nodes>get_battery_state | get_topics>get_nodes>get_battery_state | 2 | 66.67 |
| qwen3.5:2b-q8_0 | llm | shuffle | topics_nodes_battery | get_topics>get_nodes>get_battery_state | (request failed) | 1 | 33.33 |
| qwen3.5:2b-q8_0 | llm | shuffle | battery_and_look | get_battery_state>get_zed_object_labels | get_battery_state | 3 | 100.00 |
| qwen3.5:2b-q8_0 | llm | shuffle | battery_then_forward | get_battery_state>move_robot | get_battery_state>move_robot | 3 | 100.00 |
| qwen3.5:2b-q8_0 | llm | shuffle | go_then_right | go_to_detected_object>move_robot | go_to_detected_object>move_robot | 2 | 66.67 |
| qwen3.5:2b-q8_0 | llm | shuffle | go_then_right | go_to_detected_object>move_robot | get_zed_object_labels>go_to_detected_object>move_robot | 1 | 33.33 |
| qwen3.5:2b-q8_0 | llm | shuffle | left_then_right | move_robot>move_robot | move_robot>move_robot | 2 | 66.67 |
| qwen3.5:2b-q8_0 | llm | shuffle | left_then_right | move_robot>move_robot | (request failed) | 1 | 33.33 |
| qwen3.5:2b-q8_0 | llm | shuffle | look_backpack_left | get_zed_object_labels>go_to_detected_object>move_robot | get_zed_object_labels>go_to_detected_object>move_robot | 2 | 66.67 |
| qwen3.5:2b-q8_0 | llm | shuffle | look_backpack_left | get_zed_object_labels>go_to_detected_object>move_robot | (request failed) | 1 | 33.33 |
| qwen3.5:2b-q8_0 | llm | shuffle | look_then_person | get_zed_object_labels>go_to_detected_object | get_zed_object_labels>go_to_detected_object | 2 | 66.67 |
| qwen3.5:2b-q8_0 | llm | shuffle | look_then_person | get_zed_object_labels>go_to_detected_object | get_zed_object_labels | 1 | 33.33 |
| qwen3.5:2b-q8_0 | llm | shuffle | person_then_stop | go_to_detected_object>stop_robot | go_to_detected_object>stop_robot | 3 | 100.00 |
| qwen3.5:2b-q8_0 | llm | shuffle | topics_nodes_battery | get_topics>get_nodes>get_battery_state | get_topics>get_nodes>get_battery_state | 3 | 100.00 |
| qwen3.5:2b-q8_0 | llm | shuffle | battery_and_look | get_battery_state>get_zed_object_labels | get_battery_state | 2 | 66.67 |
| qwen3.5:2b-q8_0 | llm | shuffle | battery_and_look | get_battery_state>get_zed_object_labels | (request failed) | 1 | 33.33 |
| qwen3.5:2b-q8_0 | llm | shuffle | battery_then_forward | get_battery_state>move_robot | get_battery_state>move_robot | 3 | 100.00 |
| qwen3.5:2b-q8_0 | llm | shuffle | go_then_right | go_to_detected_object>move_robot | get_zed_object_labels>go_to_detected_object>move_robot | 1 | 33.33 |
| qwen3.5:2b-q8_0 | llm | shuffle | go_then_right | go_to_detected_object>move_robot | (request failed) | 1 | 33.33 |
| qwen3.5:2b-q8_0 | llm | shuffle | go_then_right | go_to_detected_object>move_robot | go_to_detected_object>move_robot | 1 | 33.33 |
| qwen3.5:2b-q8_0 | llm | shuffle | left_then_right | move_robot>move_robot | move_robot>move_robot | 3 | 100.00 |
| qwen3.5:2b-q8_0 | llm | shuffle | look_backpack_left | get_zed_object_labels>go_to_detected_object>move_robot | get_zed_object_labels>go_to_detected_object>move_robot | 3 | 100.00 |
| qwen3.5:2b-q8_0 | llm | shuffle | look_then_person | get_zed_object_labels>go_to_detected_object | get_zed_object_labels>go_to_detected_object | 2 | 66.67 |
| qwen3.5:2b-q8_0 | llm | shuffle | look_then_person | get_zed_object_labels>go_to_detected_object | (request failed) | 1 | 33.33 |
| qwen3.5:2b-q8_0 | llm | shuffle | person_then_stop | go_to_detected_object>stop_robot | go_to_detected_object>stop_robot | 3 | 100.00 |
| qwen3.5:2b-q8_0 | llm | shuffle | topics_nodes_battery | get_topics>get_nodes>get_battery_state | get_topics>get_nodes>get_battery_state | 3 | 100.00 |
| qwen3.5:2b-q8_0 | llm | shuffle | battery_and_look | get_battery_state>get_zed_object_labels | get_battery_state | 3 | 100.00 |
| qwen3.5:2b-q8_0 | llm | shuffle | battery_then_forward | get_battery_state>move_robot | get_battery_state>move_robot | 3 | 100.00 |
| qwen3.5:2b-q8_0 | llm | shuffle | go_then_right | go_to_detected_object>move_robot | go_to_detected_object>move_robot | 3 | 100.00 |
| qwen3.5:2b-q8_0 | llm | shuffle | left_then_right | move_robot>move_robot | move_robot>move_robot | 2 | 66.67 |
| qwen3.5:2b-q8_0 | llm | shuffle | left_then_right | move_robot>move_robot | (request failed) | 1 | 33.33 |
| qwen3.5:2b-q8_0 | llm | shuffle | look_backpack_left | get_zed_object_labels>go_to_detected_object>move_robot | get_zed_object_labels>go_to_detected_object>move_robot | 2 | 66.67 |
| qwen3.5:2b-q8_0 | llm | shuffle | look_backpack_left | get_zed_object_labels>go_to_detected_object>move_robot | get_zed_object_labels>go_to_detected_object>move_robot>get_action_status>move_robot | 1 | 33.33 |
| qwen3.5:2b-q8_0 | llm | shuffle | look_then_person | get_zed_object_labels>go_to_detected_object | get_zed_object_labels>go_to_detected_object | 2 | 66.67 |
| qwen3.5:2b-q8_0 | llm | shuffle | look_then_person | get_zed_object_labels>go_to_detected_object | get_topics>get_zed_object_labels>go_to_detected_object | 1 | 33.33 |
| qwen3.5:2b-q8_0 | llm | shuffle | person_then_stop | go_to_detected_object>stop_robot | go_to_detected_object>stop_robot | 1 | 33.33 |
| qwen3.5:2b-q8_0 | llm | shuffle | person_then_stop | go_to_detected_object>stop_robot | (request failed) | 1 | 33.33 |
| qwen3.5:2b-q8_0 | llm | shuffle | person_then_stop | go_to_detected_object>stop_robot | get_zed_object_labels>go_to_detected_object>stop_robot | 1 | 33.33 |
| qwen3.5:2b-q8_0 | llm | shuffle | topics_nodes_battery | get_topics>get_nodes>get_battery_state | get_topics>get_nodes>get_battery_state | 3 | 100.00 |
| qwen3.5:4b-q4_K_M | llm | shuffle | battery_and_look | get_battery_state>get_zed_object_labels | get_battery_state | 3 | 100.00 |
| qwen3.5:4b-q4_K_M | llm | shuffle | battery_then_forward | get_battery_state>move_robot | get_battery_state>move_robot | 1 | 50.00 |
| qwen3.5:4b-q4_K_M | llm | shuffle | battery_then_forward | get_battery_state>move_robot | (request failed) | 1 | 50.00 |
| qwen3.5:4b-q4_K_M | llm | shuffle | go_then_right | go_to_detected_object>move_robot | go_to_detected_object>move_robot | 2 | 66.67 |
| qwen3.5:4b-q4_K_M | llm | shuffle | go_then_right | go_to_detected_object>move_robot | (request failed) | 1 | 33.33 |
| qwen3.5:4b-q4_K_M | llm | shuffle | left_then_right | move_robot>move_robot | move_robot>move_robot | 2 | 66.67 |
| qwen3.5:4b-q4_K_M | llm | shuffle | left_then_right | move_robot>move_robot | (request failed) | 1 | 33.33 |
| qwen3.5:4b-q4_K_M | llm | shuffle | look_backpack_left | get_zed_object_labels>go_to_detected_object>move_robot | get_zed_object_labels>go_to_detected_object>move_robot | 2 | 66.67 |
| qwen3.5:4b-q4_K_M | llm | shuffle | look_backpack_left | get_zed_object_labels>go_to_detected_object>move_robot | (request failed) | 1 | 33.33 |
| qwen3.5:4b-q4_K_M | llm | shuffle | look_then_person | get_zed_object_labels>go_to_detected_object | (request failed) | 2 | 66.67 |
| qwen3.5:4b-q4_K_M | llm | shuffle | look_then_person | get_zed_object_labels>go_to_detected_object | get_zed_object_labels>go_to_detected_object | 1 | 33.33 |
| qwen3.5:4b-q4_K_M | llm | shuffle | person_then_stop | go_to_detected_object>stop_robot | get_zed_object_labels>go_to_detected_object>stop_robot | 1 | 33.33 |
| qwen3.5:4b-q4_K_M | llm | shuffle | person_then_stop | go_to_detected_object>stop_robot | go_to_detected_object | 1 | 33.33 |
| qwen3.5:4b-q4_K_M | llm | shuffle | person_then_stop | go_to_detected_object>stop_robot | go_to_detected_object>stop_robot | 1 | 33.33 |
| qwen3.5:4b-q4_K_M | llm | shuffle | topics_nodes_battery | get_topics>get_nodes>get_battery_state | get_topics>get_nodes>get_battery_state | 3 | 100.00 |
| qwen3.5:4b-q4_K_M | llm | shuffle | battery_and_look | get_battery_state>get_zed_object_labels | get_battery_state | 3 | 100.00 |
| qwen3.5:4b-q4_K_M | llm | shuffle | battery_then_forward | get_battery_state>move_robot | get_battery_state>move_robot | 2 | 66.67 |
| qwen3.5:4b-q4_K_M | llm | shuffle | battery_then_forward | get_battery_state>move_robot | (request failed) | 1 | 33.33 |
| qwen3.5:4b-q4_K_M | llm | shuffle | go_then_right | go_to_detected_object>move_robot | go_to_detected_object>move_robot | 3 | 100.00 |
| qwen3.5:4b-q4_K_M | llm | shuffle | left_then_right | move_robot>move_robot | (request failed) | 1 | 50.00 |
| qwen3.5:4b-q4_K_M | llm | shuffle | left_then_right | move_robot>move_robot | move_robot>move_robot | 1 | 50.00 |
| qwen3.5:4b-q4_K_M | llm | shuffle | look_backpack_left | get_zed_object_labels>go_to_detected_object>move_robot | get_zed_object_labels>go_to_detected_object>move_robot | 2 | 66.67 |
| qwen3.5:4b-q4_K_M | llm | shuffle | look_backpack_left | get_zed_object_labels>go_to_detected_object>move_robot | (request failed) | 1 | 33.33 |
| qwen3.5:4b-q4_K_M | llm | shuffle | look_then_person | get_zed_object_labels>go_to_detected_object | get_zed_object_labels>go_to_detected_object | 2 | 66.67 |
| qwen3.5:4b-q4_K_M | llm | shuffle | look_then_person | get_zed_object_labels>go_to_detected_object | (request failed) | 1 | 33.33 |
| qwen3.5:4b-q4_K_M | llm | shuffle | person_then_stop | go_to_detected_object>stop_robot | go_to_detected_object>get_actions>get_topics>stop_robot | 1 | 50.00 |
| qwen3.5:4b-q4_K_M | llm | shuffle | person_then_stop | go_to_detected_object>stop_robot | get_zed_object_labels>go_to_detected_object>stop_robot | 1 | 50.00 |
| qwen3.5:4b-q4_K_M | llm | shuffle | topics_nodes_battery | get_topics>get_nodes>get_battery_state | (request failed) | 2 | 100.00 |
| qwen3.5:4b-q4_K_M | llm | shuffle | battery_and_look | get_battery_state>get_zed_object_labels | get_battery_state | 2 | 100.00 |
| qwen3.5:4b-q4_K_M | llm | shuffle | battery_then_forward | get_battery_state>move_robot | (request failed) | 1 | 100.00 |
| qwen3.5:4b-q4_K_M | llm | shuffle | go_then_right | go_to_detected_object>move_robot | go_to_detected_object>move_robot | 1 | 50.00 |
| qwen3.5:4b-q4_K_M | llm | shuffle | go_then_right | go_to_detected_object>move_robot | (request failed) | 1 | 50.00 |
| qwen3.5:4b-q4_K_M | llm | shuffle | left_then_right | move_robot>move_robot | move_robot>move_robot | 1 | 100.00 |
| qwen3.5:4b-q4_K_M | llm | shuffle | look_backpack_left | get_zed_object_labels>go_to_detected_object>move_robot | get_zed_object_labels>go_to_detected_object>move_robot | 2 | 66.67 |
| qwen3.5:4b-q4_K_M | llm | shuffle | look_backpack_left | get_zed_object_labels>go_to_detected_object>move_robot | (request failed) | 1 | 33.33 |
| qwen3.5:4b-q4_K_M | llm | shuffle | look_then_person | get_zed_object_labels>go_to_detected_object | (request failed) | 2 | 66.67 |
| qwen3.5:4b-q4_K_M | llm | shuffle | look_then_person | get_zed_object_labels>go_to_detected_object | get_zed_object_labels>go_to_detected_object | 1 | 33.33 |
| qwen3.5:4b-q4_K_M | llm | shuffle | person_then_stop | go_to_detected_object>stop_robot | go_to_detected_object>stop_robot | 2 | 66.67 |
| qwen3.5:4b-q4_K_M | llm | shuffle | person_then_stop | go_to_detected_object>stop_robot | get_zed_object_labels>go_to_detected_object>stop_robot | 1 | 33.33 |
| qwen3.5:4b-q4_K_M | llm | shuffle | topics_nodes_battery | get_topics>get_nodes>get_battery_state | get_topics>get_nodes>get_battery_state | 3 | 100.00 |
| qwen3.5:4b-q4_K_M | llm | shuffle | battery_and_look | get_battery_state>get_zed_object_labels | (request failed) | 2 | 66.67 |
| qwen3.5:4b-q4_K_M | llm | shuffle | battery_and_look | get_battery_state>get_zed_object_labels | get_battery_state | 1 | 33.33 |
| qwen3.5:4b-q4_K_M | llm | shuffle | battery_then_forward | get_battery_state>move_robot | get_battery_state>move_robot | 2 | 66.67 |
| qwen3.5:4b-q4_K_M | llm | shuffle | battery_then_forward | get_battery_state>move_robot | (request failed) | 1 | 33.33 |
| qwen3.5:4b-q4_K_M | llm | shuffle | go_then_right | go_to_detected_object>move_robot | (request failed) | 1 | 50.00 |
| qwen3.5:4b-q4_K_M | llm | shuffle | go_then_right | go_to_detected_object>move_robot | go_to_detected_object>move_robot | 1 | 50.00 |
| qwen3.5:4b-q4_K_M | llm | shuffle | left_then_right | move_robot>move_robot | move_robot>move_robot | 3 | 100.00 |
| qwen3.5:4b-q4_K_M | llm | shuffle | look_backpack_left | get_zed_object_labels>go_to_detected_object>move_robot | get_zed_object_labels>go_to_detected_object>move_robot | 2 | 66.67 |
| qwen3.5:4b-q4_K_M | llm | shuffle | look_backpack_left | get_zed_object_labels>go_to_detected_object>move_robot | (request failed) | 1 | 33.33 |
| qwen3.5:4b-q4_K_M | llm | shuffle | look_then_person | get_zed_object_labels>go_to_detected_object | get_zed_object_labels>go_to_detected_object | 2 | 66.67 |
| qwen3.5:4b-q4_K_M | llm | shuffle | look_then_person | get_zed_object_labels>go_to_detected_object | (request failed) | 1 | 33.33 |
| qwen3.5:4b-q4_K_M | llm | shuffle | person_then_stop | go_to_detected_object>stop_robot | go_to_detected_object>stop_robot | 1 | 33.33 |
| qwen3.5:4b-q4_K_M | llm | shuffle | person_then_stop | go_to_detected_object>stop_robot | go_to_detected_object | 1 | 33.33 |
| qwen3.5:4b-q4_K_M | llm | shuffle | person_then_stop | go_to_detected_object>stop_robot | get_zed_object_labels>go_to_detected_object>stop_robot | 1 | 33.33 |
| qwen3.5:4b-q4_K_M | llm | shuffle | topics_nodes_battery | get_topics>get_nodes>get_battery_state | get_topics>get_nodes>get_battery_state | 3 | 100.00 |
| qwen3.5:4b-q4_K_M | llm | shuffle | battery_and_look | get_battery_state>get_zed_object_labels | get_battery_state | 2 | 100.00 |
| qwen3.5:4b-q4_K_M | llm | shuffle | battery_then_forward | get_battery_state>move_robot | (request failed) | 1 | 50.00 |
| qwen3.5:4b-q4_K_M | llm | shuffle | battery_then_forward | get_battery_state>move_robot | get_battery_state>move_robot | 1 | 50.00 |
| qwen3.5:4b-q4_K_M | llm | shuffle | go_then_right | go_to_detected_object>move_robot | go_to_detected_object>move_robot | 1 | 50.00 |
| qwen3.5:4b-q4_K_M | llm | shuffle | go_then_right | go_to_detected_object>move_robot | (request failed) | 1 | 50.00 |
| qwen3.5:4b-q4_K_M | llm | shuffle | left_then_right | move_robot>move_robot | move_robot>move_robot | 1 | 50.00 |
| qwen3.5:4b-q4_K_M | llm | shuffle | left_then_right | move_robot>move_robot | (request failed) | 1 | 50.00 |
| qwen3.5:4b-q4_K_M | llm | shuffle | look_backpack_left | get_zed_object_labels>go_to_detected_object>move_robot | get_zed_object_labels>go_to_detected_object>move_robot | 3 | 100.00 |
| qwen3.5:4b-q4_K_M | llm | shuffle | look_then_person | get_zed_object_labels>go_to_detected_object | get_zed_object_labels>go_to_detected_object | 2 | 66.67 |
| qwen3.5:4b-q4_K_M | llm | shuffle | look_then_person | get_zed_object_labels>go_to_detected_object | get_zed_object_labels | 1 | 33.33 |
| qwen3.5:4b-q4_K_M | llm | shuffle | person_then_stop | go_to_detected_object>stop_robot | get_zed_object_labels>go_to_detected_object | 1 | 50.00 |
| qwen3.5:4b-q4_K_M | llm | shuffle | person_then_stop | go_to_detected_object>stop_robot | go_to_detected_object>stop_robot | 1 | 50.00 |
| qwen3.5:4b-q4_K_M | llm | shuffle | topics_nodes_battery | get_topics>get_nodes>get_battery_state | get_topics>get_nodes>get_battery_state | 2 | 66.67 |
| qwen3.5:4b-q4_K_M | llm | shuffle | topics_nodes_battery | get_topics>get_nodes>get_battery_state | (request failed) | 1 | 33.33 |
| tev1:0.8b-bf16 | s1 | shuffle | battery_and_look | get_battery_state>get_zed_object_labels | get_battery_state>get_battery_state>get_battery_state>get_battery_state>get_battery_state | 3 | 100.00 |
| tev1:0.8b-bf16 | s1 | shuffle | battery_then_forward | get_battery_state>move_robot | get_battery_state>get_battery_state>get_battery_state>get_battery_state>get_battery_state | 2 | 66.67 |
| tev1:0.8b-bf16 | s1 | shuffle | battery_then_forward | get_battery_state>move_robot | get_battery_state>get_battery_state>get_battery_state | 1 | 33.33 |
| tev1:0.8b-bf16 | s1 | shuffle | go_then_right | go_to_detected_object>move_robot | (none) | 1 | 33.33 |
| tev1:0.8b-bf16 | s1 | shuffle | go_then_right | go_to_detected_object>move_robot | move_robot>move_robot | 1 | 33.33 |
| tev1:0.8b-bf16 | s1 | shuffle | go_then_right | go_to_detected_object>move_robot | move_robot>go_to_detected_object>move_robot>move_robot | 1 | 33.33 |
| tev1:0.8b-bf16 | s1 | shuffle | left_then_right | move_robot>move_robot | move_robot>move_robot | 2 | 66.67 |
| tev1:0.8b-bf16 | s1 | shuffle | left_then_right | move_robot>move_robot | move_robot>move_robot>move_robot>move_robot>move_robot | 1 | 33.33 |
| tev1:0.8b-bf16 | s1 | shuffle | look_backpack_left | get_zed_object_labels>go_to_detected_object>move_robot | move_robot>go_to_detected_object>move_robot | 1 | 33.33 |
| tev1:0.8b-bf16 | s1 | shuffle | look_backpack_left | get_zed_object_labels>go_to_detected_object>move_robot | (none) | 1 | 33.33 |
| tev1:0.8b-bf16 | s1 | shuffle | look_backpack_left | get_zed_object_labels>go_to_detected_object>move_robot | move_robot>get_zed_object_labels>go_to_detected_object>move_robot | 1 | 33.33 |
| tev1:0.8b-bf16 | s1 | shuffle | look_then_person | get_zed_object_labels>go_to_detected_object | (none) | 2 | 66.67 |
| tev1:0.8b-bf16 | s1 | shuffle | look_then_person | get_zed_object_labels>go_to_detected_object | get_zed_object_labels>get_zed_object_labels>get_zed_object_labels>get_zed_object_labels>get_zed_object_labels | 1 | 33.33 |
| tev1:0.8b-bf16 | s1 | shuffle | person_then_stop | go_to_detected_object>stop_robot | stop_robot | 1 | 33.33 |
| tev1:0.8b-bf16 | s1 | shuffle | person_then_stop | go_to_detected_object>stop_robot | (none) | 1 | 33.33 |
| tev1:0.8b-bf16 | s1 | shuffle | person_then_stop | go_to_detected_object>stop_robot | go_to_detected_object>stop_robot | 1 | 33.33 |
| tev1:0.8b-bf16 | s1 | shuffle | topics_nodes_battery | get_topics>get_nodes>get_battery_state | get_battery_state | 2 | 66.67 |
| tev1:0.8b-bf16 | s1 | shuffle | topics_nodes_battery | get_topics>get_nodes>get_battery_state | get_battery_state>get_nodes>get_battery_state>get_battery_state>get_battery_state | 1 | 33.33 |
| tev1:0.8b-bf16 | s1 | shuffle | battery_and_look | get_battery_state>get_zed_object_labels | get_battery_state>get_battery_state>get_battery_state>get_battery_state>get_battery_state | 3 | 100.00 |
| tev1:0.8b-bf16 | s1 | shuffle | battery_then_forward | get_battery_state>move_robot | get_battery_state>get_battery_state>get_battery_state>get_battery_state>get_battery_state | 3 | 100.00 |
| tev1:0.8b-bf16 | s1 | shuffle | go_then_right | go_to_detected_object>move_robot | move_robot>go_to_detected_object>move_robot | 1 | 33.33 |
| tev1:0.8b-bf16 | s1 | shuffle | go_then_right | go_to_detected_object>move_robot | move_robot>move_robot | 1 | 33.33 |
| tev1:0.8b-bf16 | s1 | shuffle | go_then_right | go_to_detected_object>move_robot | (none) | 1 | 33.33 |
| tev1:0.8b-bf16 | s1 | shuffle | left_then_right | move_robot>move_robot | move_robot>move_robot | 2 | 66.67 |
| tev1:0.8b-bf16 | s1 | shuffle | left_then_right | move_robot>move_robot | move_robot>move_robot>move_robot>move_robot>move_robot | 1 | 33.33 |
| tev1:0.8b-bf16 | s1 | shuffle | look_backpack_left | get_zed_object_labels>go_to_detected_object>move_robot | move_robot>go_to_detected_object>move_robot | 1 | 33.33 |
| tev1:0.8b-bf16 | s1 | shuffle | look_backpack_left | get_zed_object_labels>go_to_detected_object>move_robot | move_robot>go_to_detected_object | 1 | 33.33 |
| tev1:0.8b-bf16 | s1 | shuffle | look_backpack_left | get_zed_object_labels>go_to_detected_object>move_robot | (none) | 1 | 33.33 |
| tev1:0.8b-bf16 | s1 | shuffle | look_then_person | get_zed_object_labels>go_to_detected_object | get_zed_object_labels>get_zed_object_labels>get_zed_object_labels>get_zed_object_labels>get_zed_object_labels | 2 | 66.67 |
| tev1:0.8b-bf16 | s1 | shuffle | look_then_person | get_zed_object_labels>go_to_detected_object | (none) | 1 | 33.33 |
| tev1:0.8b-bf16 | s1 | shuffle | person_then_stop | go_to_detected_object>stop_robot | (none) | 2 | 66.67 |
| tev1:0.8b-bf16 | s1 | shuffle | person_then_stop | go_to_detected_object>stop_robot | go_to_detected_object | 1 | 33.33 |
| tev1:0.8b-bf16 | s1 | shuffle | topics_nodes_battery | get_topics>get_nodes>get_battery_state | get_battery_state>get_battery_state>get_battery_state | 1 | 33.33 |
| tev1:0.8b-bf16 | s1 | shuffle | topics_nodes_battery | get_topics>get_nodes>get_battery_state | get_battery_state>get_topics>get_battery_state>get_battery_state>get_battery_state | 1 | 33.33 |
| tev1:0.8b-bf16 | s1 | shuffle | topics_nodes_battery | get_topics>get_nodes>get_battery_state | get_battery_state>get_battery_state>get_battery_state>get_battery_state>get_battery_state | 1 | 33.33 |
| tev1:0.8b-bf16 | s1 | shuffle | battery_and_look | get_battery_state>get_zed_object_labels | get_battery_state>get_battery_state>get_battery_state>get_battery_state>get_battery_state | 3 | 100.00 |
| tev1:0.8b-bf16 | s1 | shuffle | battery_then_forward | get_battery_state>move_robot | get_battery_state>get_battery_state>get_battery_state>get_battery_state>get_battery_state | 2 | 66.67 |
| tev1:0.8b-bf16 | s1 | shuffle | battery_then_forward | get_battery_state>move_robot | get_battery_state>get_battery_state>get_battery_state | 1 | 33.33 |
| tev1:0.8b-bf16 | s1 | shuffle | go_then_right | go_to_detected_object>move_robot | move_robot | 1 | 33.33 |
| tev1:0.8b-bf16 | s1 | shuffle | go_then_right | go_to_detected_object>move_robot | move_robot>go_to_detected_object>move_robot | 1 | 33.33 |
| tev1:0.8b-bf16 | s1 | shuffle | go_then_right | go_to_detected_object>move_robot | move_robot>move_robot>move_robot>move_robot>move_robot | 1 | 33.33 |
| tev1:0.8b-bf16 | s1 | shuffle | left_then_right | move_robot>move_robot | move_robot>move_robot | 3 | 100.00 |
| tev1:0.8b-bf16 | s1 | shuffle | look_backpack_left | get_zed_object_labels>go_to_detected_object>move_robot | (none) | 1 | 33.33 |
| tev1:0.8b-bf16 | s1 | shuffle | look_backpack_left | get_zed_object_labels>go_to_detected_object>move_robot | go_to_detected_object>move_robot>move_robot | 1 | 33.33 |
| tev1:0.8b-bf16 | s1 | shuffle | look_backpack_left | get_zed_object_labels>go_to_detected_object>move_robot | move_robot>go_to_detected_object | 1 | 33.33 |
| tev1:0.8b-bf16 | s1 | shuffle | look_then_person | get_zed_object_labels>go_to_detected_object | (none) | 3 | 100.00 |
| tev1:0.8b-bf16 | s1 | shuffle | person_then_stop | go_to_detected_object>stop_robot | (none) | 2 | 66.67 |
| tev1:0.8b-bf16 | s1 | shuffle | person_then_stop | go_to_detected_object>stop_robot | go_to_detected_object | 1 | 33.33 |
| tev1:0.8b-bf16 | s1 | shuffle | topics_nodes_battery | get_topics>get_nodes>get_battery_state | get_battery_state>get_battery_state>get_battery_state>get_battery_state>get_battery_state | 3 | 100.00 |
| tev1:0.8b-bf16 | s1 | shuffle | battery_and_look | get_battery_state>get_zed_object_labels | get_battery_state>get_battery_state>get_battery_state>get_battery_state>get_battery_state | 3 | 100.00 |
| tev1:0.8b-bf16 | s1 | shuffle | battery_then_forward | get_battery_state>move_robot | get_battery_state>get_battery_state>get_battery_state>get_battery_state>get_battery_state | 3 | 100.00 |
| tev1:0.8b-bf16 | s1 | shuffle | go_then_right | go_to_detected_object>move_robot | move_robot>go_to_detected_object>go_to_detected_object>go_to_detected_object>go_to_detected_object | 2 | 66.67 |
| tev1:0.8b-bf16 | s1 | shuffle | go_then_right | go_to_detected_object>move_robot | go_to_detected_object>move_robot | 1 | 33.33 |
| tev1:0.8b-bf16 | s1 | shuffle | left_then_right | move_robot>move_robot | move_robot>move_robot | 2 | 66.67 |
| tev1:0.8b-bf16 | s1 | shuffle | left_then_right | move_robot>move_robot | move_robot | 1 | 33.33 |
| tev1:0.8b-bf16 | s1 | shuffle | look_backpack_left | get_zed_object_labels>go_to_detected_object>move_robot | move_robot>move_robot | 1 | 33.33 |
| tev1:0.8b-bf16 | s1 | shuffle | look_backpack_left | get_zed_object_labels>go_to_detected_object>move_robot | go_to_detected_object>get_actions>get_actions>get_actions>get_actions | 1 | 33.33 |
| tev1:0.8b-bf16 | s1 | shuffle | look_backpack_left | get_zed_object_labels>go_to_detected_object>move_robot | go_to_detected_object>move_robot | 1 | 33.33 |
| tev1:0.8b-bf16 | s1 | shuffle | look_then_person | get_zed_object_labels>go_to_detected_object | (none) | 3 | 100.00 |
| tev1:0.8b-bf16 | s1 | shuffle | person_then_stop | go_to_detected_object>stop_robot | go_to_detected_object>stop_robot>stop_robot | 1 | 33.33 |
| tev1:0.8b-bf16 | s1 | shuffle | person_then_stop | go_to_detected_object>stop_robot | go_to_detected_object>go_to_detected_object>go_to_detected_object>go_to_detected_object>go_to_detected_object | 1 | 33.33 |
| tev1:0.8b-bf16 | s1 | shuffle | person_then_stop | go_to_detected_object>stop_robot | go_to_detected_object>stop_robot | 1 | 33.33 |
| tev1:0.8b-bf16 | s1 | shuffle | topics_nodes_battery | get_topics>get_nodes>get_battery_state | get_battery_state>get_battery_state>get_battery_state>get_battery_state>get_battery_state | 1 | 33.33 |
| tev1:0.8b-bf16 | s1 | shuffle | topics_nodes_battery | get_topics>get_nodes>get_battery_state | get_battery_state>get_nodes>get_battery_state>get_battery_state>get_battery_state | 1 | 33.33 |
| tev1:0.8b-bf16 | s1 | shuffle | topics_nodes_battery | get_topics>get_nodes>get_battery_state | get_battery_state | 1 | 33.33 |
| tev1:0.8b-bf16 | s1 | shuffle | battery_and_look | get_battery_state>get_zed_object_labels | get_battery_state>get_battery_state>get_battery_state>get_battery_state>get_battery_state | 2 | 66.67 |
| tev1:0.8b-bf16 | s1 | shuffle | battery_and_look | get_battery_state>get_zed_object_labels | get_parameters>get_parameters>get_parameters>get_parameters>get_parameters | 1 | 33.33 |
| tev1:0.8b-bf16 | s1 | shuffle | battery_then_forward | get_battery_state>move_robot | get_battery_state>get_battery_state>get_battery_state>get_battery_state>get_battery_state | 2 | 66.67 |
| tev1:0.8b-bf16 | s1 | shuffle | battery_then_forward | get_battery_state>move_robot | analyze_previously_received_image>analyze_previously_received_image>analyze_previously_received_image>analyze_previously_received_image>analyze_previously_received_image | 1 | 33.33 |
| tev1:0.8b-bf16 | s1 | shuffle | go_then_right | go_to_detected_object>move_robot | connect_to_robot>connect_to_robot>connect_to_robot>connect_to_robot>connect_to_robot | 1 | 33.33 |
| tev1:0.8b-bf16 | s1 | shuffle | go_then_right | go_to_detected_object>move_robot | go_to_detected_object>go_to_detected_object>go_to_detected_object>go_to_detected_object>go_to_detected_object | 1 | 33.33 |
| tev1:0.8b-bf16 | s1 | shuffle | go_then_right | go_to_detected_object>move_robot | move_robot>go_to_detected_object>move_robot>send_action_goal>go_to_detected_object | 1 | 33.33 |
| tev1:0.8b-bf16 | s1 | shuffle | left_then_right | move_robot>move_robot | move_robot>move_robot>move_robot>move_robot>move_robot | 2 | 66.67 |
| tev1:0.8b-bf16 | s1 | shuffle | left_then_right | move_robot>move_robot | move_robot>move_robot>get_message_details>get_message_details>get_message_details | 1 | 33.33 |
| tev1:0.8b-bf16 | s1 | shuffle | look_backpack_left | get_zed_object_labels>go_to_detected_object>move_robot | get_topic_details>get_topic_details>get_topic_details>get_topic_details>get_topic_details | 1 | 33.33 |
| tev1:0.8b-bf16 | s1 | shuffle | look_backpack_left | get_zed_object_labels>go_to_detected_object>move_robot | send_action_goal>go_to_detected_object>send_action_goal>send_action_goal>send_action_goal | 1 | 33.33 |
| tev1:0.8b-bf16 | s1 | shuffle | look_backpack_left | get_zed_object_labels>go_to_detected_object>move_robot | get_action_status>get_action_status>get_action_status>get_action_status>get_action_status | 1 | 33.33 |
| tev1:0.8b-bf16 | s1 | shuffle | look_then_person | get_zed_object_labels>go_to_detected_object | move_robot>get_battery_state>get_battery_state>get_battery_state>get_battery_state | 1 | 33.33 |
| tev1:0.8b-bf16 | s1 | shuffle | look_then_person | get_zed_object_labels>go_to_detected_object | connect_to_robot>connect_to_robot>connect_to_robot>connect_to_robot>connect_to_robot | 1 | 33.33 |
| tev1:0.8b-bf16 | s1 | shuffle | look_then_person | get_zed_object_labels>go_to_detected_object | get_parameter>get_parameter>get_parameter>get_parameter>get_parameter | 1 | 33.33 |
| tev1:0.8b-bf16 | s1 | shuffle | person_then_stop | go_to_detected_object>stop_robot | get_service_type>get_service_type>get_service_type>get_service_type>get_service_type | 1 | 33.33 |
| tev1:0.8b-bf16 | s1 | shuffle | person_then_stop | go_to_detected_object>stop_robot | go_to_detected_object>stop_robot>stop_robot>stop_robot>stop_robot | 1 | 33.33 |
| tev1:0.8b-bf16 | s1 | shuffle | person_then_stop | go_to_detected_object>stop_robot | move_robot>move_robot>move_robot>move_robot>move_robot | 1 | 33.33 |
| tev1:0.8b-bf16 | s1 | shuffle | topics_nodes_battery | get_topics>get_nodes>get_battery_state | get_battery_state>get_battery_state>get_battery_state>get_battery_state>get_battery_state | 2 | 66.67 |
| tev1:0.8b-bf16 | s1 | shuffle | topics_nodes_battery | get_topics>get_nodes>get_battery_state | subscribe_for_duration>subscribe_for_duration>subscribe_for_duration>subscribe_for_duration>subscribe_for_duration | 1 | 33.33 |
| tev1:4b-q4_K_M | s1 | shuffle | battery_and_look | get_battery_state>get_zed_object_labels | get_battery_state | 3 | 100.00 |
| tev1:4b-q4_K_M | s1 | shuffle | battery_then_forward | get_battery_state>move_robot | get_battery_state>move_robot | 3 | 100.00 |
| tev1:4b-q4_K_M | s1 | shuffle | go_then_right | go_to_detected_object>move_robot | go_to_detected_object>move_robot | 3 | 100.00 |
| tev1:4b-q4_K_M | s1 | shuffle | left_then_right | move_robot>move_robot | move_robot>move_robot | 3 | 100.00 |
| tev1:4b-q4_K_M | s1 | shuffle | look_backpack_left | get_zed_object_labels>go_to_detected_object>move_robot | go_to_detected_object>move_robot | 3 | 100.00 |
| tev1:4b-q4_K_M | s1 | shuffle | look_then_person | get_zed_object_labels>go_to_detected_object | go_to_detected_object | 3 | 100.00 |
| tev1:4b-q4_K_M | s1 | shuffle | person_then_stop | go_to_detected_object>stop_robot | go_to_detected_object>stop_robot | 3 | 100.00 |
| tev1:4b-q4_K_M | s1 | shuffle | topics_nodes_battery | get_topics>get_nodes>get_battery_state | get_nodes>get_topics>get_battery_state | 1 | 33.33 |
| tev1:4b-q4_K_M | s1 | shuffle | topics_nodes_battery | get_topics>get_nodes>get_battery_state | get_battery_state>get_topics>get_nodes | 1 | 33.33 |
| tev1:4b-q4_K_M | s1 | shuffle | topics_nodes_battery | get_topics>get_nodes>get_battery_state | get_topics>get_nodes>get_battery_state | 1 | 33.33 |
| tev1:4b-q4_K_M | s1 | shuffle | battery_and_look | get_battery_state>get_zed_object_labels | get_battery_state | 2 | 66.67 |
| tev1:4b-q4_K_M | s1 | shuffle | battery_and_look | get_battery_state>get_zed_object_labels | get_battery_state>get_battery_state | 1 | 33.33 |
| tev1:4b-q4_K_M | s1 | shuffle | battery_then_forward | get_battery_state>move_robot | get_battery_state>move_robot | 3 | 100.00 |
| tev1:4b-q4_K_M | s1 | shuffle | go_then_right | go_to_detected_object>move_robot | go_to_detected_object>move_robot | 3 | 100.00 |
| tev1:4b-q4_K_M | s1 | shuffle | left_then_right | move_robot>move_robot | move_robot>move_robot | 3 | 100.00 |
| tev1:4b-q4_K_M | s1 | shuffle | look_backpack_left | get_zed_object_labels>go_to_detected_object>move_robot | go_to_detected_object>move_robot | 3 | 100.00 |
| tev1:4b-q4_K_M | s1 | shuffle | look_then_person | get_zed_object_labels>go_to_detected_object | go_to_detected_object | 2 | 66.67 |
| tev1:4b-q4_K_M | s1 | shuffle | look_then_person | get_zed_object_labels>go_to_detected_object | get_zed_object_labels>go_to_detected_object | 1 | 33.33 |
| tev1:4b-q4_K_M | s1 | shuffle | person_then_stop | go_to_detected_object>stop_robot | go_to_detected_object>stop_robot | 3 | 100.00 |
| tev1:4b-q4_K_M | s1 | shuffle | topics_nodes_battery | get_topics>get_nodes>get_battery_state | get_topics>get_nodes>get_battery_state | 2 | 66.67 |
| tev1:4b-q4_K_M | s1 | shuffle | topics_nodes_battery | get_topics>get_nodes>get_battery_state | get_nodes>get_topics>get_battery_state | 1 | 33.33 |
| tev1:4b-q4_K_M | s1 | shuffle | battery_and_look | get_battery_state>get_zed_object_labels | get_battery_state>get_battery_state | 2 | 66.67 |
| tev1:4b-q4_K_M | s1 | shuffle | battery_and_look | get_battery_state>get_zed_object_labels | get_battery_state | 1 | 33.33 |
| tev1:4b-q4_K_M | s1 | shuffle | battery_then_forward | get_battery_state>move_robot | get_battery_state>move_robot | 3 | 100.00 |
| tev1:4b-q4_K_M | s1 | shuffle | go_then_right | go_to_detected_object>move_robot | go_to_detected_object>move_robot | 2 | 66.67 |
| tev1:4b-q4_K_M | s1 | shuffle | go_then_right | go_to_detected_object>move_robot | move_robot>go_to_detected_object>move_robot | 1 | 33.33 |
| tev1:4b-q4_K_M | s1 | shuffle | left_then_right | move_robot>move_robot | move_robot>move_robot | 3 | 100.00 |
| tev1:4b-q4_K_M | s1 | shuffle | look_backpack_left | get_zed_object_labels>go_to_detected_object>move_robot | go_to_detected_object>move_robot | 3 | 100.00 |
| tev1:4b-q4_K_M | s1 | shuffle | look_then_person | get_zed_object_labels>go_to_detected_object | go_to_detected_object | 2 | 66.67 |
| tev1:4b-q4_K_M | s1 | shuffle | look_then_person | get_zed_object_labels>go_to_detected_object | go_to_detected_object>get_zed_object_labels | 1 | 33.33 |
| tev1:4b-q4_K_M | s1 | shuffle | person_then_stop | go_to_detected_object>stop_robot | go_to_detected_object>stop_robot | 3 | 100.00 |
| tev1:4b-q4_K_M | s1 | shuffle | topics_nodes_battery | get_topics>get_nodes>get_battery_state | get_battery_state>get_topics>get_nodes | 2 | 66.67 |
| tev1:4b-q4_K_M | s1 | shuffle | topics_nodes_battery | get_topics>get_nodes>get_battery_state | get_topics>get_nodes>get_battery_state | 1 | 33.33 |
| tev1:4b-q4_K_M | s1 | shuffle | battery_and_look | get_battery_state>get_zed_object_labels | get_battery_state>get_battery_state | 2 | 66.67 |
| tev1:4b-q4_K_M | s1 | shuffle | battery_and_look | get_battery_state>get_zed_object_labels | get_battery_state | 1 | 33.33 |
| tev1:4b-q4_K_M | s1 | shuffle | battery_then_forward | get_battery_state>move_robot | move_robot>get_battery_state>move_robot | 2 | 66.67 |
| tev1:4b-q4_K_M | s1 | shuffle | battery_then_forward | get_battery_state>move_robot | get_battery_state>move_robot | 1 | 33.33 |
| tev1:4b-q4_K_M | s1 | shuffle | go_then_right | go_to_detected_object>move_robot | move_robot>go_to_detected_object>move_robot | 2 | 66.67 |
| tev1:4b-q4_K_M | s1 | shuffle | go_then_right | go_to_detected_object>move_robot | go_to_detected_object>move_robot | 1 | 33.33 |
| tev1:4b-q4_K_M | s1 | shuffle | left_then_right | move_robot>move_robot | move_robot>move_robot | 3 | 100.00 |
| tev1:4b-q4_K_M | s1 | shuffle | look_backpack_left | get_zed_object_labels>go_to_detected_object>move_robot | go_to_detected_object>move_robot | 3 | 100.00 |
| tev1:4b-q4_K_M | s1 | shuffle | look_then_person | get_zed_object_labels>go_to_detected_object | go_to_detected_object | 3 | 100.00 |
| tev1:4b-q4_K_M | s1 | shuffle | person_then_stop | go_to_detected_object>stop_robot | go_to_detected_object>stop_robot | 3 | 100.00 |
| tev1:4b-q4_K_M | s1 | shuffle | topics_nodes_battery | get_topics>get_nodes>get_battery_state | get_battery_state>get_topics>get_nodes | 2 | 66.67 |
| tev1:4b-q4_K_M | s1 | shuffle | topics_nodes_battery | get_topics>get_nodes>get_battery_state | get_topics>get_nodes>get_battery_state | 1 | 33.33 |
| tev1:4b-q4_K_M | s1 | shuffle | battery_and_look | get_battery_state>get_zed_object_labels | get_battery_state>get_battery_state | 3 | 100.00 |
| tev1:4b-q4_K_M | s1 | shuffle | battery_then_forward | get_battery_state>move_robot | get_battery_state>move_robot | 2 | 66.67 |
| tev1:4b-q4_K_M | s1 | shuffle | battery_then_forward | get_battery_state>move_robot | move_robot>get_battery_state>move_robot | 1 | 33.33 |
| tev1:4b-q4_K_M | s1 | shuffle | go_then_right | go_to_detected_object>move_robot | go_to_detected_object>move_robot | 2 | 66.67 |
| tev1:4b-q4_K_M | s1 | shuffle | go_then_right | go_to_detected_object>move_robot | move_robot>go_to_detected_object>move_robot | 1 | 33.33 |
| tev1:4b-q4_K_M | s1 | shuffle | left_then_right | move_robot>move_robot | move_robot>move_robot | 3 | 100.00 |
| tev1:4b-q4_K_M | s1 | shuffle | look_backpack_left | get_zed_object_labels>go_to_detected_object>move_robot | move_robot>go_to_detected_object>move_robot | 2 | 66.67 |
| tev1:4b-q4_K_M | s1 | shuffle | look_backpack_left | get_zed_object_labels>go_to_detected_object>move_robot | go_to_detected_object>move_robot | 1 | 33.33 |
| tev1:4b-q4_K_M | s1 | shuffle | look_then_person | get_zed_object_labels>go_to_detected_object | go_to_detected_object | 2 | 66.67 |
| tev1:4b-q4_K_M | s1 | shuffle | look_then_person | get_zed_object_labels>go_to_detected_object | get_zed_object_labels>go_to_detected_object | 1 | 33.33 |
| tev1:4b-q4_K_M | s1 | shuffle | person_then_stop | go_to_detected_object>stop_robot | go_to_detected_object>stop_robot | 2 | 66.67 |
| tev1:4b-q4_K_M | s1 | shuffle | person_then_stop | go_to_detected_object>stop_robot | stop_robot | 1 | 33.33 |
| tev1:4b-q4_K_M | s1 | shuffle | topics_nodes_battery | get_topics>get_nodes>get_battery_state | get_nodes>get_topics>get_battery_state | 2 | 66.67 |
| tev1:4b-q4_K_M | s1 | shuffle | topics_nodes_battery | get_topics>get_nodes>get_battery_state | get_battery_state>get_topics>get_nodes | 1 | 33.33 |

## Board load (per request, with the idle baseline)

| model | backend | query | ram_used_mb_mean | ram_used_mb_baseline | cpu_load_pct_mean | gr3d_load_pct_mean | power_vdd_in_mw_mean | power_above_baseline_mw | energy_mj_per_request | temp_tj_c_max | tegrastats_samples_per_request |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| granite4:350m | llm | battery_and_look | 4451.2 | 1814.0 | 23.08 | 21.92 | 7101 | 3254 | 8808 | 65.9 | 4.0 |
| granite4:350m | llm | battery_then_forward | 4592.8 | 1814.0 | 31.19 | 33.92 | 7606 | 3758 | 14246 | 66.2 | 4.0 |
| granite4:350m | llm | go_then_right | 5766.9 | 1814.0 | 32.00 | 36.67 | 9734 | 5887 | 16238 | 65.8 | 3.3 |
| granite4:350m | llm | left_then_right | 4807.6 | 1814.0 | 30.09 | 42.00 | 9547 | 5699 | 16148 | 66.7 | 3.7 |
| granite4:350m | llm | look_backpack_left | 4612.5 | 1814.0 | 36.39 | 58.92 | 11030 | 7183 | 28251 | 67.1 | 4.3 |
| granite4:350m | llm | look_then_person | 5346.9 | 1814.0 | 32.29 | 36.52 | 9099 | 5252 | 20401 | 66.3 | 4.3 |
| granite4:350m | llm | person_then_stop | 4748.1 | 1814.0 | 29.61 | 26.42 | 8372 | 4525 | 14416 | 65.8 | 4.0 |
| granite4:350m | llm | topics_nodes_battery | 3801.7 | 1814.0 | 39.46 | 51.11 | 10310 | 6463 | 34046 | 66.9 | 5.3 |
| granite4:350m | llm | battery_and_look | 5054.4 | 1814.0 | 22.66 | 21.83 | 6653 | 2805 | 9493 | 66.0 | 3.3 |
| granite4:350m | llm | battery_then_forward | 4411.2 | 1814.0 | 31.76 | 39.42 | 9208 | 5360 | 18759 | 67.2 | 4.0 |
| granite4:350m | llm | go_then_right | 5032.9 | 1814.0 | 32.50 | 53.39 | 10313 | 6465 | 18981 | 66.8 | 3.7 |
| granite4:350m | llm | left_then_right | 4099.6 | 1814.0 | 32.52 | 40.33 | 9482 | 5634 | 17859 | 66.2 | 3.7 |
| granite4:350m | llm | look_backpack_left | 3624.8 | 1814.0 | 34.37 | 48.05 | 10456 | 6609 | 27645 | 66.3 | 4.7 |
| granite4:350m | llm | look_then_person | 4378.7 | 1814.0 | 32.11 | 42.58 | 9771 | 5923 | 21983 | 66.7 | 4.3 |
| granite4:350m | llm | person_then_stop | 5183.3 | 1814.0 | 32.19 | 40.83 | 7830 | 3983 | 16522 | 67.1 | 4.0 |
| granite4:350m | llm | topics_nodes_battery | 3822.9 | 1814.0 | 37.84 | 51.43 | 10353 | 6506 | 34821 | 66.8 | 5.7 |
| granite4:350m | llm | battery_and_look | 4986.6 | 1814.0 | 24.64 | 39.75 | 8722 | 4875 | 10849 | 66.2 | 3.3 |
| granite4:350m | llm | battery_then_forward | 4608.0 | 1814.0 | 30.27 | 44.08 | 9954 | 6106 | 20617 | 66.3 | 4.3 |
| granite4:350m | llm | go_then_right | 4658.1 | 1814.0 | 33.36 | 54.92 | 9819 | 5972 | 21971 | 66.6 | 4.0 |
| granite4:350m | llm | left_then_right | 3736.9 | 1814.0 | 30.46 | 54.58 | 11018 | 7170 | 21415 | 66.1 | 3.7 |
| granite4:350m | llm | look_backpack_left | 4618.7 | 1814.0 | 33.15 | 24.87 | 7570 | 3723 | 19153 | 66.6 | 4.3 |
| granite4:350m | llm | look_then_person | 5068.8 | 1814.0 | 29.36 | 27.76 | 7309 | 3462 | 18389 | 66.9 | 10.0 |
| granite4:350m | llm | person_then_stop | 3942.3 | 1814.0 | 30.75 | 59.39 | 11775 | 7927 | 23147 | 66.5 | 3.7 |
| granite4:350m | llm | topics_nodes_battery | 4426.4 | 1814.0 | 36.95 | 51.22 | 10718 | 6870 | 38750 | 67.0 | 6.0 |
| granite4:350m | llm | battery_and_look | 3759.1 | 1814.0 | 24.31 | 35.17 | 9803 | 5955 | 16464 | 66.7 | 3.7 |
| granite4:350m | llm | battery_then_forward | 3408.3 | 1814.0 | 31.56 | 37.70 | 10088 | 6240 | 26174 | 66.5 | 4.3 |
| granite4:350m | llm | go_then_right | 4016.7 | 1814.0 | 29.09 | 47.35 | 8866 | 5018 | 21227 | 66.5 | 4.3 |
| granite4:350m | llm | left_then_right | 4693.1 | 1814.0 | 28.40 | 40.17 | 9546 | 5699 | 20312 | 66.4 | 4.0 |
| granite4:350m | llm | look_backpack_left | 5104.0 | 1814.0 | 30.64 | 53.86 | 10674 | 6827 | 31202 | 66.5 | 5.3 |
| granite4:350m | llm | look_then_person | 5061.2 | 1814.0 | 36.16 | 59.55 | 11752 | 7904 | 34537 | 66.8 | 4.3 |
| granite4:350m | llm | person_then_stop | 6405.2 | 1814.0 | 31.93 | 56.86 | 10820 | 6972 | 29072 | 67.2 | 4.3 |
| granite4:350m | llm | topics_nodes_battery | 5377.2 | 1814.0 | 39.21 | 72.27 | 13502 | 9655 | 51175 | 67.7 | 5.3 |
| granite4:350m | llm | battery_and_look | 4160.1 | 1814.0 | 24.54 | 39.17 | 10026 | 6179 | 20583 | 66.6 | 4.0 |
| granite4:350m | llm | battery_then_forward | 3536.0 | 1814.0 | 28.55 | 44.12 | 9713 | 5865 | 28355 | 66.2 | 5.3 |
| granite4:350m | llm | go_then_right | 4098.7 | 1814.0 | 27.38 | 43.63 | 10268 | 6421 | 27717 | 66.3 | 5.0 |
| granite4:350m | llm | left_then_right | 5931.5 | 1814.0 | 30.30 | 53.96 | 11753 | 7905 | 32874 | 67.2 | 4.3 |
| granite4:350m | llm | look_backpack_left | 5645.5 | 1814.0 | 33.64 | 50.21 | 11115 | 7268 | 41777 | 67.2 | 5.7 |
| granite4:350m | llm | look_then_person | 4170.3 | 1814.0 | 27.97 | 42.20 | 10574 | 6726 | 29981 | 66.6 | 5.0 |
| granite4:350m | llm | person_then_stop | 3458.5 | 1814.0 | 29.83 | 33.42 | 11238 | 7391 | 28006 | 66.2 | 4.0 |
| granite4:350m | llm | topics_nodes_battery | 5247.0 | 1814.0 | 36.26 | 61.67 | 11717 | 7869 | 53780 | 67.9 | 6.7 |
| granite4:3b | llm | battery_and_look | 5819.6 | 1817.5 | 30.69 | 79.61 | 16491 | 12687 | 139940 | 74.6 | 10.0 |
| granite4:3b | llm | battery_then_forward | 5307.9 | 1817.5 | 27.83 | 69.95 | 14238 | 10435 | 79616 | 74.1 | 7.0 |
| granite4:3b | llm | go_then_right | 4554.1 | 1817.5 | 20.47 | 29.98 | 8143 | 4340 | 57795 | 73.2 | 16.3 |
| granite4:3b | llm | left_then_right | 4373.3 | 1817.5 | 23.86 | 42.92 | 10918 | 7115 | 77825 | 74.3 | 6.3 |
| granite4:3b | llm | look_backpack_left | 5845.5 | 1817.5 | 30.02 | 75.59 | 15336 | 11532 | 140923 | 74.8 | 11.3 |
| granite4:3b | llm | look_then_person | 4954.5 | 1817.5 | 29.57 | 74.39 | 15092 | 11288 | 131337 | 74.9 | 11.0 |
| granite4:3b | llm | person_then_stop | 5579.0 | 1817.5 | 27.38 | 58.48 | 13190 | 9387 | 78326 | 74.3 | 7.7 |
| granite4:3b | llm | topics_nodes_battery | 5592.9 | 1817.5 | 33.50 | 82.26 | 15928 | 12125 | 250532 | 74.9 | 17.7 |
| granite4:3b | llm | battery_and_look | 6436.3 | 1817.5 | 30.46 | 77.98 | 16116 | 12312 | 149337 | 74.9 | 11.0 |
| granite4:3b | llm | battery_then_forward | 6400.4 | 1817.5 | 22.70 | 40.50 | 10002 | 6198 | 79634 | 74.2 | 9.7 |
| granite4:3b | llm | go_then_right | 6427.4 | 1817.5 | 27.27 | 74.40 | 15308 | 11504 | 103103 | 74.8 | 8.7 |
| granite4:3b | llm | left_then_right | 6048.3 | 1817.5 | 25.63 | 70.06 | 14356 | 10552 | 79082 | 74.4 | 7.3 |
| granite4:3b | llm | look_backpack_left | 5199.4 | 1817.5 | 31.46 | 78.38 | 15882 | 12079 | 168589 | 74.9 | 12.3 |
| granite4:3b | llm | look_then_person | 6291.6 | 1817.5 | 24.96 | 53.03 | 12047 | 8243 | 166642 | 74.8 | 12.3 |
| granite4:3b | llm | person_then_stop | 4440.2 | 1817.5 | 23.94 | 56.48 | 12434 | 8630 | 72023 | 73.7 | 17.3 |
| granite4:3b | llm | topics_nodes_battery | 6041.1 | 1817.5 | 33.69 | 83.27 | 17121 | 13318 | 261425 | 74.8 | 16.7 |
| granite4:3b | llm | battery_and_look | 5409.8 | 1817.5 | 22.39 | 52.07 | 11557 | 7753 | 120093 | 74.6 | 10.7 |
| granite4:3b | llm | battery_then_forward | 4954.8 | 1817.5 | 18.82 | 30.12 | 9011 | 5207 | 79312 | 73.7 | 20.3 |
| granite4:3b | llm | go_then_right | 6422.5 | 1817.5 | 25.43 | 75.35 | 14561 | 10757 | 98943 | 74.4 | 8.7 |
| granite4:3b | llm | left_then_right | 4974.7 | 1817.5 | 21.59 | 52.45 | 11949 | 8146 | 74868 | 74.9 | 18.7 |
| granite4:3b | llm | look_backpack_left | 6331.9 | 1817.5 | 28.90 | 75.79 | 15287 | 11483 | 165999 | 75.0 | 13.0 |
| granite4:3b | llm | look_then_person | 5469.5 | 1817.5 | 23.89 | 55.22 | 12550 | 8747 | 166451 | 74.9 | 11.7 |
| granite4:3b | llm | person_then_stop | 5207.0 | 1817.5 | 24.52 | 69.55 | 14108 | 10304 | 91872 | 74.5 | 8.3 |
| granite4:3b | llm | topics_nodes_battery | 5860.3 | 1817.5 | 31.83 | 83.49 | 17771 | 13967 | 283420 | 75.3 | 18.0 |
| granite4:3b | llm | battery_and_look | 4750.6 | 1817.5 | 20.30 | 71.10 | 13960 | 10156 | 108711 | 74.5 | 10.3 |
| granite4:3b | llm | battery_then_forward | 5488.2 | 1817.5 | 21.04 | 57.89 | 12677 | 8874 | 119821 | 74.7 | 22.3 |
| granite4:3b | llm | go_then_right | 5424.2 | 1817.5 | 22.36 | 74.76 | 14949 | 11146 | 129002 | 74.2 | 10.3 |
| granite4:3b | llm | left_then_right | 6263.0 | 1817.5 | 22.38 | 76.67 | 14735 | 10931 | 128696 | 74.4 | 10.7 |
| granite4:3b | llm | look_backpack_left | 5419.6 | 1817.5 | 26.28 | 80.64 | 16722 | 12918 | 226649 | 74.7 | 15.3 |
| granite4:3b | llm | look_then_person | 5485.3 | 1817.5 | 24.14 | 64.54 | 14083 | 10279 | 186608 | 74.7 | 24.7 |
| granite4:3b | llm | person_then_stop | 5934.5 | 1817.5 | 21.60 | 76.10 | 15069 | 11266 | 130085 | 74.4 | 10.7 |
| granite4:3b | llm | topics_nodes_battery | 5916.0 | 1817.5 | 29.44 | 83.83 | 17765 | 13962 | 334195 | 75.0 | 20.7 |
| granite4:3b | llm | battery_and_look | 4873.1 | 1817.5 | 19.48 | 74.61 | 14803 | 10999 | 142852 | 74.3 | 12.0 |
| granite4:3b | llm | battery_then_forward | 5580.2 | 1817.5 | 21.55 | 76.23 | 14900 | 11096 | 169158 | 74.7 | 13.7 |
| granite4:3b | llm | go_then_right | 5059.1 | 1817.5 | 22.03 | 80.34 | 16120 | 12316 | 180315 | 74.4 | 13.0 |
| granite4:3b | llm | left_then_right | 5071.4 | 1817.5 | 20.45 | 77.55 | 15826 | 12022 | 168112 | 74.8 | 12.3 |
| granite4:3b | llm | look_backpack_left | 5877.1 | 1817.5 | 24.36 | 78.63 | 15888 | 12084 | 227457 | 75.0 | 16.3 |
| granite4:3b | llm | look_then_person | 5697.8 | 1817.5 | 24.07 | 87.19 | 16215 | 12411 | 220635 | 74.6 | 15.3 |
| granite4:3b | llm | person_then_stop | 4859.9 | 1817.5 | 19.55 | 63.05 | 13166 | 9362 | 143501 | 74.6 | 22.7 |
| granite4:3b | llm | topics_nodes_battery | 5920.1 | 1817.5 | 28.37 | 82.77 | 17099 | 13296 | 376085 | 75.0 | 24.0 |
| qwen3.5:0.8b-bf16 | llm | battery_and_look | 5686.2 | 1685.6 | 33.46 | 74.17 | 13138 | 9234 | 316442 | 74.5 | 25.7 |
| qwen3.5:0.8b-bf16 | llm | battery_then_forward | 5021.1 | 1685.6 | 32.00 | 68.16 | 13607 | 9703 | 261339 | 74.2 | 21.3 |
| qwen3.5:0.8b-bf16 | llm | go_then_right | 5404.4 | 1685.6 | 25.26 | 44.08 | 9479 | 5574 | 580993 | 74.2 | 49.0 |
| qwen3.5:0.8b-bf16 | llm | left_then_right | 4586.6 | 1685.6 | 33.71 | 76.80 | 13205 | 9301 | 441664 | 74.2 | 34.3 |
| qwen3.5:0.8b-bf16 | llm | look_backpack_left | 4907.1 | 1685.6 | 30.15 | 59.30 | 12072 | 8167 | 431030 | 74.2 | 48.7 |
| qwen3.5:0.8b-bf16 | llm | look_then_person | 4727.5 | 1685.6 | 33.64 | 71.09 | 13396 | 9492 | 603671 | 74.4 | 47.0 |
| qwen3.5:0.8b-bf16 | llm | person_then_stop | 6637.5 | 1685.6 | 32.32 | 69.90 | 12433 | 8528 | 326890 | 74.4 | 28.0 |
| qwen3.5:0.8b-bf16 | llm | topics_nodes_battery | 5354.0 | 1685.6 | 33.48 | 70.56 | 14026 | 10122 | 373939 | 74.2 | 28.0 |
| qwen3.5:0.8b-bf16 | llm | battery_and_look | 6002.0 | 1685.6 | 26.75 | 45.16 | 10456 | 6552 | 314893 | 74.2 | 21.0 |
| qwen3.5:0.8b-bf16 | llm | battery_then_forward | 6389.3 | 1685.6 | 25.63 | 45.47 | 9819 | 5915 | 273691 | 74.3 | 20.3 |
| qwen3.5:0.8b-bf16 | llm | go_then_right | 5861.5 | 1685.6 | 32.67 | 70.07 | 12557 | 8653 | 318564 | 74.3 | 27.7 |
| qwen3.5:0.8b-bf16 | llm | left_then_right | 6143.8 | 1685.6 | 33.50 | 72.84 | 13173 | 9269 | 879624 | 74.4 | 63.3 |
| qwen3.5:0.8b-bf16 | llm | look_backpack_left | 5615.7 | 1685.6 | 33.20 | 72.30 | 13843 | 9938 | 638587 | 74.5 | 47.7 |
| qwen3.5:0.8b-bf16 | llm | look_then_person | 5389.9 | 1685.6 | 32.68 | 69.80 | 13451 | 9546 | 390626 | 74.3 | 30.7 |
| qwen3.5:0.8b-bf16 | llm | person_then_stop | 5361.6 | 1685.6 | 33.15 | 68.65 | 13692 | 9788 | 331780 | 74.2 | 29.3 |
| qwen3.5:0.8b-bf16 | llm | topics_nodes_battery | 5991.5 | 1685.6 | 33.17 | 71.08 | 12824 | 8919 | 404944 | 74.4 | 33.3 |
| qwen3.5:0.8b-bf16 | llm | battery_and_look | 5503.8 | 1685.6 | 32.49 | 72.95 | 13361 | 9457 | 357455 | 74.3 | 28.7 |
| qwen3.5:0.8b-bf16 | llm | battery_then_forward | 4354.7 | 1685.6 | 32.35 | 73.63 | 13635 | 9731 | 265600 | 74.2 | 21.0 |
| qwen3.5:0.8b-bf16 | llm | go_then_right | 6149.5 | 1685.6 | 34.18 | 72.74 | 13309 | 9404 | 631319 | 74.2 | 49.7 |
| qwen3.5:0.8b-bf16 | llm | left_then_right | 5772.1 | 1685.6 | 32.05 | 65.60 | 14042 | 10137 | 376977 | 74.3 | 28.0 |
| qwen3.5:0.8b-bf16 | llm | look_backpack_left | 5201.2 | 1685.6 | 33.87 | 71.25 | 14017 | 10112 | 602193 | 74.3 | 45.0 |
| qwen3.5:0.8b-bf16 | llm | look_then_person | 4770.2 | 1685.6 | 29.52 | 57.33 | 11997 | 8092 | 387250 | 74.3 | 43.7 |
| qwen3.5:0.8b-bf16 | llm | person_then_stop | 4903.0 | 1685.6 | 33.64 | 70.97 | 13520 | 9615 | 651426 | 74.3 | 50.0 |
| qwen3.5:0.8b-bf16 | llm | topics_nodes_battery | 5909.7 | 1685.6 | 32.82 | 72.32 | 13910 | 10005 | 388493 | 74.3 | 29.3 |
| qwen3.5:0.8b-bf16 | llm | battery_and_look | 5784.8 | 1685.6 | 31.15 | 73.43 | 12773 | 8869 | 253492 | 74.4 | 22.0 |
| qwen3.5:0.8b-bf16 | llm | battery_then_forward | 4897.7 | 1685.6 | 30.94 | 76.51 | 13436 | 9532 | 234505 | 74.3 | 19.0 |
| qwen3.5:0.8b-bf16 | llm | go_then_right | 5435.2 | 1685.6 | 32.06 | 72.21 | 13048 | 9144 | 396802 | 74.3 | 32.0 |
| qwen3.5:0.8b-bf16 | llm | left_then_right | 5928.0 | 1685.6 | 30.91 | 71.14 | 13284 | 9380 | 320809 | 74.4 | 26.7 |
| qwen3.5:0.8b-bf16 | llm | look_backpack_left | 4213.1 | 1685.6 | 31.26 | 62.58 | 12624 | 8720 | 780325 | 74.3 | 73.3 |
| qwen3.5:0.8b-bf16 | llm | look_then_person | 5436.7 | 1685.6 | 32.60 | 73.90 | 13250 | 9346 | 607457 | 74.4 | 46.0 |
| qwen3.5:0.8b-bf16 | llm | person_then_stop | 5375.3 | 1685.6 | 31.53 | 71.14 | 13750 | 9845 | 297304 | 74.4 | 23.3 |
| qwen3.5:0.8b-bf16 | llm | topics_nodes_battery | 4522.7 | 1685.6 | 29.40 | 57.77 | 11656 | 7752 | 374430 | 74.1 | 44.7 |
| qwen3.5:0.8b-bf16 | llm | battery_and_look | 4814.7 | 1685.6 | 31.89 | 72.71 | 13871 | 9966 | 484159 | 74.3 | 35.7 |
| qwen3.5:0.8b-bf16 | llm | battery_then_forward | 4577.0 | 1685.6 | 27.67 | 56.45 | 12308 | 8403 | 245009 | 74.5 | 32.0 |
| qwen3.5:0.8b-bf16 | llm | go_then_right | 5132.0 | 1685.6 | 32.40 | 75.66 | 13851 | 9947 | 529611 | 74.5 | 39.7 |
| qwen3.5:0.8b-bf16 | llm | left_then_right | 5564.7 | 1685.6 | 32.43 | 73.80 | 13611 | 9707 | 560842 | 74.5 | 41.7 |
| qwen3.5:0.8b-bf16 | llm | look_backpack_left | 5525.3 | 1685.6 | 32.78 | 74.40 | 13170 | 9266 | 688881 | 74.4 | 53.0 |
| qwen3.5:0.8b-bf16 | llm | look_then_person | 5544.6 | 1685.6 | 25.98 | 46.88 | 10638 | 6734 | 457228 | 74.2 | 27.3 |
| qwen3.5:0.8b-bf16 | llm | person_then_stop | 5532.8 | 1685.6 | 26.66 | 52.23 | 10760 | 6856 | 598469 | 74.6 | 33.7 |
| qwen3.5:0.8b-bf16 | llm | topics_nodes_battery | 6162.9 | 1685.6 | 32.29 | 72.82 | 13837 | 9933 | 454953 | 74.2 | 34.7 |
| qwen3.5:2b-q8_0 | llm | battery_and_look | 5156.3 | 1684.3 | 33.99 | 63.57 | 15756 | 11896 | 249158 | 74.8 | 16.7 |
| qwen3.5:2b-q8_0 | llm | battery_then_forward | 5448.1 | 1684.3 | 33.35 | 71.39 | 14918 | 11058 | 204086 | 74.4 | 15.3 |
| qwen3.5:2b-q8_0 | llm | go_then_right | 5745.9 | 1684.3 | 34.83 | 70.48 | 15388 | 11528 | 455224 | 74.4 | 31.3 |
| qwen3.5:2b-q8_0 | llm | left_then_right | 5183.8 | 1684.3 | 32.55 | 59.57 | 14539 | 10679 | 456385 | 74.6 | 48.3 |
| qwen3.5:2b-q8_0 | llm | look_backpack_left | 5774.1 | 1684.3 | 35.47 | 68.22 | 15322 | 11462 | 526191 | 74.8 | 35.7 |
| qwen3.5:2b-q8_0 | llm | look_then_person | 5600.7 | 1684.3 | 33.84 | 74.97 | 14645 | 10785 | 310593 | 74.3 | 23.3 |
| qwen3.5:2b-q8_0 | llm | person_then_stop | 4964.0 | 1684.3 | 30.41 | 56.19 | 12898 | 9039 | 259706 | 74.5 | 36.0 |
| qwen3.5:2b-q8_0 | llm | topics_nodes_battery | 6550.5 | 1684.3 | 34.99 | 77.44 | 15060 | 11200 | 400871 | 74.8 | 28.7 |
| qwen3.5:2b-q8_0 | llm | battery_and_look | 6295.2 | 1684.3 | 31.49 | 69.47 | 13323 | 9463 | 127302 | 74.3 | 11.3 |
| qwen3.5:2b-q8_0 | llm | battery_then_forward | 5878.0 | 1684.3 | 33.46 | 60.48 | 14564 | 10705 | 262933 | 74.6 | 20.0 |
| qwen3.5:2b-q8_0 | llm | go_then_right | 6117.9 | 1684.3 | 36.08 | 69.70 | 16349 | 12490 | 548474 | 74.6 | 35.3 |
| qwen3.5:2b-q8_0 | llm | left_then_right | 5624.4 | 1684.3 | 34.04 | 64.32 | 15706 | 11847 | 296407 | 74.8 | 20.7 |
| qwen3.5:2b-q8_0 | llm | look_backpack_left | 6049.4 | 1684.3 | 34.51 | 72.02 | 14587 | 10727 | 381336 | 74.7 | 28.3 |
| qwen3.5:2b-q8_0 | llm | look_then_person | 6487.8 | 1684.3 | 34.36 | 65.88 | 14985 | 11125 | 311830 | 74.5 | 22.0 |
| qwen3.5:2b-q8_0 | llm | person_then_stop | 5546.5 | 1684.3 | 33.89 | 65.43 | 15493 | 11633 | 343831 | 74.3 | 24.3 |
| qwen3.5:2b-q8_0 | llm | topics_nodes_battery | 6235.6 | 1684.3 | 27.39 | 44.84 | 12302 | 8442 | 385753 | 74.8 | 22.0 |
| qwen3.5:2b-q8_0 | llm | battery_and_look | 5369.3 | 1684.3 | 26.96 | 53.48 | 11420 | 7561 | 140444 | 74.4 | 28.7 |
| qwen3.5:2b-q8_0 | llm | battery_then_forward | 6139.5 | 1684.3 | 32.67 | 70.75 | 14690 | 10830 | 259963 | 74.5 | 19.7 |
| qwen3.5:2b-q8_0 | llm | go_then_right | 5717.6 | 1684.3 | 33.49 | 68.35 | 15370 | 11511 | 307875 | 74.5 | 22.0 |
| qwen3.5:2b-q8_0 | llm | left_then_right | 5771.1 | 1684.3 | 25.62 | 47.22 | 11476 | 7616 | 246966 | 74.4 | 17.0 |
| qwen3.5:2b-q8_0 | llm | look_backpack_left | 6351.6 | 1684.3 | 27.22 | 46.94 | 11857 | 7997 | 505877 | 74.6 | 27.0 |
| qwen3.5:2b-q8_0 | llm | look_then_person | 6522.6 | 1684.3 | 35.08 | 71.39 | 15205 | 11345 | 491290 | 74.6 | 33.7 |
| qwen3.5:2b-q8_0 | llm | person_then_stop | 5371.2 | 1684.3 | 33.99 | 72.67 | 16190 | 12331 | 323840 | 74.4 | 21.3 |
| qwen3.5:2b-q8_0 | llm | topics_nodes_battery | 5978.0 | 1684.3 | 34.87 | 71.98 | 15790 | 11931 | 401094 | 74.4 | 26.7 |
| qwen3.5:2b-q8_0 | llm | battery_and_look | 5418.1 | 1684.3 | 20.16 | 29.49 | 8078 | 4218 | 139697 | 74.4 | 65.7 |
| qwen3.5:2b-q8_0 | llm | battery_then_forward | 5308.7 | 1684.3 | 27.34 | 53.94 | 12209 | 8350 | 221312 | 74.7 | 34.7 |
| qwen3.5:2b-q8_0 | llm | go_then_right | 6027.0 | 1684.3 | 32.73 | 69.43 | 15004 | 11144 | 413572 | 74.7 | 26.3 |
| qwen3.5:2b-q8_0 | llm | left_then_right | 6030.0 | 1684.3 | 33.66 | 65.31 | 15614 | 11754 | 454781 | 74.6 | 30.7 |
| qwen3.5:2b-q8_0 | llm | look_backpack_left | 5249.7 | 1684.3 | 32.00 | 56.61 | 14664 | 10804 | 692070 | 74.6 | 62.3 |
| qwen3.5:2b-q8_0 | llm | look_then_person | 5998.3 | 1684.3 | 26.30 | 45.83 | 12227 | 8367 | 444362 | 74.7 | 24.0 |
| qwen3.5:2b-q8_0 | llm | person_then_stop | 5842.8 | 1684.3 | 31.98 | 64.89 | 16217 | 12357 | 339708 | 72.8 | 23.3 |
| qwen3.5:2b-q8_0 | llm | topics_nodes_battery | 5373.9 | 1684.3 | 29.79 | 56.01 | 13384 | 9524 | 358336 | 74.5 | 43.3 |
| qwen3.5:2b-q8_0 | llm | battery_and_look | 5890.0 | 1684.3 | 27.60 | 60.59 | 14638 | 10778 | 194548 | 74.4 | 15.7 |
| qwen3.5:2b-q8_0 | llm | battery_then_forward | 5732.9 | 1684.3 | 30.85 | 66.87 | 15753 | 11894 | 300298 | 74.5 | 21.0 |
| qwen3.5:2b-q8_0 | llm | go_then_right | 5673.2 | 1684.3 | 33.63 | 73.77 | 15622 | 11762 | 647480 | 74.7 | 43.3 |
| qwen3.5:2b-q8_0 | llm | left_then_right | 5797.5 | 1684.3 | 25.20 | 47.37 | 11131 | 7272 | 403520 | 74.2 | 23.0 |
| qwen3.5:2b-q8_0 | llm | look_backpack_left | 5329.5 | 1684.3 | 32.34 | 62.90 | 14245 | 10386 | 1191801 | 74.5 | 92.0 |
| qwen3.5:2b-q8_0 | llm | look_then_person | 5575.9 | 1684.3 | 34.05 | 73.04 | 15548 | 11688 | 679733 | 74.7 | 44.7 |
| qwen3.5:2b-q8_0 | llm | person_then_stop | 6222.2 | 1684.3 | 25.31 | 49.78 | 12779 | 8920 | 402583 | 74.7 | 22.0 |
| qwen3.5:2b-q8_0 | llm | topics_nodes_battery | 6047.4 | 1684.3 | 32.66 | 75.94 | 16684 | 12825 | 457449 | 74.7 | 28.7 |
| qwen3.5:4b-q4_K_M | llm | battery_and_look | 5856.7 | 1695.1 | 22.26 | 55.42 | 11965 | 8089 | 185061 | 74.9 | 35.0 |
| qwen3.5:4b-q4_K_M | llm | battery_then_forward | 4438.7 | 1695.1 | 18.86 | 13.85 | 6371 | 2495 | 182964 | 72.0 | 38.0 |
| qwen3.5:4b-q4_K_M | llm | go_then_right | 6291.9 | 1695.1 | 24.08 | 61.96 | 14289 | 10413 | 784573 | 74.5 | 41.7 |
| qwen3.5:4b-q4_K_M | llm | left_then_right | 6489.4 | 1695.1 | 21.66 | 49.16 | 12171 | 8295 | 447908 | 74.8 | 24.3 |
| qwen3.5:4b-q4_K_M | llm | look_backpack_left | 6510.5 | 1695.1 | 24.38 | 67.26 | 15323 | 11447 | 571226 | 74.7 | 35.0 |
| qwen3.5:4b-q4_K_M | llm | look_then_person | 6448.6 | 1695.1 | 17.64 | 25.68 | 8515 | 4639 | 537374 | 74.8 | 19.7 |
| qwen3.5:4b-q4_K_M | llm | person_then_stop | 4846.9 | 1695.1 | 19.49 | 31.99 | 8897 | 5021 | 268353 | 73.4 | 83.3 |
| qwen3.5:4b-q4_K_M | llm | topics_nodes_battery | 5316.3 | 1695.1 | 22.02 | 49.85 | 11726 | 7851 | 420806 | 74.6 | 71.7 |
| qwen3.5:4b-q4_K_M | llm | battery_and_look | 5913.3 | 1695.1 | 22.05 | 55.68 | 13150 | 9274 | 209558 | 74.5 | 35.0 |
| qwen3.5:4b-q4_K_M | llm | battery_then_forward | 6330.5 | 1695.1 | 20.51 | 48.98 | 11143 | 7268 | 275449 | 74.8 | 18.3 |
| qwen3.5:4b-q4_K_M | llm | go_then_right | 6391.7 | 1695.1 | 25.58 | 80.25 | 16355 | 12479 | 388280 | 74.9 | 25.7 |
| qwen3.5:4b-q4_K_M | llm | left_then_right | 6177.4 | 1695.1 | 19.43 | 37.25 | 8962 | 5087 | 270845 | 74.8 | 17.5 |
| qwen3.5:4b-q4_K_M | llm | look_backpack_left | 5527.5 | 1695.1 | 24.32 | 52.80 | 12851 | 8975 | 830036 | 74.9 | 34.7 |
| qwen3.5:4b-q4_K_M | llm | look_then_person | 5713.8 | 1695.1 | 19.51 | 32.40 | 9287 | 5412 | 320440 | 74.3 | 41.0 |
| qwen3.5:4b-q4_K_M | llm | person_then_stop | 6066.9 | 1695.1 | 25.25 | 69.86 | 14856 | 10980 | 1468983 | 74.9 | 130.0 |
| qwen3.5:4b-q4_K_M | llm | topics_nodes_battery | 5393.0 | 1695.1 | 16.47 | 0.00 | 4854 | 978 |  | 70.1 | 7.5 |
| qwen3.5:4b-q4_K_M | llm | battery_and_look | 6437.9 | 1695.1 | 23.34 | 72.03 | 16971 | 13095 | 276471 | 74.7 | 18.0 |
| qwen3.5:4b-q4_K_M | llm | battery_then_forward | 6538.9 | 1695.1 | 14.22 | 0.00 | 4033 | 158 |  | 70.1 | 12.0 |
| qwen3.5:4b-q4_K_M | llm | go_then_right | 6442.6 | 1695.1 | 19.56 | 41.74 | 10205 | 6329 | 522808 | 74.7 | 23.5 |
| qwen3.5:4b-q4_K_M | llm | left_then_right | 6139.8 | 1695.1 | 24.93 | 77.46 | 15539 | 11663 | 407878 | 74.2 | 28.0 |
| qwen3.5:4b-q4_K_M | llm | look_backpack_left | 6444.1 | 1695.1 | 22.13 | 56.10 | 12781 | 8906 | 705175 | 74.6 | 32.7 |
| qwen3.5:4b-q4_K_M | llm | look_then_person | 6396.0 | 1695.1 | 17.59 | 24.36 | 8516 | 4641 | 637350 | 71.3 | 21.7 |
| qwen3.5:4b-q4_K_M | llm | person_then_stop | 6318.0 | 1695.1 | 25.69 | 79.12 | 15601 | 11726 | 476603 | 74.3 | 32.0 |
| qwen3.5:4b-q4_K_M | llm | topics_nodes_battery | 5353.5 | 1695.1 | 21.75 | 50.53 | 11057 | 7181 | 391847 | 74.4 | 71.0 |
| qwen3.5:4b-q4_K_M | llm | battery_and_look | 5869.3 | 1695.1 | 15.57 | 8.24 | 5252 | 1376 | 161726 | 72.2 | 33.7 |
| qwen3.5:4b-q4_K_M | llm | battery_then_forward | 5424.9 | 1695.1 | 16.72 | 21.63 | 7171 | 3296 | 250170 | 73.0 | 57.7 |
| qwen3.5:4b-q4_K_M | llm | go_then_right | 6346.3 | 1695.1 | 18.73 | 40.67 | 10254 | 6379 | 558765 | 74.6 | 24.5 |
| qwen3.5:4b-q4_K_M | llm | left_then_right | 5244.7 | 1695.1 | 20.61 | 48.02 | 11642 | 7767 | 359515 | 73.9 | 67.0 |
| qwen3.5:4b-q4_K_M | llm | look_backpack_left | 6318.3 | 1695.1 | 21.06 | 48.76 | 12768 | 8892 | 885382 | 74.6 | 40.7 |
| qwen3.5:4b-q4_K_M | llm | look_then_person | 6482.8 | 1695.1 | 20.31 | 53.73 | 12264 | 8389 | 646857 | 74.7 | 67.3 |
| qwen3.5:4b-q4_K_M | llm | person_then_stop | 6001.9 | 1695.1 | 23.57 | 71.21 | 14794 | 10918 | 842234 | 73.6 | 77.0 |
| qwen3.5:4b-q4_K_M | llm | topics_nodes_battery | 6221.1 | 1695.1 | 24.64 | 80.51 | 17606 | 13730 | 722005 | 74.7 | 42.7 |
| qwen3.5:4b-q4_K_M | llm | battery_and_look | 6064.0 | 1695.1 | 20.89 | 78.75 | 15974 | 12099 | 356388 | 74.4 | 24.0 |
| qwen3.5:4b-q4_K_M | llm | battery_then_forward | 4603.2 | 1695.1 | 19.24 | 17.98 | 7241 | 3365 | 295718 | 73.4 | 44.5 |
| qwen3.5:4b-q4_K_M | llm | go_then_right | 6168.3 | 1695.1 | 18.55 | 39.50 | 10125 | 6250 | 669996 | 74.7 | 28.5 |
| qwen3.5:4b-q4_K_M | llm | left_then_right | 5494.2 | 1695.1 | 16.15 | 18.51 | 6894 | 3018 | 317129 | 74.0 | 49.0 |
| qwen3.5:4b-q4_K_M | llm | look_backpack_left | 5088.6 | 1695.1 | 20.17 | 43.35 | 10392 | 6517 | 591341 | 74.6 | 109.3 |
| qwen3.5:4b-q4_K_M | llm | look_then_person | 5458.4 | 1695.1 | 20.15 | 47.30 | 11416 | 7540 | 420211 | 74.6 | 72.3 |
| qwen3.5:4b-q4_K_M | llm | person_then_stop | 6522.4 | 1695.1 | 23.40 | 80.31 | 16860 | 12984 | 649282 | 74.5 | 41.0 |
| qwen3.5:4b-q4_K_M | llm | topics_nodes_battery | 4812.4 | 1695.1 | 21.03 | 39.88 | 10668 | 6793 | 550792 | 74.5 | 46.3 |
| tev1:0.8b-bf16 | s1 | battery_and_look | 3961.5 | 1841.0 | 14.64 | 45.42 | 10254 | 6524 | 19761 | 66.8 | 4.0 |
| tev1:0.8b-bf16 | s1 | battery_then_forward | 3955.8 | 1841.0 | 13.67 | 40.75 | 9844 | 6114 | 17340 | 66.8 | 4.0 |
| tev1:0.8b-bf16 | s1 | go_then_right | 3960.1 | 1841.0 | 14.74 | 35.97 | 7837 | 4107 | 12062 | 64.6 | 3.3 |
| tev1:0.8b-bf16 | s1 | left_then_right | 3964.3 | 1841.0 | 16.03 | 37.08 | 9545 | 5815 | 20034 | 64.1 | 3.3 |
| tev1:0.8b-bf16 | s1 | look_backpack_left | 3965.4 | 1841.0 | 15.00 | 33.00 | 8303 | 4573 | 14535 | 65.9 | 3.3 |
| tev1:0.8b-bf16 | s1 | look_then_person | 3960.0 | 1841.0 | 13.81 | 33.75 | 7593 | 3863 | 7273 | 64.0 | 2.7 |
| tev1:0.8b-bf16 | s1 | person_then_stop | 3963.0 | 1841.0 | 13.58 | 33.00 | 7863 | 4133 | 7250 | 65.3 | 2.7 |
| tev1:0.8b-bf16 | s1 | topics_nodes_battery | 3949.1 | 1841.0 | 13.91 | 25.25 | 8153 | 4423 | 9492 | 62.5 | 3.0 |
| tev1:0.8b-bf16 | s1 | battery_and_look | 3967.5 | 1841.0 | 15.14 | 51.70 | 10951 | 7221 | 23885 | 66.5 | 4.0 |
| tev1:0.8b-bf16 | s1 | battery_then_forward | 3961.3 | 1841.0 | 14.31 | 48.42 | 10599 | 6869 | 22654 | 66.6 | 4.0 |
| tev1:0.8b-bf16 | s1 | go_then_right | 3956.3 | 1841.0 | 14.69 | 27.42 | 8035 | 4305 | 12455 | 63.5 | 3.0 |
| tev1:0.8b-bf16 | s1 | left_then_right | 3964.7 | 1841.0 | 14.65 | 39.23 | 10550 | 6820 | 20097 | 66.7 | 4.0 |
| tev1:0.8b-bf16 | s1 | look_backpack_left | 3958.2 | 1841.0 | 14.18 | 27.31 | 8224 | 4494 | 11676 | 64.6 | 3.3 |
| tev1:0.8b-bf16 | s1 | look_then_person | 3959.3 | 1841.0 | 15.27 | 49.50 | 11648 | 7918 | 19646 | 66.4 | 2.7 |
| tev1:0.8b-bf16 | s1 | person_then_stop | 3965.7 | 1841.0 | 14.13 | 11.00 | 5371 | 1641 | 3971 | 64.7 | 2.3 |
| tev1:0.8b-bf16 | s1 | topics_nodes_battery | 3955.8 | 1841.0 | 14.24 | 32.37 | 8596 | 4866 | 17447 | 66.3 | 4.3 |
| tev1:0.8b-bf16 | s1 | battery_and_look | 3968.9 | 1841.0 | 15.10 | 48.67 | 12437 | 8707 | 37428 | 67.8 | 5.0 |
| tev1:0.8b-bf16 | s1 | battery_then_forward | 3968.2 | 1841.0 | 13.99 | 56.10 | 11745 | 8015 | 31130 | 68.2 | 4.7 |
| tev1:0.8b-bf16 | s1 | go_then_right | 3961.3 | 1841.0 | 14.94 | 42.48 | 8645 | 4915 | 23278 | 68.8 | 4.7 |
| tev1:0.8b-bf16 | s1 | left_then_right | 3970.7 | 1841.0 | 14.13 | 53.67 | 10350 | 6620 | 18657 | 67.4 | 3.7 |
| tev1:0.8b-bf16 | s1 | look_backpack_left | 3959.9 | 1841.0 | 13.88 | 33.00 | 10106 | 6376 | 20592 | 66.4 | 3.7 |
| tev1:0.8b-bf16 | s1 | look_then_person | 3966.7 | 1841.0 | 12.13 | 22.00 | 5466 | 1736 | 3255 | 63.4 | 3.0 |
| tev1:0.8b-bf16 | s1 | person_then_stop | 3936.2 | 1841.0 | 12.86 | 24.75 | 7049 | 3319 | 6062 | 63.9 | 3.0 |
| tev1:0.8b-bf16 | s1 | topics_nodes_battery | 3960.9 | 1841.0 | 14.64 | 45.40 | 10987 | 7257 | 32662 | 66.2 | 5.0 |
| tev1:0.8b-bf16 | s1 | battery_and_look | 3967.3 | 1841.0 | 15.99 | 55.52 | 11352 | 7622 | 56864 | 66.6 | 7.0 |
| tev1:0.8b-bf16 | s1 | battery_then_forward | 3955.5 | 1841.0 | 15.72 | 53.84 | 13489 | 9759 | 68068 | 67.1 | 7.3 |
| tev1:0.8b-bf16 | s1 | go_then_right | 3956.6 | 1841.0 | 15.90 | 71.83 | 14057 | 10327 | 69988 | 67.8 | 6.7 |
| tev1:0.8b-bf16 | s1 | left_then_right | 3955.3 | 1841.0 | 15.26 | 56.10 | 11492 | 7762 | 29312 | 65.1 | 4.7 |
| tev1:0.8b-bf16 | s1 | look_backpack_left | 3965.1 | 1841.0 | 15.49 | 57.70 | 11542 | 7812 | 41470 | 66.9 | 5.7 |
| tev1:0.8b-bf16 | s1 | look_then_person | 3964.0 | 1841.0 | 13.67 | 33.00 | 7981 | 4251 | 7913 | 65.2 | 3.0 |
| tev1:0.8b-bf16 | s1 | person_then_stop | 3964.2 | 1841.0 | 15.14 | 60.16 | 13213 | 9483 | 57730 | 65.6 | 6.3 |
| tev1:0.8b-bf16 | s1 | topics_nodes_battery | 3961.3 | 1841.0 | 15.32 | 45.82 | 10625 | 6895 | 45165 | 64.4 | 6.0 |
| tev1:0.8b-bf16 | s1 | battery_and_look | 3956.8 | 1841.0 | 16.40 | 66.25 | 14277 | 10547 | 94842 | 68.4 | 8.7 |
| tev1:0.8b-bf16 | s1 | battery_then_forward | 3953.9 | 1841.0 | 16.01 | 72.20 | 15616 | 11886 | 103466 | 68.6 | 8.0 |
| tev1:0.8b-bf16 | s1 | go_then_right | 3965.0 | 1841.0 | 15.95 | 72.07 | 14467 | 10737 | 104606 | 69.0 | 9.3 |
| tev1:0.8b-bf16 | s1 | left_then_right | 3966.9 | 1841.0 | 16.80 | 77.24 | 14561 | 10831 | 107334 | 69.4 | 9.3 |
| tev1:0.8b-bf16 | s1 | look_backpack_left | 3960.3 | 1841.0 | 16.73 | 75.75 | 16101 | 12371 | 113806 | 66.2 | 8.7 |
| tev1:0.8b-bf16 | s1 | look_then_person | 3945.3 | 1841.0 | 16.06 | 69.86 | 14080 | 10350 | 93447 | 63.8 | 8.7 |
| tev1:0.8b-bf16 | s1 | person_then_stop | 3964.0 | 1841.0 | 16.28 | 70.92 | 13798 | 10068 | 99035 | 68.1 | 9.3 |
| tev1:0.8b-bf16 | s1 | topics_nodes_battery | 3966.8 | 1841.0 | 16.15 | 73.41 | 14866 | 11136 | 107895 | 67.6 | 9.3 |
| tev1:4b-q4_K_M | s1 | battery_and_look | 5576.0 | 1879.4 | 13.64 | 42.90 | 8129 | 4348 | 19206 | 72.8 | 4.7 |
| tev1:4b-q4_K_M | s1 | battery_then_forward | 5574.7 | 1879.4 | 14.12 | 55.33 | 10439 | 6658 | 41288 | 73.2 | 6.0 |
| tev1:4b-q4_K_M | s1 | go_then_right | 5575.5 | 1879.4 | 14.19 | 77.79 | 12849 | 9068 | 60955 | 73.0 | 6.3 |
| tev1:4b-q4_K_M | s1 | left_then_right | 5576.8 | 1879.4 | 14.36 | 72.97 | 11534 | 7753 | 50779 | 73.1 | 6.3 |
| tev1:4b-q4_K_M | s1 | look_backpack_left | 5576.0 | 1879.4 | 14.86 | 64.43 | 10837 | 7056 | 52275 | 73.1 | 6.7 |
| tev1:4b-q4_K_M | s1 | look_then_person | 5575.0 | 1879.4 | 13.93 | 71.33 | 10708 | 6927 | 34238 | 72.9 | 5.0 |
| tev1:4b-q4_K_M | s1 | person_then_stop | 5576.0 | 1879.4 | 14.79 | 59.71 | 10202 | 6421 | 43888 | 73.2 | 6.7 |
| tev1:4b-q4_K_M | s1 | topics_nodes_battery | 5571.9 | 1879.4 | 13.46 | 72.97 | 11568 | 7787 | 54558 | 71.4 | 6.7 |
| tev1:4b-q4_K_M | s1 | battery_and_look | 5577.7 | 1879.4 | 13.87 | 59.40 | 11518 | 7737 | 36338 | 73.5 | 5.0 |
| tev1:4b-q4_K_M | s1 | battery_then_forward | 5575.9 | 1879.4 | 15.11 | 72.52 | 11382 | 7601 | 51920 | 73.2 | 6.3 |
| tev1:4b-q4_K_M | s1 | go_then_right | 5574.3 | 1879.4 | 14.24 | 73.48 | 12233 | 8452 | 64938 | 73.4 | 7.0 |
| tev1:4b-q4_K_M | s1 | left_then_right | 5577.7 | 1879.4 | 14.52 | 66.00 | 10882 | 7101 | 53548 | 73.1 | 7.0 |
| tev1:4b-q4_K_M | s1 | look_backpack_left | 5574.3 | 1879.4 | 14.01 | 61.04 | 10473 | 6692 | 57134 | 73.5 | 8.0 |
| tev1:4b-q4_K_M | s1 | look_then_person | 5576.1 | 1879.4 | 14.14 | 60.96 | 10125 | 6344 | 40351 | 73.5 | 6.0 |
| tev1:4b-q4_K_M | s1 | person_then_stop | 5576.9 | 1879.4 | 15.13 | 70.71 | 11665 | 7884 | 56592 | 73.4 | 7.0 |
| tev1:4b-q4_K_M | s1 | topics_nodes_battery | 5574.7 | 1879.4 | 14.18 | 70.71 | 12136 | 8355 | 65589 | 73.2 | 7.0 |
| tev1:4b-q4_K_M | s1 | battery_and_look | 5579.0 | 1879.4 | 13.89 | 66.00 | 10335 | 6553 | 58226 | 73.2 | 8.0 |
| tev1:4b-q4_K_M | s1 | battery_then_forward | 5578.0 | 1879.4 | 14.11 | 75.56 | 11892 | 8111 | 80147 | 73.6 | 8.7 |
| tev1:4b-q4_K_M | s1 | go_then_right | 5576.2 | 1879.4 | 14.60 | 78.47 | 12781 | 9000 | 107757 | 73.7 | 10.7 |
| tev1:4b-q4_K_M | s1 | left_then_right | 5579.0 | 1879.4 | 15.32 | 79.41 | 12046 | 8265 | 86207 | 73.6 | 9.0 |
| tev1:4b-q4_K_M | s1 | look_backpack_left | 5576.2 | 1879.4 | 14.42 | 69.30 | 12000 | 8219 | 90912 | 73.8 | 10.0 |
| tev1:4b-q4_K_M | s1 | look_then_person | 5577.0 | 1879.4 | 14.56 | 71.89 | 11596 | 7815 | 66405 | 73.4 | 7.3 |
| tev1:4b-q4_K_M | s1 | person_then_stop | 5561.8 | 1879.4 | 14.72 | 74.41 | 11877 | 8096 | 82904 | 73.1 | 8.7 |
| tev1:4b-q4_K_M | s1 | topics_nodes_battery | 5575.5 | 1879.4 | 14.12 | 75.00 | 11699 | 7918 | 98596 | 73.8 | 11.0 |
| tev1:4b-q4_K_M | s1 | battery_and_look | 5577.0 | 1879.4 | 14.24 | 77.85 | 12366 | 8585 | 122195 | 73.6 | 11.7 |
| tev1:4b-q4_K_M | s1 | battery_then_forward | 5574.4 | 1879.4 | 14.55 | 88.75 | 12639 | 8858 | 180212 | 74.0 | 16.0 |
| tev1:4b-q4_K_M | s1 | go_then_right | 5574.7 | 1879.4 | 14.43 | 87.13 | 13307 | 9526 | 198859 | 73.4 | 16.7 |
| tev1:4b-q4_K_M | s1 | left_then_right | 5574.0 | 1879.4 | 14.12 | 89.21 | 13673 | 9892 | 162429 | 73.3 | 13.3 |
| tev1:4b-q4_K_M | s1 | look_backpack_left | 5577.3 | 1879.4 | 14.36 | 82.97 | 12924 | 9143 | 158740 | 74.0 | 14.0 |
| tev1:4b-q4_K_M | s1 | look_then_person | 5577.1 | 1879.4 | 13.66 | 75.44 | 11792 | 8011 | 95705 | 73.6 | 10.3 |
| tev1:4b-q4_K_M | s1 | person_then_stop | 5576.7 | 1879.4 | 14.23 | 84.29 | 12655 | 8874 | 148292 | 73.8 | 13.3 |
| tev1:4b-q4_K_M | s1 | topics_nodes_battery | 5575.0 | 1879.4 | 14.17 | 86.61 | 13899 | 10118 | 203905 | 73.7 | 15.7 |
| tev1:4b-q4_K_M | s1 | battery_and_look | 5574.5 | 1879.4 | 13.97 | 85.74 | 12597 | 8816 | 191743 | 73.9 | 17.3 |
| tev1:4b-q4_K_M | s1 | battery_then_forward | 5570.3 | 1879.4 | 14.63 | 85.33 | 13563 | 9782 | 238073 | 74.4 | 19.7 |
| tev1:4b-q4_K_M | s1 | go_then_right | 5577.9 | 1879.4 | 14.75 | 90.74 | 13905 | 10124 | 253580 | 73.8 | 19.3 |
| tev1:4b-q4_K_M | s1 | left_then_right | 5577.5 | 1879.4 | 13.90 | 89.73 | 13741 | 9960 | 219406 | 74.3 | 17.7 |
| tev1:4b-q4_K_M | s1 | look_backpack_left | 5575.1 | 1879.4 | 14.29 | 87.51 | 13158 | 9377 | 265254 | 74.0 | 22.0 |
| tev1:4b-q4_K_M | s1 | look_then_person | 5563.3 | 1879.4 | 13.84 | 82.55 | 12853 | 9072 | 161783 | 72.6 | 14.7 |
| tev1:4b-q4_K_M | s1 | person_then_stop | 5576.8 | 1879.4 | 13.98 | 87.32 | 13106 | 9325 | 185050 | 74.0 | 15.7 |
| tev1:4b-q4_K_M | s1 | topics_nodes_battery | 5576.7 | 1879.4 | 13.88 | 88.97 | 13192 | 9411 | 268114 | 74.2 | 22.0 |


Energy is `mean VDD_IN power x decision time` (the plan without loading the model; a failed request has no energy): an estimate for the whole board, not for Ollama alone. With the 1 s sampling, requests shorter than about 2 s are averaged over one or two samples.
