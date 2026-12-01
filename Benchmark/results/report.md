# Benchmark report

51 run(s).

## Runs

| run | backend | model | digest | ollama | tools | order | sets | selection only | deterministic | ollama options | n | completed | tegrastats | note |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 20261021-103759_s1_d1-latest | s1 | d1:latest | 8c2d9ddae441 | 0.40.6 | 042895ddb003721a | shuffle | 5 | False | True | {} | 10 | True | recording | batch=20261021-103733 run=simple__sweep |
| 20261022-072459_s1_d1-latest | s1 | d1:latest | 8c2d9ddae441 | 0.40.6 | 042895ddb003721a | shuffle | 5 | False | True | {} | 10 | True | recording | batch=20261022-072432 run=medium__sweep |
| 20261022-075246_s1_d1-latest | s1 | d1:latest | 8c2d9ddae441 | 0.40.6 | 042895ddb003721a | shuffle | 5 | False | True | {} | 10 | True | recording | batch=20261022-075230 run=hard__sweep |
| 20261022-093238_s1_tev1-0.8b | s1 | tev1:0.8b | abc31fdb0bf5 | 0.40.6 | 042895ddb003721a | shuffle | 5 | False | True | {} | 10 | True | recording | batch=20261022-093212 run=simple__sweep |
| 20261022-094454_s1_tev1-0.8b | s1 | tev1:0.8b | abc31fdb0bf5 | 0.40.6 | 042895ddb003721a | shuffle | 5 | False | True | {} | 10 | True | recording | batch=20261022-094223 run=medium__sweep |
| 20261022-095228_s1_tev1-0.8b | s1 | tev1:0.8b | abc31fdb0bf5 | 0.40.6 | 042895ddb003721a | shuffle | 5 | False | True | {} | 10 | True | recording | batch=20261022-095217 run=hard__sweep |
| 20261022-103201_s1_d1-omni-latest | s1 | d1-omni:latest | 1ba59f63e836 | 0.40.6 | 042895ddb003721a | shuffle | 5 | False | True | {} | 10 | True | recording | batch=20261022-103150 run=simple__sweep |
| 20261026-083220_s1_d1-omni-latest | s1 | d1-omni:latest | 1ba59f63e836 | 0.40.6 | 042895ddb003721a | shuffle | 4 | False |  | {} | 10 | True | recording | batch=20261026-081553 run=ext__sweep |
| 20261026-082716_s1_d1-omni-latest | s1 | d1-omni:latest | 1ba59f63e836 | 0.40.6 | 042895ddb003721a | shuffle | 5 | False |  | {} | 10 | True | recording | batch=20261026-081553 run=hard__sweep |
| 20261026-082205_s1_d1-omni-latest | s1 | d1-omni:latest | 1ba59f63e836 | 0.40.6 | 042895ddb003721a | shuffle | 5 | False |  | {} | 10 | True | recording | batch=20261026-081553 run=medium__sweep |
| 20261026-081623_s1_d1-omni-latest | s1 | d1-omni:latest | 1ba59f63e836 | 0.40.6 | 042895ddb003721a | shuffle | 5 | False | True | {} | 10 | True | recording | batch=20261026-081553 run=simple__sweep |
| 20261026-104033_s1_tev1-4b-q4_K_M | s1 | tev1:4b-q4_K_M | 608e3a13eec3 | 0.40.6 | 042895ddb003721a | shuffle | 5 | False |  | {} | 10 | True | recording | batch=20261026-101749 run=hard__sweep |
| 20261026-103234_s1_tev1-4b-q4_K_M | s1 | tev1:4b-q4_K_M | 608e3a13eec3 | 0.40.6 | 042895ddb003721a | shuffle | 5 | False |  | {} | 10 | True | recording | batch=20261026-101749 run=medium__sweep |
| 20261026-101819_s1_tev1-4b-q4_K_M | s1 | tev1:4b-q4_K_M | 608e3a13eec3 | 0.40.6 | 042895ddb003721a | shuffle | 5 | False | True | {} | 10 | True | recording | batch=20261026-101749 run=simple__sweep |
| 20261027-081956_s1_tev1-4b-q4_K_M | s1 | tev1:4b-q4_K_M | 608e3a13eec3 | 0.40.6 | 042895ddb003721a | shuffle | 4 | False | True | {} | 10 | True | recording | batch=20261027-081935 run=ext__sweep |
| 20261027-115542_s1_d1-3b | s1 | d1:3b | 8c2d9ddae441 | 0.40.6 | 042895ddb003721a | shuffle | 4 | False | None | {} | 10 | True | recording | batch=final_runs_d1-3b run=ext__sweep |
| 20261028-092236_s1_d1-omni-600m-bf16 | s1 | d1-omni:600m-bf16 | c1e95fce6627 | 0.40.6 | 042895ddb003721a | shuffle | 4 | False |  | {} | 10 | True | recording | batch=final_runs_d1-omni-600m-bf16 run=ext__sweep |
| 20261028-091727_s1_d1-omni-600m-bf16 | s1 | d1-omni:600m-bf16 | c1e95fce6627 | 0.40.6 | 042895ddb003721a | shuffle | 5 | False |  | {} | 10 | True | recording | batch=final_runs_d1-omni-600m-bf16 run=hard__sweep |
| 20261028-091206_s1_d1-omni-600m-bf16 | s1 | d1-omni:600m-bf16 | c1e95fce6627 | 0.40.6 | 042895ddb003721a | shuffle | 5 | False |  | {} | 10 | True | recording | batch=final_runs_d1-omni-600m-bf16 run=medium__sweep |
| 20261028-090613_s1_d1-omni-600m-bf16 | s1 | d1-omni:600m-bf16 | c1e95fce6627 | 0.40.6 | 042895ddb003721a | shuffle | 5 | False | True | {} | 10 | True | recording | batch=final_runs_d1-omni-600m-bf16 run=simple__sweep |
| 20261103-092809_llm_lfm2.5-thinking-1.2b-bf16 | llm | lfm2.5-thinking:1.2b-bf16 | 7a6bd9bb72a7 | 0.40.6 | 042895ddb003721a | shuffle | 4 | True |  | {"num_ctx": 8192} | 2 | True | recording | batch=final_runs_ext_lfm2.5-thinking-1.2b-bf16 run=ext__sweep |
| 20261103-115801_llm_nemotron-3-nano-4b-q4_K_M | llm | nemotron-3-nano:4b-q4_K_M | 6cc467f05439 | 0.40.6 | 042895ddb003721a | shuffle | 4 | True |  | {"num_ctx": 8192} | 2 | True | recording | batch=final_runs_ext_nemotron-3-nano-4b-q4_K_M run=ext__sweep |
| 20261103-101700_llm_qwen3.5-0.8b-bf16 | llm | qwen3.5:0.8b-bf16 | 53aad6f8ef31 | 0.40.6 | 042895ddb003721a | shuffle | 4 | True |  | {"num_ctx": 8192} | 2 | True | recording | batch=final_runs_ext_qwen3.5-0.8b-bf16 run=ext__sweep |
| 20261103-105948_llm_qwen3.5-2b-q8_0 | llm | qwen3.5:2b-q8_0 | 0689d44085e0 | 0.40.6 | 042895ddb003721a | shuffle | 4 | True |  | {"num_ctx": 8192} | 2 | True | recording | batch=final_runs_ext_qwen3.5-2b-q8_0 run=ext__sweep |
| 20261029-084616_llm_granite4-350m | llm | granite4:350m | 5eee845b49c4 | 0.40.6 | 042895ddb003721a | shuffle | 4 | True |  | {"num_ctx": 8192} | 10 | True | recording | batch=final_runs_granite4-350m run=ext__sweep |
| 20261029-083953_llm_granite4-350m | llm | granite4:350m | 5eee845b49c4 | 0.40.6 | 042895ddb003721a | shuffle | 5 | True |  | {"num_ctx": 8192} | 10 | True | recording | batch=final_runs_granite4-350m run=hard__sweep |
| 20261029-083334_llm_granite4-350m | llm | granite4:350m | 5eee845b49c4 | 0.40.6 | 042895ddb003721a | shuffle | 5 | True | True | {"num_ctx": 8192} | 10 | True | recording | batch=final_runs_granite4-350m run=medium__sweep |
| 20261029-105822_llm_granite4-3b | llm | granite4:3b | 89962fcc7523 | 0.40.6 | 042895ddb003721a | shuffle | 4 | True |  | {"num_ctx": 8192} | 10 | True | recording | batch=final_runs_granite4-3b run=ext__sweep |
| 20261029-104500_llm_granite4-3b | llm | granite4:3b | 89962fcc7523 | 0.40.6 | 042895ddb003721a | shuffle | 5 | True |  | {"num_ctx": 8192} | 10 | True | recording | batch=final_runs_granite4-3b run=hard__sweep |
| 20261029-102939_llm_granite4-3b | llm | granite4:3b | 89962fcc7523 | 0.40.6 | 042895ddb003721a | shuffle | 5 | True |  | {"num_ctx": 8192} | 10 | True | recording | batch=final_runs_granite4-3b run=medium__sweep |
| 20261029-101825_llm_granite4-3b | llm | granite4:3b | 89962fcc7523 | 0.40.6 | 042895ddb003721a | shuffle | 5 | True | True | {"num_ctx": 8192} | 10 | True | recording | batch=final_runs_granite4-3b run=simple__sweep |
| 20261029-205841_llm_lfm2.5-thinking-1.2b-bf16 | llm | lfm2.5-thinking:1.2b-bf16 | 7a6bd9bb72a7 | 0.40.6 | 042895ddb003721a | shuffle | 5 | True |  | {"num_ctx": 8192} | 10 | True | recording | batch=final_runs_lfm2.5-thinking-1.2b-bf16 run=hard__sweep |
| 20261029-203610_llm_lfm2.5-thinking-1.2b-bf16 | llm | lfm2.5-thinking:1.2b-bf16 | 7a6bd9bb72a7 | 0.40.6 | 042895ddb003721a | shuffle | 5 | True |  | {"num_ctx": 8192} | 10 | True | recording | batch=final_runs_lfm2.5-thinking-1.2b-bf16 run=medium__sweep |
| 20261029-200635_llm_lfm2.5-thinking-1.2b-bf16 | llm | lfm2.5-thinking:1.2b-bf16 | 7a6bd9bb72a7 | 0.40.6 | 042895ddb003721a | shuffle | 5 | True | None | {"num_ctx": 8192} | 10 | True | recording | batch=final_runs_lfm2.5-thinking-1.2b-bf16 run=simple__sweep |
| 20261029-192727_llm_nemotron-3-nano-4b-q4_K_M | llm | nemotron-3-nano:4b-q4_K_M | 6cc467f05439 | 0.40.6 | 042895ddb003721a | shuffle | 5 | True |  | {"num_ctx": 8192} | 10 | True | recording | batch=final_runs_nemotron-3-nano-4b-q4_K_M run=hard__sweep |
| 20261029-190102_llm_nemotron-3-nano-4b-q4_K_M | llm | nemotron-3-nano:4b-q4_K_M | 6cc467f05439 | 0.40.6 | 042895ddb003721a | shuffle | 5 | True |  | {"num_ctx": 8192} | 10 | True | recording | batch=final_runs_nemotron-3-nano-4b-q4_K_M run=medium__sweep |
| 20261029-184045_llm_nemotron-3-nano-4b-q4_K_M | llm | nemotron-3-nano:4b-q4_K_M | 6cc467f05439 | 0.40.6 | 042895ddb003721a | shuffle | 5 | True | None | {"num_ctx": 8192} | 10 | True | recording | batch=final_runs_nemotron-3-nano-4b-q4_K_M run=simple__sweep |
| 20261029-144333_llm_qwen3.5-0.8b-bf16 | llm | qwen3.5:0.8b-bf16 | 53aad6f8ef31 | 0.40.6 | 042895ddb003721a | shuffle | 5 | True |  | {"num_ctx": 8192} | 10 | True | recording | batch=final_runs_qwen3.5-0.8b-bf16 run=hard__sweep |
| 20261029-142214_llm_qwen3.5-0.8b-bf16 | llm | qwen3.5:0.8b-bf16 | 53aad6f8ef31 | 0.40.6 | 042895ddb003721a | shuffle | 5 | True |  | {"num_ctx": 8192} | 10 | True | recording | batch=final_runs_qwen3.5-0.8b-bf16 run=medium__sweep |
| 20261029-141022_llm_qwen3.5-0.8b-bf16 | llm | qwen3.5:0.8b-bf16 | 53aad6f8ef31 | 0.40.6 | 042895ddb003721a | shuffle | 5 | True | True | {"num_ctx": 8192} | 10 | True | recording | batch=final_runs_qwen3.5-0.8b-bf16 run=simple__sweep |
| 20261029-154144_llm_qwen3.5-2b-q8_0 | llm | qwen3.5:2b-q8_0 | 0689d44085e0 | 0.40.6 | 042895ddb003721a | shuffle | 5 | True |  | {"num_ctx": 8192} | 10 | True | recording | batch=final_runs_qwen3.5-2b-q8_0 run=hard__sweep |
| 20261029-151739_llm_qwen3.5-2b-q8_0 | llm | qwen3.5:2b-q8_0 | 0689d44085e0 | 0.40.6 | 042895ddb003721a | shuffle | 5 | True |  | {"num_ctx": 8192} | 10 | True | recording | batch=final_runs_qwen3.5-2b-q8_0 run=medium__sweep |
| 20261029-150347_llm_qwen3.5-2b-q8_0 | llm | qwen3.5:2b-q8_0 | 0689d44085e0 | 0.40.6 | 042895ddb003721a | shuffle | 5 | True | True | {"num_ctx": 8192} | 10 | True | recording | batch=final_runs_qwen3.5-2b-q8_0 run=simple__sweep |
| 20261029-174804_llm_qwen3.5-4b-q4_K_M | llm | qwen3.5:4b-q4_K_M | d8b0f5e9760c | 0.40.6 | 042895ddb003721a | shuffle | 5 | True |  | {"num_ctx": 8192} | 10 | True | recording | batch=final_runs_qwen3.5-4b-q4_K_M run=hard__sweep |
| 20261029-165855_llm_qwen3.5-4b-q4_K_M | llm | qwen3.5:4b-q4_K_M | d8b0f5e9760c | 0.40.6 | 042895ddb003721a | shuffle | 5 | True |  | {"num_ctx": 8192} | 10 | True | recording | batch=final_runs_qwen3.5-4b-q4_K_M run=medium__sweep |
| 20261029-161048_llm_qwen3.5-4b-q4_K_M | llm | qwen3.5:4b-q4_K_M | d8b0f5e9760c | 0.40.6 | 042895ddb003721a | shuffle | 5 | True | None | {"num_ctx": 8192} | 10 | True | recording | batch=final_runs_qwen3.5-4b-q4_K_M run=simple__sweep |
| 20261103-083252_llm_granite4-350m | llm | granite4:350m | 5eee845b49c4 | 0.40.6 | 042895ddb003721a | shuffle | 5 | True | True | {"num_ctx": 8192} | 10 | True | recording | batch=final_runs_retry_granite4-350m run=simple__sweep |
| 20261027-133406_s1_tev1-0.8b-bf16 | s1 | tev1:0.8b-bf16 | e3e061c8b4e6 | 0.40.6 | 042895ddb003721a | shuffle | 4 | False | True | {} | 10 | True | recording | batch=final_runs_tev1-0.8b-bf16 run=ext__sweep |
| 20261028-085808_s1_tev1-0.8b-bf16 | s1 | tev1:0.8b-bf16 | e3e061c8b4e6 | 0.40.6 | 042895ddb003721a | shuffle | 5 | False |  | {} | 10 | True | recording | batch=final_runs_tev1-0.8b-bf16 run=hard__sweep |
| 20261028-085227_s1_tev1-0.8b-bf16 | s1 | tev1:0.8b-bf16 | e3e061c8b4e6 | 0.40.6 | 042895ddb003721a | shuffle | 5 | False |  | {} | 10 | True | recording | batch=final_runs_tev1-0.8b-bf16 run=medium__sweep |
| 20261028-084618_s1_tev1-0.8b-bf16 | s1 | tev1:0.8b-bf16 | e3e061c8b4e6 | 0.40.6 | 042895ddb003721a | shuffle | 5 | False |  | {} | 10 | True | recording | batch=final_runs_tev1-0.8b-bf16 run=simple__sweep |

## Sweep over the number of tools

| model | backend | tool_order | tool_set | tools_count | n | failed | configurations | distractor_seeds | pass_percentage | pass_ci95_low | pass_ci95_high | pass_seed_min | pass_seed_max | args_via_alias | p_accepted_mean | margin_mean | selection_s_mean | selection_input_tokens_mean | ctx_fill_max | energy_mj_per_request |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| d1-omni:600m-bf16 | s1 | shuffle | L1 | 5 | 20 | 0 | 18 | 0 | 15.00 | 5.24 | 36.04 |  |  | 0 | 0.133 | -0.573 | 0.145 | 211.0 | 0.013 | 962 |
| d1-omni:600m-bf16 | s1 | shuffle | L1 | 6 | 10 | 0 | 10 | 0 | 100.00 | 72.25 | 100.00 |  |  | 0 | 0.939 | 0.898 | 0.161 | 229.0 |  | 743 |
| d1-omni:600m-bf16 | s1 | shuffle | L1 | 10 | 180 | 0 | 180 | 0 | 80.56 | 74.16 | 85.67 |  |  | 0 | 0.755 | 0.566 | 0.180 | 307.4 | 0.019 | 847 |
| d1-omni:600m-bf16 | s1 | shuffle | L2 | 10 | 30 | 0 | 30 | 0 | 33.33 | 19.23 | 51.22 |  |  | 0 | 0.407 | 0.007 | 0.170 | 307.3 | 0.019 | 1004 |
| d1-omni:600m-bf16 | s1 | shuffle | L3 | 18 | 210 | 0 | 210 | 0 | 72.38 | 65.97 | 77.99 |  |  | 0 | 0.657 | 0.402 | 0.216 | 501.4 | 0.031 | 1046 |
| d1-omni:600m-bf16 | s1 | shuffle | L4 | 25 | 210 | 0 | 210 | 0 | 70.00 | 63.49 | 75.79 |  |  | 0 | 0.596 | 0.334 | 0.289 | 676.4 | 0.041 | 1503 |
| d1-omni:600m-bf16 | s1 | shuffle | all | 36 | 210 | 0 | 210 | 0 | 70.00 | 63.49 | 75.79 |  |  | 0 | 0.545 | 0.284 | 0.313 | 919.4 | 0.056 | 1639 |
| d1-omni:latest | s1 | shuffle | L1 | 5 | 20 | 0 | 18 | 0 | 15.00 | 5.24 | 36.04 |  |  | 0 | 0.124 | -0.582 | 0.132 | 211.0 | 0.013 | 956 |
| d1-omni:latest | s1 | shuffle | L1 | 6 | 20 | 0 | 10 | 0 | 100.00 | 83.89 | 100.00 |  |  | 0 | 0.937 | 0.895 | 0.137 | 229.0 |  | 1083 |
| d1-omni:latest | s1 | shuffle | L1 | 10 | 180 | 0 | 180 | 0 | 80.56 | 74.16 | 85.67 |  |  | 0 | 0.753 | 0.563 | 0.159 | 307.4 | 0.019 | 1154 |
| d1-omni:latest | s1 | shuffle | L2 | 10 | 40 | 0 | 30 | 0 | 50.00 | 35.20 | 64.80 |  |  | 0 | 0.548 | 0.247 | 0.164 | 307.5 | 0.019 | 1174 |
| d1-omni:latest | s1 | shuffle | L3 | 18 | 220 | 0 | 210 | 0 | 73.18 | 66.97 | 78.60 |  |  | 0 | 0.670 | 0.427 | 0.217 | 501.4 | 0.031 | 1562 |
| d1-omni:latest | s1 | shuffle | L4 | 25 | 220 | 0 | 210 | 0 | 71.36 | 65.06 | 76.93 |  |  | 0 | 0.612 | 0.362 | 0.278 | 676.4 | 0.041 | 2094 |
| d1-omni:latest | s1 | shuffle | all | 36 | 220 | 0 | 210 | 0 | 71.82 | 65.54 | 77.35 |  |  | 0 | 0.558 | 0.307 | 0.366 | 919.4 | 0.056 | 2870 |
| d1:3b | s1 | shuffle | L1 | 10 | 180 | 0 | 180 | 0 | 94.44 | 90.08 | 96.95 |  |  | 0 | 0.880 | 0.796 | 1.042 | 357.9 |  | 6561 |
| d1:3b | s1 | shuffle | L3 | 18 | 180 | 0 | 180 | 0 | 95.56 | 91.48 | 97.73 |  |  | 0 | 0.865 | 0.776 | 1.844 | 570.9 |  | 12263 |
| d1:3b | s1 | shuffle | L4 | 25 | 180 | 0 | 180 | 0 | 94.44 | 90.08 | 96.95 |  |  | 0 | 0.853 | 0.771 | 2.970 | 1304.9 |  | 25396 |
| d1:3b | s1 | shuffle | all | 36 | 180 | 0 | 180 | 0 | 92.78 | 88.04 | 95.73 |  |  | 0 | 0.878 | 0.787 | 4.129 | 1775.9 |  | 37383 |
| d1:latest | s1 | shuffle | L1 | 5 | 20 | 0 | 18 | 0 | 70.00 | 48.10 | 85.45 |  |  | 0 | 0.526 | 0.159 | 0.651 | 278.5 | 0.017 | 6813 |
| d1:latest | s1 | shuffle | L1 | 6 | 10 | 0 | 10 | 0 | 100.00 | 72.25 | 100.00 |  |  | 0 | 0.911 | 0.843 | 0.960 | 295.0 |  | 10691 |
| d1:latest | s1 | shuffle | L2 | 10 | 30 | 0 | 30 | 0 | 73.33 | 55.55 | 85.82 |  |  | 0 | 0.653 | 0.392 | 0.851 | 358.0 | 0.022 | 8825 |
| d1:latest | s1 | shuffle | L3 | 18 | 30 | 0 | 30 | 0 | 66.67 | 48.78 | 80.77 |  |  | 0 | 0.608 | 0.313 | 1.461 | 571.0 | 0.035 | 18044 |
| d1:latest | s1 | shuffle | L4 | 25 | 30 | 0 | 30 | 0 | 66.67 | 48.78 | 80.77 |  |  | 0 | 0.564 | 0.258 | 2.953 | 1305.0 | 0.080 | 39450 |
| d1:latest | s1 | shuffle | all | 36 | 30 | 0 | 30 | 0 | 66.67 | 48.78 | 80.77 |  |  | 0 | 0.558 | 0.187 | 4.024 | 1776.0 | 0.108 | 53523 |
| granite4:350m | llm | shuffle | L1 | 5 | 20 | 0 | 18 | 0 | 90.00 | 69.90 | 97.21 |  |  | 0 |  |  | 1.000 | 787.0 | 0.096 | 8082 |
| granite4:350m | llm | shuffle | L1 | 6 | 10 | 0 | 10 | 0 | 100.00 | 72.25 | 100.00 |  |  | 0 |  |  | 0.787 | 829.0 | 0.101 | 6924 |
| granite4:350m | llm | shuffle | L1 | 10 | 176 | 4 | 176 | 0 | 80.68 | 74.22 | 85.83 |  |  | 0 |  |  | 0.961 | 995.5 | 0.122 | 7740 |
| granite4:350m | llm | shuffle | L2 | 10 | 30 | 0 | 30 | 0 | 66.67 | 48.78 | 80.77 |  |  | 0 |  |  | 1.064 | 995.3 | 0.122 | 9999 |
| granite4:350m | llm | shuffle | L3 | 18 | 208 | 2 | 208 | 0 | 80.29 | 74.35 | 85.12 |  |  | 0 |  |  | 1.484 | 1616.4 | 0.198 | 10021 |
| granite4:350m | llm | shuffle | L4 | 25 | 204 | 6 | 204 | 0 | 80.88 | 74.94 | 85.69 |  |  | 0 |  |  | 1.758 | 3257.4 | 0.398 | 14761 |
| granite4:350m | llm | shuffle | all | 36 | 204 | 6 | 204 | 0 | 78.92 | 72.82 | 83.96 |  |  | 0 |  |  | 2.115 | 4422.4 | 0.540 | 18861 |
| granite4:3b | llm | shuffle | L1 | 5 | 15 | 5 | 14 | 0 | 53.33 | 30.12 | 75.19 |  |  | 0 |  |  | 11.366 | 787.0 | 0.096 | 42344 |
| granite4:3b | llm | shuffle | L1 | 6 | 10 | 0 | 10 | 0 | 100.00 | 72.25 | 100.00 |  |  | 0 |  |  | 2.405 | 829.0 | 0.101 | 24062 |
| granite4:3b | llm | shuffle | L1 | 10 | 155 | 25 | 155 | 0 | 100.00 | 97.58 | 100.00 |  |  | 0 |  |  | 8.260 | 995.4 | 0.122 | 30737 |
| granite4:3b | llm | shuffle | L2 | 10 | 30 | 0 | 30 | 0 | 66.67 | 48.78 | 80.77 |  |  | 0 |  |  | 6.539 | 995.3 | 0.122 | 42834 |
| granite4:3b | llm | shuffle | L3 | 18 | 180 | 30 | 180 | 0 | 95.00 | 90.77 | 97.35 |  |  | 0 |  |  | 7.958 | 1616.4 | 0.198 | 45203 |
| granite4:3b | llm | shuffle | L4 | 25 | 185 | 25 | 185 | 0 | 94.05 | 89.67 | 96.65 |  |  | 0 |  |  | 9.758 | 3257.4 | 0.398 | 87485 |
| granite4:3b | llm | shuffle | all | 36 | 185 | 25 | 185 | 0 | 91.35 | 86.41 | 94.61 |  |  | 0 |  |  | 13.849 | 4422.4 | 0.540 | 121254 |
| lfm2.5-thinking:1.2b-bf16 | llm | shuffle | L1 | 5 | 19 | 1 | 17 | 0 | 5.26 | 0.94 | 24.64 |  |  | 0 |  |  | 32.239 | 803.7 | 0.098 | 555009 |
| lfm2.5-thinking:1.2b-bf16 | llm | shuffle | L1 | 6 | 7 | 3 | 7 | 0 | 28.57 | 8.22 | 64.11 |  |  | 0 |  |  | 56.928 | 848.7 | 0.104 | 865838 |
| lfm2.5-thinking:1.2b-bf16 | llm | shuffle | L1 | 10 | 35 | 1 | 35 | 0 | 77.14 | 60.98 | 87.93 |  |  | 0 |  |  | 15.425 | 1027.8 | 0.126 | 250690 |
| lfm2.5-thinking:1.2b-bf16 | llm | shuffle | L2 | 10 | 29 | 1 | 29 | 0 | 48.28 | 31.39 | 65.57 |  |  | 0 |  |  | 23.679 | 1027.7 | 0.126 | 410468 |
| lfm2.5-thinking:1.2b-bf16 | llm | shuffle | L3 | 18 | 66 | 0 | 66 | 0 | 80.30 | 69.16 | 88.11 |  |  | 0 |  |  | 13.643 | 1760.1 | 0.215 | 245611 |
| lfm2.5-thinking:1.2b-bf16 | llm | shuffle | L4 | 25 | 64 | 2 | 64 | 0 | 85.94 | 75.38 | 92.42 |  |  | 0 |  |  | 13.315 | 3861.2 | 0.472 | 232616 |
| lfm2.5-thinking:1.2b-bf16 | llm | shuffle | all | 36 | 63 | 3 | 63 | 0 | 80.95 | 69.59 | 88.75 |  |  | 0 |  |  | 14.880 | 5219.2 | 0.637 | 268251 |
| nemotron-3-nano:4b-q4_K_M | llm | shuffle | L1 | 5 | 13 | 7 | 13 | 0 | 53.85 | 29.14 | 76.79 |  |  | 0 |  |  | 36.694 | 1239.0 | 0.151 | 308657 |
| nemotron-3-nano:4b-q4_K_M | llm | shuffle | L1 | 6 | 8 | 2 | 8 | 0 | 100.00 | 67.56 | 100.00 |  |  | 0 |  |  | 9.775 | 1291.0 | 0.158 | 74681 |
| nemotron-3-nano:4b-q4_K_M | llm | shuffle | L1 | 10 | 31 | 5 | 31 | 0 | 87.10 | 71.15 | 94.87 |  |  | 0 |  |  | 16.324 | 1491.5 | 0.182 | 93861 |
| nemotron-3-nano:4b-q4_K_M | llm | shuffle | L2 | 10 | 14 | 16 | 14 | 0 | 71.43 | 45.35 | 88.28 |  |  | 0 |  |  | 26.700 | 1491.3 | 0.182 | 115507 |
| nemotron-3-nano:4b-q4_K_M | llm | shuffle | L3 | 18 | 51 | 15 | 51 | 0 | 82.35 | 69.75 | 90.43 |  |  | 0 |  |  | 20.697 | 2473.4 | 0.302 | 146407 |
| nemotron-3-nano:4b-q4_K_M | llm | shuffle | L4 | 25 | 48 | 18 | 48 | 0 | 81.25 | 68.06 | 89.81 |  |  | 0 |  |  | 24.544 | 5157.5 | 0.630 | 243934 |
| nemotron-3-nano:4b-q4_K_M | llm | shuffle | all | 36 | 48 | 18 | 48 | 0 | 83.33 | 70.42 | 91.30 |  |  | 0 |  |  | 30.970 | 6946.5 | 0.848 | 322754 |
| qwen3.5:0.8b-bf16 | llm | shuffle | L1 | 5 | 19 | 1 | 17 | 0 | 68.42 | 46.01 | 84.64 |  |  | 0 |  |  | 15.143 | 982.0 | 0.120 | 203394 |
| qwen3.5:0.8b-bf16 | llm | shuffle | L1 | 6 | 9 | 1 | 9 | 0 | 100.00 | 70.08 | 100.00 |  |  | 0 |  |  | 4.130 | 1034.0 | 0.126 | 51201 |
| qwen3.5:0.8b-bf16 | llm | shuffle | L1 | 10 | 34 | 2 | 34 | 0 | 91.18 | 77.04 | 96.95 |  |  | 0 |  |  | 11.715 | 1241.5 | 0.152 | 113734 |
| qwen3.5:0.8b-bf16 | llm | shuffle | L2 | 10 | 29 | 1 | 29 | 0 | 68.97 | 50.77 | 82.72 |  |  | 0 |  |  | 12.891 | 1241.3 | 0.152 | 155987 |
| qwen3.5:0.8b-bf16 | llm | shuffle | L3 | 18 | 62 | 4 | 62 | 0 | 74.19 | 62.12 | 83.45 |  |  | 0 |  |  | 10.741 | 1998.4 | 0.244 | 138819 |
| qwen3.5:0.8b-bf16 | llm | shuffle | L4 | 25 | 63 | 3 | 63 | 0 | 77.78 | 66.09 | 86.28 |  |  | 0 |  |  | 11.040 | 3896.4 | 0.476 | 150607 |
| qwen3.5:0.8b-bf16 | llm | shuffle | all | 36 | 63 | 3 | 63 | 0 | 74.60 | 62.66 | 83.72 |  |  | 0 |  |  | 12.201 | 5296.4 | 0.647 | 149823 |
| qwen3.5:2b-q8_0 | llm | shuffle | L1 | 5 | 18 | 2 | 17 | 0 | 44.44 | 24.56 | 66.28 |  |  | 0 |  |  | 14.950 | 982.0 | 0.120 | 173635 |
| qwen3.5:2b-q8_0 | llm | shuffle | L1 | 6 | 10 | 0 | 10 | 0 | 100.00 | 72.25 | 100.00 |  |  | 0 |  |  | 9.038 | 1034.0 | 0.126 | 56182 |
| qwen3.5:2b-q8_0 | llm | shuffle | L1 | 10 | 30 | 6 | 30 | 0 | 96.67 | 83.33 | 99.41 |  |  | 0 |  |  | 13.946 | 1241.6 | 0.152 | 84408 |
| qwen3.5:2b-q8_0 | llm | shuffle | L2 | 10 | 26 | 4 | 26 | 0 | 73.08 | 53.92 | 86.30 |  |  | 0 |  |  | 13.676 | 1241.3 | 0.152 | 152754 |
| qwen3.5:2b-q8_0 | llm | shuffle | L3 | 18 | 58 | 8 | 58 | 0 | 81.03 | 69.15 | 89.07 |  |  | 0 |  |  | 17.309 | 1998.4 | 0.244 | 133439 |
| qwen3.5:2b-q8_0 | llm | shuffle | L4 | 25 | 58 | 8 | 58 | 0 | 84.48 | 73.07 | 91.62 |  |  | 0 |  |  | 19.238 | 3896.3 | 0.476 | 170321 |
| qwen3.5:2b-q8_0 | llm | shuffle | all | 36 | 54 | 12 | 54 | 0 | 88.89 | 77.81 | 94.81 |  |  | 0 |  |  | 19.367 | 5296.4 | 0.647 | 182284 |
| qwen3.5:4b-q4_K_M | llm | shuffle | L1 | 5 | 0 | 20 | 0 | 0 |  |  |  |  |  | 0 |  |  |  |  |  |  |
| qwen3.5:4b-q4_K_M | llm | shuffle | L1 | 6 | 0 | 10 | 0 | 0 |  |  |  |  |  | 0 |  |  |  |  |  |  |
| qwen3.5:4b-q4_K_M | llm | shuffle | L2 | 10 | 0 | 30 | 0 | 0 |  |  |  |  |  | 0 |  |  |  |  |  |  |
| qwen3.5:4b-q4_K_M | llm | shuffle | L3 | 18 | 2 | 28 | 2 | 0 | 100.00 | 34.24 | 100.00 |  |  | 0 |  |  | 37.055 | 1999.0 | 0.244 | 199575 |
| qwen3.5:4b-q4_K_M | llm | shuffle | L4 | 25 | 0 | 30 | 0 | 0 |  |  |  |  |  | 0 |  |  |  |  |  |  |
| qwen3.5:4b-q4_K_M | llm | shuffle | all | 36 | 1 | 29 | 1 | 0 | 100.00 | 20.65 | 100.00 |  |  | 0 |  |  | 14.532 | 5297.0 | 0.647 | 233955 |
| tev1:0.8b | s1 | shuffle | L1 | 5 | 20 | 0 | 18 | 0 | 40.00 | 21.88 | 61.34 |  |  | 0 | 0.406 | -0.133 | 0.361 | 424.0 | 0.052 | 4973 |
| tev1:0.8b | s1 | shuffle | L1 | 6 | 10 | 0 | 10 | 0 | 100.00 | 72.25 | 100.00 |  |  | 0 | 0.923 | 0.852 | 0.383 | 458.0 |  | 4140 |
| tev1:0.8b | s1 | shuffle | L2 | 10 | 30 | 0 | 30 | 0 | 83.33 | 66.44 | 92.66 |  |  | 0 | 0.759 | 0.598 | 0.475 | 593.3 | 0.072 | 5755 |
| tev1:0.8b | s1 | shuffle | L3 | 18 | 30 | 0 | 30 | 0 | 96.67 | 83.33 | 99.41 |  |  | 0 | 0.798 | 0.641 | 0.700 | 953.3 | 0.116 | 8691 |
| tev1:0.8b | s1 | shuffle | L4 | 25 | 30 | 0 | 30 | 0 | 83.33 | 66.44 | 92.66 |  |  | 0 | 0.668 | 0.485 | 1.204 | 1732.3 | 0.211 | 16637 |
| tev1:0.8b | s1 | shuffle | all | 36 | 30 | 0 | 30 | 0 | 56.67 | 39.20 | 72.62 |  |  | 0 | 0.466 | 0.217 | 1.609 | 2408.3 | 0.294 | 26056 |
| tev1:0.8b-bf16 | s1 | shuffle | L1 | 5 | 20 | 0 | 18 | 0 | 35.00 | 18.12 | 56.71 |  |  | 0 | 0.406 | -0.137 | 0.346 | 424.0 | 0.052 | 2698 |
| tev1:0.8b-bf16 | s1 | shuffle | L1 | 6 | 10 | 0 | 10 | 0 | 100.00 | 72.25 | 100.00 |  |  | 0 | 0.931 | 0.867 | 0.369 | 458.0 |  | 2660 |
| tev1:0.8b-bf16 | s1 | shuffle | L1 | 10 | 180 | 0 | 180 | 0 | 95.56 | 91.48 | 97.73 |  |  | 0 | 0.858 | 0.754 | 0.447 | 593.4 |  | 4000 |
| tev1:0.8b-bf16 | s1 | shuffle | L2 | 10 | 30 | 0 | 30 | 0 | 83.33 | 66.44 | 92.66 |  |  | 0 | 0.758 | 0.595 | 0.474 | 593.3 | 0.072 | 3966 |
| tev1:0.8b-bf16 | s1 | shuffle | L3 | 18 | 210 | 0 | 210 | 0 | 95.24 | 91.46 | 97.39 |  |  | 0 | 0.875 | 0.781 | 0.627 | 953.4 | 0.116 | 5925 |
| tev1:0.8b-bf16 | s1 | shuffle | L4 | 25 | 210 | 0 | 210 | 0 | 94.76 | 90.87 | 97.05 |  |  | 0 | 0.818 | 0.731 | 1.033 | 1732.4 | 0.211 | 10680 |
| tev1:0.8b-bf16 | s1 | shuffle | all | 36 | 210 | 0 | 210 | 0 | 64.29 | 57.60 | 70.46 |  |  | 0 | 0.546 | 0.327 | 1.342 | 2408.4 | 0.294 | 17627 |
| tev1:4b-q4_K_M | s1 | shuffle | L1 | 5 | 20 | 0 | 18 | 0 | 100.00 | 83.89 | 100.00 |  |  | 0 | 0.721 | 0.458 | 1.381 | 424.0 | 0.052 | 18635 |
| tev1:4b-q4_K_M | s1 | shuffle | L1 | 6 | 10 | 0 | 10 | 0 | 100.00 | 72.25 | 100.00 |  |  | 0 | 0.911 | 0.822 | 1.500 | 458.0 |  | 13343 |
| tev1:4b-q4_K_M | s1 | shuffle | L1 | 10 | 180 | 0 | 180 | 0 | 96.67 | 92.92 | 98.46 |  |  | 0 | 0.950 | 0.902 | 1.858 | 593.4 | 0.073 | 18831 |
| tev1:4b-q4_K_M | s1 | shuffle | L2 | 10 | 30 | 0 | 30 | 0 | 100.00 | 88.65 | 100.00 |  |  | 0 | 0.869 | 0.745 | 1.930 | 593.3 | 0.072 | 23304 |
| tev1:4b-q4_K_M | s1 | shuffle | L3 | 18 | 210 | 0 | 210 | 0 | 97.62 | 94.55 | 98.98 |  |  | 0 | 0.950 | 0.902 | 2.696 | 953.4 | 0.117 | 29316 |
| tev1:4b-q4_K_M | s1 | shuffle | L4 | 25 | 210 | 0 | 210 | 0 | 93.81 | 89.70 | 96.35 |  |  | 0 | 0.923 | 0.849 | 4.739 | 1732.4 | 0.212 | 56425 |
| tev1:4b-q4_K_M | s1 | shuffle | all | 36 | 210 | 0 | 210 | 0 | 93.81 | 89.70 | 96.35 |  |  | 0 | 0.938 | 0.889 | 6.325 | 2408.4 | 0.294 | 76862 |


All the queries and distractor draws of a tool set (the sets of one size, whatever the seed) are pooled; `pass_seed_min/max` are the lowest and highest pass rate among the seeds. The interval treats the requests as independent: `configurations` (distinct query x tool list x order) says how many independent observations there really are. `ctx_fill_max` close to 1 means the prompt may have been cut.

## How the requests went wrong

| model | backend | tool_order | tool_set | tools_count | error_class | count | percentage |
| --- | --- | --- | --- | --- | --- | --- | --- |
| d1-omni:600m-bf16 | s1 | shuffle | L1 | 5 | sibling | 10 | 50.00 |
| d1-omni:600m-bf16 | s1 | shuffle | L1 | 5 | unrelated | 4 | 20.00 |
| d1-omni:600m-bf16 | s1 | shuffle | L1 | 5 | no_tool | 3 | 15.00 |
| d1-omni:600m-bf16 | s1 | shuffle | L1 | 5 | ok | 3 | 15.00 |
| d1-omni:600m-bf16 | s1 | shuffle | L1 | 6 | ok | 10 | 100.00 |
| d1-omni:600m-bf16 | s1 | shuffle | L1 | 10 | ok | 145 | 80.56 |
| d1-omni:600m-bf16 | s1 | shuffle | L1 | 10 | sibling | 19 | 10.56 |
| d1-omni:600m-bf16 | s1 | shuffle | L1 | 10 | unrelated | 10 | 5.56 |
| d1-omni:600m-bf16 | s1 | shuffle | L1 | 10 | unexpected_tool | 4 | 2.22 |
| d1-omni:600m-bf16 | s1 | shuffle | L1 | 10 | no_tool | 2 | 1.11 |
| d1-omni:600m-bf16 | s1 | shuffle | L2 | 10 | ok | 10 | 33.33 |
| d1-omni:600m-bf16 | s1 | shuffle | L2 | 10 | sibling | 9 | 30.00 |
| d1-omni:600m-bf16 | s1 | shuffle | L2 | 10 | no_tool | 6 | 20.00 |
| d1-omni:600m-bf16 | s1 | shuffle | L2 | 10 | unrelated | 4 | 13.33 |
| d1-omni:600m-bf16 | s1 | shuffle | L2 | 10 | wrong_args | 1 | 3.33 |
| d1-omni:600m-bf16 | s1 | shuffle | L3 | 18 | ok | 152 | 72.38 |
| d1-omni:600m-bf16 | s1 | shuffle | L3 | 18 | sibling | 29 | 13.81 |
| d1-omni:600m-bf16 | s1 | shuffle | L3 | 18 | no_tool | 17 | 8.10 |
| d1-omni:600m-bf16 | s1 | shuffle | L3 | 18 | unrelated | 12 | 5.71 |
| d1-omni:600m-bf16 | s1 | shuffle | L4 | 25 | ok | 147 | 70.00 |
| d1-omni:600m-bf16 | s1 | shuffle | L4 | 25 | sibling | 28 | 13.33 |
| d1-omni:600m-bf16 | s1 | shuffle | L4 | 25 | no_tool | 18 | 8.57 |
| d1-omni:600m-bf16 | s1 | shuffle | L4 | 25 | unrelated | 17 | 8.10 |
| d1-omni:600m-bf16 | s1 | shuffle | all | 36 | ok | 147 | 70.00 |
| d1-omni:600m-bf16 | s1 | shuffle | all | 36 | no_tool | 26 | 12.38 |
| d1-omni:600m-bf16 | s1 | shuffle | all | 36 | sibling | 23 | 10.95 |
| d1-omni:600m-bf16 | s1 | shuffle | all | 36 | unrelated | 11 | 5.24 |
| d1-omni:600m-bf16 | s1 | shuffle | all | 36 | unexpected_tool | 2 | 0.95 |
| d1-omni:600m-bf16 | s1 | shuffle | all | 36 | wrong_args | 1 | 0.48 |
| d1-omni:latest | s1 | shuffle | L1 | 5 | sibling | 10 | 50.00 |
| d1-omni:latest | s1 | shuffle | L1 | 5 | unrelated | 4 | 20.00 |
| d1-omni:latest | s1 | shuffle | L1 | 5 | no_tool | 3 | 15.00 |
| d1-omni:latest | s1 | shuffle | L1 | 5 | ok | 3 | 15.00 |
| d1-omni:latest | s1 | shuffle | L1 | 6 | ok | 20 | 100.00 |
| d1-omni:latest | s1 | shuffle | L1 | 10 | ok | 145 | 80.56 |
| d1-omni:latest | s1 | shuffle | L1 | 10 | sibling | 19 | 10.56 |
| d1-omni:latest | s1 | shuffle | L1 | 10 | unrelated | 10 | 5.56 |
| d1-omni:latest | s1 | shuffle | L1 | 10 | unexpected_tool | 4 | 2.22 |
| d1-omni:latest | s1 | shuffle | L1 | 10 | no_tool | 2 | 1.11 |
| d1-omni:latest | s1 | shuffle | L2 | 10 | ok | 20 | 50.00 |
| d1-omni:latest | s1 | shuffle | L2 | 10 | sibling | 9 | 22.50 |
| d1-omni:latest | s1 | shuffle | L2 | 10 | unrelated | 7 | 17.50 |
| d1-omni:latest | s1 | shuffle | L2 | 10 | no_tool | 3 | 7.50 |
| d1-omni:latest | s1 | shuffle | L2 | 10 | wrong_args | 1 | 2.50 |
| d1-omni:latest | s1 | shuffle | L3 | 18 | ok | 161 | 73.18 |
| d1-omni:latest | s1 | shuffle | L3 | 18 | sibling | 29 | 13.18 |
| d1-omni:latest | s1 | shuffle | L3 | 18 | no_tool | 18 | 8.18 |
| d1-omni:latest | s1 | shuffle | L3 | 18 | unrelated | 12 | 5.45 |
| d1-omni:latest | s1 | shuffle | L4 | 25 | ok | 157 | 71.36 |
| d1-omni:latest | s1 | shuffle | L4 | 25 | sibling | 28 | 12.73 |
| d1-omni:latest | s1 | shuffle | L4 | 25 | no_tool | 19 | 8.64 |
| d1-omni:latest | s1 | shuffle | L4 | 25 | unrelated | 16 | 7.27 |
| d1-omni:latest | s1 | shuffle | all | 36 | ok | 158 | 71.82 |
| d1-omni:latest | s1 | shuffle | all | 36 | no_tool | 24 | 10.91 |
| d1-omni:latest | s1 | shuffle | all | 36 | sibling | 23 | 10.45 |
| d1-omni:latest | s1 | shuffle | all | 36 | unrelated | 12 | 5.45 |
| d1-omni:latest | s1 | shuffle | all | 36 | unexpected_tool | 2 | 0.91 |
| d1-omni:latest | s1 | shuffle | all | 36 | wrong_args | 1 | 0.45 |
| d1:3b | s1 | shuffle | L1 | 10 | ok | 170 | 94.44 |
| d1:3b | s1 | shuffle | L1 | 10 | no_tool | 10 | 5.56 |
| d1:3b | s1 | shuffle | L3 | 18 | ok | 172 | 95.56 |
| d1:3b | s1 | shuffle | L3 | 18 | no_tool | 8 | 4.44 |
| d1:3b | s1 | shuffle | L4 | 25 | ok | 170 | 94.44 |
| d1:3b | s1 | shuffle | L4 | 25 | no_tool | 10 | 5.56 |
| d1:3b | s1 | shuffle | all | 36 | ok | 167 | 92.78 |
| d1:3b | s1 | shuffle | all | 36 | no_tool | 13 | 7.22 |
| d1:latest | s1 | shuffle | L1 | 5 | ok | 14 | 70.00 |
| d1:latest | s1 | shuffle | L1 | 5 | no_tool | 6 | 30.00 |
| d1:latest | s1 | shuffle | L1 | 6 | ok | 10 | 100.00 |
| d1:latest | s1 | shuffle | L2 | 10 | ok | 22 | 73.33 |
| d1:latest | s1 | shuffle | L2 | 10 | no_tool | 8 | 26.67 |
| d1:latest | s1 | shuffle | L3 | 18 | ok | 20 | 66.67 |
| d1:latest | s1 | shuffle | L3 | 18 | no_tool | 10 | 33.33 |
| d1:latest | s1 | shuffle | L4 | 25 | ok | 20 | 66.67 |
| d1:latest | s1 | shuffle | L4 | 25 | no_tool | 10 | 33.33 |
| d1:latest | s1 | shuffle | all | 36 | ok | 20 | 66.67 |
| d1:latest | s1 | shuffle | all | 36 | no_tool | 10 | 33.33 |
| granite4:350m | llm | shuffle | L1 | 5 | ok | 18 | 90.00 |
| granite4:350m | llm | shuffle | L1 | 5 | no_tool | 2 | 10.00 |
| granite4:350m | llm | shuffle | L1 | 6 | ok | 10 | 100.00 |
| granite4:350m | llm | shuffle | L1 | 10 | ok | 142 | 78.89 |
| granite4:350m | llm | shuffle | L1 | 10 | unexpected_tool | 16 | 8.89 |
| granite4:350m | llm | shuffle | L1 | 10 | unrelated | 15 | 8.33 |
| granite4:350m | llm | shuffle | L1 | 10 | request_failed | 4 | 2.22 |
| granite4:350m | llm | shuffle | L1 | 10 | sibling | 3 | 1.67 |
| granite4:350m | llm | shuffle | L2 | 10 | ok | 20 | 66.67 |
| granite4:350m | llm | shuffle | L2 | 10 | unrelated | 8 | 26.67 |
| granite4:350m | llm | shuffle | L2 | 10 | no_tool | 2 | 6.67 |
| granite4:350m | llm | shuffle | L3 | 18 | ok | 167 | 79.52 |
| granite4:350m | llm | shuffle | L3 | 18 | unrelated | 24 | 11.43 |
| granite4:350m | llm | shuffle | L3 | 18 | unexpected_tool | 11 | 5.24 |
| granite4:350m | llm | shuffle | L3 | 18 | sibling | 4 | 1.90 |
| granite4:350m | llm | shuffle | L3 | 18 | request_failed | 2 | 0.95 |
| granite4:350m | llm | shuffle | L3 | 18 | wrong_args | 1 | 0.48 |
| granite4:350m | llm | shuffle | L3 | 18 | no_tool | 1 | 0.48 |
| granite4:350m | llm | shuffle | L4 | 25 | ok | 165 | 78.57 |
| granite4:350m | llm | shuffle | L4 | 25 | unrelated | 22 | 10.48 |
| granite4:350m | llm | shuffle | L4 | 25 | unexpected_tool | 11 | 5.24 |
| granite4:350m | llm | shuffle | L4 | 25 | request_failed | 6 | 2.86 |
| granite4:350m | llm | shuffle | L4 | 25 | sibling | 6 | 2.86 |
| granite4:350m | llm | shuffle | all | 36 | ok | 161 | 76.67 |
| granite4:350m | llm | shuffle | all | 36 | unrelated | 21 | 10.00 |
| granite4:350m | llm | shuffle | all | 36 | unexpected_tool | 14 | 6.67 |
| granite4:350m | llm | shuffle | all | 36 | sibling | 7 | 3.33 |
| granite4:350m | llm | shuffle | all | 36 | request_failed | 6 | 2.86 |
| granite4:350m | llm | shuffle | all | 36 | no_tool | 1 | 0.48 |
| granite4:3b | llm | shuffle | L1 | 5 | ok | 8 | 40.00 |
| granite4:3b | llm | shuffle | L1 | 5 | wrong_args | 7 | 35.00 |
| granite4:3b | llm | shuffle | L1 | 5 | request_failed | 5 | 25.00 |
| granite4:3b | llm | shuffle | L1 | 6 | ok | 10 | 100.00 |
| granite4:3b | llm | shuffle | L1 | 10 | ok | 155 | 86.11 |
| granite4:3b | llm | shuffle | L1 | 10 | request_failed | 25 | 13.89 |
| granite4:3b | llm | shuffle | L2 | 10 | ok | 20 | 66.67 |
| granite4:3b | llm | shuffle | L2 | 10 | wrong_args | 10 | 33.33 |
| granite4:3b | llm | shuffle | L3 | 18 | ok | 171 | 81.43 |
| granite4:3b | llm | shuffle | L3 | 18 | request_failed | 30 | 14.29 |
| granite4:3b | llm | shuffle | L3 | 18 | wrong_args | 7 | 3.33 |
| granite4:3b | llm | shuffle | L3 | 18 | unrelated | 1 | 0.48 |
| granite4:3b | llm | shuffle | L3 | 18 | no_tool | 1 | 0.48 |
| granite4:3b | llm | shuffle | L4 | 25 | ok | 174 | 82.86 |
| granite4:3b | llm | shuffle | L4 | 25 | request_failed | 25 | 11.90 |
| granite4:3b | llm | shuffle | L4 | 25 | sibling | 3 | 1.43 |
| granite4:3b | llm | shuffle | L4 | 25 | wrong_args | 3 | 1.43 |
| granite4:3b | llm | shuffle | L4 | 25 | unrelated | 3 | 1.43 |
| granite4:3b | llm | shuffle | L4 | 25 | no_tool | 2 | 0.95 |
| granite4:3b | llm | shuffle | all | 36 | ok | 169 | 80.48 |
| granite4:3b | llm | shuffle | all | 36 | request_failed | 25 | 11.90 |
| granite4:3b | llm | shuffle | all | 36 | unrelated | 7 | 3.33 |
| granite4:3b | llm | shuffle | all | 36 | no_tool | 7 | 3.33 |
| granite4:3b | llm | shuffle | all | 36 | sibling | 2 | 0.95 |
| lfm2.5-thinking:1.2b-bf16 | llm | shuffle | L1 | 5 | no_tool | 18 | 90.00 |
| lfm2.5-thinking:1.2b-bf16 | llm | shuffle | L1 | 5 | ok | 1 | 5.00 |
| lfm2.5-thinking:1.2b-bf16 | llm | shuffle | L1 | 5 | request_failed | 1 | 5.00 |
| lfm2.5-thinking:1.2b-bf16 | llm | shuffle | L1 | 6 | no_tool | 5 | 50.00 |
| lfm2.5-thinking:1.2b-bf16 | llm | shuffle | L1 | 6 | request_failed | 3 | 30.00 |
| lfm2.5-thinking:1.2b-bf16 | llm | shuffle | L1 | 6 | ok | 2 | 20.00 |
| lfm2.5-thinking:1.2b-bf16 | llm | shuffle | L1 | 10 | ok | 27 | 75.00 |
| lfm2.5-thinking:1.2b-bf16 | llm | shuffle | L1 | 10 | no_tool | 8 | 22.22 |
| lfm2.5-thinking:1.2b-bf16 | llm | shuffle | L1 | 10 | request_failed | 1 | 2.78 |
| lfm2.5-thinking:1.2b-bf16 | llm | shuffle | L2 | 10 | no_tool | 15 | 50.00 |
| lfm2.5-thinking:1.2b-bf16 | llm | shuffle | L2 | 10 | ok | 14 | 46.67 |
| lfm2.5-thinking:1.2b-bf16 | llm | shuffle | L2 | 10 | request_failed | 1 | 3.33 |
| lfm2.5-thinking:1.2b-bf16 | llm | shuffle | L3 | 18 | ok | 53 | 80.30 |
| lfm2.5-thinking:1.2b-bf16 | llm | shuffle | L3 | 18 | no_tool | 13 | 19.70 |
| lfm2.5-thinking:1.2b-bf16 | llm | shuffle | L4 | 25 | ok | 55 | 83.33 |
| lfm2.5-thinking:1.2b-bf16 | llm | shuffle | L4 | 25 | no_tool | 8 | 12.12 |
| lfm2.5-thinking:1.2b-bf16 | llm | shuffle | L4 | 25 | request_failed | 2 | 3.03 |
| lfm2.5-thinking:1.2b-bf16 | llm | shuffle | L4 | 25 | sibling | 1 | 1.52 |
| lfm2.5-thinking:1.2b-bf16 | llm | shuffle | all | 36 | ok | 51 | 77.27 |
| lfm2.5-thinking:1.2b-bf16 | llm | shuffle | all | 36 | no_tool | 10 | 15.15 |
| lfm2.5-thinking:1.2b-bf16 | llm | shuffle | all | 36 | request_failed | 3 | 4.55 |
| lfm2.5-thinking:1.2b-bf16 | llm | shuffle | all | 36 | sibling | 1 | 1.52 |
| lfm2.5-thinking:1.2b-bf16 | llm | shuffle | all | 36 | unknown_tool | 1 | 1.52 |
| nemotron-3-nano:4b-q4_K_M | llm | shuffle | L1 | 5 | request_failed | 7 | 35.00 |
| nemotron-3-nano:4b-q4_K_M | llm | shuffle | L1 | 5 | ok | 7 | 35.00 |
| nemotron-3-nano:4b-q4_K_M | llm | shuffle | L1 | 5 | unrelated | 5 | 25.00 |
| nemotron-3-nano:4b-q4_K_M | llm | shuffle | L1 | 5 | wrong_args | 1 | 5.00 |
| nemotron-3-nano:4b-q4_K_M | llm | shuffle | L1 | 6 | ok | 8 | 80.00 |
| nemotron-3-nano:4b-q4_K_M | llm | shuffle | L1 | 6 | request_failed | 2 | 20.00 |
| nemotron-3-nano:4b-q4_K_M | llm | shuffle | L1 | 10 | ok | 27 | 75.00 |
| nemotron-3-nano:4b-q4_K_M | llm | shuffle | L1 | 10 | request_failed | 5 | 13.89 |
| nemotron-3-nano:4b-q4_K_M | llm | shuffle | L1 | 10 | unrelated | 3 | 8.33 |
| nemotron-3-nano:4b-q4_K_M | llm | shuffle | L1 | 10 | unknown_tool | 1 | 2.78 |
| nemotron-3-nano:4b-q4_K_M | llm | shuffle | L2 | 10 | request_failed | 16 | 53.33 |
| nemotron-3-nano:4b-q4_K_M | llm | shuffle | L2 | 10 | ok | 10 | 33.33 |
| nemotron-3-nano:4b-q4_K_M | llm | shuffle | L2 | 10 | unrelated | 3 | 10.00 |
| nemotron-3-nano:4b-q4_K_M | llm | shuffle | L2 | 10 | wrong_args | 1 | 3.33 |
| nemotron-3-nano:4b-q4_K_M | llm | shuffle | L3 | 18 | ok | 42 | 63.64 |
| nemotron-3-nano:4b-q4_K_M | llm | shuffle | L3 | 18 | request_failed | 15 | 22.73 |
| nemotron-3-nano:4b-q4_K_M | llm | shuffle | L3 | 18 | unknown_tool | 5 | 7.58 |
| nemotron-3-nano:4b-q4_K_M | llm | shuffle | L3 | 18 | unrelated | 4 | 6.06 |
| nemotron-3-nano:4b-q4_K_M | llm | shuffle | L4 | 25 | ok | 39 | 59.09 |
| nemotron-3-nano:4b-q4_K_M | llm | shuffle | L4 | 25 | request_failed | 18 | 27.27 |
| nemotron-3-nano:4b-q4_K_M | llm | shuffle | L4 | 25 | unrelated | 6 | 9.09 |
| nemotron-3-nano:4b-q4_K_M | llm | shuffle | L4 | 25 | unknown_tool | 3 | 4.55 |
| nemotron-3-nano:4b-q4_K_M | llm | shuffle | all | 36 | ok | 40 | 60.61 |
| nemotron-3-nano:4b-q4_K_M | llm | shuffle | all | 36 | request_failed | 18 | 27.27 |
| nemotron-3-nano:4b-q4_K_M | llm | shuffle | all | 36 | unrelated | 6 | 9.09 |
| nemotron-3-nano:4b-q4_K_M | llm | shuffle | all | 36 | unknown_tool | 1 | 1.52 |
| nemotron-3-nano:4b-q4_K_M | llm | shuffle | all | 36 | wrong_args | 1 | 1.52 |
| qwen3.5:0.8b-bf16 | llm | shuffle | L1 | 5 | ok | 13 | 65.00 |
| qwen3.5:0.8b-bf16 | llm | shuffle | L1 | 5 | unrelated | 3 | 15.00 |
| qwen3.5:0.8b-bf16 | llm | shuffle | L1 | 5 | no_tool | 2 | 10.00 |
| qwen3.5:0.8b-bf16 | llm | shuffle | L1 | 5 | wrong_args | 1 | 5.00 |
| qwen3.5:0.8b-bf16 | llm | shuffle | L1 | 5 | request_failed | 1 | 5.00 |
| qwen3.5:0.8b-bf16 | llm | shuffle | L1 | 6 | ok | 9 | 90.00 |
| qwen3.5:0.8b-bf16 | llm | shuffle | L1 | 6 | request_failed | 1 | 10.00 |
| qwen3.5:0.8b-bf16 | llm | shuffle | L1 | 10 | ok | 31 | 86.11 |
| qwen3.5:0.8b-bf16 | llm | shuffle | L1 | 10 | unrelated | 2 | 5.56 |
| qwen3.5:0.8b-bf16 | llm | shuffle | L1 | 10 | request_failed | 2 | 5.56 |
| qwen3.5:0.8b-bf16 | llm | shuffle | L1 | 10 | unexpected_tool | 1 | 2.78 |
| qwen3.5:0.8b-bf16 | llm | shuffle | L2 | 10 | ok | 20 | 66.67 |
| qwen3.5:0.8b-bf16 | llm | shuffle | L2 | 10 | unrelated | 7 | 23.33 |
| qwen3.5:0.8b-bf16 | llm | shuffle | L2 | 10 | request_failed | 1 | 3.33 |
| qwen3.5:0.8b-bf16 | llm | shuffle | L2 | 10 | wrong_args | 1 | 3.33 |
| qwen3.5:0.8b-bf16 | llm | shuffle | L2 | 10 | no_tool | 1 | 3.33 |
| qwen3.5:0.8b-bf16 | llm | shuffle | L3 | 18 | ok | 46 | 69.70 |
| qwen3.5:0.8b-bf16 | llm | shuffle | L3 | 18 | unrelated | 15 | 22.73 |
| qwen3.5:0.8b-bf16 | llm | shuffle | L3 | 18 | request_failed | 4 | 6.06 |
| qwen3.5:0.8b-bf16 | llm | shuffle | L3 | 18 | no_tool | 1 | 1.52 |
| qwen3.5:0.8b-bf16 | llm | shuffle | L4 | 25 | ok | 49 | 74.24 |
| qwen3.5:0.8b-bf16 | llm | shuffle | L4 | 25 | unrelated | 7 | 10.61 |
| qwen3.5:0.8b-bf16 | llm | shuffle | L4 | 25 | wrong_args | 4 | 6.06 |
| qwen3.5:0.8b-bf16 | llm | shuffle | L4 | 25 | request_failed | 3 | 4.55 |
| qwen3.5:0.8b-bf16 | llm | shuffle | L4 | 25 | no_tool | 3 | 4.55 |
| qwen3.5:0.8b-bf16 | llm | shuffle | all | 36 | ok | 47 | 71.21 |
| qwen3.5:0.8b-bf16 | llm | shuffle | all | 36 | unrelated | 6 | 9.09 |
| qwen3.5:0.8b-bf16 | llm | shuffle | all | 36 | no_tool | 6 | 9.09 |
| qwen3.5:0.8b-bf16 | llm | shuffle | all | 36 | request_failed | 3 | 4.55 |
| qwen3.5:0.8b-bf16 | llm | shuffle | all | 36 | wrong_args | 3 | 4.55 |
| qwen3.5:0.8b-bf16 | llm | shuffle | all | 36 | sibling | 1 | 1.52 |
| qwen3.5:2b-q8_0 | llm | shuffle | L1 | 5 | ok | 8 | 40.00 |
| qwen3.5:2b-q8_0 | llm | shuffle | L1 | 5 | wrong_args | 7 | 35.00 |
| qwen3.5:2b-q8_0 | llm | shuffle | L1 | 5 | request_failed | 2 | 10.00 |
| qwen3.5:2b-q8_0 | llm | shuffle | L1 | 5 | no_tool | 2 | 10.00 |
| qwen3.5:2b-q8_0 | llm | shuffle | L1 | 5 | unrelated | 1 | 5.00 |
| qwen3.5:2b-q8_0 | llm | shuffle | L1 | 6 | ok | 10 | 100.00 |
| qwen3.5:2b-q8_0 | llm | shuffle | L1 | 10 | ok | 29 | 80.56 |
| qwen3.5:2b-q8_0 | llm | shuffle | L1 | 10 | request_failed | 6 | 16.67 |
| qwen3.5:2b-q8_0 | llm | shuffle | L1 | 10 | no_tool | 1 | 2.78 |
| qwen3.5:2b-q8_0 | llm | shuffle | L2 | 10 | ok | 19 | 63.33 |
| qwen3.5:2b-q8_0 | llm | shuffle | L2 | 10 | wrong_args | 5 | 16.67 |
| qwen3.5:2b-q8_0 | llm | shuffle | L2 | 10 | request_failed | 4 | 13.33 |
| qwen3.5:2b-q8_0 | llm | shuffle | L2 | 10 | no_tool | 2 | 6.67 |
| qwen3.5:2b-q8_0 | llm | shuffle | L3 | 18 | ok | 47 | 71.21 |
| qwen3.5:2b-q8_0 | llm | shuffle | L3 | 18 | request_failed | 8 | 12.12 |
| qwen3.5:2b-q8_0 | llm | shuffle | L3 | 18 | wrong_args | 6 | 9.09 |
| qwen3.5:2b-q8_0 | llm | shuffle | L3 | 18 | unrelated | 5 | 7.58 |
| qwen3.5:2b-q8_0 | llm | shuffle | L4 | 25 | ok | 49 | 74.24 |
| qwen3.5:2b-q8_0 | llm | shuffle | L4 | 25 | request_failed | 8 | 12.12 |
| qwen3.5:2b-q8_0 | llm | shuffle | L4 | 25 | wrong_args | 5 | 7.58 |
| qwen3.5:2b-q8_0 | llm | shuffle | L4 | 25 | no_tool | 3 | 4.55 |
| qwen3.5:2b-q8_0 | llm | shuffle | L4 | 25 | unrelated | 1 | 1.52 |
| qwen3.5:2b-q8_0 | llm | shuffle | all | 36 | ok | 48 | 72.73 |
| qwen3.5:2b-q8_0 | llm | shuffle | all | 36 | request_failed | 12 | 18.18 |
| qwen3.5:2b-q8_0 | llm | shuffle | all | 36 | no_tool | 4 | 6.06 |
| qwen3.5:2b-q8_0 | llm | shuffle | all | 36 | wrong_args | 1 | 1.52 |
| qwen3.5:2b-q8_0 | llm | shuffle | all | 36 | unrelated | 1 | 1.52 |
| qwen3.5:4b-q4_K_M | llm | shuffle | L1 | 5 | request_failed | 20 | 100.00 |
| qwen3.5:4b-q4_K_M | llm | shuffle | L1 | 6 | request_failed | 10 | 100.00 |
| qwen3.5:4b-q4_K_M | llm | shuffle | L2 | 10 | request_failed | 30 | 100.00 |
| qwen3.5:4b-q4_K_M | llm | shuffle | L3 | 18 | request_failed | 28 | 93.33 |
| qwen3.5:4b-q4_K_M | llm | shuffle | L3 | 18 | ok | 2 | 6.67 |
| qwen3.5:4b-q4_K_M | llm | shuffle | L4 | 25 | request_failed | 30 | 100.00 |
| qwen3.5:4b-q4_K_M | llm | shuffle | all | 36 | request_failed | 29 | 96.67 |
| qwen3.5:4b-q4_K_M | llm | shuffle | all | 36 | ok | 1 | 3.33 |
| tev1:0.8b | s1 | shuffle | L1 | 5 | no_tool | 12 | 60.00 |
| tev1:0.8b | s1 | shuffle | L1 | 5 | ok | 8 | 40.00 |
| tev1:0.8b | s1 | shuffle | L1 | 6 | ok | 10 | 100.00 |
| tev1:0.8b | s1 | shuffle | L2 | 10 | ok | 25 | 83.33 |
| tev1:0.8b | s1 | shuffle | L2 | 10 | no_tool | 4 | 13.33 |
| tev1:0.8b | s1 | shuffle | L2 | 10 | sibling | 1 | 3.33 |
| tev1:0.8b | s1 | shuffle | L3 | 18 | ok | 29 | 96.67 |
| tev1:0.8b | s1 | shuffle | L3 | 18 | no_tool | 1 | 3.33 |
| tev1:0.8b | s1 | shuffle | L4 | 25 | ok | 25 | 83.33 |
| tev1:0.8b | s1 | shuffle | L4 | 25 | no_tool | 5 | 16.67 |
| tev1:0.8b | s1 | shuffle | all | 36 | ok | 17 | 56.67 |
| tev1:0.8b | s1 | shuffle | all | 36 | unrelated | 12 | 40.00 |
| tev1:0.8b | s1 | shuffle | all | 36 | sibling | 1 | 3.33 |
| tev1:0.8b-bf16 | s1 | shuffle | L1 | 5 | no_tool | 13 | 65.00 |
| tev1:0.8b-bf16 | s1 | shuffle | L1 | 5 | ok | 7 | 35.00 |
| tev1:0.8b-bf16 | s1 | shuffle | L1 | 6 | ok | 10 | 100.00 |
| tev1:0.8b-bf16 | s1 | shuffle | L1 | 10 | ok | 172 | 95.56 |
| tev1:0.8b-bf16 | s1 | shuffle | L1 | 10 | no_tool | 4 | 2.22 |
| tev1:0.8b-bf16 | s1 | shuffle | L1 | 10 | unexpected_tool | 3 | 1.67 |
| tev1:0.8b-bf16 | s1 | shuffle | L1 | 10 | sibling | 1 | 0.56 |
| tev1:0.8b-bf16 | s1 | shuffle | L2 | 10 | ok | 25 | 83.33 |
| tev1:0.8b-bf16 | s1 | shuffle | L2 | 10 | no_tool | 4 | 13.33 |
| tev1:0.8b-bf16 | s1 | shuffle | L2 | 10 | sibling | 1 | 3.33 |
| tev1:0.8b-bf16 | s1 | shuffle | L3 | 18 | ok | 200 | 95.24 |
| tev1:0.8b-bf16 | s1 | shuffle | L3 | 18 | no_tool | 9 | 4.29 |
| tev1:0.8b-bf16 | s1 | shuffle | L3 | 18 | unrelated | 1 | 0.48 |
| tev1:0.8b-bf16 | s1 | shuffle | L4 | 25 | ok | 199 | 94.76 |
| tev1:0.8b-bf16 | s1 | shuffle | L4 | 25 | no_tool | 10 | 4.76 |
| tev1:0.8b-bf16 | s1 | shuffle | L4 | 25 | sibling | 1 | 0.48 |
| tev1:0.8b-bf16 | s1 | shuffle | all | 36 | ok | 135 | 64.29 |
| tev1:0.8b-bf16 | s1 | shuffle | all | 36 | unrelated | 40 | 19.05 |
| tev1:0.8b-bf16 | s1 | shuffle | all | 36 | unexpected_tool | 30 | 14.29 |
| tev1:0.8b-bf16 | s1 | shuffle | all | 36 | sibling | 5 | 2.38 |
| tev1:4b-q4_K_M | s1 | shuffle | L1 | 5 | ok | 20 | 100.00 |
| tev1:4b-q4_K_M | s1 | shuffle | L1 | 6 | ok | 10 | 100.00 |
| tev1:4b-q4_K_M | s1 | shuffle | L1 | 10 | ok | 174 | 96.67 |
| tev1:4b-q4_K_M | s1 | shuffle | L1 | 10 | no_tool | 6 | 3.33 |
| tev1:4b-q4_K_M | s1 | shuffle | L2 | 10 | ok | 30 | 100.00 |
| tev1:4b-q4_K_M | s1 | shuffle | L3 | 18 | ok | 205 | 97.62 |
| tev1:4b-q4_K_M | s1 | shuffle | L3 | 18 | no_tool | 5 | 2.38 |
| tev1:4b-q4_K_M | s1 | shuffle | L4 | 25 | ok | 197 | 93.81 |
| tev1:4b-q4_K_M | s1 | shuffle | L4 | 25 | no_tool | 13 | 6.19 |
| tev1:4b-q4_K_M | s1 | shuffle | all | 36 | ok | 197 | 93.81 |
| tev1:4b-q4_K_M | s1 | shuffle | all | 36 | no_tool | 12 | 5.71 |
| tev1:4b-q4_K_M | s1 | shuffle | all | 36 | sibling | 1 | 0.48 |


## Position of the right tool in the list

| model | backend | tool_order | tool_set | tools_count | position | n | pass_percentage | pass_ci95_low | pass_ci95_high | p_accepted_mean |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| d1-omni:600m-bf16 | s1 | shuffle | L1 | 5 | first third | 10 | 0.00 | 0.00 | 27.75 | 0.079 |
| d1-omni:600m-bf16 | s1 | shuffle | L1 | 5 | middle third | 6 | 16.67 | 3.01 | 56.35 | 0.139 |
| d1-omni:600m-bf16 | s1 | shuffle | L1 | 5 | last third | 4 | 50.00 | 15.00 | 85.00 | 0.259 |
| d1-omni:600m-bf16 | s1 | shuffle | L1 | 6 | first third | 2 | 100.00 | 34.24 | 100.00 | 0.917 |
| d1-omni:600m-bf16 | s1 | shuffle | L1 | 6 | middle third | 4 | 100.00 | 51.01 | 100.00 | 0.969 |
| d1-omni:600m-bf16 | s1 | shuffle | L1 | 6 | last third | 4 | 100.00 | 51.01 | 100.00 | 0.919 |
| d1-omni:600m-bf16 | s1 | shuffle | L1 | 10 | first third | 60 | 81.67 | 70.08 | 89.44 | 0.795 |
| d1-omni:600m-bf16 | s1 | shuffle | L1 | 10 | middle third | 46 | 71.74 | 57.45 | 82.68 | 0.705 |
| d1-omni:600m-bf16 | s1 | shuffle | L1 | 10 | last third | 44 | 84.09 | 70.63 | 92.07 | 0.766 |
| d1-omni:600m-bf16 | s1 | shuffle | L2 | 10 | first third | 16 | 43.75 | 23.10 | 66.82 | 0.544 |
| d1-omni:600m-bf16 | s1 | shuffle | L2 | 10 | middle third | 11 | 27.27 | 9.75 | 56.57 | 0.317 |
| d1-omni:600m-bf16 | s1 | shuffle | L2 | 10 | last third | 3 | 0.00 | 0.00 | 56.15 | 0.006 |
| d1-omni:600m-bf16 | s1 | shuffle | L3 | 18 | first third | 71 | 78.87 | 68.02 | 86.76 | 0.721 |
| d1-omni:600m-bf16 | s1 | shuffle | L3 | 18 | middle third | 51 | 64.71 | 50.99 | 76.37 | 0.600 |
| d1-omni:600m-bf16 | s1 | shuffle | L3 | 18 | last third | 58 | 56.90 | 44.12 | 68.82 | 0.507 |
| d1-omni:600m-bf16 | s1 | shuffle | L4 | 25 | first third | 64 | 71.88 | 59.87 | 81.41 | 0.636 |
| d1-omni:600m-bf16 | s1 | shuffle | L4 | 25 | middle third | 51 | 56.86 | 43.27 | 69.50 | 0.506 |
| d1-omni:600m-bf16 | s1 | shuffle | L4 | 25 | last third | 65 | 64.62 | 52.47 | 75.12 | 0.523 |
| d1-omni:600m-bf16 | s1 | shuffle | all | 36 | first third | 69 | 71.01 | 59.43 | 80.38 | 0.601 |
| d1-omni:600m-bf16 | s1 | shuffle | all | 36 | middle third | 64 | 60.94 | 48.69 | 71.94 | 0.496 |
| d1-omni:600m-bf16 | s1 | shuffle | all | 36 | last third | 47 | 65.96 | 51.67 | 77.83 | 0.474 |
| d1-omni:latest | s1 | shuffle | L1 | 5 | first third | 10 | 0.00 | 0.00 | 27.75 | 0.079 |
| d1-omni:latest | s1 | shuffle | L1 | 5 | middle third | 6 | 16.67 | 3.01 | 56.35 | 0.127 |
| d1-omni:latest | s1 | shuffle | L1 | 5 | last third | 4 | 50.00 | 15.00 | 85.00 | 0.231 |
| d1-omni:latest | s1 | shuffle | L1 | 6 | first third | 4 | 100.00 | 51.01 | 100.00 | 0.918 |
| d1-omni:latest | s1 | shuffle | L1 | 6 | middle third | 8 | 100.00 | 67.56 | 100.00 | 0.966 |
| d1-omni:latest | s1 | shuffle | L1 | 6 | last third | 8 | 100.00 | 67.56 | 100.00 | 0.918 |
| d1-omni:latest | s1 | shuffle | L1 | 10 | first third | 60 | 81.67 | 70.08 | 89.44 | 0.792 |
| d1-omni:latest | s1 | shuffle | L1 | 10 | middle third | 46 | 71.74 | 57.45 | 82.68 | 0.710 |
| d1-omni:latest | s1 | shuffle | L1 | 10 | last third | 44 | 84.09 | 70.63 | 92.07 | 0.766 |
| d1-omni:latest | s1 | shuffle | L2 | 10 | first third | 23 | 60.87 | 40.79 | 77.84 | 0.677 |
| d1-omni:latest | s1 | shuffle | L2 | 10 | middle third | 14 | 42.86 | 21.38 | 67.41 | 0.451 |
| d1-omni:latest | s1 | shuffle | L2 | 10 | last third | 3 | 0.00 | 0.00 | 56.15 | 0.006 |
| d1-omni:latest | s1 | shuffle | L3 | 18 | first third | 74 | 79.73 | 69.21 | 87.31 | 0.735 |
| d1-omni:latest | s1 | shuffle | L3 | 18 | middle third | 54 | 66.67 | 53.36 | 77.76 | 0.620 |
| d1-omni:latest | s1 | shuffle | L3 | 18 | last third | 62 | 58.06 | 45.67 | 69.52 | 0.532 |
| d1-omni:latest | s1 | shuffle | L4 | 25 | first third | 71 | 74.65 | 63.45 | 83.32 | 0.665 |
| d1-omni:latest | s1 | shuffle | L4 | 25 | middle third | 52 | 57.69 | 44.19 | 70.13 | 0.516 |
| d1-omni:latest | s1 | shuffle | L4 | 25 | last third | 67 | 65.67 | 53.73 | 75.91 | 0.539 |
| d1-omni:latest | s1 | shuffle | all | 36 | first third | 76 | 73.68 | 62.82 | 82.27 | 0.623 |
| d1-omni:latest | s1 | shuffle | all | 36 | middle third | 65 | 61.54 | 49.38 | 72.41 | 0.500 |
| d1-omni:latest | s1 | shuffle | all | 36 | last third | 49 | 69.39 | 55.47 | 80.48 | 0.483 |
| d1:3b | s1 | shuffle | L1 | 10 | first third | 60 | 95.00 | 86.30 | 98.29 | 0.855 |
| d1:3b | s1 | shuffle | L1 | 10 | middle third | 46 | 91.30 | 79.68 | 96.57 | 0.855 |
| d1:3b | s1 | shuffle | L1 | 10 | last third | 44 | 93.18 | 81.77 | 97.65 | 0.871 |
| d1:3b | s1 | shuffle | L3 | 18 | first third | 61 | 96.72 | 88.81 | 99.10 | 0.851 |
| d1:3b | s1 | shuffle | L3 | 18 | middle third | 45 | 93.33 | 82.14 | 97.71 | 0.822 |
| d1:3b | s1 | shuffle | L3 | 18 | last third | 44 | 93.18 | 81.77 | 97.65 | 0.861 |
| d1:3b | s1 | shuffle | L4 | 25 | first third | 50 | 92.00 | 81.16 | 96.85 | 0.834 |
| d1:3b | s1 | shuffle | L4 | 25 | middle third | 45 | 93.33 | 82.14 | 97.71 | 0.839 |
| d1:3b | s1 | shuffle | L4 | 25 | last third | 55 | 94.55 | 85.15 | 98.13 | 0.834 |
| d1:3b | s1 | shuffle | all | 36 | first third | 55 | 92.73 | 82.74 | 97.14 | 0.875 |
| d1:3b | s1 | shuffle | all | 36 | middle third | 58 | 89.66 | 79.21 | 95.17 | 0.845 |
| d1:3b | s1 | shuffle | all | 36 | last third | 37 | 91.89 | 78.70 | 97.20 | 0.854 |
| d1:latest | s1 | shuffle | L1 | 5 | first third | 10 | 60.00 | 31.27 | 83.18 | 0.521 |
| d1:latest | s1 | shuffle | L1 | 5 | middle third | 6 | 83.33 | 43.65 | 96.99 | 0.538 |
| d1:latest | s1 | shuffle | L1 | 5 | last third | 4 | 75.00 | 30.06 | 95.44 | 0.521 |
| d1:latest | s1 | shuffle | L1 | 6 | first third | 2 | 100.00 | 34.24 | 100.00 | 0.859 |
| d1:latest | s1 | shuffle | L1 | 6 | middle third | 4 | 100.00 | 51.01 | 100.00 | 0.916 |
| d1:latest | s1 | shuffle | L1 | 6 | last third | 4 | 100.00 | 51.01 | 100.00 | 0.932 |
| d1:latest | s1 | shuffle | L2 | 10 | first third | 16 | 93.75 | 71.67 | 98.89 | 0.789 |
| d1:latest | s1 | shuffle | L2 | 10 | middle third | 11 | 63.64 | 35.38 | 84.83 | 0.548 |
| d1:latest | s1 | shuffle | L2 | 10 | last third | 3 | 0.00 | 0.00 | 56.15 | 0.318 |
| d1:latest | s1 | shuffle | L3 | 18 | first third | 10 | 50.00 | 23.66 | 76.34 | 0.501 |
| d1:latest | s1 | shuffle | L3 | 18 | middle third | 6 | 100.00 | 60.97 | 100.00 | 0.832 |
| d1:latest | s1 | shuffle | L3 | 18 | last third | 14 | 64.29 | 38.76 | 83.66 | 0.588 |
| d1:latest | s1 | shuffle | L4 | 25 | first third | 14 | 64.29 | 38.76 | 83.66 | 0.578 |
| d1:latest | s1 | shuffle | L4 | 25 | middle third | 6 | 66.67 | 30.00 | 90.32 | 0.539 |
| d1:latest | s1 | shuffle | L4 | 25 | last third | 10 | 70.00 | 39.68 | 89.22 | 0.558 |
| d1:latest | s1 | shuffle | all | 36 | first third | 14 | 64.29 | 38.76 | 83.66 | 0.580 |
| d1:latest | s1 | shuffle | all | 36 | middle third | 6 | 66.67 | 30.00 | 90.32 | 0.540 |
| d1:latest | s1 | shuffle | all | 36 | last third | 10 | 70.00 | 39.68 | 89.22 | 0.539 |
| granite4:350m | llm | shuffle | L1 | 5 | first third | 10 | 80.00 | 49.02 | 94.33 |  |
| granite4:350m | llm | shuffle | L1 | 5 | middle third | 6 | 100.00 | 60.97 | 100.00 |  |
| granite4:350m | llm | shuffle | L1 | 5 | last third | 4 | 100.00 | 51.01 | 100.00 |  |
| granite4:350m | llm | shuffle | L1 | 6 | first third | 2 | 100.00 | 34.24 | 100.00 |  |
| granite4:350m | llm | shuffle | L1 | 6 | middle third | 4 | 100.00 | 51.01 | 100.00 |  |
| granite4:350m | llm | shuffle | L1 | 6 | last third | 4 | 100.00 | 51.01 | 100.00 |  |
| granite4:350m | llm | shuffle | L1 | 10 | first third | 59 | 84.75 | 73.48 | 91.76 |  |
| granite4:350m | llm | shuffle | L1 | 10 | middle third | 45 | 88.89 | 76.50 | 95.16 |  |
| granite4:350m | llm | shuffle | L1 | 10 | last third | 42 | 90.48 | 77.93 | 96.23 |  |
| granite4:350m | llm | shuffle | L2 | 10 | first third | 16 | 81.25 | 56.99 | 93.41 |  |
| granite4:350m | llm | shuffle | L2 | 10 | middle third | 11 | 54.55 | 28.01 | 78.73 |  |
| granite4:350m | llm | shuffle | L2 | 10 | last third | 3 | 33.33 | 6.15 | 79.23 |  |
| granite4:350m | llm | shuffle | L3 | 18 | first third | 71 | 84.51 | 74.35 | 91.12 |  |
| granite4:350m | llm | shuffle | L3 | 18 | middle third | 51 | 80.39 | 67.54 | 88.98 |  |
| granite4:350m | llm | shuffle | L3 | 18 | last third | 57 | 84.21 | 72.64 | 91.46 |  |
| granite4:350m | llm | shuffle | L4 | 25 | first third | 61 | 83.61 | 72.39 | 90.84 |  |
| granite4:350m | llm | shuffle | L4 | 25 | middle third | 51 | 82.35 | 69.75 | 90.43 |  |
| granite4:350m | llm | shuffle | L4 | 25 | last third | 64 | 85.94 | 75.38 | 92.42 |  |
| granite4:350m | llm | shuffle | all | 36 | first third | 68 | 85.29 | 75.00 | 91.81 |  |
| granite4:350m | llm | shuffle | all | 36 | middle third | 63 | 85.71 | 75.03 | 92.30 |  |
| granite4:350m | llm | shuffle | all | 36 | last third | 46 | 78.26 | 64.43 | 87.74 |  |
| granite4:3b | llm | shuffle | L1 | 5 | first third | 9 | 44.44 | 18.88 | 73.34 |  |
| granite4:3b | llm | shuffle | L1 | 5 | middle third | 3 | 33.33 | 6.15 | 79.23 |  |
| granite4:3b | llm | shuffle | L1 | 5 | last third | 3 | 100.00 | 43.85 | 100.00 |  |
| granite4:3b | llm | shuffle | L1 | 6 | first third | 2 | 100.00 | 34.24 | 100.00 |  |
| granite4:3b | llm | shuffle | L1 | 6 | middle third | 4 | 100.00 | 51.01 | 100.00 |  |
| granite4:3b | llm | shuffle | L1 | 6 | last third | 4 | 100.00 | 51.01 | 100.00 |  |
| granite4:3b | llm | shuffle | L1 | 10 | first third | 54 | 100.00 | 93.36 | 100.00 |  |
| granite4:3b | llm | shuffle | L1 | 10 | middle third | 40 | 100.00 | 91.24 | 100.00 |  |
| granite4:3b | llm | shuffle | L1 | 10 | last third | 36 | 100.00 | 90.36 | 100.00 |  |
| granite4:3b | llm | shuffle | L2 | 10 | first third | 16 | 56.25 | 33.18 | 76.90 |  |
| granite4:3b | llm | shuffle | L2 | 10 | middle third | 11 | 72.73 | 43.43 | 90.25 |  |
| granite4:3b | llm | shuffle | L2 | 10 | last third | 3 | 100.00 | 43.85 | 100.00 |  |
| granite4:3b | llm | shuffle | L3 | 18 | first third | 61 | 98.36 | 91.28 | 99.71 |  |
| granite4:3b | llm | shuffle | L3 | 18 | middle third | 44 | 95.45 | 84.86 | 98.74 |  |
| granite4:3b | llm | shuffle | L3 | 18 | last third | 48 | 87.50 | 75.30 | 94.14 |  |
| granite4:3b | llm | shuffle | L4 | 25 | first third | 56 | 91.07 | 80.74 | 96.13 |  |
| granite4:3b | llm | shuffle | L4 | 25 | middle third | 48 | 91.67 | 80.45 | 96.71 |  |
| granite4:3b | llm | shuffle | L4 | 25 | last third | 53 | 96.23 | 87.25 | 98.96 |  |
| granite4:3b | llm | shuffle | all | 36 | first third | 60 | 88.33 | 77.82 | 94.23 |  |
| granite4:3b | llm | shuffle | all | 36 | middle third | 56 | 92.86 | 83.02 | 97.19 |  |
| granite4:3b | llm | shuffle | all | 36 | last third | 45 | 88.89 | 76.50 | 95.16 |  |
| lfm2.5-thinking:1.2b-bf16 | llm | shuffle | L1 | 5 | first third | 10 | 0.00 | 0.00 | 27.75 |  |
| lfm2.5-thinking:1.2b-bf16 | llm | shuffle | L1 | 5 | middle third | 5 | 20.00 | 3.62 | 62.45 |  |
| lfm2.5-thinking:1.2b-bf16 | llm | shuffle | L1 | 5 | last third | 4 | 0.00 | 0.00 | 48.99 |  |
| lfm2.5-thinking:1.2b-bf16 | llm | shuffle | L1 | 6 | first third | 2 | 0.00 | 0.00 | 65.76 |  |
| lfm2.5-thinking:1.2b-bf16 | llm | shuffle | L1 | 6 | middle third | 2 | 50.00 | 9.45 | 90.55 |  |
| lfm2.5-thinking:1.2b-bf16 | llm | shuffle | L1 | 6 | last third | 3 | 33.33 | 6.15 | 79.23 |  |
| lfm2.5-thinking:1.2b-bf16 | llm | shuffle | L1 | 10 | first third | 13 | 76.92 | 49.74 | 91.82 |  |
| lfm2.5-thinking:1.2b-bf16 | llm | shuffle | L1 | 10 | middle third | 9 | 77.78 | 45.26 | 93.68 |  |
| lfm2.5-thinking:1.2b-bf16 | llm | shuffle | L1 | 10 | last third | 7 | 57.14 | 25.05 | 84.18 |  |
| lfm2.5-thinking:1.2b-bf16 | llm | shuffle | L2 | 10 | first third | 16 | 68.75 | 44.40 | 85.84 |  |
| lfm2.5-thinking:1.2b-bf16 | llm | shuffle | L2 | 10 | middle third | 10 | 30.00 | 10.78 | 60.32 |  |
| lfm2.5-thinking:1.2b-bf16 | llm | shuffle | L2 | 10 | last third | 3 | 0.00 | 0.00 | 56.15 |  |
| lfm2.5-thinking:1.2b-bf16 | llm | shuffle | L3 | 18 | first third | 27 | 70.37 | 51.52 | 84.15 |  |
| lfm2.5-thinking:1.2b-bf16 | llm | shuffle | L3 | 18 | middle third | 11 | 100.00 | 74.12 | 100.00 |  |
| lfm2.5-thinking:1.2b-bf16 | llm | shuffle | L3 | 18 | last third | 22 | 77.27 | 56.56 | 89.88 |  |
| lfm2.5-thinking:1.2b-bf16 | llm | shuffle | L4 | 25 | first third | 27 | 81.48 | 63.30 | 91.82 |  |
| lfm2.5-thinking:1.2b-bf16 | llm | shuffle | L4 | 25 | middle third | 12 | 83.33 | 55.20 | 95.30 |  |
| lfm2.5-thinking:1.2b-bf16 | llm | shuffle | L4 | 25 | last third | 20 | 90.00 | 69.90 | 97.21 |  |
| lfm2.5-thinking:1.2b-bf16 | llm | shuffle | all | 36 | first third | 24 | 70.83 | 50.83 | 85.09 |  |
| lfm2.5-thinking:1.2b-bf16 | llm | shuffle | all | 36 | middle third | 17 | 88.24 | 65.66 | 96.71 |  |
| lfm2.5-thinking:1.2b-bf16 | llm | shuffle | all | 36 | last third | 16 | 81.25 | 56.99 | 93.41 |  |
| nemotron-3-nano:4b-q4_K_M | llm | shuffle | L1 | 5 | first third | 5 | 40.00 | 11.76 | 76.93 |  |
| nemotron-3-nano:4b-q4_K_M | llm | shuffle | L1 | 5 | middle third | 5 | 40.00 | 11.76 | 76.93 |  |
| nemotron-3-nano:4b-q4_K_M | llm | shuffle | L1 | 5 | last third | 3 | 100.00 | 43.85 | 100.00 |  |
| nemotron-3-nano:4b-q4_K_M | llm | shuffle | L1 | 6 | first third | 2 | 100.00 | 34.24 | 100.00 |  |
| nemotron-3-nano:4b-q4_K_M | llm | shuffle | L1 | 6 | middle third | 3 | 100.00 | 43.85 | 100.00 |  |
| nemotron-3-nano:4b-q4_K_M | llm | shuffle | L1 | 6 | last third | 3 | 100.00 | 43.85 | 100.00 |  |
| nemotron-3-nano:4b-q4_K_M | llm | shuffle | L1 | 10 | first third | 12 | 91.67 | 64.61 | 98.51 |  |
| nemotron-3-nano:4b-q4_K_M | llm | shuffle | L1 | 10 | middle third | 7 | 71.43 | 35.89 | 91.78 |  |
| nemotron-3-nano:4b-q4_K_M | llm | shuffle | L1 | 10 | last third | 6 | 83.33 | 43.65 | 96.99 |  |
| nemotron-3-nano:4b-q4_K_M | llm | shuffle | L2 | 10 | first third | 7 | 57.14 | 25.05 | 84.18 |  |
| nemotron-3-nano:4b-q4_K_M | llm | shuffle | L2 | 10 | middle third | 4 | 75.00 | 30.06 | 95.44 |  |
| nemotron-3-nano:4b-q4_K_M | llm | shuffle | L2 | 10 | last third | 3 | 100.00 | 43.85 | 100.00 |  |
| nemotron-3-nano:4b-q4_K_M | llm | shuffle | L3 | 18 | first third | 22 | 86.36 | 66.66 | 95.25 |  |
| nemotron-3-nano:4b-q4_K_M | llm | shuffle | L3 | 18 | middle third | 8 | 75.00 | 40.93 | 92.85 |  |
| nemotron-3-nano:4b-q4_K_M | llm | shuffle | L3 | 18 | last third | 16 | 75.00 | 50.50 | 89.82 |  |
| nemotron-3-nano:4b-q4_K_M | llm | shuffle | L4 | 25 | first third | 22 | 90.91 | 72.18 | 97.47 |  |
| nemotron-3-nano:4b-q4_K_M | llm | shuffle | L4 | 25 | middle third | 7 | 57.14 | 25.05 | 84.18 |  |
| nemotron-3-nano:4b-q4_K_M | llm | shuffle | L4 | 25 | last third | 13 | 69.23 | 42.37 | 87.32 |  |
| nemotron-3-nano:4b-q4_K_M | llm | shuffle | all | 36 | first third | 18 | 88.89 | 67.20 | 96.90 |  |
| nemotron-3-nano:4b-q4_K_M | llm | shuffle | all | 36 | middle third | 13 | 76.92 | 49.74 | 91.82 |  |
| nemotron-3-nano:4b-q4_K_M | llm | shuffle | all | 36 | last third | 12 | 75.00 | 46.77 | 91.11 |  |
| qwen3.5:0.8b-bf16 | llm | shuffle | L1 | 5 | first third | 9 | 100.00 | 70.08 | 100.00 |  |
| qwen3.5:0.8b-bf16 | llm | shuffle | L1 | 5 | middle third | 6 | 33.33 | 9.68 | 70.00 |  |
| qwen3.5:0.8b-bf16 | llm | shuffle | L1 | 5 | last third | 4 | 50.00 | 15.00 | 85.00 |  |
| qwen3.5:0.8b-bf16 | llm | shuffle | L1 | 6 | first third | 1 | 100.00 | 20.65 | 100.00 |  |
| qwen3.5:0.8b-bf16 | llm | shuffle | L1 | 6 | middle third | 4 | 100.00 | 51.01 | 100.00 |  |
| qwen3.5:0.8b-bf16 | llm | shuffle | L1 | 6 | last third | 4 | 100.00 | 51.01 | 100.00 |  |
| qwen3.5:0.8b-bf16 | llm | shuffle | L1 | 10 | first third | 13 | 100.00 | 77.19 | 100.00 |  |
| qwen3.5:0.8b-bf16 | llm | shuffle | L1 | 10 | middle third | 8 | 87.50 | 52.91 | 97.76 |  |
| qwen3.5:0.8b-bf16 | llm | shuffle | L1 | 10 | last third | 8 | 87.50 | 52.91 | 97.76 |  |
| qwen3.5:0.8b-bf16 | llm | shuffle | L2 | 10 | first third | 15 | 66.67 | 41.71 | 84.82 |  |
| qwen3.5:0.8b-bf16 | llm | shuffle | L2 | 10 | middle third | 11 | 72.73 | 43.43 | 90.25 |  |
| qwen3.5:0.8b-bf16 | llm | shuffle | L2 | 10 | last third | 3 | 66.67 | 20.77 | 93.85 |  |
| qwen3.5:0.8b-bf16 | llm | shuffle | L3 | 18 | first third | 24 | 79.17 | 59.53 | 90.76 |  |
| qwen3.5:0.8b-bf16 | llm | shuffle | L3 | 18 | middle third | 11 | 72.73 | 43.43 | 90.25 |  |
| qwen3.5:0.8b-bf16 | llm | shuffle | L3 | 18 | last third | 21 | 61.90 | 40.88 | 79.25 |  |
| qwen3.5:0.8b-bf16 | llm | shuffle | L4 | 25 | first third | 27 | 74.07 | 55.32 | 86.83 |  |
| qwen3.5:0.8b-bf16 | llm | shuffle | L4 | 25 | middle third | 12 | 75.00 | 46.77 | 91.11 |  |
| qwen3.5:0.8b-bf16 | llm | shuffle | L4 | 25 | last third | 18 | 77.78 | 54.78 | 91.00 |  |
| qwen3.5:0.8b-bf16 | llm | shuffle | all | 36 | first third | 24 | 66.67 | 46.71 | 82.03 |  |
| qwen3.5:0.8b-bf16 | llm | shuffle | all | 36 | middle third | 19 | 78.95 | 56.67 | 91.49 |  |
| qwen3.5:0.8b-bf16 | llm | shuffle | all | 36 | last third | 14 | 71.43 | 45.35 | 88.28 |  |
| qwen3.5:2b-q8_0 | llm | shuffle | L1 | 5 | first third | 8 | 50.00 | 21.52 | 78.48 |  |
| qwen3.5:2b-q8_0 | llm | shuffle | L1 | 5 | middle third | 6 | 33.33 | 9.68 | 70.00 |  |
| qwen3.5:2b-q8_0 | llm | shuffle | L1 | 5 | last third | 4 | 50.00 | 15.00 | 85.00 |  |
| qwen3.5:2b-q8_0 | llm | shuffle | L1 | 6 | first third | 2 | 100.00 | 34.24 | 100.00 |  |
| qwen3.5:2b-q8_0 | llm | shuffle | L1 | 6 | middle third | 4 | 100.00 | 51.01 | 100.00 |  |
| qwen3.5:2b-q8_0 | llm | shuffle | L1 | 6 | last third | 4 | 100.00 | 51.01 | 100.00 |  |
| qwen3.5:2b-q8_0 | llm | shuffle | L1 | 10 | first third | 8 | 100.00 | 67.56 | 100.00 |  |
| qwen3.5:2b-q8_0 | llm | shuffle | L1 | 10 | middle third | 9 | 88.89 | 56.50 | 98.01 |  |
| qwen3.5:2b-q8_0 | llm | shuffle | L1 | 10 | last third | 8 | 100.00 | 67.56 | 100.00 |  |
| qwen3.5:2b-q8_0 | llm | shuffle | L2 | 10 | first third | 14 | 71.43 | 45.35 | 88.28 |  |
| qwen3.5:2b-q8_0 | llm | shuffle | L2 | 10 | middle third | 10 | 70.00 | 39.68 | 89.22 |  |
| qwen3.5:2b-q8_0 | llm | shuffle | L2 | 10 | last third | 2 | 100.00 | 34.24 | 100.00 |  |
| qwen3.5:2b-q8_0 | llm | shuffle | L3 | 18 | first third | 24 | 91.67 | 74.15 | 97.68 |  |
| qwen3.5:2b-q8_0 | llm | shuffle | L3 | 18 | middle third | 9 | 88.89 | 56.50 | 98.01 |  |
| qwen3.5:2b-q8_0 | llm | shuffle | L3 | 18 | last third | 20 | 60.00 | 38.66 | 78.12 |  |
| qwen3.5:2b-q8_0 | llm | shuffle | L4 | 25 | first third | 23 | 91.30 | 73.20 | 97.58 |  |
| qwen3.5:2b-q8_0 | llm | shuffle | L4 | 25 | middle third | 11 | 81.82 | 52.30 | 94.86 |  |
| qwen3.5:2b-q8_0 | llm | shuffle | L4 | 25 | last third | 18 | 72.22 | 49.13 | 87.50 |  |
| qwen3.5:2b-q8_0 | llm | shuffle | all | 36 | first third | 19 | 84.21 | 62.43 | 94.48 |  |
| qwen3.5:2b-q8_0 | llm | shuffle | all | 36 | middle third | 18 | 88.89 | 67.20 | 96.90 |  |
| qwen3.5:2b-q8_0 | llm | shuffle | all | 36 | last third | 12 | 91.67 | 64.61 | 98.51 |  |
| qwen3.5:4b-q4_K_M | llm | shuffle | L3 | 18 | middle third | 1 | 100.00 | 20.65 | 100.00 |  |
| qwen3.5:4b-q4_K_M | llm | shuffle | L3 | 18 | last third | 1 | 100.00 | 20.65 | 100.00 |  |
| qwen3.5:4b-q4_K_M | llm | shuffle | all | 36 | first third | 1 | 100.00 | 20.65 | 100.00 |  |
| tev1:0.8b | s1 | shuffle | L1 | 5 | first third | 10 | 0.00 | 0.00 | 27.75 | 0.278 |
| tev1:0.8b | s1 | shuffle | L1 | 5 | middle third | 6 | 66.67 | 30.00 | 90.32 | 0.455 |
| tev1:0.8b | s1 | shuffle | L1 | 5 | last third | 4 | 100.00 | 51.01 | 100.00 | 0.652 |
| tev1:0.8b | s1 | shuffle | L1 | 6 | first third | 2 | 100.00 | 34.24 | 100.00 | 0.872 |
| tev1:0.8b | s1 | shuffle | L1 | 6 | middle third | 4 | 100.00 | 51.01 | 100.00 | 0.925 |
| tev1:0.8b | s1 | shuffle | L1 | 6 | last third | 4 | 100.00 | 51.01 | 100.00 | 0.946 |
| tev1:0.8b | s1 | shuffle | L2 | 10 | first third | 16 | 75.00 | 50.50 | 89.82 | 0.747 |
| tev1:0.8b | s1 | shuffle | L2 | 10 | middle third | 11 | 90.91 | 62.26 | 98.38 | 0.767 |
| tev1:0.8b | s1 | shuffle | L2 | 10 | last third | 3 | 100.00 | 43.85 | 100.00 | 0.797 |
| tev1:0.8b | s1 | shuffle | L3 | 18 | first third | 10 | 100.00 | 72.25 | 100.00 | 0.747 |
| tev1:0.8b | s1 | shuffle | L3 | 18 | middle third | 6 | 83.33 | 43.65 | 96.99 | 0.734 |
| tev1:0.8b | s1 | shuffle | L3 | 18 | last third | 14 | 100.00 | 78.47 | 100.00 | 0.861 |
| tev1:0.8b | s1 | shuffle | L4 | 25 | first third | 14 | 78.57 | 52.41 | 92.43 | 0.632 |
| tev1:0.8b | s1 | shuffle | L4 | 25 | middle third | 6 | 66.67 | 30.00 | 90.32 | 0.635 |
| tev1:0.8b | s1 | shuffle | L4 | 25 | last third | 10 | 100.00 | 72.25 | 100.00 | 0.739 |
| tev1:0.8b | s1 | shuffle | all | 36 | first third | 14 | 78.57 | 52.41 | 92.43 | 0.581 |
| tev1:0.8b | s1 | shuffle | all | 36 | middle third | 6 | 66.67 | 30.00 | 90.32 | 0.629 |
| tev1:0.8b | s1 | shuffle | all | 36 | last third | 10 | 20.00 | 5.67 | 50.98 | 0.208 |
| tev1:0.8b-bf16 | s1 | shuffle | L1 | 5 | first third | 10 | 0.00 | 0.00 | 27.75 | 0.276 |
| tev1:0.8b-bf16 | s1 | shuffle | L1 | 5 | middle third | 6 | 50.00 | 18.76 | 81.24 | 0.457 |
| tev1:0.8b-bf16 | s1 | shuffle | L1 | 5 | last third | 4 | 100.00 | 51.01 | 100.00 | 0.656 |
| tev1:0.8b-bf16 | s1 | shuffle | L1 | 6 | first third | 2 | 100.00 | 34.24 | 100.00 | 0.890 |
| tev1:0.8b-bf16 | s1 | shuffle | L1 | 6 | middle third | 4 | 100.00 | 51.01 | 100.00 | 0.930 |
| tev1:0.8b-bf16 | s1 | shuffle | L1 | 6 | last third | 4 | 100.00 | 51.01 | 100.00 | 0.952 |
| tev1:0.8b-bf16 | s1 | shuffle | L1 | 10 | first third | 60 | 96.67 | 88.64 | 99.08 | 0.884 |
| tev1:0.8b-bf16 | s1 | shuffle | L1 | 10 | middle third | 46 | 95.65 | 85.47 | 98.80 | 0.878 |
| tev1:0.8b-bf16 | s1 | shuffle | L1 | 10 | last third | 44 | 97.73 | 88.19 | 99.60 | 0.885 |
| tev1:0.8b-bf16 | s1 | shuffle | L2 | 10 | first third | 16 | 75.00 | 50.50 | 89.82 | 0.741 |
| tev1:0.8b-bf16 | s1 | shuffle | L2 | 10 | middle third | 11 | 90.91 | 62.26 | 98.38 | 0.772 |
| tev1:0.8b-bf16 | s1 | shuffle | L2 | 10 | last third | 3 | 100.00 | 43.85 | 100.00 | 0.802 |
| tev1:0.8b-bf16 | s1 | shuffle | L3 | 18 | first third | 71 | 90.14 | 81.02 | 95.14 | 0.823 |
| tev1:0.8b-bf16 | s1 | shuffle | L3 | 18 | middle third | 51 | 94.12 | 84.08 | 97.98 | 0.860 |
| tev1:0.8b-bf16 | s1 | shuffle | L3 | 18 | last third | 58 | 100.00 | 93.79 | 100.00 | 0.930 |
| tev1:0.8b-bf16 | s1 | shuffle | L4 | 25 | first third | 64 | 89.06 | 79.10 | 94.60 | 0.765 |
| tev1:0.8b-bf16 | s1 | shuffle | L4 | 25 | middle third | 51 | 92.16 | 81.50 | 96.91 | 0.865 |
| tev1:0.8b-bf16 | s1 | shuffle | L4 | 25 | last third | 65 | 100.00 | 94.42 | 100.00 | 0.863 |
| tev1:0.8b-bf16 | s1 | shuffle | all | 36 | first third | 69 | 92.75 | 84.13 | 96.87 | 0.713 |
| tev1:0.8b-bf16 | s1 | shuffle | all | 36 | middle third | 64 | 95.31 | 87.10 | 98.39 | 0.856 |
| tev1:0.8b-bf16 | s1 | shuffle | all | 36 | last third | 47 | 21.28 | 11.99 | 34.90 | 0.222 |
| tev1:4b-q4_K_M | s1 | shuffle | L1 | 5 | first third | 10 | 100.00 | 72.25 | 100.00 | 0.753 |
| tev1:4b-q4_K_M | s1 | shuffle | L1 | 5 | middle third | 6 | 100.00 | 60.97 | 100.00 | 0.740 |
| tev1:4b-q4_K_M | s1 | shuffle | L1 | 5 | last third | 4 | 100.00 | 51.01 | 100.00 | 0.615 |
| tev1:4b-q4_K_M | s1 | shuffle | L1 | 6 | first third | 2 | 100.00 | 34.24 | 100.00 | 0.868 |
| tev1:4b-q4_K_M | s1 | shuffle | L1 | 6 | middle third | 4 | 100.00 | 51.01 | 100.00 | 0.925 |
| tev1:4b-q4_K_M | s1 | shuffle | L1 | 6 | last third | 4 | 100.00 | 51.01 | 100.00 | 0.918 |
| tev1:4b-q4_K_M | s1 | shuffle | L1 | 10 | first third | 60 | 100.00 | 93.98 | 100.00 | 0.965 |
| tev1:4b-q4_K_M | s1 | shuffle | L1 | 10 | middle third | 46 | 95.65 | 85.47 | 98.80 | 0.930 |
| tev1:4b-q4_K_M | s1 | shuffle | L1 | 10 | last third | 44 | 90.91 | 78.84 | 96.41 | 0.917 |
| tev1:4b-q4_K_M | s1 | shuffle | L2 | 10 | first third | 16 | 100.00 | 80.64 | 100.00 | 0.927 |
| tev1:4b-q4_K_M | s1 | shuffle | L2 | 10 | middle third | 11 | 100.00 | 74.12 | 100.00 | 0.817 |
| tev1:4b-q4_K_M | s1 | shuffle | L2 | 10 | last third | 3 | 100.00 | 43.85 | 100.00 | 0.750 |
| tev1:4b-q4_K_M | s1 | shuffle | L3 | 18 | first third | 71 | 100.00 | 94.87 | 100.00 | 0.951 |
| tev1:4b-q4_K_M | s1 | shuffle | L3 | 18 | middle third | 51 | 100.00 | 93.00 | 100.00 | 0.965 |
| tev1:4b-q4_K_M | s1 | shuffle | L3 | 18 | last third | 58 | 91.38 | 81.36 | 96.26 | 0.910 |
| tev1:4b-q4_K_M | s1 | shuffle | L4 | 25 | first third | 64 | 95.31 | 87.10 | 98.39 | 0.942 |
| tev1:4b-q4_K_M | s1 | shuffle | L4 | 25 | middle third | 51 | 92.16 | 81.50 | 96.91 | 0.918 |
| tev1:4b-q4_K_M | s1 | shuffle | L4 | 25 | last third | 65 | 90.77 | 81.29 | 95.70 | 0.873 |
| tev1:4b-q4_K_M | s1 | shuffle | all | 36 | first third | 69 | 95.65 | 87.98 | 98.51 | 0.962 |
| tev1:4b-q4_K_M | s1 | shuffle | all | 36 | middle third | 64 | 95.31 | 87.10 | 98.39 | 0.960 |
| tev1:4b-q4_K_M | s1 | shuffle | all | 36 | last third | 47 | 85.11 | 72.31 | 92.59 | 0.835 |


## Tool choice and decision time

Pass rates, their intervals and the times are over the requests that got an answer (`n`): a failed request (Ollama crashed or timed out) is not a wrong choice, and is counted in `failed`. Decision time is choosing the tool plus its arguments (System One: `selection_s + arguments_s`; an LLM: the call that chooses the tool, arguments included), without running the tool or writing the answer, and without the failed requests. The request right after a failed one is also left out of the time (`after_failure`): Ollama reloads the model inside it, and the load time is not recorded. The whole latency is still in pass_summary.csv (`latency_ms_*`).

| model | backend | query | tool_set | tools_count | n | failed | pass_percentage | pass_ci95_low | pass_ci95_high | decision_ms_mean | decision_ms_median | decision_ms_p95 | input_tokens_mean | errors |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| d1-omni:600m-bf16 | s1 | medium | L1 | 5 | 10 | 0 | 30.00 | 10.78 | 60.32 | 161.30 | 150.00 | 219.00 | 225.4 | 0 |
| d1-omni:600m-bf16 | s1 | hard | L1 | 5 | 10 | 0 | 0.00 | 0.00 | 27.75 | 185.20 | 183.50 | 201.00 | 247.0 | 0 |
| d1-omni:600m-bf16 | s1 | simple | L1 | 6 | 10 | 0 | 100.00 | 72.25 | 100.00 | 160.50 | 159.50 | 183.00 | 229.0 | 0 |
| d1-omni:600m-bf16 | s1 | actions_en | L1 | 10 | 10 | 0 | 100.00 | 72.25 | 100.00 | 184.10 | 184.50 | 195.00 | 309.0 | 0 |
| d1-omni:600m-bf16 | s1 | battery_en1 | L1 | 10 | 10 | 0 | 100.00 | 72.25 | 100.00 | 173.80 | 175.50 | 186.00 | 308.0 | 0 |
| d1-omni:600m-bf16 | s1 | battery_en2 | L1 | 10 | 10 | 0 | 100.00 | 72.25 | 100.00 | 183.50 | 184.00 | 205.00 | 308.0 | 0 |
| d1-omni:600m-bf16 | s1 | goto_backpack_en | L1 | 10 | 10 | 0 | 10.00 | 1.79 | 40.42 | 229.40 | 235.00 | 251.00 | 346.0 | 0 |
| d1-omni:600m-bf16 | s1 | goto_person_en | L1 | 10 | 10 | 0 | 0.00 | 0.00 | 27.75 | 231.90 | 234.00 | 263.00 | 343.0 | 0 |
| d1-omni:600m-bf16 | s1 | move_forward_en | L1 | 10 | 10 | 0 | 100.00 | 72.25 | 100.00 | 222.10 | 222.50 | 257.00 | 343.0 | 0 |
| d1-omni:600m-bf16 | s1 | move_left_en | L1 | 10 | 10 | 0 | 100.00 | 72.25 | 100.00 | 219.80 | 221.00 | 240.00 | 339.0 | 0 |
| d1-omni:600m-bf16 | s1 | nodes_en1 | L1 | 10 | 10 | 0 | 100.00 | 72.25 | 100.00 | 175.80 | 174.00 | 200.00 | 307.0 | 0 |
| d1-omni:600m-bf16 | s1 | nodes_en2 | L1 | 10 | 10 | 0 | 100.00 | 72.25 | 100.00 | 173.90 | 172.00 | 206.00 | 308.0 | 0 |
| d1-omni:600m-bf16 | s1 | none_geo | L1 | 10 | 10 | 0 | 100.00 | 72.25 | 100.00 | 190.90 | 192.50 | 203.00 | 309.0 | 0 |
| d1-omni:600m-bf16 | s1 | none_hello | L1 | 10 | 10 | 0 | 60.00 | 31.27 | 83.18 | 182.30 | 188.50 | 204.00 | 308.0 | 0 |
| d1-omni:600m-bf16 | s1 | none_joke | L1 | 10 | 10 | 0 | 100.00 | 72.25 | 100.00 | 180.60 | 182.50 | 188.00 | 307.0 | 0 |
| d1-omni:600m-bf16 | s1 | see_en | L1 | 10 | 10 | 0 | 0.00 | 0.00 | 27.75 | 220.60 | 224.00 | 247.00 | 349.0 | 0 |
| d1-omni:600m-bf16 | s1 | services_en | L1 | 10 | 10 | 0 | 100.00 | 72.25 | 100.00 | 176.40 | 177.00 | 192.00 | 307.0 | 0 |
| d1-omni:600m-bf16 | s1 | stop_en1 | L1 | 10 | 10 | 0 | 100.00 | 72.25 | 100.00 | 181.90 | 181.00 | 202.00 | 304.0 | 0 |
| d1-omni:600m-bf16 | s1 | stop_en2 | L1 | 10 | 10 | 0 | 100.00 | 72.25 | 100.00 | 183.70 | 184.00 | 209.00 | 307.0 | 0 |
| d1-omni:600m-bf16 | s1 | topics_en | L1 | 10 | 10 | 0 | 100.00 | 72.25 | 100.00 | 179.20 | 179.00 | 206.00 | 307.0 | 0 |
| d1-omni:600m-bf16 | s1 | version_en | L1 | 10 | 10 | 0 | 80.00 | 49.02 | 94.33 | 176.20 | 179.50 | 188.00 | 309.0 | 0 |
| d1-omni:600m-bf16 | s1 | simple | L2 | 10 | 10 | 0 | 100.00 | 72.25 | 100.00 | 186.60 | 180.50 | 209.00 | 308.0 | 0 |
| d1-omni:600m-bf16 | s1 | medium | L2 | 10 | 10 | 0 | 0.00 | 0.00 | 27.75 | 166.40 | 165.00 | 181.00 | 307.0 | 0 |
| d1-omni:600m-bf16 | s1 | hard | L2 | 10 | 10 | 0 | 0.00 | 0.00 | 27.75 | 206.30 | 203.00 | 240.00 | 348.0 | 0 |
| d1-omni:600m-bf16 | s1 | simple | L3 | 18 | 10 | 0 | 100.00 | 72.25 | 100.00 | 216.70 | 217.50 | 247.00 | 502.0 | 0 |
| d1-omni:600m-bf16 | s1 | medium | L3 | 18 | 10 | 0 | 0.00 | 0.00 | 27.75 | 216.00 | 218.50 | 243.00 | 501.0 | 0 |
| d1-omni:600m-bf16 | s1 | hard | L3 | 18 | 10 | 0 | 0.00 | 0.00 | 27.75 | 256.70 | 256.50 | 280.00 | 537.0 | 0 |
| d1-omni:600m-bf16 | s1 | actions_en | L3 | 18 | 10 | 0 | 100.00 | 72.25 | 100.00 | 214.20 | 211.00 | 241.00 | 503.0 | 0 |
| d1-omni:600m-bf16 | s1 | battery_en1 | L3 | 18 | 10 | 0 | 100.00 | 72.25 | 100.00 | 221.20 | 216.50 | 303.00 | 502.0 | 0 |
| d1-omni:600m-bf16 | s1 | battery_en2 | L3 | 18 | 10 | 0 | 100.00 | 72.25 | 100.00 | 217.40 | 215.50 | 239.00 | 502.0 | 0 |
| d1-omni:600m-bf16 | s1 | goto_backpack_en | L3 | 18 | 10 | 0 | 0.00 | 0.00 | 27.75 | 258.70 | 253.50 | 287.00 | 535.0 | 0 |
| d1-omni:600m-bf16 | s1 | goto_person_en | L3 | 18 | 10 | 0 | 0.00 | 0.00 | 27.75 | 251.80 | 245.00 | 279.00 | 533.4 | 0 |
| d1-omni:600m-bf16 | s1 | move_forward_en | L3 | 18 | 10 | 0 | 100.00 | 72.25 | 100.00 | 267.30 | 272.50 | 287.00 | 537.0 | 0 |
| d1-omni:600m-bf16 | s1 | move_left_en | L3 | 18 | 10 | 0 | 100.00 | 72.25 | 100.00 | 259.20 | 257.50 | 286.00 | 533.0 | 0 |
| d1-omni:600m-bf16 | s1 | nodes_en1 | L3 | 18 | 10 | 0 | 100.00 | 72.25 | 100.00 | 218.30 | 215.50 | 240.00 | 501.0 | 0 |
| d1-omni:600m-bf16 | s1 | nodes_en2 | L3 | 18 | 10 | 0 | 100.00 | 72.25 | 100.00 | 213.40 | 212.00 | 235.00 | 502.0 | 0 |
| d1-omni:600m-bf16 | s1 | none_geo | L3 | 18 | 10 | 0 | 100.00 | 72.25 | 100.00 | 218.50 | 217.50 | 242.00 | 503.0 | 0 |
| d1-omni:600m-bf16 | s1 | none_hello | L3 | 18 | 10 | 0 | 100.00 | 72.25 | 100.00 | 212.80 | 212.00 | 250.00 | 502.0 | 0 |
| d1-omni:600m-bf16 | s1 | none_joke | L3 | 18 | 10 | 0 | 100.00 | 72.25 | 100.00 | 224.20 | 225.00 | 248.00 | 501.0 | 0 |
| d1-omni:600m-bf16 | s1 | see_en | L3 | 18 | 10 | 0 | 0.00 | 0.00 | 27.75 | 258.40 | 259.00 | 279.00 | 543.0 | 0 |
| d1-omni:600m-bf16 | s1 | services_en | L3 | 18 | 10 | 0 | 100.00 | 72.25 | 100.00 | 215.50 | 216.50 | 238.00 | 501.0 | 0 |
| d1-omni:600m-bf16 | s1 | stop_en1 | L3 | 18 | 10 | 0 | 90.00 | 59.58 | 98.21 | 209.70 | 205.50 | 238.00 | 498.0 | 0 |
| d1-omni:600m-bf16 | s1 | stop_en2 | L3 | 18 | 10 | 0 | 100.00 | 72.25 | 100.00 | 214.80 | 219.00 | 226.00 | 501.0 | 0 |
| d1-omni:600m-bf16 | s1 | topics_en | L3 | 18 | 10 | 0 | 100.00 | 72.25 | 100.00 | 213.00 | 212.00 | 235.00 | 501.0 | 0 |
| d1-omni:600m-bf16 | s1 | version_en | L3 | 18 | 10 | 0 | 30.00 | 10.78 | 60.32 | 216.60 | 219.00 | 235.00 | 503.0 | 0 |
| d1-omni:600m-bf16 | s1 | simple | L4 | 25 | 10 | 0 | 100.00 | 72.25 | 100.00 | 289.50 | 296.00 | 314.00 | 677.0 | 0 |
| d1-omni:600m-bf16 | s1 | medium | L4 | 25 | 10 | 0 | 0.00 | 0.00 | 27.75 | 298.30 | 298.00 | 337.00 | 676.0 | 0 |
| d1-omni:600m-bf16 | s1 | hard | L4 | 25 | 10 | 0 | 0.00 | 0.00 | 27.75 | 340.20 | 333.00 | 429.00 | 712.0 | 0 |
| d1-omni:600m-bf16 | s1 | actions_en | L4 | 25 | 10 | 0 | 60.00 | 31.27 | 83.18 | 284.10 | 285.00 | 308.00 | 681.8 | 0 |
| d1-omni:600m-bf16 | s1 | battery_en1 | L4 | 25 | 10 | 0 | 100.00 | 72.25 | 100.00 | 293.10 | 296.00 | 316.00 | 677.0 | 0 |
| d1-omni:600m-bf16 | s1 | battery_en2 | L4 | 25 | 10 | 0 | 100.00 | 72.25 | 100.00 | 295.90 | 298.00 | 315.00 | 677.0 | 0 |
| d1-omni:600m-bf16 | s1 | goto_backpack_en | L4 | 25 | 10 | 0 | 0.00 | 0.00 | 27.75 | 319.60 | 316.00 | 359.00 | 703.0 | 0 |
| d1-omni:600m-bf16 | s1 | goto_person_en | L4 | 25 | 10 | 0 | 0.00 | 0.00 | 27.75 | 328.10 | 331.50 | 369.00 | 712.0 | 0 |
| d1-omni:600m-bf16 | s1 | move_forward_en | L4 | 25 | 10 | 0 | 100.00 | 72.25 | 100.00 | 335.60 | 336.50 | 353.00 | 712.0 | 0 |
| d1-omni:600m-bf16 | s1 | move_left_en | L4 | 25 | 10 | 0 | 100.00 | 72.25 | 100.00 | 341.30 | 342.50 | 361.00 | 708.0 | 0 |
| d1-omni:600m-bf16 | s1 | nodes_en1 | L4 | 25 | 10 | 0 | 100.00 | 72.25 | 100.00 | 288.00 | 284.00 | 320.00 | 676.0 | 0 |
| d1-omni:600m-bf16 | s1 | nodes_en2 | L4 | 25 | 10 | 0 | 100.00 | 72.25 | 100.00 | 275.20 | 273.50 | 289.00 | 677.0 | 0 |
| d1-omni:600m-bf16 | s1 | none_geo | L4 | 25 | 10 | 0 | 100.00 | 72.25 | 100.00 | 289.10 | 287.00 | 318.00 | 678.0 | 0 |
| d1-omni:600m-bf16 | s1 | none_hello | L4 | 25 | 10 | 0 | 100.00 | 72.25 | 100.00 | 287.80 | 292.50 | 306.00 | 677.0 | 0 |
| d1-omni:600m-bf16 | s1 | none_joke | L4 | 25 | 10 | 0 | 100.00 | 72.25 | 100.00 | 288.90 | 290.50 | 304.00 | 676.0 | 0 |
| d1-omni:600m-bf16 | s1 | see_en | L4 | 25 | 10 | 0 | 0.00 | 0.00 | 27.75 | 329.90 | 332.50 | 360.00 | 718.0 | 0 |
| d1-omni:600m-bf16 | s1 | services_en | L4 | 25 | 10 | 0 | 100.00 | 72.25 | 100.00 | 285.80 | 293.50 | 312.00 | 676.0 | 0 |
| d1-omni:600m-bf16 | s1 | stop_en1 | L4 | 25 | 10 | 0 | 100.00 | 72.25 | 100.00 | 288.00 | 287.50 | 307.00 | 673.0 | 0 |
| d1-omni:600m-bf16 | s1 | stop_en2 | L4 | 25 | 10 | 0 | 100.00 | 72.25 | 100.00 | 291.50 | 294.00 | 314.00 | 676.0 | 0 |
| d1-omni:600m-bf16 | s1 | topics_en | L4 | 25 | 10 | 0 | 100.00 | 72.25 | 100.00 | 288.30 | 285.00 | 322.00 | 676.0 | 0 |
| d1-omni:600m-bf16 | s1 | version_en | L4 | 25 | 10 | 0 | 10.00 | 1.79 | 40.42 | 286.10 | 287.00 | 312.00 | 678.0 | 0 |
| d1-omni:600m-bf16 | s1 | simple | all | 36 | 10 | 0 | 100.00 | 72.25 | 100.00 | 318.70 | 321.00 | 430.00 | 920.0 | 0 |
| d1-omni:600m-bf16 | s1 | medium | all | 36 | 10 | 0 | 0.00 | 0.00 | 27.75 | 327.60 | 325.50 | 347.00 | 919.0 | 0 |
| d1-omni:600m-bf16 | s1 | hard | all | 36 | 10 | 0 | 0.00 | 0.00 | 27.75 | 349.70 | 342.50 | 386.00 | 960.0 | 0 |
| d1-omni:600m-bf16 | s1 | actions_en | all | 36 | 10 | 0 | 80.00 | 49.02 | 94.33 | 309.60 | 312.00 | 336.00 | 921.0 | 0 |
| d1-omni:600m-bf16 | s1 | battery_en1 | all | 36 | 10 | 0 | 100.00 | 72.25 | 100.00 | 307.00 | 306.50 | 338.00 | 920.0 | 0 |
| d1-omni:600m-bf16 | s1 | battery_en2 | all | 36 | 10 | 0 | 100.00 | 72.25 | 100.00 | 317.20 | 319.50 | 334.00 | 920.0 | 0 |
| d1-omni:600m-bf16 | s1 | goto_backpack_en | all | 36 | 10 | 0 | 0.00 | 0.00 | 27.75 | 333.20 | 341.50 | 379.00 | 939.0 | 0 |
| d1-omni:600m-bf16 | s1 | goto_person_en | all | 36 | 10 | 0 | 0.00 | 0.00 | 27.75 | 346.50 | 349.00 | 369.00 | 944.2 | 0 |
| d1-omni:600m-bf16 | s1 | move_forward_en | all | 36 | 10 | 0 | 100.00 | 72.25 | 100.00 | 345.30 | 346.00 | 378.00 | 955.0 | 0 |
| d1-omni:600m-bf16 | s1 | move_left_en | all | 36 | 10 | 0 | 100.00 | 72.25 | 100.00 | 345.90 | 348.00 | 360.00 | 951.0 | 0 |
| d1-omni:600m-bf16 | s1 | nodes_en1 | all | 36 | 10 | 0 | 100.00 | 72.25 | 100.00 | 314.40 | 314.50 | 352.00 | 919.0 | 0 |
| d1-omni:600m-bf16 | s1 | nodes_en2 | all | 36 | 10 | 0 | 100.00 | 72.25 | 100.00 | 312.30 | 313.00 | 326.00 | 920.0 | 0 |
| d1-omni:600m-bf16 | s1 | none_geo | all | 36 | 10 | 0 | 80.00 | 49.02 | 94.33 | 315.30 | 316.50 | 342.00 | 921.0 | 0 |
| d1-omni:600m-bf16 | s1 | none_hello | all | 36 | 10 | 0 | 100.00 | 72.25 | 100.00 | 314.20 | 314.00 | 326.00 | 920.0 | 0 |
| d1-omni:600m-bf16 | s1 | none_joke | all | 36 | 10 | 0 | 100.00 | 72.25 | 100.00 | 318.10 | 321.00 | 331.00 | 919.0 | 0 |
| d1-omni:600m-bf16 | s1 | see_en | all | 36 | 10 | 0 | 0.00 | 0.00 | 27.75 | 347.50 | 345.50 | 378.00 | 961.0 | 0 |
| d1-omni:600m-bf16 | s1 | services_en | all | 36 | 10 | 0 | 90.00 | 59.58 | 98.21 | 316.00 | 317.50 | 353.00 | 919.0 | 0 |
| d1-omni:600m-bf16 | s1 | stop_en1 | all | 36 | 10 | 0 | 100.00 | 72.25 | 100.00 | 314.40 | 315.50 | 327.00 | 916.0 | 0 |
| d1-omni:600m-bf16 | s1 | stop_en2 | all | 36 | 10 | 0 | 100.00 | 72.25 | 100.00 | 304.90 | 304.50 | 331.00 | 919.0 | 0 |
| d1-omni:600m-bf16 | s1 | topics_en | all | 36 | 10 | 0 | 100.00 | 72.25 | 100.00 | 310.70 | 314.50 | 329.00 | 919.0 | 0 |
| d1-omni:600m-bf16 | s1 | version_en | all | 36 | 10 | 0 | 20.00 | 5.67 | 50.98 | 313.30 | 316.00 | 331.00 | 921.0 | 0 |
| d1-omni:latest | s1 | medium | L1 | 5 | 10 | 0 | 30.00 | 10.78 | 60.32 | 146.40 | 145.00 | 168.00 | 225.4 | 0 |
| d1-omni:latest | s1 | hard | L1 | 5 | 10 | 0 | 0.00 | 0.00 | 27.75 | 163.70 | 162.50 | 190.00 | 247.0 | 0 |
| d1-omni:latest | s1 | simple | L1 | 6 | 20 | 0 | 100.00 | 83.89 | 100.00 | 137.25 | 138.50 | 159.00 | 229.0 | 0 |
| d1-omni:latest | s1 | actions_en | L1 | 10 | 10 | 0 | 100.00 | 72.25 | 100.00 | 158.60 | 159.50 | 179.00 | 309.0 | 0 |
| d1-omni:latest | s1 | battery_en1 | L1 | 10 | 10 | 0 | 100.00 | 72.25 | 100.00 | 159.70 | 161.50 | 172.00 | 308.0 | 0 |
| d1-omni:latest | s1 | battery_en2 | L1 | 10 | 10 | 0 | 100.00 | 72.25 | 100.00 | 163.90 | 163.00 | 185.00 | 308.0 | 0 |
| d1-omni:latest | s1 | goto_backpack_en | L1 | 10 | 10 | 0 | 10.00 | 1.79 | 40.42 | 204.50 | 201.00 | 237.00 | 346.0 | 0 |
| d1-omni:latest | s1 | goto_person_en | L1 | 10 | 10 | 0 | 0.00 | 0.00 | 27.75 | 199.20 | 197.50 | 225.00 | 343.0 | 0 |
| d1-omni:latest | s1 | move_forward_en | L1 | 10 | 10 | 0 | 100.00 | 72.25 | 100.00 | 196.40 | 194.00 | 243.00 | 343.0 | 0 |
| d1-omni:latest | s1 | move_left_en | L1 | 10 | 10 | 0 | 100.00 | 72.25 | 100.00 | 195.90 | 194.50 | 212.00 | 339.0 | 0 |
| d1-omni:latest | s1 | nodes_en1 | L1 | 10 | 10 | 0 | 100.00 | 72.25 | 100.00 | 159.40 | 158.00 | 170.00 | 307.0 | 0 |
| d1-omni:latest | s1 | nodes_en2 | L1 | 10 | 10 | 0 | 100.00 | 72.25 | 100.00 | 156.90 | 155.00 | 173.00 | 308.0 | 0 |
| d1-omni:latest | s1 | none_geo | L1 | 10 | 10 | 0 | 100.00 | 72.25 | 100.00 | 160.70 | 161.00 | 171.00 | 309.0 | 0 |
| d1-omni:latest | s1 | none_hello | L1 | 10 | 10 | 0 | 60.00 | 31.27 | 83.18 | 156.40 | 155.50 | 171.00 | 308.0 | 0 |
| d1-omni:latest | s1 | none_joke | L1 | 10 | 10 | 0 | 100.00 | 72.25 | 100.00 | 155.90 | 154.00 | 183.00 | 307.0 | 0 |
| d1-omni:latest | s1 | see_en | L1 | 10 | 10 | 0 | 0.00 | 0.00 | 27.75 | 202.40 | 202.00 | 228.00 | 349.0 | 0 |
| d1-omni:latest | s1 | services_en | L1 | 10 | 10 | 0 | 100.00 | 72.25 | 100.00 | 161.90 | 164.00 | 169.00 | 307.0 | 0 |
| d1-omni:latest | s1 | stop_en1 | L1 | 10 | 10 | 0 | 100.00 | 72.25 | 100.00 | 165.80 | 154.00 | 255.00 | 304.0 | 0 |
| d1-omni:latest | s1 | stop_en2 | L1 | 10 | 10 | 0 | 100.00 | 72.25 | 100.00 | 164.50 | 160.50 | 186.00 | 307.0 | 0 |
| d1-omni:latest | s1 | topics_en | L1 | 10 | 10 | 0 | 100.00 | 72.25 | 100.00 | 156.00 | 155.50 | 169.00 | 307.0 | 0 |
| d1-omni:latest | s1 | version_en | L1 | 10 | 10 | 0 | 80.00 | 49.02 | 94.33 | 155.80 | 154.00 | 184.00 | 309.0 | 0 |
| d1-omni:latest | s1 | simple | L2 | 10 | 20 | 0 | 100.00 | 83.89 | 100.00 | 163.40 | 167.00 | 177.00 | 308.0 | 0 |
| d1-omni:latest | s1 | medium | L2 | 10 | 10 | 0 | 0.00 | 0.00 | 27.75 | 175.80 | 167.00 | 235.00 | 314.2 | 0 |
| d1-omni:latest | s1 | hard | L2 | 10 | 10 | 0 | 0.00 | 0.00 | 27.75 | 207.00 | 207.50 | 233.00 | 348.0 | 0 |
| d1-omni:latest | s1 | simple | L3 | 18 | 20 | 0 | 100.00 | 83.89 | 100.00 | 233.15 | 226.50 | 306.00 | 502.0 | 0 |
| d1-omni:latest | s1 | medium | L3 | 18 | 10 | 0 | 0.00 | 0.00 | 27.75 | 215.60 | 217.50 | 229.00 | 501.0 | 0 |
| d1-omni:latest | s1 | hard | L3 | 18 | 10 | 0 | 0.00 | 0.00 | 27.75 | 262.10 | 259.50 | 281.00 | 537.0 | 0 |
| d1-omni:latest | s1 | actions_en | L3 | 18 | 10 | 0 | 100.00 | 72.25 | 100.00 | 213.50 | 213.50 | 228.00 | 503.0 | 0 |
| d1-omni:latest | s1 | battery_en1 | L3 | 18 | 10 | 0 | 100.00 | 72.25 | 100.00 | 214.20 | 212.50 | 238.00 | 502.0 | 0 |
| d1-omni:latest | s1 | battery_en2 | L3 | 18 | 10 | 0 | 100.00 | 72.25 | 100.00 | 214.00 | 217.50 | 226.00 | 502.0 | 0 |
| d1-omni:latest | s1 | goto_backpack_en | L3 | 18 | 10 | 0 | 0.00 | 0.00 | 27.75 | 255.60 | 255.50 | 279.00 | 535.0 | 0 |
| d1-omni:latest | s1 | goto_person_en | L3 | 18 | 10 | 0 | 0.00 | 0.00 | 27.75 | 255.20 | 258.00 | 292.00 | 533.4 | 0 |
| d1-omni:latest | s1 | move_forward_en | L3 | 18 | 10 | 0 | 100.00 | 72.25 | 100.00 | 252.20 | 249.00 | 269.00 | 537.0 | 0 |
| d1-omni:latest | s1 | move_left_en | L3 | 18 | 10 | 0 | 100.00 | 72.25 | 100.00 | 251.00 | 254.00 | 278.00 | 533.0 | 0 |
| d1-omni:latest | s1 | nodes_en1 | L3 | 18 | 10 | 0 | 100.00 | 72.25 | 100.00 | 217.40 | 213.50 | 247.00 | 501.0 | 0 |
| d1-omni:latest | s1 | nodes_en2 | L3 | 18 | 10 | 0 | 100.00 | 72.25 | 100.00 | 219.30 | 218.00 | 236.00 | 502.0 | 0 |
| d1-omni:latest | s1 | none_geo | L3 | 18 | 10 | 0 | 100.00 | 72.25 | 100.00 | 212.00 | 210.00 | 230.00 | 503.0 | 0 |
| d1-omni:latest | s1 | none_hello | L3 | 18 | 10 | 0 | 100.00 | 72.25 | 100.00 | 214.30 | 215.00 | 235.00 | 502.0 | 0 |
| d1-omni:latest | s1 | none_joke | L3 | 18 | 10 | 0 | 100.00 | 72.25 | 100.00 | 216.50 | 216.00 | 231.00 | 501.0 | 0 |
| d1-omni:latest | s1 | see_en | L3 | 18 | 10 | 0 | 0.00 | 0.00 | 27.75 | 260.00 | 257.50 | 288.00 | 543.0 | 0 |
| d1-omni:latest | s1 | services_en | L3 | 18 | 10 | 0 | 100.00 | 72.25 | 100.00 | 211.60 | 207.50 | 239.00 | 501.0 | 0 |
| d1-omni:latest | s1 | stop_en1 | L3 | 18 | 10 | 0 | 90.00 | 59.58 | 98.21 | 214.10 | 214.00 | 223.00 | 498.0 | 0 |
| d1-omni:latest | s1 | stop_en2 | L3 | 18 | 10 | 0 | 100.00 | 72.25 | 100.00 | 215.80 | 215.00 | 238.00 | 501.0 | 0 |
| d1-omni:latest | s1 | topics_en | L3 | 18 | 10 | 0 | 100.00 | 72.25 | 100.00 | 215.40 | 216.00 | 229.00 | 501.0 | 0 |
| d1-omni:latest | s1 | version_en | L3 | 18 | 10 | 0 | 20.00 | 5.67 | 50.98 | 220.90 | 219.00 | 245.00 | 503.0 | 0 |
| d1-omni:latest | s1 | simple | L4 | 25 | 20 | 0 | 100.00 | 83.89 | 100.00 | 290.35 | 291.50 | 310.00 | 677.0 | 0 |
| d1-omni:latest | s1 | medium | L4 | 25 | 10 | 0 | 0.00 | 0.00 | 27.75 | 284.90 | 283.50 | 311.00 | 676.0 | 0 |
| d1-omni:latest | s1 | hard | L4 | 25 | 10 | 0 | 0.00 | 0.00 | 27.75 | 334.40 | 326.50 | 417.00 | 712.0 | 0 |
| d1-omni:latest | s1 | actions_en | L4 | 25 | 10 | 0 | 60.00 | 31.27 | 83.18 | 274.70 | 273.50 | 296.00 | 681.8 | 0 |
| d1-omni:latest | s1 | battery_en1 | L4 | 25 | 10 | 0 | 100.00 | 72.25 | 100.00 | 275.00 | 278.00 | 288.00 | 677.0 | 0 |
| d1-omni:latest | s1 | battery_en2 | L4 | 25 | 10 | 0 | 100.00 | 72.25 | 100.00 | 277.30 | 276.00 | 312.00 | 677.0 | 0 |
| d1-omni:latest | s1 | goto_backpack_en | L4 | 25 | 10 | 0 | 0.00 | 0.00 | 27.75 | 309.10 | 311.50 | 346.00 | 706.5 | 0 |
| d1-omni:latest | s1 | goto_person_en | L4 | 25 | 10 | 0 | 0.00 | 0.00 | 27.75 | 311.60 | 315.50 | 330.00 | 708.4 | 0 |
| d1-omni:latest | s1 | move_forward_en | L4 | 25 | 10 | 0 | 100.00 | 72.25 | 100.00 | 311.20 | 312.00 | 326.00 | 712.0 | 0 |
| d1-omni:latest | s1 | move_left_en | L4 | 25 | 10 | 0 | 100.00 | 72.25 | 100.00 | 317.90 | 316.00 | 337.00 | 708.0 | 0 |
| d1-omni:latest | s1 | nodes_en1 | L4 | 25 | 10 | 0 | 100.00 | 72.25 | 100.00 | 282.10 | 282.00 | 301.00 | 676.0 | 0 |
| d1-omni:latest | s1 | nodes_en2 | L4 | 25 | 10 | 0 | 100.00 | 72.25 | 100.00 | 278.70 | 278.50 | 290.00 | 677.0 | 0 |
| d1-omni:latest | s1 | none_geo | L4 | 25 | 10 | 0 | 100.00 | 72.25 | 100.00 | 283.30 | 284.50 | 301.00 | 678.0 | 0 |
| d1-omni:latest | s1 | none_hello | L4 | 25 | 10 | 0 | 100.00 | 72.25 | 100.00 | 274.10 | 274.00 | 291.00 | 677.0 | 0 |
| d1-omni:latest | s1 | none_joke | L4 | 25 | 10 | 0 | 100.00 | 72.25 | 100.00 | 277.00 | 278.00 | 286.00 | 676.0 | 0 |
| d1-omni:latest | s1 | see_en | L4 | 25 | 10 | 0 | 0.00 | 0.00 | 27.75 | 313.90 | 310.50 | 344.00 | 718.0 | 0 |
| d1-omni:latest | s1 | services_en | L4 | 25 | 10 | 0 | 100.00 | 72.25 | 100.00 | 274.70 | 275.50 | 290.00 | 676.0 | 0 |
| d1-omni:latest | s1 | stop_en1 | L4 | 25 | 10 | 0 | 100.00 | 72.25 | 100.00 | 278.30 | 280.50 | 292.00 | 673.0 | 0 |
| d1-omni:latest | s1 | stop_en2 | L4 | 25 | 10 | 0 | 100.00 | 72.25 | 100.00 | 275.20 | 273.50 | 297.00 | 676.0 | 0 |
| d1-omni:latest | s1 | topics_en | L4 | 25 | 10 | 0 | 100.00 | 72.25 | 100.00 | 270.30 | 271.00 | 288.00 | 676.0 | 0 |
| d1-omni:latest | s1 | version_en | L4 | 25 | 10 | 0 | 10.00 | 1.79 | 40.42 | 280.70 | 284.00 | 293.00 | 678.0 | 0 |
| d1-omni:latest | s1 | simple | all | 36 | 20 | 0 | 100.00 | 83.89 | 100.00 | 377.75 | 378.50 | 408.00 | 920.0 | 0 |
| d1-omni:latest | s1 | medium | all | 36 | 10 | 0 | 0.00 | 0.00 | 27.75 | 375.90 | 377.00 | 401.00 | 919.0 | 0 |
| d1-omni:latest | s1 | hard | all | 36 | 10 | 0 | 0.00 | 0.00 | 27.75 | 401.70 | 402.00 | 418.00 | 960.0 | 0 |
| d1-omni:latest | s1 | actions_en | all | 36 | 10 | 0 | 80.00 | 49.02 | 94.33 | 357.00 | 358.00 | 370.00 | 921.0 | 0 |
| d1-omni:latest | s1 | battery_en1 | all | 36 | 10 | 0 | 100.00 | 72.25 | 100.00 | 369.60 | 368.00 | 396.00 | 920.0 | 0 |
| d1-omni:latest | s1 | battery_en2 | all | 36 | 10 | 0 | 100.00 | 72.25 | 100.00 | 363.50 | 362.00 | 380.00 | 920.0 | 0 |
| d1-omni:latest | s1 | goto_backpack_en | all | 36 | 10 | 0 | 0.00 | 0.00 | 27.75 | 384.30 | 387.00 | 412.00 | 942.5 | 0 |
| d1-omni:latest | s1 | goto_person_en | all | 36 | 10 | 0 | 0.00 | 0.00 | 27.75 | 388.10 | 390.00 | 416.00 | 944.2 | 0 |
| d1-omni:latest | s1 | move_forward_en | all | 36 | 10 | 0 | 100.00 | 72.25 | 100.00 | 393.90 | 394.50 | 420.00 | 955.0 | 0 |
| d1-omni:latest | s1 | move_left_en | all | 36 | 10 | 0 | 100.00 | 72.25 | 100.00 | 401.10 | 398.50 | 424.00 | 951.0 | 0 |
| d1-omni:latest | s1 | nodes_en1 | all | 36 | 10 | 0 | 100.00 | 72.25 | 100.00 | 366.40 | 365.50 | 385.00 | 919.0 | 0 |
| d1-omni:latest | s1 | nodes_en2 | all | 36 | 10 | 0 | 100.00 | 72.25 | 100.00 | 368.30 | 368.00 | 384.00 | 920.0 | 0 |
| d1-omni:latest | s1 | none_geo | all | 36 | 10 | 0 | 80.00 | 49.02 | 94.33 | 363.60 | 366.50 | 376.00 | 921.0 | 0 |
| d1-omni:latest | s1 | none_hello | all | 36 | 10 | 0 | 100.00 | 72.25 | 100.00 | 363.70 | 364.50 | 377.00 | 920.0 | 0 |
| d1-omni:latest | s1 | none_joke | all | 36 | 10 | 0 | 100.00 | 72.25 | 100.00 | 364.50 | 363.50 | 386.00 | 919.0 | 0 |
| d1-omni:latest | s1 | see_en | all | 36 | 10 | 0 | 0.00 | 0.00 | 27.75 | 406.60 | 407.50 | 425.00 | 961.0 | 0 |
| d1-omni:latest | s1 | services_en | all | 36 | 10 | 0 | 100.00 | 72.25 | 100.00 | 364.20 | 363.00 | 386.00 | 919.0 | 0 |
| d1-omni:latest | s1 | stop_en1 | all | 36 | 10 | 0 | 100.00 | 72.25 | 100.00 | 361.00 | 362.00 | 370.00 | 916.0 | 0 |
| d1-omni:latest | s1 | stop_en2 | all | 36 | 10 | 0 | 100.00 | 72.25 | 100.00 | 360.40 | 359.50 | 384.00 | 919.0 | 0 |
| d1-omni:latest | s1 | topics_en | all | 36 | 10 | 0 | 100.00 | 72.25 | 100.00 | 370.50 | 368.00 | 394.00 | 919.0 | 0 |
| d1-omni:latest | s1 | version_en | all | 36 | 10 | 0 | 20.00 | 5.67 | 50.98 | 368.90 | 367.00 | 383.00 | 921.0 | 0 |
| d1:3b | s1 | actions_en | L1 | 10 | 10 | 0 | 100.00 | 72.25 | 100.00 | 984.00 | 945.50 | 1177.00 | 360.0 | 0 |
| d1:3b | s1 | battery_en1 | L1 | 10 | 10 | 0 | 100.00 | 72.25 | 100.00 | 1063.80 | 1057.50 | 1308.00 | 359.0 | 0 |
| d1:3b | s1 | battery_en2 | L1 | 10 | 10 | 0 | 100.00 | 72.25 | 100.00 | 1088.30 | 1083.50 | 1278.00 | 359.0 | 0 |
| d1:3b | s1 | goto_backpack_en | L1 | 10 | 10 | 0 | 40.00 | 16.82 | 68.73 | 1208.60 | 1134.00 | 1599.00 | 390.4 | 0 |
| d1:3b | s1 | goto_person_en | L1 | 10 | 10 | 0 | 100.00 | 72.25 | 100.00 | 1262.00 | 1246.00 | 1474.00 | 444.0 | 0 |
| d1:3b | s1 | move_forward_en | L1 | 10 | 10 | 0 | 100.00 | 72.25 | 100.00 | 1323.70 | 1332.00 | 1651.00 | 405.0 | 0 |
| d1:3b | s1 | move_left_en | L1 | 10 | 10 | 0 | 100.00 | 72.25 | 100.00 | 1288.70 | 1283.00 | 1445.00 | 401.0 | 0 |
| d1:3b | s1 | nodes_en1 | L1 | 10 | 10 | 0 | 100.00 | 72.25 | 100.00 | 1055.10 | 1054.50 | 1142.00 | 358.0 | 0 |
| d1:3b | s1 | nodes_en2 | L1 | 10 | 10 | 0 | 100.00 | 72.25 | 100.00 | 1034.30 | 1028.00 | 1191.00 | 358.0 | 0 |
| d1:3b | s1 | none_geo | L1 | 10 | 10 | 0 | 100.00 | 72.25 | 100.00 | 1041.40 | 1034.50 | 1198.00 | 360.0 | 0 |
| d1:3b | s1 | none_hello | L1 | 10 | 10 | 0 | 100.00 | 72.25 | 100.00 | 1039.90 | 1029.50 | 1198.00 | 359.0 | 0 |
| d1:3b | s1 | none_joke | L1 | 10 | 10 | 0 | 100.00 | 72.25 | 100.00 | 1039.10 | 1008.50 | 1301.00 | 357.0 | 0 |
| d1:3b | s1 | see_en | L1 | 10 | 10 | 0 | 100.00 | 72.25 | 100.00 | 1037.60 | 1058.00 | 1152.00 | 361.0 | 10 |
| d1:3b | s1 | services_en | L1 | 10 | 10 | 0 | 100.00 | 72.25 | 100.00 | 1078.30 | 1098.50 | 1175.00 | 358.0 | 0 |
| d1:3b | s1 | stop_en1 | L1 | 10 | 10 | 0 | 100.00 | 72.25 | 100.00 | 1013.20 | 1011.50 | 1264.00 | 355.0 | 0 |
| d1:3b | s1 | stop_en2 | L1 | 10 | 10 | 0 | 100.00 | 72.25 | 100.00 | 1027.80 | 967.00 | 1260.00 | 357.0 | 0 |
| d1:3b | s1 | topics_en | L1 | 10 | 10 | 0 | 100.00 | 72.25 | 100.00 | 1059.00 | 1059.00 | 1239.00 | 357.0 | 0 |
| d1:3b | s1 | version_en | L1 | 10 | 10 | 0 | 60.00 | 31.27 | 83.18 | 1017.20 | 1017.50 | 1307.00 | 360.0 | 0 |
| d1:3b | s1 | actions_en | L3 | 18 | 10 | 0 | 100.00 | 72.25 | 100.00 | 1567.70 | 1592.00 | 1835.00 | 573.0 | 0 |
| d1:3b | s1 | battery_en1 | L3 | 18 | 10 | 0 | 100.00 | 72.25 | 100.00 | 1408.10 | 1358.50 | 1785.00 | 572.0 | 0 |
| d1:3b | s1 | battery_en2 | L3 | 18 | 10 | 0 | 100.00 | 72.25 | 100.00 | 1560.80 | 1577.50 | 1767.00 | 572.0 | 0 |
| d1:3b | s1 | goto_backpack_en | L3 | 18 | 10 | 0 | 50.00 | 23.66 | 76.34 | 1587.10 | 1563.00 | 2043.00 | 612.0 | 0 |
| d1:3b | s1 | goto_person_en | L3 | 18 | 10 | 0 | 100.00 | 72.25 | 100.00 | 1708.70 | 1695.00 | 1834.00 | 657.0 | 0 |
| d1:3b | s1 | move_forward_en | L3 | 18 | 10 | 0 | 100.00 | 72.25 | 100.00 | 7690.00 | 1728.50 | 61207.00 | 618.0 | 0 |
| d1:3b | s1 | move_left_en | L3 | 18 | 10 | 0 | 100.00 | 72.25 | 100.00 | 1759.40 | 1733.50 | 2137.00 | 614.0 | 0 |
| d1:3b | s1 | nodes_en1 | L3 | 18 | 10 | 0 | 100.00 | 72.25 | 100.00 | 1495.90 | 1469.50 | 1819.00 | 571.0 | 0 |
| d1:3b | s1 | nodes_en2 | L3 | 18 | 10 | 0 | 100.00 | 72.25 | 100.00 | 1521.90 | 1493.00 | 1782.00 | 571.0 | 0 |
| d1:3b | s1 | none_geo | L3 | 18 | 10 | 0 | 100.00 | 72.25 | 100.00 | 1546.60 | 1516.50 | 1990.00 | 573.0 | 0 |
| d1:3b | s1 | none_hello | L3 | 18 | 10 | 0 | 100.00 | 72.25 | 100.00 | 1562.90 | 1625.50 | 1821.00 | 572.0 | 0 |
| d1:3b | s1 | none_joke | L3 | 18 | 10 | 0 | 100.00 | 72.25 | 100.00 | 1479.00 | 1492.00 | 1663.00 | 570.0 | 0 |
| d1:3b | s1 | see_en | L3 | 18 | 10 | 0 | 100.00 | 72.25 | 100.00 | 1584.80 | 1593.00 | 1715.00 | 574.0 | 10 |
| d1:3b | s1 | services_en | L3 | 18 | 10 | 0 | 100.00 | 72.25 | 100.00 | 1508.00 | 1473.50 | 1682.00 | 571.0 | 0 |
| d1:3b | s1 | stop_en1 | L3 | 18 | 10 | 0 | 100.00 | 72.25 | 100.00 | 1472.00 | 1479.00 | 1712.00 | 568.0 | 0 |
| d1:3b | s1 | stop_en2 | L3 | 18 | 10 | 0 | 100.00 | 72.25 | 100.00 | 1517.60 | 1508.50 | 1738.00 | 570.0 | 0 |
| d1:3b | s1 | topics_en | L3 | 18 | 10 | 0 | 100.00 | 72.25 | 100.00 | 1498.90 | 1541.50 | 1678.00 | 570.0 | 0 |
| d1:3b | s1 | version_en | L3 | 18 | 10 | 0 | 70.00 | 39.68 | 89.22 | 1469.30 | 1399.50 | 1781.00 | 573.0 | 0 |
| d1:3b | s1 | actions_en | L4 | 25 | 10 | 0 | 100.00 | 72.25 | 100.00 | 2898.90 | 2900.50 | 3290.00 | 1307.0 | 0 |
| d1:3b | s1 | battery_en1 | L4 | 25 | 10 | 0 | 100.00 | 72.25 | 100.00 | 3067.60 | 3035.50 | 3440.00 | 1306.0 | 0 |
| d1:3b | s1 | battery_en2 | L4 | 25 | 10 | 0 | 100.00 | 72.25 | 100.00 | 2797.90 | 2784.50 | 3098.00 | 1306.0 | 0 |
| d1:3b | s1 | goto_backpack_en | L4 | 25 | 10 | 0 | 20.00 | 5.67 | 50.98 | 2909.40 | 2902.50 | 3278.00 | 1320.2 | 0 |
| d1:3b | s1 | goto_person_en | L4 | 25 | 10 | 0 | 100.00 | 72.25 | 100.00 | 3254.60 | 3281.00 | 3610.00 | 1391.0 | 0 |
| d1:3b | s1 | move_forward_en | L4 | 25 | 10 | 0 | 100.00 | 72.25 | 100.00 | 3220.00 | 3244.50 | 3403.00 | 1352.0 | 0 |
| d1:3b | s1 | move_left_en | L4 | 25 | 10 | 0 | 100.00 | 72.25 | 100.00 | 3190.10 | 3246.00 | 3400.00 | 1348.0 | 0 |
| d1:3b | s1 | nodes_en1 | L4 | 25 | 10 | 0 | 100.00 | 72.25 | 100.00 | 3059.10 | 3079.00 | 3463.00 | 1305.0 | 0 |
| d1:3b | s1 | nodes_en2 | L4 | 25 | 10 | 0 | 100.00 | 72.25 | 100.00 | 2916.00 | 2902.00 | 3481.00 | 1305.0 | 0 |
| d1:3b | s1 | none_geo | L4 | 25 | 10 | 0 | 100.00 | 72.25 | 100.00 | 2999.40 | 3026.50 | 3241.00 | 1307.0 | 0 |
| d1:3b | s1 | none_hello | L4 | 25 | 10 | 0 | 100.00 | 72.25 | 100.00 | 2999.60 | 3054.50 | 3222.00 | 1306.0 | 0 |
| d1:3b | s1 | none_joke | L4 | 25 | 10 | 0 | 100.00 | 72.25 | 100.00 | 2908.90 | 2949.50 | 3202.00 | 1304.0 | 0 |
| d1:3b | s1 | see_en | L4 | 25 | 10 | 0 | 80.00 | 49.02 | 94.33 | 2997.40 | 2954.00 | 3304.00 | 1308.0 | 8 |
| d1:3b | s1 | services_en | L4 | 25 | 10 | 0 | 100.00 | 72.25 | 100.00 | 3003.90 | 3019.00 | 3434.00 | 1305.0 | 0 |
| d1:3b | s1 | stop_en1 | L4 | 25 | 10 | 0 | 100.00 | 72.25 | 100.00 | 2930.70 | 2942.00 | 3360.00 | 1302.0 | 0 |
| d1:3b | s1 | stop_en2 | L4 | 25 | 10 | 0 | 100.00 | 72.25 | 100.00 | 2969.00 | 2947.00 | 3371.00 | 1304.0 | 0 |
| d1:3b | s1 | topics_en | L4 | 25 | 10 | 0 | 100.00 | 72.25 | 100.00 | 2989.40 | 3007.00 | 3266.00 | 1304.0 | 0 |
| d1:3b | s1 | version_en | L4 | 25 | 10 | 0 | 100.00 | 72.25 | 100.00 | 3020.80 | 2982.00 | 3343.00 | 1307.0 | 0 |
| d1:3b | s1 | actions_en | all | 36 | 10 | 0 | 100.00 | 72.25 | 100.00 | 4226.00 | 4281.00 | 4925.00 | 1778.0 | 0 |
| d1:3b | s1 | battery_en1 | all | 36 | 10 | 0 | 100.00 | 72.25 | 100.00 | 3969.30 | 3921.00 | 4375.00 | 1777.0 | 0 |
| d1:3b | s1 | battery_en2 | all | 36 | 10 | 0 | 100.00 | 72.25 | 100.00 | 4192.20 | 4212.50 | 4825.00 | 1777.0 | 0 |
| d1:3b | s1 | goto_backpack_en | all | 36 | 10 | 0 | 0.00 | 0.00 | 27.75 | 4203.70 | 4206.00 | 4457.00 | 1774.0 | 0 |
| d1:3b | s1 | goto_person_en | all | 36 | 10 | 0 | 100.00 | 72.25 | 100.00 | 4408.20 | 4403.50 | 4728.00 | 1862.0 | 0 |
| d1:3b | s1 | move_forward_en | all | 36 | 10 | 0 | 100.00 | 72.25 | 100.00 | 4157.40 | 4103.00 | 4747.00 | 1823.0 | 0 |
| d1:3b | s1 | move_left_en | all | 36 | 10 | 0 | 100.00 | 72.25 | 100.00 | 4360.10 | 4409.50 | 4584.00 | 1819.0 | 0 |
| d1:3b | s1 | nodes_en1 | all | 36 | 10 | 0 | 100.00 | 72.25 | 100.00 | 4032.10 | 4103.50 | 4310.00 | 1776.0 | 0 |
| d1:3b | s1 | nodes_en2 | all | 36 | 10 | 0 | 100.00 | 72.25 | 100.00 | 4138.70 | 4119.50 | 4591.00 | 1776.0 | 0 |
| d1:3b | s1 | none_geo | all | 36 | 10 | 0 | 100.00 | 72.25 | 100.00 | 4281.20 | 4324.50 | 4526.00 | 1778.0 | 0 |
| d1:3b | s1 | none_hello | all | 36 | 10 | 0 | 100.00 | 72.25 | 100.00 | 4033.80 | 4000.50 | 4623.00 | 1777.0 | 0 |
| d1:3b | s1 | none_joke | all | 36 | 10 | 0 | 100.00 | 72.25 | 100.00 | 4262.00 | 4308.50 | 4486.00 | 1775.0 | 0 |
| d1:3b | s1 | see_en | all | 36 | 10 | 0 | 90.00 | 59.58 | 98.21 | 4088.60 | 4123.50 | 4428.00 | 1779.0 | 9 |
| d1:3b | s1 | services_en | all | 36 | 10 | 0 | 100.00 | 72.25 | 100.00 | 4093.20 | 4049.50 | 4485.00 | 1776.0 | 0 |
| d1:3b | s1 | stop_en1 | all | 36 | 10 | 0 | 100.00 | 72.25 | 100.00 | 4189.50 | 4211.50 | 4617.00 | 1773.0 | 0 |
| d1:3b | s1 | stop_en2 | all | 36 | 10 | 0 | 100.00 | 72.25 | 100.00 | 4095.20 | 4100.50 | 4626.00 | 1775.0 | 0 |
| d1:3b | s1 | topics_en | all | 36 | 10 | 0 | 100.00 | 72.25 | 100.00 | 4136.30 | 4089.50 | 4620.00 | 1775.0 | 0 |
| d1:3b | s1 | version_en | all | 36 | 10 | 0 | 80.00 | 49.02 | 94.33 | 4071.40 | 4086.00 | 4537.00 | 1778.0 | 0 |
| d1:latest | s1 | medium | L1 | 5 | 10 | 0 | 40.00 | 16.82 | 68.73 | 896.90 | 903.00 | 1065.00 | 279.0 | 0 |
| d1:latest | s1 | hard | L1 | 5 | 10 | 0 | 100.00 | 72.25 | 100.00 | 550.40 | 554.50 | 583.00 | 365.0 | 0 |
| d1:latest | s1 | simple | L1 | 6 | 10 | 0 | 100.00 | 72.25 | 100.00 | 960.20 | 928.00 | 1179.00 | 295.0 | 0 |
| d1:latest | s1 | simple | L2 | 10 | 10 | 0 | 100.00 | 72.25 | 100.00 | 1059.70 | 1062.00 | 1188.00 | 359.0 | 0 |
| d1:latest | s1 | medium | L2 | 10 | 10 | 0 | 20.00 | 5.67 | 50.98 | 1010.90 | 1011.00 | 1137.00 | 358.0 | 0 |
| d1:latest | s1 | hard | L2 | 10 | 10 | 0 | 100.00 | 72.25 | 100.00 | 628.30 | 635.50 | 654.00 | 444.0 | 0 |
| d1:latest | s1 | simple | L3 | 18 | 10 | 0 | 100.00 | 72.25 | 100.00 | 1862.00 | 1841.50 | 2182.00 | 572.0 | 0 |
| d1:latest | s1 | medium | L3 | 18 | 10 | 0 | 0.00 | 0.00 | 27.75 | 1808.10 | 1871.00 | 2134.00 | 571.0 | 0 |
| d1:latest | s1 | hard | L3 | 18 | 10 | 0 | 100.00 | 72.25 | 100.00 | 842.20 | 849.50 | 894.00 | 657.0 | 0 |
| d1:latest | s1 | simple | L4 | 25 | 10 | 0 | 100.00 | 72.25 | 100.00 | 3705.70 | 3724.00 | 4136.00 | 1306.0 | 0 |
| d1:latest | s1 | medium | L4 | 25 | 10 | 0 | 0.00 | 0.00 | 27.75 | 3747.10 | 3734.50 | 4149.00 | 1305.0 | 0 |
| d1:latest | s1 | hard | L4 | 25 | 10 | 0 | 100.00 | 72.25 | 100.00 | 1535.60 | 1561.50 | 1587.00 | 1391.0 | 0 |
| d1:latest | s1 | simple | all | 36 | 10 | 0 | 100.00 | 72.25 | 100.00 | 5215.60 | 5331.50 | 5645.00 | 1777.0 | 0 |
| d1:latest | s1 | medium | all | 36 | 10 | 0 | 0.00 | 0.00 | 27.75 | 5036.10 | 5036.50 | 5488.00 | 1776.0 | 0 |
| d1:latest | s1 | hard | all | 36 | 10 | 0 | 100.00 | 72.25 | 100.00 | 1952.00 | 2002.00 | 2042.00 | 1862.0 | 0 |
| granite4:350m | llm | medium | L1 | 5 | 10 | 0 | 80.00 | 49.02 | 94.33 | 898.60 | 833.00 | 1346.00 | 787.0 | 0 |
| granite4:350m | llm | hard | L1 | 5 | 10 | 0 | 100.00 | 72.25 | 100.00 | 1100.80 | 965.00 | 1787.00 | 787.0 | 0 |
| granite4:350m | llm | simple | L1 | 6 | 10 | 0 | 100.00 | 72.25 | 100.00 | 787.20 | 782.00 | 856.00 | 829.0 | 0 |
| granite4:350m | llm | actions_en | L1 | 10 | 10 | 0 | 100.00 | 72.25 | 100.00 | 816.80 | 793.00 | 1016.00 | 997.0 | 0 |
| granite4:350m | llm | battery_en1 | L1 | 10 | 10 | 0 | 100.00 | 72.25 | 100.00 | 792.90 | 786.00 | 894.00 | 996.0 | 0 |
| granite4:350m | llm | battery_en2 | L1 | 10 | 10 | 0 | 100.00 | 72.25 | 100.00 | 796.00 | 801.00 | 825.00 | 996.0 | 0 |
| granite4:350m | llm | goto_backpack_en | L1 | 10 | 10 | 0 | 0.00 | 0.00 | 27.75 | 1118.30 | 1163.00 | 1547.00 | 995.0 | 0 |
| granite4:350m | llm | goto_person_en | L1 | 10 | 10 | 0 | 50.00 | 23.66 | 76.34 | 1081.30 | 958.50 | 1566.00 | 995.0 | 0 |
| granite4:350m | llm | move_forward_en | L1 | 10 | 10 | 0 | 100.00 | 72.25 | 100.00 | 1078.20 | 1057.00 | 1284.00 | 995.0 | 0 |
| granite4:350m | llm | move_left_en | L1 | 10 | 10 | 0 | 100.00 | 72.25 | 100.00 | 936.80 | 924.50 | 1164.00 | 993.0 | 0 |
| granite4:350m | llm | nodes_en1 | L1 | 10 | 10 | 0 | 100.00 | 72.25 | 100.00 | 769.40 | 769.00 | 862.00 | 995.0 | 0 |
| granite4:350m | llm | nodes_en2 | L1 | 10 | 9 | 1 | 100.00 | 70.08 | 100.00 | 755.89 | 754.00 | 792.00 | 996.0 | 1 |
| granite4:350m | llm | none_geo | L1 | 10 | 10 | 0 | 0.00 | 0.00 | 27.75 | 976.90 | 923.00 | 1462.00 | 997.0 | 0 |
| granite4:350m | llm | none_hello | L1 | 10 | 10 | 0 | 80.00 | 49.02 | 94.33 | 765.11 | 751.00 | 876.00 | 996.0 | 0 |
| granite4:350m | llm | none_joke | L1 | 10 | 10 | 0 | 60.00 | 31.27 | 83.18 | 1046.00 | 809.00 | 3146.00 | 995.0 | 0 |
| granite4:350m | llm | see_en | L1 | 10 | 10 | 0 | 100.00 | 72.25 | 100.00 | 864.90 | 849.50 | 1009.00 | 998.0 | 0 |
| granite4:350m | llm | services_en | L1 | 10 | 10 | 0 | 100.00 | 72.25 | 100.00 | 777.30 | 783.50 | 846.00 | 995.0 | 0 |
| granite4:350m | llm | stop_en1 | L1 | 10 | 9 | 1 | 100.00 | 70.08 | 100.00 | 754.22 | 755.00 | 801.00 | 992.0 | 1 |
| granite4:350m | llm | stop_en2 | L1 | 10 | 9 | 1 | 66.67 | 35.42 | 87.94 | 916.89 | 833.00 | 1246.00 | 995.0 | 1 |
| granite4:350m | llm | topics_en | L1 | 10 | 9 | 1 | 100.00 | 70.08 | 100.00 | 807.67 | 799.00 | 854.00 | 995.0 | 1 |
| granite4:350m | llm | version_en | L1 | 10 | 10 | 0 | 100.00 | 72.25 | 100.00 | 804.40 | 800.50 | 863.00 | 997.0 | 0 |
| granite4:350m | llm | simple | L2 | 10 | 10 | 0 | 100.00 | 72.25 | 100.00 | 821.30 | 816.50 | 876.00 | 996.0 | 0 |
| granite4:350m | llm | medium | L2 | 10 | 10 | 0 | 20.00 | 5.67 | 50.98 | 982.90 | 875.00 | 1675.00 | 995.0 | 0 |
| granite4:350m | llm | hard | L2 | 10 | 10 | 0 | 80.00 | 49.02 | 94.33 | 1388.60 | 1521.00 | 1762.00 | 995.0 | 0 |
| granite4:350m | llm | simple | L3 | 18 | 10 | 0 | 100.00 | 72.25 | 100.00 | 959.00 | 959.00 | 1006.00 | 1617.0 | 0 |
| granite4:350m | llm | medium | L3 | 18 | 10 | 0 | 20.00 | 5.67 | 50.98 | 1123.60 | 1005.00 | 1539.00 | 1624.7 | 1 |
| granite4:350m | llm | hard | L3 | 18 | 9 | 1 | 88.89 | 56.50 | 98.01 | 1129.78 | 1099.00 | 1312.00 | 1616.0 | 1 |
| granite4:350m | llm | actions_en | L3 | 18 | 10 | 0 | 90.00 | 59.58 | 98.21 | 1014.00 | 992.50 | 1215.00 | 1618.0 | 0 |
| granite4:350m | llm | battery_en1 | L3 | 18 | 10 | 0 | 100.00 | 72.25 | 100.00 | 972.56 | 947.00 | 1238.00 | 1617.0 | 0 |
| granite4:350m | llm | battery_en2 | L3 | 18 | 10 | 0 | 100.00 | 72.25 | 100.00 | 968.30 | 916.00 | 1244.00 | 1617.0 | 0 |
| granite4:350m | llm | goto_backpack_en | L3 | 18 | 10 | 0 | 0.00 | 0.00 | 27.75 | 1095.10 | 1079.50 | 1327.00 | 1616.0 | 0 |
| granite4:350m | llm | goto_person_en | L3 | 18 | 10 | 0 | 70.00 | 39.68 | 89.22 | 1099.90 | 1076.50 | 1278.00 | 1616.0 | 0 |
| granite4:350m | llm | move_forward_en | L3 | 18 | 10 | 0 | 90.00 | 59.58 | 98.21 | 1202.89 | 1234.00 | 1445.00 | 1624.6 | 1 |
| granite4:350m | llm | move_left_en | L3 | 18 | 10 | 0 | 90.00 | 59.58 | 98.21 | 1137.00 | 1146.00 | 1243.00 | 1614.0 | 0 |
| granite4:350m | llm | nodes_en1 | L3 | 18 | 10 | 0 | 90.00 | 59.58 | 98.21 | 931.33 | 940.00 | 1085.00 | 1616.0 | 0 |
| granite4:350m | llm | nodes_en2 | L3 | 18 | 10 | 0 | 100.00 | 72.25 | 100.00 | 916.78 | 909.00 | 964.00 | 1617.0 | 0 |
| granite4:350m | llm | none_geo | L3 | 18 | 10 | 0 | 70.00 | 39.68 | 89.22 | 1123.40 | 1040.50 | 1635.00 | 1618.0 | 0 |
| granite4:350m | llm | none_hello | L3 | 18 | 10 | 0 | 30.00 | 10.78 | 60.32 | 966.40 | 951.00 | 1130.00 | 1652.5 | 4 |
| granite4:350m | llm | none_joke | L3 | 18 | 9 | 1 | 88.89 | 56.50 | 98.01 | 1012.22 | 1008.00 | 1208.00 | 1616.0 | 1 |
| granite4:350m | llm | see_en | L3 | 18 | 10 | 0 | 90.00 | 59.58 | 98.21 | 1185.30 | 1161.00 | 1562.00 | 1619.0 | 0 |
| granite4:350m | llm | services_en | L3 | 18 | 10 | 0 | 100.00 | 72.25 | 100.00 | 905.30 | 904.50 | 933.00 | 1616.0 | 0 |
| granite4:350m | llm | stop_en1 | L3 | 18 | 10 | 0 | 100.00 | 72.25 | 100.00 | 923.90 | 936.00 | 985.00 | 1613.0 | 0 |
| granite4:350m | llm | stop_en2 | L3 | 18 | 10 | 0 | 90.00 | 59.58 | 98.21 | 2269.70 | 927.50 | 14239.00 | 1616.0 | 0 |
| granite4:350m | llm | topics_en | L3 | 18 | 10 | 0 | 80.00 | 49.02 | 94.33 | 950.11 | 930.00 | 1154.00 | 1624.7 | 1 |
| granite4:350m | llm | version_en | L3 | 18 | 10 | 0 | 100.00 | 72.25 | 100.00 | 961.89 | 951.00 | 1026.00 | 1618.0 | 0 |
| granite4:350m | llm | simple | L4 | 25 | 10 | 0 | 100.00 | 72.25 | 100.00 | 1362.90 | 1367.50 | 1413.00 | 3258.0 | 0 |
| granite4:350m | llm | medium | L4 | 25 | 10 | 0 | 10.00 | 1.79 | 40.42 | 1469.00 | 1427.50 | 1827.00 | 3283.2 | 3 |
| granite4:350m | llm | hard | L4 | 25 | 10 | 0 | 90.00 | 59.58 | 98.21 | 1781.70 | 1701.00 | 2285.00 | 3257.0 | 0 |
| granite4:350m | llm | actions_en | L4 | 25 | 10 | 0 | 100.00 | 72.25 | 100.00 | 1337.44 | 1311.00 | 1471.00 | 3259.0 | 0 |
| granite4:350m | llm | battery_en1 | L4 | 25 | 10 | 0 | 100.00 | 72.25 | 100.00 | 1357.80 | 1350.50 | 1487.00 | 3258.0 | 0 |
| granite4:350m | llm | battery_en2 | L4 | 25 | 9 | 1 | 100.00 | 70.08 | 100.00 | 1326.00 | 1333.00 | 1367.00 | 3258.0 | 1 |
| granite4:350m | llm | goto_backpack_en | L4 | 25 | 10 | 0 | 0.00 | 0.00 | 27.75 | 1533.00 | 1540.00 | 1733.00 | 3265.8 | 1 |
| granite4:350m | llm | goto_person_en | L4 | 25 | 9 | 1 | 66.67 | 35.42 | 87.94 | 1677.00 | 1643.00 | 1933.00 | 3257.0 | 1 |
| granite4:350m | llm | move_forward_en | L4 | 25 | 9 | 1 | 100.00 | 70.08 | 100.00 | 1595.00 | 1586.00 | 1734.00 | 3257.0 | 1 |
| granite4:350m | llm | move_left_en | L4 | 25 | 9 | 1 | 100.00 | 70.08 | 100.00 | 1575.11 | 1574.00 | 1668.00 | 3255.0 | 1 |
| granite4:350m | llm | nodes_en1 | L4 | 25 | 10 | 0 | 90.00 | 59.58 | 98.21 | 1359.11 | 1316.00 | 1572.00 | 3257.0 | 0 |
| granite4:350m | llm | nodes_en2 | L4 | 25 | 10 | 0 | 100.00 | 72.25 | 100.00 | 1325.50 | 1326.50 | 1396.00 | 3258.0 | 0 |
| granite4:350m | llm | none_geo | L4 | 25 | 9 | 1 | 44.44 | 18.88 | 73.34 | 1505.56 | 1441.00 | 1996.00 | 3259.0 | 1 |
| granite4:350m | llm | none_hello | L4 | 25 | 10 | 0 | 90.00 | 59.58 | 98.21 | 1311.00 | 1327.00 | 1366.00 | 3258.0 | 0 |
| granite4:350m | llm | none_joke | L4 | 25 | 9 | 1 | 44.44 | 18.88 | 73.34 | 1475.00 | 1382.00 | 1747.00 | 3276.4 | 3 |
| granite4:350m | llm | see_en | L4 | 25 | 10 | 0 | 80.00 | 49.02 | 94.33 | 1508.90 | 1511.00 | 1753.00 | 3260.0 | 0 |
| granite4:350m | llm | services_en | L4 | 25 | 10 | 0 | 100.00 | 72.25 | 100.00 | 1311.44 | 1302.00 | 1384.00 | 3257.0 | 0 |
| granite4:350m | llm | stop_en1 | L4 | 25 | 10 | 0 | 100.00 | 72.25 | 100.00 | 1279.90 | 1284.50 | 1358.00 | 3254.0 | 0 |
| granite4:350m | llm | stop_en2 | L4 | 25 | 10 | 0 | 90.00 | 59.58 | 98.21 | 1352.40 | 1348.00 | 1449.00 | 3257.0 | 0 |
| granite4:350m | llm | topics_en | L4 | 25 | 10 | 0 | 90.00 | 59.58 | 98.21 | 1334.60 | 1319.50 | 1608.00 | 3257.0 | 0 |
| granite4:350m | llm | version_en | L4 | 25 | 10 | 0 | 100.00 | 72.25 | 100.00 | 1334.10 | 1344.50 | 1401.00 | 3259.0 | 0 |
| granite4:350m | llm | simple | all | 36 | 10 | 0 | 80.00 | 49.02 | 94.33 | 1693.30 | 1672.50 | 1952.00 | 4423.0 | 0 |
| granite4:350m | llm | medium | all | 36 | 10 | 0 | 0.00 | 0.00 | 27.75 | 1721.90 | 1648.50 | 2147.00 | 4465.4 | 5 |
| granite4:350m | llm | hard | all | 36 | 10 | 0 | 100.00 | 72.25 | 100.00 | 2049.56 | 2029.00 | 2567.00 | 4422.0 | 0 |
| granite4:350m | llm | actions_en | all | 36 | 10 | 0 | 100.00 | 72.25 | 100.00 | 1755.70 | 1774.00 | 1900.00 | 4424.0 | 0 |
| granite4:350m | llm | battery_en1 | all | 36 | 10 | 0 | 100.00 | 72.25 | 100.00 | 1664.60 | 1665.50 | 1775.00 | 4423.0 | 0 |
| granite4:350m | llm | battery_en2 | all | 36 | 10 | 0 | 100.00 | 72.25 | 100.00 | 1661.40 | 1656.00 | 1786.00 | 4423.0 | 0 |
| granite4:350m | llm | goto_backpack_en | all | 36 | 10 | 0 | 0.00 | 0.00 | 27.75 | 1801.80 | 1775.50 | 1931.00 | 4439.4 | 2 |
| granite4:350m | llm | goto_person_en | all | 36 | 10 | 0 | 80.00 | 49.02 | 94.33 | 2010.20 | 2030.50 | 2414.00 | 4422.0 | 0 |
| granite4:350m | llm | move_forward_en | all | 36 | 9 | 1 | 100.00 | 70.08 | 100.00 | 1853.44 | 1859.00 | 1949.00 | 4422.0 | 1 |
| granite4:350m | llm | move_left_en | all | 36 | 9 | 1 | 100.00 | 70.08 | 100.00 | 1826.11 | 1851.00 | 1969.00 | 4420.0 | 1 |
| granite4:350m | llm | nodes_en1 | all | 36 | 10 | 0 | 100.00 | 72.25 | 100.00 | 1608.70 | 1594.00 | 1828.00 | 4422.0 | 0 |
| granite4:350m | llm | nodes_en2 | all | 36 | 9 | 1 | 100.00 | 70.08 | 100.00 | 1574.22 | 1575.00 | 1642.00 | 4423.0 | 1 |
| granite4:350m | llm | none_geo | all | 36 | 10 | 0 | 40.00 | 16.82 | 68.73 | 1770.67 | 1750.00 | 1996.00 | 4424.0 | 0 |
| granite4:350m | llm | none_hello | all | 36 | 8 | 2 | 100.00 | 67.56 | 100.00 | 1543.14 | 1534.00 | 1657.00 | 4423.0 | 2 |
| granite4:350m | llm | none_joke | all | 36 | 9 | 1 | 11.11 | 1.99 | 43.50 | 1791.11 | 1739.00 | 2240.00 | 4422.0 | 1 |
| granite4:350m | llm | see_en | all | 36 | 10 | 0 | 80.00 | 49.02 | 94.33 | 1796.80 | 1813.50 | 2005.00 | 4434.0 | 1 |
| granite4:350m | llm | services_en | all | 36 | 10 | 0 | 90.00 | 59.58 | 98.21 | 1578.67 | 1562.00 | 1673.00 | 4430.7 | 1 |
| granite4:350m | llm | stop_en1 | all | 36 | 10 | 0 | 100.00 | 72.25 | 100.00 | 1565.70 | 1575.00 | 1621.00 | 4419.0 | 0 |
| granite4:350m | llm | stop_en2 | all | 36 | 10 | 0 | 90.00 | 59.58 | 98.21 | 1601.20 | 1561.50 | 1935.00 | 4422.0 | 0 |
| granite4:350m | llm | topics_en | all | 36 | 10 | 0 | 90.00 | 59.58 | 98.21 | 1596.80 | 1586.00 | 1721.00 | 4422.0 | 0 |
| granite4:350m | llm | version_en | all | 36 | 10 | 0 | 100.00 | 72.25 | 100.00 | 1605.50 | 1603.50 | 1652.00 | 4424.0 | 0 |
| granite4:3b | llm | medium | L1 | 5 | 8 | 2 | 100.00 | 67.56 | 100.00 | 3753.83 | 3730.50 | 3983.00 | 787.0 | 2 |
| granite4:3b | llm | hard | L1 | 5 | 7 | 3 | 0.00 | 0.00 | 35.43 | 2679.80 | 2740.00 | 2849.00 | 787.0 | 3 |
| granite4:3b | llm | simple | L1 | 6 | 10 | 0 | 100.00 | 72.25 | 100.00 | 2404.70 | 2302.00 | 2989.00 | 829.0 | 0 |
| granite4:3b | llm | actions_en | L1 | 10 | 9 | 1 | 100.00 | 70.08 | 100.00 | 2600.57 | 2615.00 | 2861.00 | 997.0 | 1 |
| granite4:3b | llm | battery_en1 | L1 | 10 | 9 | 1 | 100.00 | 70.08 | 100.00 | 2752.71 | 2898.00 | 3128.00 | 996.0 | 1 |
| granite4:3b | llm | battery_en2 | L1 | 10 | 8 | 2 | 100.00 | 67.56 | 100.00 | 3007.57 | 3012.00 | 3492.00 | 996.0 | 2 |
| granite4:3b | llm | goto_backpack_en | L1 | 10 | 9 | 1 | 100.00 | 70.08 | 100.00 | 2890.71 | 2769.00 | 3215.00 | 995.0 | 1 |
| granite4:3b | llm | goto_person_en | L1 | 10 | 8 | 2 | 100.00 | 67.56 | 100.00 | 3039.33 | 3029.00 | 3265.00 | 995.0 | 2 |
| granite4:3b | llm | move_forward_en | L1 | 10 | 9 | 1 | 100.00 | 70.08 | 100.00 | 3011.12 | 3015.00 | 3261.00 | 995.0 | 1 |
| granite4:3b | llm | move_left_en | L1 | 10 | 8 | 2 | 100.00 | 67.56 | 100.00 | 2689.38 | 2696.50 | 2969.00 | 993.0 | 2 |
| granite4:3b | llm | nodes_en1 | L1 | 10 | 9 | 1 | 100.00 | 70.08 | 100.00 | 2347.71 | 2396.00 | 2491.00 | 995.0 | 1 |
| granite4:3b | llm | nodes_en2 | L1 | 10 | 7 | 3 | 100.00 | 64.57 | 100.00 | 2462.14 | 2417.00 | 2904.00 | 996.0 | 3 |
| granite4:3b | llm | none_geo | L1 | 10 | 10 | 0 | 100.00 | 72.25 | 100.00 | 2098.56 | 2146.00 | 2392.00 | 997.0 | 0 |
| granite4:3b | llm | none_hello | L1 | 10 | 7 | 3 | 100.00 | 64.57 | 100.00 | 2542.00 | 2497.00 | 2699.00 | 996.0 | 3 |
| granite4:3b | llm | none_joke | L1 | 10 | 8 | 2 | 100.00 | 67.56 | 100.00 | 2989.17 | 3005.50 | 3254.00 | 995.0 | 2 |
| granite4:3b | llm | see_en | L1 | 10 | 7 | 3 | 100.00 | 64.57 | 100.00 | 3642.67 | 3669.00 | 3918.00 | 998.0 | 3 |
| granite4:3b | llm | services_en | L1 | 10 | 9 | 1 | 100.00 | 70.08 | 100.00 | 2575.50 | 2620.00 | 2679.00 | 995.0 | 1 |
| granite4:3b | llm | stop_en1 | L1 | 10 | 10 | 0 | 100.00 | 72.25 | 100.00 | 2783.71 | 2762.00 | 3086.00 | 992.0 | 0 |
| granite4:3b | llm | stop_en2 | L1 | 10 | 9 | 1 | 100.00 | 70.08 | 100.00 | 2600.86 | 2667.00 | 2893.00 | 995.0 | 1 |
| granite4:3b | llm | topics_en | L1 | 10 | 9 | 1 | 100.00 | 70.08 | 100.00 | 5928.00 | 2564.00 | 32786.00 | 995.0 | 1 |
| granite4:3b | llm | version_en | L1 | 10 | 10 | 0 | 100.00 | 72.25 | 100.00 | 2673.78 | 2551.00 | 3216.00 | 997.0 | 0 |
| granite4:3b | llm | simple | L2 | 10 | 10 | 0 | 100.00 | 72.25 | 100.00 | 2797.56 | 2796.00 | 3098.00 | 996.0 | 0 |
| granite4:3b | llm | medium | L2 | 10 | 10 | 0 | 100.00 | 72.25 | 100.00 | 4220.67 | 4255.00 | 4328.00 | 995.0 | 0 |
| granite4:3b | llm | hard | L2 | 10 | 10 | 0 | 0.00 | 0.00 | 27.75 | 3329.44 | 3259.00 | 3711.00 | 995.0 | 0 |
| granite4:3b | llm | simple | L3 | 18 | 10 | 0 | 100.00 | 72.25 | 100.00 | 3605.56 | 3542.00 | 4142.00 | 1617.0 | 0 |
| granite4:3b | llm | medium | L3 | 18 | 8 | 2 | 87.50 | 52.91 | 97.76 | 5469.25 | 5056.00 | 8438.00 | 1616.0 | 2 |
| granite4:3b | llm | hard | L3 | 18 | 9 | 1 | 22.22 | 6.32 | 54.74 | 4107.88 | 3969.50 | 5038.00 | 1616.0 | 1 |
| granite4:3b | llm | actions_en | L3 | 18 | 9 | 1 | 100.00 | 70.08 | 100.00 | 3418.88 | 3438.50 | 3697.00 | 1618.0 | 1 |
| granite4:3b | llm | battery_en1 | L3 | 18 | 9 | 1 | 100.00 | 70.08 | 100.00 | 3799.33 | 3882.00 | 4016.00 | 1617.0 | 1 |
| granite4:3b | llm | battery_en2 | L3 | 18 | 7 | 3 | 100.00 | 64.57 | 100.00 | 3567.57 | 3540.00 | 4068.00 | 1617.0 | 3 |
| granite4:3b | llm | goto_backpack_en | L3 | 18 | 9 | 1 | 100.00 | 70.08 | 100.00 | 3808.14 | 3676.00 | 4158.00 | 1616.0 | 1 |
| granite4:3b | llm | goto_person_en | L3 | 18 | 9 | 1 | 88.89 | 56.50 | 98.01 | 3881.71 | 3908.00 | 4088.00 | 1616.0 | 1 |
| granite4:3b | llm | move_forward_en | L3 | 18 | 8 | 2 | 100.00 | 67.56 | 100.00 | 3893.71 | 3864.00 | 4396.00 | 1616.0 | 2 |
| granite4:3b | llm | move_left_en | L3 | 18 | 10 | 0 | 100.00 | 72.25 | 100.00 | 3491.00 | 3494.00 | 3766.00 | 1614.0 | 0 |
| granite4:3b | llm | nodes_en1 | L3 | 18 | 6 | 4 | 100.00 | 60.97 | 100.00 | 3242.20 | 3258.00 | 3372.00 | 1616.0 | 4 |
| granite4:3b | llm | nodes_en2 | L3 | 18 | 9 | 1 | 100.00 | 70.08 | 100.00 | 3469.17 | 3339.00 | 3819.00 | 1617.0 | 1 |
| granite4:3b | llm | none_geo | L3 | 18 | 10 | 0 | 100.00 | 72.25 | 100.00 | 2991.75 | 3047.00 | 3174.00 | 1618.0 | 0 |
| granite4:3b | llm | none_hello | L3 | 18 | 10 | 0 | 100.00 | 72.25 | 100.00 | 3473.67 | 3466.00 | 3782.00 | 1617.0 | 0 |
| granite4:3b | llm | none_joke | L3 | 18 | 7 | 3 | 100.00 | 64.57 | 100.00 | 3953.60 | 3769.00 | 4617.00 | 1616.0 | 3 |
| granite4:3b | llm | see_en | L3 | 18 | 9 | 1 | 100.00 | 70.08 | 100.00 | 4506.38 | 4481.50 | 4946.00 | 1619.0 | 1 |
| granite4:3b | llm | services_en | L3 | 18 | 8 | 2 | 100.00 | 67.56 | 100.00 | 3417.67 | 3387.50 | 3652.00 | 1616.0 | 2 |
| granite4:3b | llm | stop_en1 | L3 | 18 | 9 | 1 | 100.00 | 70.08 | 100.00 | 3355.25 | 3410.00 | 3734.00 | 1613.0 | 1 |
| granite4:3b | llm | stop_en2 | L3 | 18 | 8 | 2 | 100.00 | 67.56 | 100.00 | 3383.57 | 3335.00 | 3699.00 | 1616.0 | 2 |
| granite4:3b | llm | topics_en | L3 | 18 | 9 | 1 | 100.00 | 70.08 | 100.00 | 3444.33 | 3519.00 | 3637.00 | 1616.0 | 1 |
| granite4:3b | llm | version_en | L3 | 18 | 7 | 3 | 100.00 | 64.57 | 100.00 | 8684.67 | 3749.00 | 34295.00 | 1618.0 | 3 |
| granite4:3b | llm | simple | L4 | 25 | 9 | 1 | 100.00 | 70.08 | 100.00 | 6120.44 | 6155.00 | 6587.00 | 3258.0 | 1 |
| granite4:3b | llm | medium | L4 | 25 | 9 | 1 | 77.78 | 45.26 | 93.68 | 11217.88 | 7977.50 | 27479.00 | 3257.0 | 1 |
| granite4:3b | llm | hard | L4 | 25 | 9 | 1 | 33.33 | 12.06 | 64.58 | 7103.12 | 7021.50 | 7788.00 | 3257.0 | 1 |
| granite4:3b | llm | actions_en | L4 | 25 | 7 | 3 | 100.00 | 64.57 | 100.00 | 6109.83 | 6141.00 | 6527.00 | 3259.0 | 3 |
| granite4:3b | llm | battery_en1 | L4 | 25 | 7 | 3 | 100.00 | 64.57 | 100.00 | 6297.57 | 6269.00 | 6636.00 | 3258.0 | 3 |
| granite4:3b | llm | battery_en2 | L4 | 25 | 8 | 2 | 100.00 | 67.56 | 100.00 | 6050.50 | 5969.50 | 6568.00 | 3258.0 | 2 |
| granite4:3b | llm | goto_backpack_en | L4 | 25 | 10 | 0 | 100.00 | 72.25 | 100.00 | 6265.00 | 6246.50 | 6737.00 | 3257.0 | 0 |
| granite4:3b | llm | goto_person_en | L4 | 25 | 8 | 2 | 100.00 | 67.56 | 100.00 | 6742.57 | 6598.00 | 7334.00 | 3257.0 | 2 |
| granite4:3b | llm | move_forward_en | L4 | 25 | 10 | 0 | 100.00 | 72.25 | 100.00 | 6128.11 | 6062.00 | 7010.00 | 3257.0 | 0 |
| granite4:3b | llm | move_left_en | L4 | 25 | 8 | 2 | 100.00 | 67.56 | 100.00 | 5909.50 | 5772.50 | 6473.00 | 3255.0 | 2 |
| granite4:3b | llm | nodes_en1 | L4 | 25 | 9 | 1 | 100.00 | 70.08 | 100.00 | 5954.14 | 5929.00 | 6420.00 | 3257.0 | 1 |
| granite4:3b | llm | nodes_en2 | L4 | 25 | 8 | 2 | 100.00 | 67.56 | 100.00 | 6134.00 | 5976.00 | 6786.00 | 3258.0 | 2 |
| granite4:3b | llm | none_geo | L4 | 25 | 9 | 1 | 100.00 | 70.08 | 100.00 | 5512.38 | 5368.50 | 6324.00 | 3259.0 | 1 |
| granite4:3b | llm | none_hello | L4 | 25 | 10 | 0 | 100.00 | 72.25 | 100.00 | 5923.56 | 5982.00 | 6093.00 | 3258.0 | 0 |
| granite4:3b | llm | none_joke | L4 | 25 | 9 | 1 | 100.00 | 70.08 | 100.00 | 6511.12 | 6519.50 | 6942.00 | 3257.0 | 1 |
| granite4:3b | llm | see_en | L4 | 25 | 10 | 0 | 100.00 | 72.25 | 100.00 | 7249.80 | 7149.00 | 8120.00 | 3260.0 | 0 |
| granite4:3b | llm | services_en | L4 | 25 | 8 | 2 | 100.00 | 67.56 | 100.00 | 5997.43 | 5894.00 | 6590.00 | 3257.0 | 2 |
| granite4:3b | llm | stop_en1 | L4 | 25 | 9 | 1 | 100.00 | 70.08 | 100.00 | 5864.14 | 5955.00 | 5965.00 | 3254.0 | 1 |
| granite4:3b | llm | stop_en2 | L4 | 25 | 10 | 0 | 70.00 | 39.68 | 89.22 | 6118.20 | 6042.00 | 6648.00 | 3257.0 | 0 |
| granite4:3b | llm | topics_en | L4 | 25 | 10 | 0 | 100.00 | 72.25 | 100.00 | 8974.50 | 5878.00 | 36929.00 | 3257.0 | 0 |
| granite4:3b | llm | version_en | L4 | 25 | 8 | 2 | 100.00 | 67.56 | 100.00 | 5799.29 | 5874.00 | 6037.00 | 3259.0 | 2 |
| granite4:3b | llm | simple | all | 36 | 9 | 1 | 100.00 | 70.08 | 100.00 | 8536.89 | 8274.00 | 11297.00 | 4423.0 | 1 |
| granite4:3b | llm | medium | all | 36 | 9 | 1 | 33.33 | 12.06 | 64.58 | 14564.62 | 15382.50 | 20191.00 | 4422.0 | 1 |
| granite4:3b | llm | hard | all | 36 | 9 | 1 | 33.33 | 12.06 | 64.58 | 8881.44 | 8628.00 | 9488.00 | 4422.0 | 1 |
| granite4:3b | llm | actions_en | all | 36 | 9 | 1 | 100.00 | 70.08 | 100.00 | 7800.75 | 7836.00 | 8466.00 | 4424.0 | 1 |
| granite4:3b | llm | battery_en1 | all | 36 | 8 | 2 | 100.00 | 67.56 | 100.00 | 8279.50 | 8286.00 | 8641.00 | 4423.0 | 2 |
| granite4:3b | llm | battery_en2 | all | 36 | 10 | 0 | 100.00 | 72.25 | 100.00 | 7990.80 | 8068.50 | 8531.00 | 4423.0 | 0 |
| granite4:3b | llm | goto_backpack_en | all | 36 | 9 | 1 | 100.00 | 70.08 | 100.00 | 8237.14 | 8232.00 | 8726.00 | 4422.0 | 1 |
| granite4:3b | llm | goto_person_en | all | 36 | 9 | 1 | 88.89 | 56.50 | 98.01 | 8356.14 | 8290.00 | 8696.00 | 4422.0 | 1 |
| granite4:3b | llm | move_forward_en | all | 36 | 10 | 0 | 100.00 | 72.25 | 100.00 | 8531.22 | 8533.00 | 9028.00 | 4422.0 | 0 |
| granite4:3b | llm | move_left_en | all | 36 | 9 | 1 | 100.00 | 70.08 | 100.00 | 8191.25 | 8027.00 | 9077.00 | 4420.0 | 1 |
| granite4:3b | llm | nodes_en1 | all | 36 | 10 | 0 | 100.00 | 72.25 | 100.00 | 8090.00 | 7989.00 | 9399.00 | 4422.0 | 0 |
| granite4:3b | llm | nodes_en2 | all | 36 | 7 | 3 | 100.00 | 64.57 | 100.00 | 7631.80 | 7502.00 | 8031.00 | 4423.0 | 3 |
| granite4:3b | llm | none_geo | all | 36 | 10 | 0 | 100.00 | 72.25 | 100.00 | 10513.00 | 7531.00 | 38333.00 | 4424.0 | 0 |
| granite4:3b | llm | none_hello | all | 36 | 7 | 3 | 100.00 | 64.57 | 100.00 | 7910.60 | 8048.00 | 8078.00 | 4423.0 | 3 |
| granite4:3b | llm | none_joke | all | 36 | 7 | 3 | 100.00 | 64.57 | 100.00 | 8697.50 | 8366.50 | 10213.00 | 4422.0 | 3 |
| granite4:3b | llm | see_en | all | 36 | 8 | 2 | 100.00 | 67.56 | 100.00 | 8874.86 | 9011.00 | 9301.00 | 4425.0 | 2 |
| granite4:3b | llm | services_en | all | 36 | 9 | 1 | 100.00 | 70.08 | 100.00 | 8137.22 | 8003.00 | 9287.00 | 4422.0 | 1 |
| granite4:3b | llm | stop_en1 | all | 36 | 9 | 1 | 88.89 | 56.50 | 98.01 | 9583.17 | 7382.50 | 20618.00 | 4419.0 | 1 |
| granite4:3b | llm | stop_en2 | all | 36 | 9 | 1 | 77.78 | 45.26 | 93.68 | 7640.33 | 7608.00 | 8038.00 | 4422.0 | 1 |
| granite4:3b | llm | topics_en | all | 36 | 10 | 0 | 100.00 | 72.25 | 100.00 | 7798.00 | 7856.00 | 7963.00 | 4422.0 | 0 |
| granite4:3b | llm | version_en | all | 36 | 8 | 2 | 100.00 | 67.56 | 100.00 | 8351.14 | 7931.00 | 9398.00 | 4424.0 | 2 |
| lfm2.5-thinking:1.2b-bf16 | llm | medium | L1 | 5 | 9 | 1 | 0.00 | 0.00 | 29.92 | 28679.38 | 28458.00 | 36565.00 | 803.9 | 1 |
| lfm2.5-thinking:1.2b-bf16 | llm | hard | L1 | 5 | 10 | 0 | 10.00 | 1.79 | 40.42 | 32495.50 | 24427.00 | 63687.00 | 803.6 | 0 |
| lfm2.5-thinking:1.2b-bf16 | llm | simple | L1 | 6 | 7 | 3 | 28.57 | 8.22 | 64.11 | 48111.20 | 44138.00 | 62188.00 | 848.7 | 3 |
| lfm2.5-thinking:1.2b-bf16 | llm | actions_en | L1 | 10 | 2 | 0 | 50.00 | 9.45 | 90.55 | 30430.00 | 30430.00 | 30430.00 | 1029.5 | 0 |
| lfm2.5-thinking:1.2b-bf16 | llm | battery_en1 | L1 | 10 | 2 | 0 | 100.00 | 34.24 | 100.00 | 6926.00 | 6926.00 | 7424.00 | 1028.5 | 0 |
| lfm2.5-thinking:1.2b-bf16 | llm | battery_en2 | L1 | 10 | 2 | 0 | 100.00 | 34.24 | 100.00 | 9124.00 | 9124.00 | 9683.00 | 1028.0 | 0 |
| lfm2.5-thinking:1.2b-bf16 | llm | goto_backpack_en | L1 | 10 | 2 | 0 | 50.00 | 9.45 | 90.55 | 13733.50 | 13733.50 | 17973.00 | 1027.5 | 0 |
| lfm2.5-thinking:1.2b-bf16 | llm | goto_person_en | L1 | 10 | 2 | 0 | 100.00 | 34.24 | 100.00 | 12276.00 | 12276.00 | 18147.00 | 1028.5 | 0 |
| lfm2.5-thinking:1.2b-bf16 | llm | move_forward_en | L1 | 10 | 2 | 0 | 100.00 | 34.24 | 100.00 | 23355.00 | 23355.00 | 30774.00 | 1027.0 | 0 |
| lfm2.5-thinking:1.2b-bf16 | llm | move_left_en | L1 | 10 | 2 | 0 | 100.00 | 34.24 | 100.00 | 22497.50 | 22497.50 | 36578.00 | 1025.0 | 0 |
| lfm2.5-thinking:1.2b-bf16 | llm | nodes_en1 | L1 | 10 | 2 | 0 | 100.00 | 34.24 | 100.00 | 5102.00 | 5102.00 | 5561.00 | 1027.5 | 0 |
| lfm2.5-thinking:1.2b-bf16 | llm | nodes_en2 | L1 | 10 | 1 | 1 | 100.00 | 20.65 | 100.00 | 5378.00 | 5378.00 | 5378.00 | 1028.0 | 1 |
| lfm2.5-thinking:1.2b-bf16 | llm | none_geo | L1 | 10 | 2 | 0 | 100.00 | 34.24 | 100.00 | 14473.50 | 14473.50 | 15374.00 | 1029.0 | 0 |
| lfm2.5-thinking:1.2b-bf16 | llm | none_hello | L1 | 10 | 2 | 0 | 100.00 | 34.24 | 100.00 | 5364.00 | 5364.00 | 5433.00 | 1028.5 | 0 |
| lfm2.5-thinking:1.2b-bf16 | llm | none_joke | L1 | 10 | 2 | 0 | 100.00 | 34.24 | 100.00 | 11146.00 | 11146.00 | 12886.00 | 1027.5 | 0 |
| lfm2.5-thinking:1.2b-bf16 | llm | see_en | L1 | 10 | 2 | 0 | 0.00 | 0.00 | 65.76 | 19522.00 | 19522.00 | 27543.00 | 1030.0 | 0 |
| lfm2.5-thinking:1.2b-bf16 | llm | services_en | L1 | 10 | 2 | 0 | 100.00 | 34.24 | 100.00 | 5687.50 | 5687.50 | 5690.00 | 1027.5 | 0 |
| lfm2.5-thinking:1.2b-bf16 | llm | stop_en1 | L1 | 10 | 2 | 0 | 0.00 | 0.00 | 65.76 | 6248.00 | 6248.00 | 6667.00 | 1024.5 | 0 |
| lfm2.5-thinking:1.2b-bf16 | llm | stop_en2 | L1 | 10 | 2 | 0 | 100.00 | 34.24 | 100.00 | 12481.00 | 12481.00 | 16590.00 | 1027.0 | 0 |
| lfm2.5-thinking:1.2b-bf16 | llm | topics_en | L1 | 10 | 2 | 0 | 0.00 | 0.00 | 65.76 | 30886.00 | 30886.00 | 30886.00 | 1027.0 | 0 |
| lfm2.5-thinking:1.2b-bf16 | llm | version_en | L1 | 10 | 2 | 0 | 100.00 | 34.24 | 100.00 | 14585.50 | 14585.50 | 14845.00 | 1030.0 | 0 |
| lfm2.5-thinking:1.2b-bf16 | llm | simple | L2 | 10 | 10 | 0 | 50.00 | 23.66 | 76.34 | 27840.50 | 24526.50 | 57006.00 | 1028.6 | 0 |
| lfm2.5-thinking:1.2b-bf16 | llm | medium | L2 | 10 | 9 | 1 | 0.00 | 0.00 | 29.92 | 20415.56 | 17276.00 | 53408.00 | 1027.2 | 1 |
| lfm2.5-thinking:1.2b-bf16 | llm | hard | L2 | 10 | 10 | 0 | 90.00 | 59.58 | 98.21 | 23024.00 | 17498.00 | 80413.00 | 1027.3 | 0 |
| lfm2.5-thinking:1.2b-bf16 | llm | simple | L3 | 18 | 10 | 0 | 100.00 | 72.25 | 100.00 | 10182.44 | 9214.00 | 17751.00 | 1760.7 | 0 |
| lfm2.5-thinking:1.2b-bf16 | llm | medium | L3 | 18 | 10 | 0 | 10.00 | 1.79 | 40.42 | 16999.20 | 16734.00 | 27189.00 | 1759.3 | 0 |
| lfm2.5-thinking:1.2b-bf16 | llm | hard | L3 | 18 | 10 | 0 | 100.00 | 72.25 | 100.00 | 15847.60 | 14860.00 | 26257.00 | 1759.7 | 0 |
| lfm2.5-thinking:1.2b-bf16 | llm | actions_en | L3 | 18 | 2 | 0 | 100.00 | 34.24 | 100.00 | 7194.50 | 7194.50 | 7977.00 | 1762.0 | 0 |
| lfm2.5-thinking:1.2b-bf16 | llm | battery_en1 | L3 | 18 | 2 | 0 | 100.00 | 34.24 | 100.00 | 7801.50 | 7801.50 | 7960.00 | 1761.0 | 0 |
| lfm2.5-thinking:1.2b-bf16 | llm | battery_en2 | L3 | 18 | 2 | 0 | 100.00 | 34.24 | 100.00 | 8083.50 | 8083.50 | 8089.00 | 1760.5 | 0 |
| lfm2.5-thinking:1.2b-bf16 | llm | goto_backpack_en | L3 | 18 | 2 | 0 | 100.00 | 34.24 | 100.00 | 12618.00 | 12618.00 | 14741.00 | 1760.0 | 0 |
| lfm2.5-thinking:1.2b-bf16 | llm | goto_person_en | L3 | 18 | 2 | 0 | 100.00 | 34.24 | 100.00 | 8903.50 | 8903.50 | 9057.00 | 1761.0 | 0 |
| lfm2.5-thinking:1.2b-bf16 | llm | move_forward_en | L3 | 18 | 2 | 0 | 100.00 | 34.24 | 100.00 | 21984.50 | 21984.50 | 28128.00 | 1759.5 | 0 |
| lfm2.5-thinking:1.2b-bf16 | llm | move_left_en | L3 | 18 | 2 | 0 | 100.00 | 34.24 | 100.00 | 10877.00 | 10877.00 | 13207.00 | 1758.0 | 0 |
| lfm2.5-thinking:1.2b-bf16 | llm | nodes_en1 | L3 | 18 | 2 | 0 | 100.00 | 34.24 | 100.00 | 5805.50 | 5805.50 | 7078.00 | 1760.0 | 0 |
| lfm2.5-thinking:1.2b-bf16 | llm | nodes_en2 | L3 | 18 | 2 | 0 | 100.00 | 34.24 | 100.00 | 6187.00 | 6187.00 | 6739.00 | 1761.0 | 0 |
| lfm2.5-thinking:1.2b-bf16 | llm | none_geo | L3 | 18 | 2 | 0 | 100.00 | 34.24 | 100.00 | 37946.00 | 37946.00 | 40376.00 | 1761.5 | 0 |
| lfm2.5-thinking:1.2b-bf16 | llm | none_hello | L3 | 18 | 2 | 0 | 100.00 | 34.24 | 100.00 | 5269.50 | 5269.50 | 5583.00 | 1761.0 | 0 |
| lfm2.5-thinking:1.2b-bf16 | llm | none_joke | L3 | 18 | 2 | 0 | 100.00 | 34.24 | 100.00 | 24164.50 | 24164.50 | 29132.00 | 1759.5 | 0 |
| lfm2.5-thinking:1.2b-bf16 | llm | see_en | L3 | 18 | 2 | 0 | 0.00 | 0.00 | 65.76 | 13347.50 | 13347.50 | 14048.00 | 1762.5 | 0 |
| lfm2.5-thinking:1.2b-bf16 | llm | services_en | L3 | 18 | 2 | 0 | 50.00 | 9.45 | 90.55 | 23103.00 | 23103.00 | 40802.00 | 1759.5 | 0 |
| lfm2.5-thinking:1.2b-bf16 | llm | stop_en1 | L3 | 18 | 2 | 0 | 50.00 | 9.45 | 90.55 | 10068.00 | 10068.00 | 13631.00 | 1756.5 | 0 |
| lfm2.5-thinking:1.2b-bf16 | llm | stop_en2 | L3 | 18 | 2 | 0 | 100.00 | 34.24 | 100.00 | 11107.50 | 11107.50 | 11743.00 | 1760.0 | 0 |
| lfm2.5-thinking:1.2b-bf16 | llm | topics_en | L3 | 18 | 2 | 0 | 100.00 | 34.24 | 100.00 | 6050.00 | 6050.00 | 6328.00 | 1759.5 | 0 |
| lfm2.5-thinking:1.2b-bf16 | llm | version_en | L3 | 18 | 2 | 0 | 100.00 | 34.24 | 100.00 | 15888.00 | 15888.00 | 18292.00 | 1761.0 | 0 |
| lfm2.5-thinking:1.2b-bf16 | llm | simple | L4 | 25 | 10 | 0 | 100.00 | 72.25 | 100.00 | 9348.90 | 8351.50 | 14017.00 | 3861.8 | 0 |
| lfm2.5-thinking:1.2b-bf16 | llm | medium | L4 | 25 | 10 | 0 | 40.00 | 16.82 | 68.73 | 14103.00 | 14663.00 | 17613.00 | 3860.6 | 0 |
| lfm2.5-thinking:1.2b-bf16 | llm | hard | L4 | 25 | 9 | 1 | 88.89 | 56.50 | 98.01 | 21858.67 | 20306.00 | 35463.00 | 3860.7 | 1 |
| lfm2.5-thinking:1.2b-bf16 | llm | actions_en | L4 | 25 | 2 | 0 | 100.00 | 34.24 | 100.00 | 13578.50 | 13578.50 | 19516.00 | 3863.0 | 0 |
| lfm2.5-thinking:1.2b-bf16 | llm | battery_en1 | L4 | 25 | 2 | 0 | 100.00 | 34.24 | 100.00 | 7501.50 | 7501.50 | 8201.00 | 3862.0 | 0 |
| lfm2.5-thinking:1.2b-bf16 | llm | battery_en2 | L4 | 25 | 2 | 0 | 100.00 | 34.24 | 100.00 | 9115.50 | 9115.50 | 9398.00 | 3861.5 | 0 |
| lfm2.5-thinking:1.2b-bf16 | llm | goto_backpack_en | L4 | 25 | 2 | 0 | 100.00 | 34.24 | 100.00 | 12716.00 | 12716.00 | 16679.00 | 3861.0 | 0 |
| lfm2.5-thinking:1.2b-bf16 | llm | goto_person_en | L4 | 25 | 2 | 0 | 100.00 | 34.24 | 100.00 | 9811.00 | 9811.00 | 11161.00 | 3861.5 | 0 |
| lfm2.5-thinking:1.2b-bf16 | llm | move_forward_en | L4 | 25 | 2 | 0 | 100.00 | 34.24 | 100.00 | 9217.50 | 9217.50 | 9969.00 | 3861.0 | 0 |
| lfm2.5-thinking:1.2b-bf16 | llm | move_left_en | L4 | 25 | 2 | 0 | 100.00 | 34.24 | 100.00 | 13463.50 | 13463.50 | 16036.00 | 3859.0 | 0 |
| lfm2.5-thinking:1.2b-bf16 | llm | nodes_en1 | L4 | 25 | 2 | 0 | 100.00 | 34.24 | 100.00 | 7430.50 | 7430.50 | 7662.00 | 3860.5 | 0 |
| lfm2.5-thinking:1.2b-bf16 | llm | nodes_en2 | L4 | 25 | 2 | 0 | 100.00 | 34.24 | 100.00 | 5628.50 | 5628.50 | 5698.00 | 3862.0 | 0 |
| lfm2.5-thinking:1.2b-bf16 | llm | none_geo | L4 | 25 | 2 | 0 | 100.00 | 34.24 | 100.00 | 31275.00 | 31275.00 | 34939.00 | 3862.5 | 0 |
| lfm2.5-thinking:1.2b-bf16 | llm | none_hello | L4 | 25 | 2 | 0 | 100.00 | 34.24 | 100.00 | 6118.50 | 6118.50 | 6470.00 | 3861.5 | 0 |
| lfm2.5-thinking:1.2b-bf16 | llm | none_joke | L4 | 25 | 1 | 1 | 100.00 | 20.65 | 100.00 | 31920.00 | 31920.00 | 31920.00 | 3861.0 | 1 |
| lfm2.5-thinking:1.2b-bf16 | llm | see_en | L4 | 25 | 2 | 0 | 0.00 | 0.00 | 65.76 | 16884.50 | 16884.50 | 20174.00 | 3864.0 | 0 |
| lfm2.5-thinking:1.2b-bf16 | llm | services_en | L4 | 25 | 2 | 0 | 100.00 | 34.24 | 100.00 | 6680.50 | 6680.50 | 8261.00 | 3860.5 | 0 |
| lfm2.5-thinking:1.2b-bf16 | llm | stop_en1 | L4 | 25 | 2 | 0 | 100.00 | 34.24 | 100.00 | 7551.00 | 7551.00 | 8181.00 | 3858.0 | 0 |
| lfm2.5-thinking:1.2b-bf16 | llm | stop_en2 | L4 | 25 | 2 | 0 | 100.00 | 34.24 | 100.00 | 8515.50 | 8515.50 | 8637.00 | 3860.5 | 0 |
| lfm2.5-thinking:1.2b-bf16 | llm | topics_en | L4 | 25 | 2 | 0 | 100.00 | 34.24 | 100.00 | 8141.00 | 8141.00 | 11061.00 | 3861.0 | 0 |
| lfm2.5-thinking:1.2b-bf16 | llm | version_en | L4 | 25 | 2 | 0 | 100.00 | 34.24 | 100.00 | 6075.50 | 6075.50 | 6556.00 | 3863.0 | 0 |
| lfm2.5-thinking:1.2b-bf16 | llm | simple | all | 36 | 9 | 1 | 100.00 | 70.08 | 100.00 | 8276.88 | 8425.00 | 9318.00 | 5219.9 | 1 |
| lfm2.5-thinking:1.2b-bf16 | llm | medium | all | 36 | 10 | 0 | 10.00 | 1.79 | 40.42 | 19175.30 | 19853.00 | 29496.00 | 5219.0 | 0 |
| lfm2.5-thinking:1.2b-bf16 | llm | hard | all | 36 | 9 | 1 | 100.00 | 70.08 | 100.00 | 18759.00 | 20114.00 | 27186.00 | 5218.7 | 1 |
| lfm2.5-thinking:1.2b-bf16 | llm | actions_en | all | 36 | 2 | 0 | 100.00 | 34.24 | 100.00 | 9023.50 | 9023.50 | 12149.00 | 5221.0 | 0 |
| lfm2.5-thinking:1.2b-bf16 | llm | battery_en1 | all | 36 | 2 | 0 | 100.00 | 34.24 | 100.00 | 15255.50 | 15255.50 | 23777.00 | 5220.0 | 0 |
| lfm2.5-thinking:1.2b-bf16 | llm | battery_en2 | all | 36 | 2 | 0 | 100.00 | 34.24 | 100.00 | 10633.50 | 10633.50 | 10724.00 | 5220.0 | 0 |
| lfm2.5-thinking:1.2b-bf16 | llm | goto_backpack_en | all | 36 | 2 | 0 | 50.00 | 9.45 | 90.55 | 23754.50 | 23754.50 | 29973.00 | 5218.5 | 0 |
| lfm2.5-thinking:1.2b-bf16 | llm | goto_person_en | all | 36 | 2 | 0 | 100.00 | 34.24 | 100.00 | 9519.00 | 9519.00 | 10867.00 | 5220.0 | 0 |
| lfm2.5-thinking:1.2b-bf16 | llm | move_forward_en | all | 36 | 2 | 0 | 100.00 | 34.24 | 100.00 | 19805.00 | 19805.00 | 28356.00 | 5219.0 | 0 |
| lfm2.5-thinking:1.2b-bf16 | llm | move_left_en | all | 36 | 2 | 0 | 100.00 | 34.24 | 100.00 | 21744.50 | 21744.50 | 30580.00 | 5216.5 | 0 |
| lfm2.5-thinking:1.2b-bf16 | llm | nodes_en1 | all | 36 | 2 | 0 | 100.00 | 34.24 | 100.00 | 7422.00 | 7422.00 | 7801.00 | 5218.5 | 0 |
| lfm2.5-thinking:1.2b-bf16 | llm | nodes_en2 | all | 36 | 2 | 0 | 100.00 | 34.24 | 100.00 | 7838.00 | 7838.00 | 7838.00 | 5219.5 | 0 |
| lfm2.5-thinking:1.2b-bf16 | llm | none_geo | all | 36 | 2 | 0 | 100.00 | 34.24 | 100.00 | 19435.00 | 19435.00 | 24897.00 | 5221.0 | 0 |
| lfm2.5-thinking:1.2b-bf16 | llm | none_hello | all | 36 | 2 | 0 | 100.00 | 34.24 | 100.00 | 11936.50 | 11936.50 | 16063.00 | 5219.5 | 0 |
| lfm2.5-thinking:1.2b-bf16 | llm | none_joke | all | 36 | 2 | 0 | 100.00 | 34.24 | 100.00 | 18024.50 | 18024.50 | 24178.00 | 5219.0 | 0 |
| lfm2.5-thinking:1.2b-bf16 | llm | see_en | all | 36 | 2 | 0 | 50.00 | 9.45 | 90.55 | 22459.50 | 22459.50 | 27685.00 | 5222.0 | 0 |
| lfm2.5-thinking:1.2b-bf16 | llm | services_en | all | 36 | 2 | 0 | 100.00 | 34.24 | 100.00 | 7501.50 | 7501.50 | 8876.00 | 5218.5 | 0 |
| lfm2.5-thinking:1.2b-bf16 | llm | stop_en1 | all | 36 | 2 | 0 | 100.00 | 34.24 | 100.00 | 6269.50 | 6269.50 | 7067.00 | 5215.5 | 0 |
| lfm2.5-thinking:1.2b-bf16 | llm | stop_en2 | all | 36 | 2 | 0 | 100.00 | 34.24 | 100.00 | 11747.00 | 11747.00 | 13338.00 | 5219.0 | 0 |
| lfm2.5-thinking:1.2b-bf16 | llm | topics_en | all | 36 | 1 | 1 | 100.00 | 20.65 | 100.00 | 6360.00 | 6360.00 | 6360.00 | 5218.0 | 1 |
| lfm2.5-thinking:1.2b-bf16 | llm | version_en | all | 36 | 2 | 0 | 50.00 | 9.45 | 90.55 | 8307.00 | 8307.00 | 9965.00 | 5221.0 | 1 |
| nemotron-3-nano:4b-q4_K_M | llm | medium | L1 | 5 | 7 | 3 | 100.00 | 64.57 | 100.00 | 8183.50 | 8183.50 | 8302.00 | 1239.0 | 3 |
| nemotron-3-nano:4b-q4_K_M | llm | hard | L1 | 5 | 6 | 4 | 0.00 | 0.00 | 39.03 | 24218.33 | 17622.00 | 41048.00 | 1239.0 | 4 |
| nemotron-3-nano:4b-q4_K_M | llm | simple | L1 | 6 | 8 | 2 | 100.00 | 67.56 | 100.00 | 5209.60 | 5215.00 | 6202.00 | 1291.0 | 2 |
| nemotron-3-nano:4b-q4_K_M | llm | actions_en | L1 | 10 | 2 | 0 | 100.00 | 34.24 | 100.00 |  |  |  | 1493.0 | 0 |
| nemotron-3-nano:4b-q4_K_M | llm | battery_en1 | L1 | 10 | 2 | 0 | 100.00 | 34.24 | 100.00 | 5861.00 | 5861.00 | 6228.00 | 1492.0 | 0 |
| nemotron-3-nano:4b-q4_K_M | llm | battery_en2 | L1 | 10 | 2 | 0 | 50.00 | 9.45 | 90.55 | 7790.00 | 7790.00 | 7790.00 | 1492.0 | 1 |
| nemotron-3-nano:4b-q4_K_M | llm | goto_backpack_en | L1 | 10 | 2 | 0 | 0.00 | 0.00 | 65.76 | 8129.50 | 8129.50 | 8975.00 | 1491.0 | 0 |
| nemotron-3-nano:4b-q4_K_M | llm | goto_person_en | L1 | 10 | 2 | 0 | 50.00 | 9.45 | 90.55 | 9497.00 | 9497.00 | 9497.00 | 1491.0 | 0 |
| nemotron-3-nano:4b-q4_K_M | llm | move_forward_en | L1 | 10 | 2 | 0 | 100.00 | 34.24 | 100.00 |  |  |  | 1491.0 | 0 |
| nemotron-3-nano:4b-q4_K_M | llm | move_left_en | L1 | 10 | 2 | 0 | 100.00 | 34.24 | 100.00 |  |  |  | 1489.0 | 0 |
| nemotron-3-nano:4b-q4_K_M | llm | nodes_en1 | L1 | 10 | 2 | 0 | 100.00 | 34.24 | 100.00 | 4593.00 | 4593.00 | 4747.00 | 1491.0 | 0 |
| nemotron-3-nano:4b-q4_K_M | llm | nodes_en2 | L1 | 10 | 1 | 1 | 100.00 | 20.65 | 100.00 | 4940.00 | 4940.00 | 4940.00 | 1492.0 | 1 |
| nemotron-3-nano:4b-q4_K_M | llm | none_geo | L1 | 10 | 2 | 0 | 100.00 | 34.24 | 100.00 | 11316.00 | 11316.00 | 11316.00 | 1493.0 | 0 |
| nemotron-3-nano:4b-q4_K_M | llm | none_hello | L1 | 10 | 2 | 0 | 100.00 | 34.24 | 100.00 | 5434.00 | 5434.00 | 5649.00 | 1492.0 | 0 |
| nemotron-3-nano:4b-q4_K_M | llm | none_joke | L1 | 10 | 2 | 0 | 100.00 | 34.24 | 100.00 | 5903.50 | 5903.50 | 5937.00 | 1491.0 | 0 |
| nemotron-3-nano:4b-q4_K_M | llm | see_en | L1 | 10 | 1 | 1 | 100.00 | 20.65 | 100.00 | 7829.00 | 7829.00 | 7829.00 | 1494.0 | 1 |
| nemotron-3-nano:4b-q4_K_M | llm | services_en | L1 | 10 | 2 | 0 | 100.00 | 34.24 | 100.00 | 6246.50 | 6246.50 | 8020.00 | 1491.0 | 0 |
| nemotron-3-nano:4b-q4_K_M | llm | stop_en1 | L1 | 10 | 1 | 1 | 100.00 | 20.65 | 100.00 | 4872.00 | 4872.00 | 4872.00 | 1488.0 | 1 |
| nemotron-3-nano:4b-q4_K_M | llm | stop_en2 | L1 | 10 | 2 | 0 | 100.00 | 34.24 | 100.00 | 4638.00 | 4638.00 | 4638.00 | 1491.0 | 0 |
| nemotron-3-nano:4b-q4_K_M | llm | topics_en | L1 | 10 | 0 | 2 |  |  |  |  |  |  |  | 2 |
| nemotron-3-nano:4b-q4_K_M | llm | version_en | L1 | 10 | 2 | 0 | 100.00 | 34.24 | 100.00 | 4531.00 | 4531.00 | 4531.00 | 1493.0 | 0 |
| nemotron-3-nano:4b-q4_K_M | llm | simple | L2 | 10 | 4 | 6 | 100.00 | 51.01 | 100.00 | 5813.50 | 5834.50 | 6586.00 | 1492.0 | 6 |
| nemotron-3-nano:4b-q4_K_M | llm | medium | L2 | 10 | 6 | 4 | 100.00 | 60.97 | 100.00 | 9624.75 | 9335.50 | 11164.00 | 1491.0 | 4 |
| nemotron-3-nano:4b-q4_K_M | llm | hard | L2 | 10 | 4 | 6 | 0.00 | 0.00 | 48.99 |  |  |  | 1491.0 | 6 |
| nemotron-3-nano:4b-q4_K_M | llm | simple | L3 | 18 | 9 | 1 | 88.89 | 56.50 | 98.01 | 7055.00 | 7183.00 | 7459.00 | 2474.0 | 2 |
| nemotron-3-nano:4b-q4_K_M | llm | medium | L3 | 18 | 8 | 2 | 100.00 | 67.56 | 100.00 | 13414.50 | 12429.50 | 18085.00 | 2473.0 | 2 |
| nemotron-3-nano:4b-q4_K_M | llm | hard | L3 | 18 | 7 | 3 | 28.57 | 8.22 | 64.11 | 20529.00 | 20529.00 | 20529.00 | 2473.0 | 5 |
| nemotron-3-nano:4b-q4_K_M | llm | actions_en | L3 | 18 | 1 | 1 | 100.00 | 20.65 | 100.00 | 6606.00 | 6606.00 | 6606.00 | 2475.0 | 1 |
| nemotron-3-nano:4b-q4_K_M | llm | battery_en1 | L3 | 18 | 2 | 0 | 50.00 | 9.45 | 90.55 | 7243.00 | 7243.00 | 7689.00 | 2474.0 | 1 |
| nemotron-3-nano:4b-q4_K_M | llm | battery_en2 | L3 | 18 | 2 | 0 | 50.00 | 9.45 | 90.55 | 7027.00 | 7027.00 | 7027.00 | 2474.0 | 1 |
| nemotron-3-nano:4b-q4_K_M | llm | goto_backpack_en | L3 | 18 | 1 | 1 | 0.00 | 0.00 | 79.35 | 12575.00 | 12575.00 | 12575.00 | 2473.0 | 1 |
| nemotron-3-nano:4b-q4_K_M | llm | goto_person_en | L3 | 18 | 1 | 1 | 100.00 | 20.65 | 100.00 | 11494.00 | 11494.00 | 11494.00 | 2473.0 | 1 |
| nemotron-3-nano:4b-q4_K_M | llm | move_forward_en | L3 | 18 | 2 | 0 | 100.00 | 34.24 | 100.00 | 11812.00 | 11812.00 | 11812.00 | 2473.0 | 0 |
| nemotron-3-nano:4b-q4_K_M | llm | move_left_en | L3 | 18 | 2 | 0 | 100.00 | 34.24 | 100.00 | 12576.00 | 12576.00 | 13589.00 | 2471.0 | 0 |
| nemotron-3-nano:4b-q4_K_M | llm | nodes_en1 | L3 | 18 | 2 | 0 | 100.00 | 34.24 | 100.00 | 7372.00 | 7372.00 | 7759.00 | 2473.0 | 0 |
| nemotron-3-nano:4b-q4_K_M | llm | nodes_en2 | L3 | 18 | 2 | 0 | 100.00 | 34.24 | 100.00 | 6023.00 | 6023.00 | 6061.00 | 2474.0 | 0 |
| nemotron-3-nano:4b-q4_K_M | llm | none_geo | L3 | 18 | 1 | 1 | 100.00 | 20.65 | 100.00 | 8274.00 | 8274.00 | 8274.00 | 2475.0 | 1 |
| nemotron-3-nano:4b-q4_K_M | llm | none_hello | L3 | 18 | 2 | 0 | 100.00 | 34.24 | 100.00 | 6446.00 | 6446.00 | 6446.00 | 2474.0 | 0 |
| nemotron-3-nano:4b-q4_K_M | llm | none_joke | L3 | 18 | 2 | 0 | 100.00 | 34.24 | 100.00 | 8295.00 | 8295.00 | 9229.00 | 2473.0 | 0 |
| nemotron-3-nano:4b-q4_K_M | llm | see_en | L3 | 18 | 2 | 0 | 100.00 | 34.24 | 100.00 | 12132.00 | 12132.00 | 13284.00 | 2476.0 | 0 |
| nemotron-3-nano:4b-q4_K_M | llm | services_en | L3 | 18 | 2 | 0 | 100.00 | 34.24 | 100.00 | 7267.00 | 7267.00 | 7340.00 | 2473.0 | 0 |
| nemotron-3-nano:4b-q4_K_M | llm | stop_en1 | L3 | 18 | 1 | 1 | 100.00 | 20.65 | 100.00 |  |  |  | 2470.0 | 1 |
| nemotron-3-nano:4b-q4_K_M | llm | stop_en2 | L3 | 18 | 0 | 2 |  |  |  |  |  |  |  | 2 |
| nemotron-3-nano:4b-q4_K_M | llm | topics_en | L3 | 18 | 1 | 1 | 100.00 | 20.65 | 100.00 |  |  |  | 2473.0 | 1 |
| nemotron-3-nano:4b-q4_K_M | llm | version_en | L3 | 18 | 1 | 1 | 100.00 | 20.65 | 100.00 | 7039.00 | 7039.00 | 7039.00 | 2475.0 | 1 |
| nemotron-3-nano:4b-q4_K_M | llm | simple | L4 | 25 | 10 | 0 | 80.00 | 49.02 | 94.33 | 11405.00 | 11116.50 | 14087.00 | 5158.0 | 2 |
| nemotron-3-nano:4b-q4_K_M | llm | medium | L4 | 25 | 7 | 3 | 85.71 | 48.69 | 97.43 | 19469.25 | 19425.50 | 22508.00 | 5157.0 | 3 |
| nemotron-3-nano:4b-q4_K_M | llm | hard | L4 | 25 | 7 | 3 | 28.57 | 8.22 | 64.11 | 27614.00 | 22551.00 | 38045.00 | 5157.0 | 3 |
| nemotron-3-nano:4b-q4_K_M | llm | actions_en | L4 | 25 | 1 | 1 | 0.00 | 0.00 | 79.35 | 13039.00 | 13039.00 | 13039.00 | 5159.0 | 2 |
| nemotron-3-nano:4b-q4_K_M | llm | battery_en1 | L4 | 25 | 2 | 0 | 100.00 | 34.24 | 100.00 | 12378.00 | 12378.00 | 12883.00 | 5158.0 | 0 |
| nemotron-3-nano:4b-q4_K_M | llm | battery_en2 | L4 | 25 | 1 | 1 | 100.00 | 20.65 | 100.00 |  |  |  | 5158.0 | 1 |
| nemotron-3-nano:4b-q4_K_M | llm | goto_backpack_en | L4 | 25 | 2 | 0 | 100.00 | 34.24 | 100.00 | 23212.00 | 23212.00 | 23212.00 | 5157.0 | 0 |
| nemotron-3-nano:4b-q4_K_M | llm | goto_person_en | L4 | 25 | 1 | 1 | 100.00 | 20.65 | 100.00 |  |  |  | 5157.0 | 1 |
| nemotron-3-nano:4b-q4_K_M | llm | move_forward_en | L4 | 25 | 1 | 1 | 100.00 | 20.65 | 100.00 |  |  |  | 5157.0 | 1 |
| nemotron-3-nano:4b-q4_K_M | llm | move_left_en | L4 | 25 | 2 | 0 | 100.00 | 34.24 | 100.00 | 13474.00 | 13474.00 | 14433.00 | 5155.0 | 0 |
| nemotron-3-nano:4b-q4_K_M | llm | nodes_en1 | L4 | 25 | 1 | 1 | 100.00 | 20.65 | 100.00 | 11201.00 | 11201.00 | 11201.00 | 5157.0 | 1 |
| nemotron-3-nano:4b-q4_K_M | llm | nodes_en2 | L4 | 25 | 1 | 1 | 100.00 | 20.65 | 100.00 | 11176.00 | 11176.00 | 11176.00 | 5158.0 | 1 |
| nemotron-3-nano:4b-q4_K_M | llm | none_geo | L4 | 25 | 2 | 0 | 100.00 | 34.24 | 100.00 | 12560.50 | 12560.50 | 13210.00 | 5159.0 | 0 |
| nemotron-3-nano:4b-q4_K_M | llm | none_hello | L4 | 25 | 2 | 0 | 100.00 | 34.24 | 100.00 |  |  |  | 5158.0 | 0 |
| nemotron-3-nano:4b-q4_K_M | llm | none_joke | L4 | 25 | 2 | 0 | 100.00 | 34.24 | 100.00 | 17891.50 | 17891.50 | 23328.00 | 5157.0 | 0 |
| nemotron-3-nano:4b-q4_K_M | llm | see_en | L4 | 25 | 2 | 0 | 100.00 | 34.24 | 100.00 | 15458.00 | 15458.00 | 16343.00 | 5160.0 | 0 |
| nemotron-3-nano:4b-q4_K_M | llm | services_en | L4 | 25 | 2 | 0 | 100.00 | 34.24 | 100.00 | 11361.00 | 11361.00 | 11388.00 | 5157.0 | 0 |
| nemotron-3-nano:4b-q4_K_M | llm | stop_en1 | L4 | 25 | 1 | 1 | 100.00 | 20.65 | 100.00 | 10632.00 | 10632.00 | 10632.00 | 5154.0 | 1 |
| nemotron-3-nano:4b-q4_K_M | llm | stop_en2 | L4 | 25 | 0 | 2 |  |  |  |  |  |  |  | 2 |
| nemotron-3-nano:4b-q4_K_M | llm | topics_en | L4 | 25 | 0 | 2 |  |  |  |  |  |  |  | 2 |
| nemotron-3-nano:4b-q4_K_M | llm | version_en | L4 | 25 | 1 | 1 | 100.00 | 20.65 | 100.00 | 12283.00 | 12283.00 | 12283.00 | 5159.0 | 1 |
| nemotron-3-nano:4b-q4_K_M | llm | simple | all | 36 | 7 | 3 | 100.00 | 64.57 | 100.00 | 15387.20 | 15481.00 | 16516.00 | 6947.0 | 3 |
| nemotron-3-nano:4b-q4_K_M | llm | medium | all | 36 | 7 | 3 | 100.00 | 64.57 | 100.00 | 23922.75 | 22751.00 | 31269.00 | 6946.0 | 3 |
| nemotron-3-nano:4b-q4_K_M | llm | hard | all | 36 | 6 | 4 | 16.67 | 3.01 | 56.35 | 48039.67 | 49191.00 | 63343.00 | 6946.0 | 4 |
| nemotron-3-nano:4b-q4_K_M | llm | actions_en | all | 36 | 2 | 0 | 100.00 | 34.24 | 100.00 | 14889.00 | 14889.00 | 14889.00 | 6948.0 | 0 |
| nemotron-3-nano:4b-q4_K_M | llm | battery_en1 | all | 36 | 2 | 0 | 50.00 | 9.45 | 90.55 | 15980.00 | 15980.00 | 15980.00 | 6947.0 | 1 |
| nemotron-3-nano:4b-q4_K_M | llm | battery_en2 | all | 36 | 2 | 0 | 100.00 | 34.24 | 100.00 | 16318.00 | 16318.00 | 16318.00 | 6947.0 | 0 |
| nemotron-3-nano:4b-q4_K_M | llm | goto_backpack_en | all | 36 | 2 | 0 | 0.00 | 0.00 | 65.76 | 20092.50 | 20092.50 | 23679.00 | 6946.0 | 0 |
| nemotron-3-nano:4b-q4_K_M | llm | goto_person_en | all | 36 | 1 | 1 | 100.00 | 20.65 | 100.00 | 17734.00 | 17734.00 | 17734.00 | 6946.0 | 1 |
| nemotron-3-nano:4b-q4_K_M | llm | move_forward_en | all | 36 | 2 | 0 | 100.00 | 34.24 | 100.00 | 19885.00 | 19885.00 | 19885.00 | 6946.0 | 0 |
| nemotron-3-nano:4b-q4_K_M | llm | move_left_en | all | 36 | 2 | 0 | 100.00 | 34.24 | 100.00 | 17094.00 | 17094.00 | 17094.00 | 6944.0 | 0 |
| nemotron-3-nano:4b-q4_K_M | llm | nodes_en1 | all | 36 | 1 | 1 | 100.00 | 20.65 | 100.00 |  |  |  | 6946.0 | 1 |
| nemotron-3-nano:4b-q4_K_M | llm | nodes_en2 | all | 36 | 2 | 0 | 100.00 | 34.24 | 100.00 | 13834.00 | 13834.00 | 13834.00 | 6947.0 | 0 |
| nemotron-3-nano:4b-q4_K_M | llm | none_geo | all | 36 | 1 | 1 | 100.00 | 20.65 | 100.00 | 14736.00 | 14736.00 | 14736.00 | 6948.0 | 1 |
| nemotron-3-nano:4b-q4_K_M | llm | none_hello | all | 36 | 2 | 0 | 100.00 | 34.24 | 100.00 | 14213.00 | 14213.00 | 14213.00 | 6947.0 | 0 |
| nemotron-3-nano:4b-q4_K_M | llm | none_joke | all | 36 | 2 | 0 | 100.00 | 34.24 | 100.00 | 16412.50 | 16412.50 | 16795.00 | 6946.0 | 0 |
| nemotron-3-nano:4b-q4_K_M | llm | see_en | all | 36 | 2 | 0 | 100.00 | 34.24 | 100.00 | 17514.00 | 17514.00 | 19234.00 | 6949.0 | 0 |
| nemotron-3-nano:4b-q4_K_M | llm | services_en | all | 36 | 2 | 0 | 100.00 | 34.24 | 100.00 | 14854.00 | 14854.00 | 14854.00 | 6946.0 | 0 |
| nemotron-3-nano:4b-q4_K_M | llm | stop_en1 | all | 36 | 1 | 1 | 100.00 | 20.65 | 100.00 | 14466.00 | 14466.00 | 14466.00 | 6943.0 | 1 |
| nemotron-3-nano:4b-q4_K_M | llm | stop_en2 | all | 36 | 1 | 1 | 100.00 | 20.65 | 100.00 | 15398.00 | 15398.00 | 15398.00 | 6946.0 | 1 |
| nemotron-3-nano:4b-q4_K_M | llm | topics_en | all | 36 | 0 | 2 |  |  |  |  |  |  |  | 2 |
| nemotron-3-nano:4b-q4_K_M | llm | version_en | all | 36 | 1 | 1 | 100.00 | 20.65 | 100.00 |  |  |  | 6948.0 | 1 |
| qwen3.5:0.8b-bf16 | llm | medium | L1 | 5 | 9 | 1 | 55.56 | 26.66 | 81.12 | 14911.44 | 15477.00 | 23445.00 | 982.0 | 1 |
| qwen3.5:0.8b-bf16 | llm | hard | L1 | 5 | 10 | 0 | 80.00 | 49.02 | 94.33 | 12880.78 | 10771.00 | 22279.00 | 982.0 | 0 |
| qwen3.5:0.8b-bf16 | llm | simple | L1 | 6 | 9 | 1 | 100.00 | 70.08 | 100.00 | 4129.56 | 4005.00 | 5573.00 | 1034.0 | 1 |
| qwen3.5:0.8b-bf16 | llm | actions_en | L1 | 10 | 2 | 0 | 100.00 | 34.24 | 100.00 | 4859.00 | 4859.00 | 5827.00 | 1243.0 | 0 |
| qwen3.5:0.8b-bf16 | llm | battery_en1 | L1 | 10 | 2 | 0 | 100.00 | 34.24 | 100.00 | 5660.00 | 5660.00 | 5931.00 | 1242.0 | 0 |
| qwen3.5:0.8b-bf16 | llm | battery_en2 | L1 | 10 | 2 | 0 | 100.00 | 34.24 | 100.00 | 6927.00 | 6927.00 | 6927.00 | 1242.0 | 0 |
| qwen3.5:0.8b-bf16 | llm | goto_backpack_en | L1 | 10 | 2 | 0 | 100.00 | 34.24 | 100.00 | 10046.00 | 10046.00 | 11018.00 | 1241.0 | 0 |
| qwen3.5:0.8b-bf16 | llm | goto_person_en | L1 | 10 | 2 | 0 | 0.00 | 0.00 | 65.76 | 7077.50 | 7077.50 | 7790.00 | 1241.0 | 0 |
| qwen3.5:0.8b-bf16 | llm | move_forward_en | L1 | 10 | 2 | 0 | 100.00 | 34.24 | 100.00 | 15231.50 | 15231.50 | 18342.00 | 1241.0 | 0 |
| qwen3.5:0.8b-bf16 | llm | move_left_en | L1 | 10 | 1 | 1 | 100.00 | 20.65 | 100.00 | 27717.00 | 27717.00 | 27717.00 | 1239.0 | 1 |
| qwen3.5:0.8b-bf16 | llm | nodes_en1 | L1 | 10 | 2 | 0 | 100.00 | 34.24 | 100.00 | 3812.00 | 3812.00 | 3812.00 | 1241.0 | 0 |
| qwen3.5:0.8b-bf16 | llm | nodes_en2 | L1 | 10 | 2 | 0 | 100.00 | 34.24 | 100.00 | 5394.50 | 5394.50 | 5608.00 | 1242.0 | 0 |
| qwen3.5:0.8b-bf16 | llm | none_geo | L1 | 10 | 1 | 1 | 100.00 | 20.65 | 100.00 | 15277.00 | 15277.00 | 15277.00 | 1243.0 | 1 |
| qwen3.5:0.8b-bf16 | llm | none_hello | L1 | 10 | 2 | 0 | 100.00 | 34.24 | 100.00 | 17348.00 | 17348.00 | 17348.00 | 1242.0 | 0 |
| qwen3.5:0.8b-bf16 | llm | none_joke | L1 | 10 | 2 | 0 | 50.00 | 9.45 | 90.55 | 5395.00 | 5395.00 | 5748.00 | 1241.0 | 0 |
| qwen3.5:0.8b-bf16 | llm | see_en | L1 | 10 | 2 | 0 | 100.00 | 34.24 | 100.00 | 10875.00 | 10875.00 | 10875.00 | 1244.0 | 0 |
| qwen3.5:0.8b-bf16 | llm | services_en | L1 | 10 | 2 | 0 | 100.00 | 34.24 | 100.00 | 4661.00 | 4661.00 | 5089.00 | 1241.0 | 0 |
| qwen3.5:0.8b-bf16 | llm | stop_en1 | L1 | 10 | 2 | 0 | 100.00 | 34.24 | 100.00 | 8061.00 | 8061.00 | 9799.00 | 1238.0 | 0 |
| qwen3.5:0.8b-bf16 | llm | stop_en2 | L1 | 10 | 2 | 0 | 100.00 | 34.24 | 100.00 | 5324.50 | 5324.50 | 6638.00 | 1241.0 | 0 |
| qwen3.5:0.8b-bf16 | llm | topics_en | L1 | 10 | 2 | 0 | 100.00 | 34.24 | 100.00 | 3953.50 | 3953.50 | 4215.00 | 1241.0 | 0 |
| qwen3.5:0.8b-bf16 | llm | version_en | L1 | 10 | 2 | 0 | 100.00 | 34.24 | 100.00 | 6025.00 | 6025.00 | 6350.00 | 1243.0 | 0 |
| qwen3.5:0.8b-bf16 | llm | simple | L2 | 10 | 10 | 0 | 100.00 | 72.25 | 100.00 | 4296.44 | 4021.00 | 6138.00 | 1242.0 | 0 |
| qwen3.5:0.8b-bf16 | llm | medium | L2 | 10 | 10 | 0 | 70.00 | 39.68 | 89.22 | 16968.80 | 16320.50 | 27275.00 | 1241.0 | 0 |
| qwen3.5:0.8b-bf16 | llm | hard | L2 | 10 | 9 | 1 | 33.33 | 12.06 | 64.58 | 11015.50 | 11201.00 | 13396.00 | 1241.0 | 1 |
| qwen3.5:0.8b-bf16 | llm | simple | L3 | 18 | 9 | 1 | 100.00 | 70.08 | 100.00 | 4800.11 | 4670.00 | 5587.00 | 1999.0 | 1 |
| qwen3.5:0.8b-bf16 | llm | medium | L3 | 18 | 9 | 1 | 33.33 | 12.06 | 64.58 | 18842.00 | 20443.00 | 32484.00 | 1998.0 | 1 |
| qwen3.5:0.8b-bf16 | llm | hard | L3 | 18 | 10 | 0 | 30.00 | 10.78 | 60.32 | 8165.90 | 7416.00 | 13262.00 | 1998.0 | 0 |
| qwen3.5:0.8b-bf16 | llm | actions_en | L3 | 18 | 2 | 0 | 100.00 | 34.24 | 100.00 | 7418.00 | 7418.00 | 9375.00 | 2000.0 | 0 |
| qwen3.5:0.8b-bf16 | llm | battery_en1 | L3 | 18 | 2 | 0 | 100.00 | 34.24 | 100.00 | 7409.00 | 7409.00 | 8016.00 | 1999.0 | 0 |
| qwen3.5:0.8b-bf16 | llm | battery_en2 | L3 | 18 | 2 | 0 | 100.00 | 34.24 | 100.00 | 14930.00 | 14930.00 | 23550.00 | 1999.0 | 0 |
| qwen3.5:0.8b-bf16 | llm | goto_backpack_en | L3 | 18 | 2 | 0 | 0.00 | 0.00 | 65.76 | 9067.00 | 9067.00 | 11190.00 | 1998.0 | 0 |
| qwen3.5:0.8b-bf16 | llm | goto_person_en | L3 | 18 | 2 | 0 | 100.00 | 34.24 | 100.00 | 16880.00 | 16880.00 | 26369.00 | 1998.0 | 0 |
| qwen3.5:0.8b-bf16 | llm | move_forward_en | L3 | 18 | 2 | 0 | 50.00 | 9.45 | 90.55 | 10521.00 | 10521.00 | 10521.00 | 1998.0 | 0 |
| qwen3.5:0.8b-bf16 | llm | move_left_en | L3 | 18 | 2 | 0 | 100.00 | 34.24 | 100.00 | 13142.50 | 13142.50 | 14750.00 | 1996.0 | 0 |
| qwen3.5:0.8b-bf16 | llm | nodes_en1 | L3 | 18 | 2 | 0 | 100.00 | 34.24 | 100.00 | 3982.50 | 3982.50 | 4323.00 | 1998.0 | 0 |
| qwen3.5:0.8b-bf16 | llm | nodes_en2 | L3 | 18 | 1 | 1 | 100.00 | 20.65 | 100.00 | 3632.00 | 3632.00 | 3632.00 | 1999.0 | 1 |
| qwen3.5:0.8b-bf16 | llm | none_geo | L3 | 18 | 2 | 0 | 100.00 | 34.24 | 100.00 | 12906.50 | 12906.50 | 16419.00 | 2000.0 | 0 |
| qwen3.5:0.8b-bf16 | llm | none_hello | L3 | 18 | 2 | 0 | 100.00 | 34.24 | 100.00 | 11225.00 | 11225.00 | 16445.00 | 1999.0 | 0 |
| qwen3.5:0.8b-bf16 | llm | none_joke | L3 | 18 | 2 | 0 | 100.00 | 34.24 | 100.00 | 6249.00 | 6249.00 | 6830.00 | 1998.0 | 0 |
| qwen3.5:0.8b-bf16 | llm | see_en | L3 | 18 | 2 | 0 | 100.00 | 34.24 | 100.00 | 11620.50 | 11620.50 | 12406.00 | 2001.0 | 0 |
| qwen3.5:0.8b-bf16 | llm | services_en | L3 | 18 | 2 | 0 | 100.00 | 34.24 | 100.00 | 6297.00 | 6297.00 | 6297.00 | 1998.0 | 0 |
| qwen3.5:0.8b-bf16 | llm | stop_en1 | L3 | 18 | 1 | 1 | 100.00 | 20.65 | 100.00 | 5107.00 | 5107.00 | 5107.00 | 1995.0 | 1 |
| qwen3.5:0.8b-bf16 | llm | stop_en2 | L3 | 18 | 2 | 0 | 100.00 | 34.24 | 100.00 | 7417.50 | 7417.50 | 8421.00 | 1998.0 | 0 |
| qwen3.5:0.8b-bf16 | llm | topics_en | L3 | 18 | 2 | 0 | 100.00 | 34.24 | 100.00 | 5322.50 | 5322.50 | 6626.00 | 1998.0 | 0 |
| qwen3.5:0.8b-bf16 | llm | version_en | L3 | 18 | 2 | 0 | 100.00 | 34.24 | 100.00 | 4680.00 | 4680.00 | 4883.00 | 2000.0 | 0 |
| qwen3.5:0.8b-bf16 | llm | simple | L4 | 25 | 9 | 1 | 100.00 | 70.08 | 100.00 | 5733.62 | 5331.00 | 7659.00 | 3897.0 | 1 |
| qwen3.5:0.8b-bf16 | llm | medium | L4 | 25 | 10 | 0 | 40.00 | 16.82 | 68.73 | 16547.30 | 13192.00 | 34938.00 | 3896.0 | 0 |
| qwen3.5:0.8b-bf16 | llm | hard | L4 | 25 | 10 | 0 | 40.00 | 16.82 | 68.73 | 10516.22 | 9043.00 | 21395.00 | 3896.0 | 0 |
| qwen3.5:0.8b-bf16 | llm | actions_en | L4 | 25 | 2 | 0 | 100.00 | 34.24 | 100.00 | 6601.00 | 6601.00 | 8387.00 | 3898.0 | 0 |
| qwen3.5:0.8b-bf16 | llm | battery_en1 | L4 | 25 | 1 | 1 | 100.00 | 20.65 | 100.00 | 6224.00 | 6224.00 | 6224.00 | 3897.0 | 1 |
| qwen3.5:0.8b-bf16 | llm | battery_en2 | L4 | 25 | 2 | 0 | 100.00 | 34.24 | 100.00 | 7852.50 | 7852.50 | 8270.00 | 3897.0 | 0 |
| qwen3.5:0.8b-bf16 | llm | goto_backpack_en | L4 | 25 | 2 | 0 | 100.00 | 34.24 | 100.00 | 10386.50 | 10386.50 | 13351.00 | 3896.0 | 0 |
| qwen3.5:0.8b-bf16 | llm | goto_person_en | L4 | 25 | 2 | 0 | 50.00 | 9.45 | 90.55 | 16205.50 | 16205.50 | 19811.00 | 3896.0 | 0 |
| qwen3.5:0.8b-bf16 | llm | move_forward_en | L4 | 25 | 2 | 0 | 50.00 | 9.45 | 90.55 | 16932.00 | 16932.00 | 21687.00 | 3896.0 | 0 |
| qwen3.5:0.8b-bf16 | llm | move_left_en | L4 | 25 | 2 | 0 | 100.00 | 34.24 | 100.00 | 11800.00 | 11800.00 | 12100.00 | 3894.0 | 0 |
| qwen3.5:0.8b-bf16 | llm | nodes_en1 | L4 | 25 | 2 | 0 | 100.00 | 34.24 | 100.00 | 4730.00 | 4730.00 | 5072.00 | 3896.0 | 0 |
| qwen3.5:0.8b-bf16 | llm | nodes_en2 | L4 | 25 | 2 | 0 | 100.00 | 34.24 | 100.00 | 5340.00 | 5340.00 | 5454.00 | 3897.0 | 0 |
| qwen3.5:0.8b-bf16 | llm | none_geo | L4 | 25 | 2 | 0 | 100.00 | 34.24 | 100.00 | 16342.50 | 16342.50 | 24276.00 | 3898.0 | 0 |
| qwen3.5:0.8b-bf16 | llm | none_hello | L4 | 25 | 2 | 0 | 100.00 | 34.24 | 100.00 | 14000.50 | 14000.50 | 19105.00 | 3897.0 | 0 |
| qwen3.5:0.8b-bf16 | llm | none_joke | L4 | 25 | 2 | 0 | 100.00 | 34.24 | 100.00 | 6652.50 | 6652.50 | 7059.00 | 3896.0 | 0 |
| qwen3.5:0.8b-bf16 | llm | see_en | L4 | 25 | 2 | 0 | 100.00 | 34.24 | 100.00 | 9399.00 | 9399.00 | 11010.00 | 3899.0 | 0 |
| qwen3.5:0.8b-bf16 | llm | services_en | L4 | 25 | 2 | 0 | 100.00 | 34.24 | 100.00 | 5374.00 | 5374.00 | 5408.00 | 3896.0 | 0 |
| qwen3.5:0.8b-bf16 | llm | stop_en1 | L4 | 25 | 1 | 1 | 100.00 | 20.65 | 100.00 | 7425.00 | 7425.00 | 7425.00 | 3893.0 | 1 |
| qwen3.5:0.8b-bf16 | llm | stop_en2 | L4 | 25 | 2 | 0 | 100.00 | 34.24 | 100.00 | 8211.00 | 8211.00 | 8253.00 | 3896.0 | 0 |
| qwen3.5:0.8b-bf16 | llm | topics_en | L4 | 25 | 2 | 0 | 100.00 | 34.24 | 100.00 | 5491.00 | 5491.00 | 5862.00 | 3896.0 | 0 |
| qwen3.5:0.8b-bf16 | llm | version_en | L4 | 25 | 2 | 0 | 100.00 | 34.24 | 100.00 | 7451.00 | 7451.00 | 7995.00 | 3898.0 | 0 |
| qwen3.5:0.8b-bf16 | llm | simple | all | 36 | 10 | 0 | 100.00 | 72.25 | 100.00 | 6047.40 | 6011.00 | 7920.00 | 5297.0 | 0 |
| qwen3.5:0.8b-bf16 | llm | medium | all | 36 | 10 | 0 | 30.00 | 10.78 | 60.32 | 21213.38 | 18766.00 | 41290.00 | 5296.0 | 0 |
| qwen3.5:0.8b-bf16 | llm | hard | all | 36 | 8 | 2 | 25.00 | 7.15 | 59.07 | 12531.50 | 11068.00 | 26175.00 | 5296.0 | 2 |
| qwen3.5:0.8b-bf16 | llm | actions_en | all | 36 | 2 | 0 | 100.00 | 34.24 | 100.00 | 6788.00 | 6788.00 | 7241.00 | 5298.0 | 0 |
| qwen3.5:0.8b-bf16 | llm | battery_en1 | all | 36 | 2 | 0 | 100.00 | 34.24 | 100.00 | 6759.00 | 6759.00 | 7586.00 | 5297.0 | 0 |
| qwen3.5:0.8b-bf16 | llm | battery_en2 | all | 36 | 2 | 0 | 100.00 | 34.24 | 100.00 | 8050.00 | 8050.00 | 9462.00 | 5297.0 | 0 |
| qwen3.5:0.8b-bf16 | llm | goto_backpack_en | all | 36 | 2 | 0 | 50.00 | 9.45 | 90.55 | 11867.50 | 11867.50 | 13918.00 | 5296.0 | 0 |
| qwen3.5:0.8b-bf16 | llm | goto_person_en | all | 36 | 2 | 0 | 50.00 | 9.45 | 90.55 | 14159.50 | 14159.50 | 18324.00 | 5296.0 | 0 |
| qwen3.5:0.8b-bf16 | llm | move_forward_en | all | 36 | 2 | 0 | 100.00 | 34.24 | 100.00 | 11431.00 | 11431.00 | 12570.00 | 5296.0 | 0 |
| qwen3.5:0.8b-bf16 | llm | move_left_en | all | 36 | 1 | 1 | 100.00 | 20.65 | 100.00 | 13176.00 | 13176.00 | 13176.00 | 5294.0 | 1 |
| qwen3.5:0.8b-bf16 | llm | nodes_en1 | all | 36 | 2 | 0 | 100.00 | 34.24 | 100.00 | 5949.50 | 5949.50 | 6151.00 | 5296.0 | 0 |
| qwen3.5:0.8b-bf16 | llm | nodes_en2 | all | 36 | 2 | 0 | 100.00 | 34.24 | 100.00 | 5982.00 | 5982.00 | 6275.00 | 5297.0 | 0 |
| qwen3.5:0.8b-bf16 | llm | none_geo | all | 36 | 2 | 0 | 100.00 | 34.24 | 100.00 | 7967.50 | 7967.50 | 8039.00 | 5298.0 | 0 |
| qwen3.5:0.8b-bf16 | llm | none_hello | all | 36 | 2 | 0 | 100.00 | 34.24 | 100.00 | 5869.50 | 5869.50 | 6636.00 | 5297.0 | 0 |
| qwen3.5:0.8b-bf16 | llm | none_joke | all | 36 | 2 | 0 | 100.00 | 34.24 | 100.00 | 8043.00 | 8043.00 | 8316.00 | 5296.0 | 0 |
| qwen3.5:0.8b-bf16 | llm | see_en | all | 36 | 2 | 0 | 100.00 | 34.24 | 100.00 | 11508.50 | 11508.50 | 13697.00 | 5299.0 | 0 |
| qwen3.5:0.8b-bf16 | llm | services_en | all | 36 | 2 | 0 | 100.00 | 34.24 | 100.00 | 6695.50 | 6695.50 | 7117.00 | 5296.0 | 0 |
| qwen3.5:0.8b-bf16 | llm | stop_en1 | all | 36 | 2 | 0 | 50.00 | 9.45 | 90.55 | 5734.00 | 5734.00 | 5734.00 | 5293.0 | 0 |
| qwen3.5:0.8b-bf16 | llm | stop_en2 | all | 36 | 2 | 0 | 100.00 | 34.24 | 100.00 | 8443.00 | 8443.00 | 9579.00 | 5296.0 | 0 |
| qwen3.5:0.8b-bf16 | llm | topics_en | all | 36 | 2 | 0 | 100.00 | 34.24 | 100.00 | 5751.50 | 5751.50 | 6060.00 | 5296.0 | 0 |
| qwen3.5:0.8b-bf16 | llm | version_en | all | 36 | 2 | 0 | 100.00 | 34.24 | 100.00 | 6522.00 | 6522.00 | 7206.00 | 5298.0 | 0 |
| qwen3.5:2b-q8_0 | llm | medium | L1 | 5 | 9 | 1 | 77.78 | 45.26 | 93.68 | 9609.88 | 7089.50 | 20073.00 | 982.0 | 1 |
| qwen3.5:2b-q8_0 | llm | hard | L1 | 5 | 9 | 1 | 11.11 | 1.99 | 43.50 | 11331.00 | 10237.50 | 22521.00 | 982.0 | 1 |
| qwen3.5:2b-q8_0 | llm | simple | L1 | 6 | 10 | 0 | 100.00 | 72.25 | 100.00 | 4594.44 | 4200.00 | 6644.00 | 1034.0 | 0 |
| qwen3.5:2b-q8_0 | llm | actions_en | L1 | 10 | 2 | 0 | 100.00 | 34.24 | 100.00 | 5751.00 | 5751.00 | 6104.00 | 1243.0 | 0 |
| qwen3.5:2b-q8_0 | llm | battery_en1 | L1 | 10 | 2 | 0 | 100.00 | 34.24 | 100.00 | 5028.00 | 5028.00 | 5116.00 | 1242.0 | 0 |
| qwen3.5:2b-q8_0 | llm | battery_en2 | L1 | 10 | 2 | 0 | 100.00 | 34.24 | 100.00 | 4909.00 | 4909.00 | 4912.00 | 1242.0 | 0 |
| qwen3.5:2b-q8_0 | llm | goto_backpack_en | L1 | 10 | 1 | 1 | 100.00 | 20.65 | 100.00 |  |  |  | 1241.0 | 1 |
| qwen3.5:2b-q8_0 | llm | goto_person_en | L1 | 10 | 2 | 0 | 100.00 | 34.24 | 100.00 | 9020.00 | 9020.00 | 9069.00 | 1241.0 | 0 |
| qwen3.5:2b-q8_0 | llm | move_forward_en | L1 | 10 | 2 | 0 | 100.00 | 34.24 | 100.00 | 9009.00 | 9009.00 | 9009.00 | 1241.0 | 0 |
| qwen3.5:2b-q8_0 | llm | move_left_en | L1 | 10 | 2 | 0 | 100.00 | 34.24 | 100.00 | 10461.50 | 10461.50 | 12397.00 | 1239.0 | 0 |
| qwen3.5:2b-q8_0 | llm | nodes_en1 | L1 | 10 | 1 | 1 | 100.00 | 20.65 | 100.00 | 4402.00 | 4402.00 | 4402.00 | 1241.0 | 1 |
| qwen3.5:2b-q8_0 | llm | nodes_en2 | L1 | 10 | 2 | 0 | 100.00 | 34.24 | 100.00 | 4443.50 | 4443.50 | 4744.00 | 1242.0 | 0 |
| qwen3.5:2b-q8_0 | llm | none_geo | L1 | 10 | 2 | 0 | 100.00 | 34.24 | 100.00 | 7193.50 | 7193.50 | 9176.00 | 1243.0 | 0 |
| qwen3.5:2b-q8_0 | llm | none_hello | L1 | 10 | 1 | 1 | 100.00 | 20.65 | 100.00 |  |  |  | 1242.0 | 1 |
| qwen3.5:2b-q8_0 | llm | none_joke | L1 | 10 | 2 | 0 | 100.00 | 34.24 | 100.00 | 5126.50 | 5126.50 | 5776.00 | 1241.0 | 0 |
| qwen3.5:2b-q8_0 | llm | see_en | L1 | 10 | 2 | 0 | 100.00 | 34.24 | 100.00 | 6143.00 | 6143.00 | 7554.00 | 1244.0 | 0 |
| qwen3.5:2b-q8_0 | llm | services_en | L1 | 10 | 2 | 0 | 100.00 | 34.24 | 100.00 | 4260.50 | 4260.50 | 5092.00 | 1241.0 | 0 |
| qwen3.5:2b-q8_0 | llm | stop_en1 | L1 | 10 | 1 | 1 | 0.00 | 0.00 | 79.35 |  |  |  | 1238.0 | 1 |
| qwen3.5:2b-q8_0 | llm | stop_en2 | L1 | 10 | 1 | 1 | 100.00 | 20.65 | 100.00 | 6651.00 | 6651.00 | 6651.00 | 1241.0 | 1 |
| qwen3.5:2b-q8_0 | llm | topics_en | L1 | 10 | 1 | 1 | 100.00 | 20.65 | 100.00 | 4902.00 | 4902.00 | 4902.00 | 1241.0 | 1 |
| qwen3.5:2b-q8_0 | llm | version_en | L1 | 10 | 2 | 0 | 100.00 | 34.24 | 100.00 | 5084.00 | 5084.00 | 5084.00 | 1243.0 | 0 |
| qwen3.5:2b-q8_0 | llm | simple | L2 | 10 | 8 | 2 | 100.00 | 67.56 | 100.00 | 5037.38 | 4724.50 | 7286.00 | 1242.0 | 2 |
| qwen3.5:2b-q8_0 | llm | medium | L2 | 10 | 8 | 2 | 75.00 | 40.93 | 92.85 | 12630.62 | 10510.50 | 23220.00 | 1241.0 | 2 |
| qwen3.5:2b-q8_0 | llm | hard | L2 | 10 | 10 | 0 | 50.00 | 23.66 | 76.34 | 11818.00 | 9967.50 | 23499.00 | 1241.0 | 0 |
| qwen3.5:2b-q8_0 | llm | simple | L3 | 18 | 10 | 0 | 100.00 | 72.25 | 100.00 | 5223.89 | 4927.00 | 7294.00 | 1999.0 | 0 |
| qwen3.5:2b-q8_0 | llm | medium | L3 | 18 | 9 | 1 | 66.67 | 35.42 | 87.94 | 12579.14 | 11954.00 | 17627.00 | 1998.0 | 1 |
| qwen3.5:2b-q8_0 | llm | hard | L3 | 18 | 7 | 3 | 14.29 | 2.57 | 51.31 | 12736.80 | 13653.00 | 14507.00 | 1998.0 | 3 |
| qwen3.5:2b-q8_0 | llm | actions_en | L3 | 18 | 2 | 0 | 100.00 | 34.24 | 100.00 | 6187.00 | 6187.00 | 6187.00 | 2000.0 | 0 |
| qwen3.5:2b-q8_0 | llm | battery_en1 | L3 | 18 | 2 | 0 | 100.00 | 34.24 | 100.00 | 5950.00 | 5950.00 | 6313.00 | 1999.0 | 0 |
| qwen3.5:2b-q8_0 | llm | battery_en2 | L3 | 18 | 2 | 0 | 100.00 | 34.24 | 100.00 | 5980.50 | 5980.50 | 6169.00 | 1999.0 | 0 |
| qwen3.5:2b-q8_0 | llm | goto_backpack_en | L3 | 18 | 2 | 0 | 0.00 | 0.00 | 65.76 | 12460.00 | 12460.00 | 18293.00 | 1998.0 | 0 |
| qwen3.5:2b-q8_0 | llm | goto_person_en | L3 | 18 | 2 | 0 | 100.00 | 34.24 | 100.00 | 11014.00 | 11014.00 | 12347.00 | 1998.0 | 0 |
| qwen3.5:2b-q8_0 | llm | move_forward_en | L3 | 18 | 1 | 1 | 100.00 | 20.65 | 100.00 | 15575.00 | 15575.00 | 15575.00 | 1998.0 | 1 |
| qwen3.5:2b-q8_0 | llm | move_left_en | L3 | 18 | 2 | 0 | 100.00 | 34.24 | 100.00 | 9961.50 | 9961.50 | 11141.00 | 1996.0 | 0 |
| qwen3.5:2b-q8_0 | llm | nodes_en1 | L3 | 18 | 2 | 0 | 100.00 | 34.24 | 100.00 | 4932.00 | 4932.00 | 4932.00 | 1998.0 | 0 |
| qwen3.5:2b-q8_0 | llm | nodes_en2 | L3 | 18 | 1 | 1 | 100.00 | 20.65 | 100.00 | 5611.00 | 5611.00 | 5611.00 | 1999.0 | 1 |
| qwen3.5:2b-q8_0 | llm | none_geo | L3 | 18 | 2 | 0 | 100.00 | 34.24 | 100.00 | 5164.00 | 5164.00 | 5164.00 | 2000.0 | 0 |
| qwen3.5:2b-q8_0 | llm | none_hello | L3 | 18 | 2 | 0 | 100.00 | 34.24 | 100.00 | 5883.00 | 5883.00 | 5883.00 | 1999.0 | 0 |
| qwen3.5:2b-q8_0 | llm | none_joke | L3 | 18 | 1 | 1 | 100.00 | 20.65 | 100.00 | 5244.00 | 5244.00 | 5244.00 | 1998.0 | 1 |
| qwen3.5:2b-q8_0 | llm | see_en | L3 | 18 | 2 | 0 | 100.00 | 34.24 | 100.00 | 6614.50 | 6614.50 | 6696.00 | 2001.0 | 0 |
| qwen3.5:2b-q8_0 | llm | services_en | L3 | 18 | 2 | 0 | 100.00 | 34.24 | 100.00 | 6741.00 | 6741.00 | 6741.00 | 1998.0 | 0 |
| qwen3.5:2b-q8_0 | llm | stop_en1 | L3 | 18 | 2 | 0 | 100.00 | 34.24 | 100.00 | 9926.00 | 9926.00 | 10637.00 | 1995.0 | 0 |
| qwen3.5:2b-q8_0 | llm | stop_en2 | L3 | 18 | 2 | 0 | 100.00 | 34.24 | 100.00 | 11466.00 | 11466.00 | 14937.00 | 1998.0 | 0 |
| qwen3.5:2b-q8_0 | llm | topics_en | L3 | 18 | 1 | 1 | 100.00 | 20.65 | 100.00 |  |  |  | 1998.0 | 1 |
| qwen3.5:2b-q8_0 | llm | version_en | L3 | 18 | 2 | 0 | 100.00 | 34.24 | 100.00 | 6578.50 | 6578.50 | 7369.00 | 2000.0 | 0 |
| qwen3.5:2b-q8_0 | llm | simple | L4 | 25 | 10 | 0 | 100.00 | 72.25 | 100.00 | 6834.22 | 6716.00 | 10565.00 | 3897.0 | 0 |
| qwen3.5:2b-q8_0 | llm | medium | L4 | 25 | 10 | 0 | 90.00 | 59.58 | 98.21 | 14839.00 | 12896.00 | 28706.00 | 3896.0 | 0 |
| qwen3.5:2b-q8_0 | llm | hard | L4 | 25 | 8 | 2 | 25.00 | 7.15 | 59.07 | 14099.14 | 14312.00 | 19430.00 | 3896.0 | 2 |
| qwen3.5:2b-q8_0 | llm | actions_en | L4 | 25 | 1 | 1 | 100.00 | 20.65 | 100.00 | 7015.00 | 7015.00 | 7015.00 | 3898.0 | 1 |
| qwen3.5:2b-q8_0 | llm | battery_en1 | L4 | 25 | 1 | 1 | 100.00 | 20.65 | 100.00 |  |  |  | 3897.0 | 1 |
| qwen3.5:2b-q8_0 | llm | battery_en2 | L4 | 25 | 2 | 0 | 100.00 | 34.24 | 100.00 | 7346.00 | 7346.00 | 7346.00 | 3897.0 | 0 |
| qwen3.5:2b-q8_0 | llm | goto_backpack_en | L4 | 25 | 1 | 1 | 100.00 | 20.65 | 100.00 | 13870.00 | 13870.00 | 13870.00 | 3896.0 | 1 |
| qwen3.5:2b-q8_0 | llm | goto_person_en | L4 | 25 | 2 | 0 | 100.00 | 34.24 | 100.00 | 12940.00 | 12940.00 | 12940.00 | 3896.0 | 0 |
| qwen3.5:2b-q8_0 | llm | move_forward_en | L4 | 25 | 2 | 0 | 100.00 | 34.24 | 100.00 | 16750.50 | 16750.50 | 17608.00 | 3896.0 | 0 |
| qwen3.5:2b-q8_0 | llm | move_left_en | L4 | 25 | 2 | 0 | 100.00 | 34.24 | 100.00 | 8968.00 | 8968.00 | 9062.00 | 3894.0 | 0 |
| qwen3.5:2b-q8_0 | llm | nodes_en1 | L4 | 25 | 1 | 1 | 100.00 | 20.65 | 100.00 |  |  |  | 3896.0 | 1 |
| qwen3.5:2b-q8_0 | llm | nodes_en2 | L4 | 25 | 2 | 0 | 100.00 | 34.24 | 100.00 | 6746.00 | 6746.00 | 6746.00 | 3897.0 | 0 |
| qwen3.5:2b-q8_0 | llm | none_geo | L4 | 25 | 2 | 0 | 100.00 | 34.24 | 100.00 | 7660.50 | 7660.50 | 8768.00 | 3898.0 | 0 |
| qwen3.5:2b-q8_0 | llm | none_hello | L4 | 25 | 2 | 0 | 100.00 | 34.24 | 100.00 | 6812.00 | 6812.00 | 6812.00 | 3897.0 | 0 |
| qwen3.5:2b-q8_0 | llm | none_joke | L4 | 25 | 2 | 0 | 100.00 | 34.24 | 100.00 | 9208.00 | 9208.00 | 9208.00 | 3896.0 | 0 |
| qwen3.5:2b-q8_0 | llm | see_en | L4 | 25 | 1 | 1 | 100.00 | 20.65 | 100.00 | 12135.00 | 12135.00 | 12135.00 | 3899.0 | 1 |
| qwen3.5:2b-q8_0 | llm | services_en | L4 | 25 | 1 | 1 | 100.00 | 20.65 | 100.00 | 6199.00 | 6199.00 | 6199.00 | 3896.0 | 1 |
| qwen3.5:2b-q8_0 | llm | stop_en1 | L4 | 25 | 2 | 0 | 0.00 | 0.00 | 65.76 | 12509.00 | 12509.00 | 15974.00 | 3893.0 | 0 |
| qwen3.5:2b-q8_0 | llm | stop_en2 | L4 | 25 | 2 | 0 | 100.00 | 34.24 | 100.00 | 29880.00 | 29880.00 | 51199.00 | 3896.0 | 0 |
| qwen3.5:2b-q8_0 | llm | topics_en | L4 | 25 | 2 | 0 | 100.00 | 34.24 | 100.00 | 7113.00 | 7113.00 | 7113.00 | 3896.0 | 0 |
| qwen3.5:2b-q8_0 | llm | version_en | L4 | 25 | 2 | 0 | 100.00 | 34.24 | 100.00 | 7007.50 | 7007.50 | 7454.00 | 3898.0 | 0 |
| qwen3.5:2b-q8_0 | llm | simple | all | 36 | 9 | 1 | 100.00 | 70.08 | 100.00 | 7353.00 | 7114.00 | 8457.00 | 5297.0 | 1 |
| qwen3.5:2b-q8_0 | llm | medium | all | 36 | 8 | 2 | 62.50 | 30.57 | 86.32 | 27745.17 | 24940.50 | 59384.00 | 5296.0 | 2 |
| qwen3.5:2b-q8_0 | llm | hard | all | 36 | 8 | 2 | 75.00 | 40.93 | 92.85 | 13970.33 | 13656.00 | 17051.00 | 5296.0 | 2 |
| qwen3.5:2b-q8_0 | llm | actions_en | all | 36 | 2 | 0 | 100.00 | 34.24 | 100.00 | 7260.00 | 7260.00 | 7260.00 | 5298.0 | 0 |
| qwen3.5:2b-q8_0 | llm | battery_en1 | all | 36 | 2 | 0 | 100.00 | 34.24 | 100.00 | 6996.00 | 6996.00 | 7164.00 | 5297.0 | 0 |
| qwen3.5:2b-q8_0 | llm | battery_en2 | all | 36 | 2 | 0 | 100.00 | 34.24 | 100.00 | 8201.00 | 8201.00 | 8456.00 | 5297.0 | 0 |
| qwen3.5:2b-q8_0 | llm | goto_backpack_en | all | 36 | 1 | 1 | 100.00 | 20.65 | 100.00 | 13918.00 | 13918.00 | 13918.00 | 5296.0 | 1 |
| qwen3.5:2b-q8_0 | llm | goto_person_en | all | 36 | 2 | 0 | 100.00 | 34.24 | 100.00 | 11384.50 | 11384.50 | 14567.00 | 5296.0 | 0 |
| qwen3.5:2b-q8_0 | llm | move_forward_en | all | 36 | 0 | 2 |  |  |  |  |  |  |  | 2 |
| qwen3.5:2b-q8_0 | llm | move_left_en | all | 36 | 2 | 0 | 100.00 | 34.24 | 100.00 | 11197.50 | 11197.50 | 11785.00 | 5294.0 | 0 |
| qwen3.5:2b-q8_0 | llm | nodes_en1 | all | 36 | 2 | 0 | 100.00 | 34.24 | 100.00 | 29229.00 | 29229.00 | 49360.00 | 5296.0 | 0 |
| qwen3.5:2b-q8_0 | llm | nodes_en2 | all | 36 | 2 | 0 | 100.00 | 34.24 | 100.00 | 6840.50 | 6840.50 | 6923.00 | 5297.0 | 0 |
| qwen3.5:2b-q8_0 | llm | none_geo | all | 36 | 1 | 1 | 100.00 | 20.65 | 100.00 | 8019.00 | 8019.00 | 8019.00 | 5298.0 | 1 |
| qwen3.5:2b-q8_0 | llm | none_hello | all | 36 | 2 | 0 | 100.00 | 34.24 | 100.00 | 8718.00 | 8718.00 | 8857.00 | 5297.0 | 0 |
| qwen3.5:2b-q8_0 | llm | none_joke | all | 36 | 2 | 0 | 100.00 | 34.24 | 100.00 | 8757.00 | 8757.00 | 9068.00 | 5296.0 | 0 |
| qwen3.5:2b-q8_0 | llm | see_en | all | 36 | 2 | 0 | 100.00 | 34.24 | 100.00 | 8566.00 | 8566.00 | 8566.00 | 5299.0 | 0 |
| qwen3.5:2b-q8_0 | llm | services_en | all | 36 | 2 | 0 | 100.00 | 34.24 | 100.00 | 8299.00 | 8299.00 | 8299.00 | 5296.0 | 0 |
| qwen3.5:2b-q8_0 | llm | stop_en1 | all | 36 | 2 | 0 | 50.00 | 9.45 | 90.55 | 13373.50 | 13373.50 | 18087.00 | 5293.0 | 0 |
| qwen3.5:2b-q8_0 | llm | stop_en2 | all | 36 | 0 | 2 |  |  |  |  |  |  |  | 2 |
| qwen3.5:2b-q8_0 | llm | topics_en | all | 36 | 1 | 1 | 100.00 | 20.65 | 100.00 |  |  |  | 5296.0 | 1 |
| qwen3.5:2b-q8_0 | llm | version_en | all | 36 | 2 | 0 | 100.00 | 34.24 | 100.00 | 7650.50 | 7650.50 | 7961.00 | 5298.0 | 0 |
| qwen3.5:4b-q4_K_M | llm | medium | L1 | 5 | 0 | 10 |  |  |  |  |  |  |  | 10 |
| qwen3.5:4b-q4_K_M | llm | hard | L1 | 5 | 0 | 10 |  |  |  |  |  |  |  | 10 |
| qwen3.5:4b-q4_K_M | llm | simple | L1 | 6 | 0 | 10 |  |  |  |  |  |  |  | 10 |
| qwen3.5:4b-q4_K_M | llm | simple | L2 | 10 | 0 | 10 |  |  |  |  |  |  |  | 10 |
| qwen3.5:4b-q4_K_M | llm | medium | L2 | 10 | 0 | 10 |  |  |  |  |  |  |  | 10 |
| qwen3.5:4b-q4_K_M | llm | hard | L2 | 10 | 0 | 10 |  |  |  |  |  |  |  | 10 |
| qwen3.5:4b-q4_K_M | llm | simple | L3 | 18 | 2 | 8 | 100.00 | 34.24 | 100.00 | 13127.00 | 13127.00 | 13127.00 | 1999.0 | 8 |
| qwen3.5:4b-q4_K_M | llm | medium | L3 | 18 | 0 | 10 |  |  |  |  |  |  |  | 10 |
| qwen3.5:4b-q4_K_M | llm | hard | L3 | 18 | 0 | 10 |  |  |  |  |  |  |  | 10 |
| qwen3.5:4b-q4_K_M | llm | simple | L4 | 25 | 0 | 10 |  |  |  |  |  |  |  | 10 |
| qwen3.5:4b-q4_K_M | llm | medium | L4 | 25 | 0 | 10 |  |  |  |  |  |  |  | 10 |
| qwen3.5:4b-q4_K_M | llm | hard | L4 | 25 | 0 | 10 |  |  |  |  |  |  |  | 10 |
| qwen3.5:4b-q4_K_M | llm | simple | all | 36 | 1 | 9 | 100.00 | 20.65 | 100.00 | 14532.00 | 14532.00 | 14532.00 | 5297.0 | 9 |
| qwen3.5:4b-q4_K_M | llm | medium | all | 36 | 0 | 10 |  |  |  |  |  |  |  | 10 |
| qwen3.5:4b-q4_K_M | llm | hard | all | 36 | 0 | 10 |  |  |  |  |  |  |  | 10 |
| tev1:0.8b | s1 | medium | L1 | 5 | 10 | 0 | 40.00 | 16.82 | 68.73 | 359.40 | 367.50 | 385.00 | 424.0 | 0 |
| tev1:0.8b | s1 | hard | L1 | 5 | 10 | 0 | 40.00 | 16.82 | 68.73 | 461.60 | 393.50 | 639.00 | 556.8 | 0 |
| tev1:0.8b | s1 | simple | L1 | 6 | 10 | 0 | 100.00 | 72.25 | 100.00 | 383.20 | 386.00 | 402.00 | 458.0 | 0 |
| tev1:0.8b | s1 | simple | L2 | 10 | 10 | 0 | 100.00 | 72.25 | 100.00 | 486.80 | 486.00 | 522.00 | 594.0 | 0 |
| tev1:0.8b | s1 | medium | L2 | 10 | 10 | 0 | 90.00 | 59.58 | 98.21 | 470.10 | 476.00 | 514.00 | 593.0 | 0 |
| tev1:0.8b | s1 | hard | L2 | 10 | 10 | 0 | 60.00 | 31.27 | 83.18 | 632.10 | 710.50 | 749.00 | 807.1 | 0 |
| tev1:0.8b | s1 | simple | L3 | 18 | 10 | 0 | 100.00 | 72.25 | 100.00 | 714.90 | 702.50 | 807.00 | 954.0 | 0 |
| tev1:0.8b | s1 | medium | L3 | 18 | 10 | 0 | 100.00 | 72.25 | 100.00 | 690.30 | 700.50 | 716.00 | 953.0 | 0 |
| tev1:0.8b | s1 | hard | L3 | 18 | 10 | 0 | 90.00 | 59.58 | 98.21 | 919.90 | 928.50 | 1006.00 | 1251.8 | 0 |
| tev1:0.8b | s1 | simple | L4 | 25 | 10 | 0 | 100.00 | 72.25 | 100.00 | 1216.50 | 1223.50 | 1245.00 | 1733.0 | 0 |
| tev1:0.8b | s1 | medium | L4 | 25 | 10 | 0 | 50.00 | 23.66 | 76.34 | 1179.30 | 1181.00 | 1214.00 | 1732.0 | 0 |
| tev1:0.8b | s1 | hard | L4 | 25 | 10 | 0 | 100.00 | 72.25 | 100.00 | 1471.80 | 1471.00 | 1553.00 | 2064.0 | 0 |
| tev1:0.8b | s1 | simple | all | 36 | 10 | 0 | 80.00 | 49.02 | 94.33 | 1652.60 | 1663.50 | 1677.00 | 2409.0 | 0 |
| tev1:0.8b | s1 | medium | all | 36 | 10 | 0 | 20.00 | 5.67 | 50.98 | 2344.20 | 1604.50 | 5276.00 | 3566.6 | 3 |
| tev1:0.8b | s1 | hard | all | 36 | 10 | 0 | 70.00 | 39.68 | 89.22 | 1760.00 | 1799.50 | 1907.00 | 2640.4 | 1 |
| tev1:0.8b-bf16 | s1 | medium | L1 | 5 | 10 | 0 | 40.00 | 16.82 | 68.73 | 352.70 | 355.00 | 375.00 | 424.0 | 0 |
| tev1:0.8b-bf16 | s1 | hard | L1 | 5 | 10 | 0 | 30.00 | 10.78 | 60.32 | 418.30 | 349.50 | 624.00 | 523.6 | 0 |
| tev1:0.8b-bf16 | s1 | simple | L1 | 6 | 10 | 0 | 100.00 | 72.25 | 100.00 | 369.30 | 359.00 | 399.00 | 458.0 | 0 |
| tev1:0.8b-bf16 | s1 | actions_en | L1 | 10 | 10 | 0 | 70.00 | 39.68 | 89.22 | 452.20 | 450.50 | 473.00 | 595.0 | 0 |
| tev1:0.8b-bf16 | s1 | battery_en1 | L1 | 10 | 10 | 0 | 100.00 | 72.25 | 100.00 | 454.80 | 455.00 | 470.00 | 594.0 | 0 |
| tev1:0.8b-bf16 | s1 | battery_en2 | L1 | 10 | 10 | 0 | 100.00 | 72.25 | 100.00 | 444.40 | 443.50 | 460.00 | 594.0 | 0 |
| tev1:0.8b-bf16 | s1 | goto_backpack_en | L1 | 10 | 10 | 0 | 100.00 | 72.25 | 100.00 | 708.70 | 708.50 | 752.00 | 923.0 | 0 |
| tev1:0.8b-bf16 | s1 | goto_person_en | L1 | 10 | 10 | 0 | 80.00 | 49.02 | 94.33 | 661.20 | 691.50 | 714.00 | 873.5 | 0 |
| tev1:0.8b-bf16 | s1 | move_forward_en | L1 | 10 | 10 | 0 | 100.00 | 72.25 | 100.00 | 601.30 | 603.00 | 620.00 | 742.0 | 0 |
| tev1:0.8b-bf16 | s1 | move_left_en | L1 | 10 | 10 | 0 | 100.00 | 72.25 | 100.00 | 608.60 | 607.50 | 634.00 | 738.0 | 0 |
| tev1:0.8b-bf16 | s1 | nodes_en1 | L1 | 10 | 10 | 0 | 100.00 | 72.25 | 100.00 | 444.90 | 444.00 | 462.00 | 593.0 | 0 |
| tev1:0.8b-bf16 | s1 | nodes_en2 | L1 | 10 | 10 | 0 | 100.00 | 72.25 | 100.00 | 447.80 | 445.00 | 457.00 | 594.0 | 0 |
| tev1:0.8b-bf16 | s1 | none_geo | L1 | 10 | 10 | 0 | 70.00 | 39.68 | 89.22 | 473.80 | 453.00 | 702.00 | 628.4 | 0 |
| tev1:0.8b-bf16 | s1 | none_hello | L1 | 10 | 10 | 0 | 100.00 | 72.25 | 100.00 | 447.90 | 439.50 | 483.00 | 594.0 | 0 |
| tev1:0.8b-bf16 | s1 | none_joke | L1 | 10 | 10 | 0 | 100.00 | 72.25 | 100.00 | 441.50 | 443.50 | 466.00 | 593.0 | 0 |
| tev1:0.8b-bf16 | s1 | see_en | L1 | 10 | 10 | 0 | 100.00 | 72.25 | 100.00 | 445.00 | 444.00 | 465.00 | 596.0 | 0 |
| tev1:0.8b-bf16 | s1 | services_en | L1 | 10 | 10 | 0 | 100.00 | 72.25 | 100.00 | 451.10 | 448.50 | 478.00 | 593.0 | 0 |
| tev1:0.8b-bf16 | s1 | stop_en1 | L1 | 10 | 10 | 0 | 100.00 | 72.25 | 100.00 | 458.90 | 458.50 | 483.00 | 590.0 | 0 |
| tev1:0.8b-bf16 | s1 | stop_en2 | L1 | 10 | 10 | 0 | 100.00 | 72.25 | 100.00 | 442.60 | 439.00 | 460.00 | 593.0 | 0 |
| tev1:0.8b-bf16 | s1 | topics_en | L1 | 10 | 10 | 0 | 100.00 | 72.25 | 100.00 | 439.00 | 440.50 | 458.00 | 593.0 | 0 |
| tev1:0.8b-bf16 | s1 | version_en | L1 | 10 | 10 | 0 | 100.00 | 72.25 | 100.00 | 444.00 | 443.00 | 470.00 | 595.0 | 0 |
| tev1:0.8b-bf16 | s1 | simple | L2 | 10 | 10 | 0 | 100.00 | 72.25 | 100.00 | 477.20 | 477.00 | 518.00 | 594.0 | 0 |
| tev1:0.8b-bf16 | s1 | medium | L2 | 10 | 10 | 0 | 90.00 | 59.58 | 98.21 | 478.60 | 475.50 | 540.00 | 593.0 | 0 |
| tev1:0.8b-bf16 | s1 | hard | L2 | 10 | 10 | 0 | 60.00 | 31.27 | 83.18 | 635.80 | 716.00 | 734.00 | 807.1 | 0 |
| tev1:0.8b-bf16 | s1 | simple | L3 | 18 | 10 | 0 | 100.00 | 72.25 | 100.00 | 665.40 | 663.00 | 722.00 | 954.0 | 0 |
| tev1:0.8b-bf16 | s1 | medium | L3 | 18 | 10 | 0 | 100.00 | 72.25 | 100.00 | 649.80 | 649.00 | 677.00 | 953.0 | 0 |
| tev1:0.8b-bf16 | s1 | hard | L3 | 18 | 10 | 0 | 90.00 | 59.58 | 98.21 | 878.20 | 902.00 | 943.00 | 1251.8 | 0 |
| tev1:0.8b-bf16 | s1 | actions_en | L3 | 18 | 10 | 0 | 20.00 | 5.67 | 50.98 | 618.90 | 619.00 | 652.00 | 955.0 | 0 |
| tev1:0.8b-bf16 | s1 | battery_en1 | L3 | 18 | 10 | 0 | 100.00 | 72.25 | 100.00 | 613.20 | 610.00 | 628.00 | 954.0 | 0 |
| tev1:0.8b-bf16 | s1 | battery_en2 | L3 | 18 | 10 | 0 | 100.00 | 72.25 | 100.00 | 623.60 | 628.00 | 658.00 | 954.0 | 0 |
| tev1:0.8b-bf16 | s1 | goto_backpack_en | L3 | 18 | 10 | 0 | 100.00 | 72.25 | 100.00 | 882.00 | 883.50 | 910.00 | 1283.0 | 0 |
| tev1:0.8b-bf16 | s1 | goto_person_en | L3 | 18 | 10 | 0 | 100.00 | 72.25 | 100.00 | 867.40 | 872.00 | 913.00 | 1285.0 | 0 |
| tev1:0.8b-bf16 | s1 | move_forward_en | L3 | 18 | 10 | 0 | 100.00 | 72.25 | 100.00 | 765.60 | 777.50 | 826.00 | 1102.0 | 0 |
| tev1:0.8b-bf16 | s1 | move_left_en | L3 | 18 | 10 | 0 | 100.00 | 72.25 | 100.00 | 769.30 | 778.50 | 813.00 | 1098.0 | 0 |
| tev1:0.8b-bf16 | s1 | nodes_en1 | L3 | 18 | 10 | 0 | 100.00 | 72.25 | 100.00 | 620.50 | 620.00 | 645.00 | 953.0 | 0 |
| tev1:0.8b-bf16 | s1 | nodes_en2 | L3 | 18 | 10 | 0 | 100.00 | 72.25 | 100.00 | 625.60 | 623.50 | 654.00 | 954.0 | 0 |
| tev1:0.8b-bf16 | s1 | none_geo | L3 | 18 | 10 | 0 | 100.00 | 72.25 | 100.00 | 626.80 | 628.50 | 637.00 | 955.0 | 0 |
| tev1:0.8b-bf16 | s1 | none_hello | L3 | 18 | 10 | 0 | 100.00 | 72.25 | 100.00 | 623.30 | 621.50 | 641.00 | 954.0 | 0 |
| tev1:0.8b-bf16 | s1 | none_joke | L3 | 18 | 10 | 0 | 100.00 | 72.25 | 100.00 | 624.70 | 629.50 | 652.00 | 953.0 | 0 |
| tev1:0.8b-bf16 | s1 | see_en | L3 | 18 | 10 | 0 | 100.00 | 72.25 | 100.00 | 624.30 | 623.00 | 644.00 | 956.0 | 0 |
| tev1:0.8b-bf16 | s1 | services_en | L3 | 18 | 10 | 0 | 90.00 | 59.58 | 98.21 | 622.20 | 626.00 | 633.00 | 953.0 | 0 |
| tev1:0.8b-bf16 | s1 | stop_en1 | L3 | 18 | 10 | 0 | 100.00 | 72.25 | 100.00 | 620.70 | 620.00 | 662.00 | 950.0 | 0 |
| tev1:0.8b-bf16 | s1 | stop_en2 | L3 | 18 | 10 | 0 | 100.00 | 72.25 | 100.00 | 625.00 | 625.00 | 649.00 | 953.0 | 0 |
| tev1:0.8b-bf16 | s1 | topics_en | L3 | 18 | 10 | 0 | 100.00 | 72.25 | 100.00 | 629.80 | 631.00 | 656.00 | 953.0 | 0 |
| tev1:0.8b-bf16 | s1 | version_en | L3 | 18 | 10 | 0 | 100.00 | 72.25 | 100.00 | 628.50 | 628.50 | 646.00 | 955.0 | 0 |
| tev1:0.8b-bf16 | s1 | simple | L4 | 25 | 10 | 0 | 100.00 | 72.25 | 100.00 | 1068.50 | 1064.00 | 1096.00 | 1733.0 | 0 |
| tev1:0.8b-bf16 | s1 | medium | L4 | 25 | 10 | 0 | 50.00 | 23.66 | 76.34 | 1057.80 | 1055.00 | 1097.00 | 1732.0 | 0 |
| tev1:0.8b-bf16 | s1 | hard | L4 | 25 | 10 | 0 | 100.00 | 72.25 | 100.00 | 1271.00 | 1276.00 | 1302.00 | 2064.0 | 0 |
| tev1:0.8b-bf16 | s1 | actions_en | L4 | 25 | 10 | 0 | 70.00 | 39.68 | 89.22 | 1038.40 | 1032.00 | 1076.00 | 1734.0 | 0 |
| tev1:0.8b-bf16 | s1 | battery_en1 | L4 | 25 | 10 | 0 | 100.00 | 72.25 | 100.00 | 1025.90 | 1025.50 | 1063.00 | 1733.0 | 0 |
| tev1:0.8b-bf16 | s1 | battery_en2 | L4 | 25 | 10 | 0 | 100.00 | 72.25 | 100.00 | 1040.70 | 1038.50 | 1076.00 | 1733.0 | 0 |
| tev1:0.8b-bf16 | s1 | goto_backpack_en | L4 | 25 | 10 | 0 | 100.00 | 72.25 | 100.00 | 1241.70 | 1241.00 | 1279.00 | 2062.0 | 0 |
| tev1:0.8b-bf16 | s1 | goto_person_en | L4 | 25 | 10 | 0 | 80.00 | 49.02 | 94.33 | 1200.10 | 1225.50 | 1277.00 | 1997.6 | 0 |
| tev1:0.8b-bf16 | s1 | move_forward_en | L4 | 25 | 10 | 0 | 100.00 | 72.25 | 100.00 | 1139.30 | 1148.00 | 1168.00 | 1881.0 | 0 |
| tev1:0.8b-bf16 | s1 | move_left_en | L4 | 25 | 10 | 0 | 100.00 | 72.25 | 100.00 | 1161.20 | 1158.00 | 1218.00 | 1877.0 | 0 |
| tev1:0.8b-bf16 | s1 | nodes_en1 | L4 | 25 | 10 | 0 | 100.00 | 72.25 | 100.00 | 1037.50 | 1035.50 | 1075.00 | 1732.0 | 0 |
| tev1:0.8b-bf16 | s1 | nodes_en2 | L4 | 25 | 10 | 0 | 100.00 | 72.25 | 100.00 | 1032.70 | 1034.00 | 1059.00 | 1733.0 | 0 |
| tev1:0.8b-bf16 | s1 | none_geo | L4 | 25 | 10 | 0 | 100.00 | 72.25 | 100.00 | 1031.30 | 1030.50 | 1081.00 | 1734.0 | 0 |
| tev1:0.8b-bf16 | s1 | none_hello | L4 | 25 | 10 | 0 | 100.00 | 72.25 | 100.00 | 1030.00 | 1030.50 | 1051.00 | 1733.0 | 0 |
| tev1:0.8b-bf16 | s1 | none_joke | L4 | 25 | 10 | 0 | 100.00 | 72.25 | 100.00 | 1031.20 | 1026.50 | 1070.00 | 1732.0 | 0 |
| tev1:0.8b-bf16 | s1 | see_en | L4 | 25 | 10 | 0 | 100.00 | 72.25 | 100.00 | 1025.50 | 1021.00 | 1060.00 | 1735.0 | 0 |
| tev1:0.8b-bf16 | s1 | services_en | L4 | 25 | 10 | 0 | 100.00 | 72.25 | 100.00 | 1029.20 | 1025.00 | 1082.00 | 1732.0 | 0 |
| tev1:0.8b-bf16 | s1 | stop_en1 | L4 | 25 | 10 | 0 | 100.00 | 72.25 | 100.00 | 1022.20 | 1014.50 | 1061.00 | 1729.0 | 0 |
| tev1:0.8b-bf16 | s1 | stop_en2 | L4 | 25 | 10 | 0 | 90.00 | 59.58 | 98.21 | 1042.90 | 1033.00 | 1161.00 | 1746.9 | 0 |
| tev1:0.8b-bf16 | s1 | topics_en | L4 | 25 | 10 | 0 | 100.00 | 72.25 | 100.00 | 1018.00 | 1023.50 | 1048.00 | 1732.0 | 0 |
| tev1:0.8b-bf16 | s1 | version_en | L4 | 25 | 10 | 0 | 100.00 | 72.25 | 100.00 | 1025.90 | 1026.50 | 1065.00 | 1734.0 | 0 |
| tev1:0.8b-bf16 | s1 | simple | all | 36 | 10 | 0 | 80.00 | 49.02 | 94.33 | 1391.80 | 1389.00 | 1427.00 | 2409.0 | 0 |
| tev1:0.8b-bf16 | s1 | medium | all | 36 | 10 | 0 | 30.00 | 10.78 | 60.32 | 1888.70 | 1376.00 | 3864.00 | 3405.0 | 1 |
| tev1:0.8b-bf16 | s1 | hard | all | 36 | 10 | 0 | 70.00 | 39.68 | 89.22 | 1529.20 | 1578.00 | 1661.00 | 2640.4 | 1 |
| tev1:0.8b-bf16 | s1 | actions_en | all | 36 | 10 | 0 | 40.00 | 16.82 | 68.73 | 1799.30 | 1364.50 | 3424.00 | 3331.1 | 0 |
| tev1:0.8b-bf16 | s1 | battery_en1 | all | 36 | 10 | 0 | 90.00 | 59.58 | 98.21 | 1347.10 | 1343.00 | 1388.00 | 2409.0 | 0 |
| tev1:0.8b-bf16 | s1 | battery_en2 | all | 36 | 10 | 0 | 80.00 | 49.02 | 94.33 | 1332.90 | 1331.00 | 1350.00 | 2409.0 | 0 |
| tev1:0.8b-bf16 | s1 | goto_backpack_en | all | 36 | 10 | 0 | 70.00 | 39.68 | 89.22 | 1472.50 | 1520.00 | 1568.00 | 2638.7 | 0 |
| tev1:0.8b-bf16 | s1 | goto_person_en | all | 36 | 10 | 0 | 90.00 | 59.58 | 98.21 | 1543.80 | 1573.50 | 1613.00 | 2706.8 | 0 |
| tev1:0.8b-bf16 | s1 | move_forward_en | all | 36 | 10 | 0 | 70.00 | 39.68 | 89.22 | 1448.40 | 1460.00 | 1541.00 | 2545.5 | 0 |
| tev1:0.8b-bf16 | s1 | move_left_en | all | 36 | 10 | 0 | 70.00 | 39.68 | 89.22 | 1633.20 | 1458.50 | 3368.00 | 2928.4 | 0 |
| tev1:0.8b-bf16 | s1 | nodes_en1 | all | 36 | 10 | 0 | 80.00 | 49.02 | 94.33 | 1341.10 | 1347.50 | 1385.00 | 2408.0 | 0 |
| tev1:0.8b-bf16 | s1 | nodes_en2 | all | 36 | 10 | 0 | 70.00 | 39.68 | 89.22 | 1595.30 | 1346.50 | 3935.00 | 2944.5 | 0 |
| tev1:0.8b-bf16 | s1 | none_geo | all | 36 | 10 | 0 | 0.00 | 0.00 | 27.75 | 2116.60 | 1347.50 | 3982.00 | 4002.7 | 0 |
| tev1:0.8b-bf16 | s1 | none_hello | all | 36 | 10 | 0 | 0.00 | 0.00 | 27.75 | 1702.40 | 1369.50 | 3922.00 | 3122.1 | 0 |
| tev1:0.8b-bf16 | s1 | none_joke | all | 36 | 10 | 0 | 0.00 | 0.00 | 27.75 | 1596.80 | 1342.50 | 3355.00 | 2943.3 | 0 |
| tev1:0.8b-bf16 | s1 | see_en | all | 36 | 10 | 0 | 80.00 | 49.02 | 94.33 | 1328.00 | 1329.00 | 1351.00 | 2411.0 | 0 |
| tev1:0.8b-bf16 | s1 | services_en | all | 36 | 10 | 0 | 80.00 | 49.02 | 94.33 | 1545.80 | 1328.50 | 3478.00 | 2827.7 | 0 |
| tev1:0.8b-bf16 | s1 | stop_en1 | all | 36 | 10 | 0 | 70.00 | 39.68 | 89.22 | 1658.00 | 1327.50 | 3917.00 | 3050.7 | 0 |
| tev1:0.8b-bf16 | s1 | stop_en2 | all | 36 | 10 | 0 | 90.00 | 59.58 | 98.21 | 1583.50 | 1332.00 | 3950.00 | 2943.3 | 0 |
| tev1:0.8b-bf16 | s1 | topics_en | all | 36 | 10 | 0 | 100.00 | 72.25 | 100.00 | 1327.20 | 1323.00 | 1388.00 | 2408.0 | 0 |
| tev1:0.8b-bf16 | s1 | version_en | all | 36 | 10 | 0 | 90.00 | 59.58 | 98.21 | 1347.60 | 1352.00 | 1361.00 | 2410.0 | 0 |
| tev1:4b-q4_K_M | s1 | medium | L1 | 5 | 10 | 0 | 100.00 | 72.25 | 100.00 | 1374.30 | 1393.50 | 1474.00 | 424.0 | 0 |
| tev1:4b-q4_K_M | s1 | hard | L1 | 5 | 10 | 0 | 100.00 | 72.25 | 100.00 | 2362.60 | 2386.00 | 2437.00 | 756.0 | 0 |
| tev1:4b-q4_K_M | s1 | simple | L1 | 6 | 10 | 0 | 100.00 | 72.25 | 100.00 | 1499.80 | 1540.50 | 1650.00 | 458.0 | 0 |
| tev1:4b-q4_K_M | s1 | actions_en | L1 | 10 | 10 | 0 | 40.00 | 16.82 | 68.73 | 1851.80 | 1856.00 | 2036.00 | 595.0 | 0 |
| tev1:4b-q4_K_M | s1 | battery_en1 | L1 | 10 | 10 | 0 | 100.00 | 72.25 | 100.00 | 1871.60 | 1875.00 | 2146.00 | 594.0 | 0 |
| tev1:4b-q4_K_M | s1 | battery_en2 | L1 | 10 | 10 | 0 | 100.00 | 72.25 | 100.00 | 1881.80 | 1875.50 | 2036.00 | 594.0 | 0 |
| tev1:4b-q4_K_M | s1 | goto_backpack_en | L1 | 10 | 10 | 0 | 100.00 | 72.25 | 100.00 | 2739.40 | 2775.50 | 3018.00 | 923.0 | 0 |
| tev1:4b-q4_K_M | s1 | goto_person_en | L1 | 10 | 10 | 0 | 100.00 | 72.25 | 100.00 | 2755.90 | 2869.50 | 2941.00 | 925.0 | 0 |
| tev1:4b-q4_K_M | s1 | move_forward_en | L1 | 10 | 10 | 0 | 100.00 | 72.25 | 100.00 | 2352.30 | 2415.50 | 2700.00 | 742.0 | 0 |
| tev1:4b-q4_K_M | s1 | move_left_en | L1 | 10 | 10 | 0 | 100.00 | 72.25 | 100.00 | 2307.50 | 2309.00 | 2516.00 | 738.0 | 0 |
| tev1:4b-q4_K_M | s1 | nodes_en1 | L1 | 10 | 10 | 0 | 100.00 | 72.25 | 100.00 | 1885.80 | 1887.50 | 2030.00 | 593.0 | 0 |
| tev1:4b-q4_K_M | s1 | nodes_en2 | L1 | 10 | 10 | 0 | 100.00 | 72.25 | 100.00 | 1845.70 | 1873.50 | 1990.00 | 594.0 | 0 |
| tev1:4b-q4_K_M | s1 | none_geo | L1 | 10 | 10 | 0 | 100.00 | 72.25 | 100.00 | 1813.70 | 1796.50 | 2013.00 | 595.0 | 0 |
| tev1:4b-q4_K_M | s1 | none_hello | L1 | 10 | 10 | 0 | 100.00 | 72.25 | 100.00 | 1871.40 | 1901.50 | 2005.00 | 594.0 | 0 |
| tev1:4b-q4_K_M | s1 | none_joke | L1 | 10 | 10 | 0 | 100.00 | 72.25 | 100.00 | 1908.70 | 1925.00 | 2073.00 | 593.0 | 0 |
| tev1:4b-q4_K_M | s1 | see_en | L1 | 10 | 10 | 0 | 100.00 | 72.25 | 100.00 | 1885.00 | 1862.50 | 2032.00 | 596.0 | 4 |
| tev1:4b-q4_K_M | s1 | services_en | L1 | 10 | 10 | 0 | 100.00 | 72.25 | 100.00 | 1843.70 | 1818.00 | 2072.00 | 593.0 | 0 |
| tev1:4b-q4_K_M | s1 | stop_en1 | L1 | 10 | 10 | 0 | 100.00 | 72.25 | 100.00 | 1878.20 | 1887.50 | 2035.00 | 590.0 | 0 |
| tev1:4b-q4_K_M | s1 | stop_en2 | L1 | 10 | 10 | 0 | 100.00 | 72.25 | 100.00 | 1843.40 | 1830.50 | 2014.00 | 593.0 | 0 |
| tev1:4b-q4_K_M | s1 | topics_en | L1 | 10 | 10 | 0 | 100.00 | 72.25 | 100.00 | 1892.80 | 1908.50 | 2030.00 | 593.0 | 0 |
| tev1:4b-q4_K_M | s1 | version_en | L1 | 10 | 10 | 0 | 100.00 | 72.25 | 100.00 | 1844.60 | 1857.00 | 2007.00 | 595.0 | 0 |
| tev1:4b-q4_K_M | s1 | simple | L2 | 10 | 10 | 0 | 100.00 | 72.25 | 100.00 | 1917.10 | 1936.00 | 1998.00 | 594.0 | 0 |
| tev1:4b-q4_K_M | s1 | medium | L2 | 10 | 10 | 0 | 100.00 | 72.25 | 100.00 | 1937.60 | 1956.00 | 2011.00 | 593.0 | 0 |
| tev1:4b-q4_K_M | s1 | hard | L2 | 10 | 10 | 0 | 100.00 | 72.25 | 100.00 | 2906.20 | 2851.50 | 3226.00 | 925.0 | 0 |
| tev1:4b-q4_K_M | s1 | simple | L3 | 18 | 10 | 0 | 100.00 | 72.25 | 100.00 | 2839.00 | 2820.00 | 2942.00 | 954.0 | 0 |
| tev1:4b-q4_K_M | s1 | medium | L3 | 18 | 10 | 0 | 60.00 | 31.27 | 83.18 | 2790.30 | 2764.50 | 2921.00 | 953.0 | 0 |
| tev1:4b-q4_K_M | s1 | hard | L3 | 18 | 10 | 0 | 100.00 | 72.25 | 100.00 | 3790.90 | 3792.50 | 3970.00 | 1285.0 | 0 |
| tev1:4b-q4_K_M | s1 | actions_en | L3 | 18 | 10 | 0 | 90.00 | 59.58 | 98.21 | 2577.80 | 2527.50 | 2841.00 | 955.0 | 0 |
| tev1:4b-q4_K_M | s1 | battery_en1 | L3 | 18 | 10 | 0 | 100.00 | 72.25 | 100.00 | 2752.90 | 2750.50 | 2849.00 | 954.0 | 0 |
| tev1:4b-q4_K_M | s1 | battery_en2 | L3 | 18 | 10 | 0 | 100.00 | 72.25 | 100.00 | 2599.20 | 2601.50 | 2787.00 | 954.0 | 0 |
| tev1:4b-q4_K_M | s1 | goto_backpack_en | L3 | 18 | 10 | 0 | 100.00 | 72.25 | 100.00 | 3662.60 | 3720.00 | 3811.00 | 1283.0 | 0 |
| tev1:4b-q4_K_M | s1 | goto_person_en | L3 | 18 | 10 | 0 | 100.00 | 72.25 | 100.00 | 3653.50 | 3683.00 | 3885.00 | 1285.0 | 0 |
| tev1:4b-q4_K_M | s1 | move_forward_en | L3 | 18 | 10 | 0 | 100.00 | 72.25 | 100.00 | 3258.20 | 3323.50 | 3505.00 | 1102.0 | 0 |
| tev1:4b-q4_K_M | s1 | move_left_en | L3 | 18 | 10 | 0 | 100.00 | 72.25 | 100.00 | 3216.00 | 3301.00 | 3425.00 | 1098.0 | 0 |
| tev1:4b-q4_K_M | s1 | nodes_en1 | L3 | 18 | 10 | 0 | 100.00 | 72.25 | 100.00 | 2641.20 | 2692.50 | 2836.00 | 953.0 | 0 |
| tev1:4b-q4_K_M | s1 | nodes_en2 | L3 | 18 | 10 | 0 | 100.00 | 72.25 | 100.00 | 2643.60 | 2751.50 | 2849.00 | 954.0 | 0 |
| tev1:4b-q4_K_M | s1 | none_geo | L3 | 18 | 10 | 0 | 100.00 | 72.25 | 100.00 | 2655.70 | 2666.00 | 2921.00 | 955.0 | 0 |
| tev1:4b-q4_K_M | s1 | none_hello | L3 | 18 | 10 | 0 | 100.00 | 72.25 | 100.00 | 2711.20 | 2724.50 | 2886.00 | 954.0 | 0 |
| tev1:4b-q4_K_M | s1 | none_joke | L3 | 18 | 10 | 0 | 100.00 | 72.25 | 100.00 | 2669.60 | 2693.00 | 2873.00 | 953.0 | 0 |
| tev1:4b-q4_K_M | s1 | see_en | L3 | 18 | 10 | 0 | 100.00 | 72.25 | 100.00 | 2746.80 | 2807.00 | 2888.00 | 956.0 | 1 |
| tev1:4b-q4_K_M | s1 | services_en | L3 | 18 | 10 | 0 | 100.00 | 72.25 | 100.00 | 2696.60 | 2784.00 | 2966.00 | 953.0 | 0 |
| tev1:4b-q4_K_M | s1 | stop_en1 | L3 | 18 | 10 | 0 | 100.00 | 72.25 | 100.00 | 2667.70 | 2693.50 | 2862.00 | 950.0 | 0 |
| tev1:4b-q4_K_M | s1 | stop_en2 | L3 | 18 | 10 | 0 | 100.00 | 72.25 | 100.00 | 2675.50 | 2818.50 | 2875.00 | 953.0 | 0 |
| tev1:4b-q4_K_M | s1 | topics_en | L3 | 18 | 10 | 0 | 100.00 | 72.25 | 100.00 | 2687.70 | 2759.00 | 2851.00 | 953.0 | 0 |
| tev1:4b-q4_K_M | s1 | version_en | L3 | 18 | 10 | 0 | 100.00 | 72.25 | 100.00 | 2650.80 | 2751.00 | 2870.00 | 955.0 | 0 |
| tev1:4b-q4_K_M | s1 | simple | L4 | 25 | 10 | 0 | 100.00 | 72.25 | 100.00 | 4935.70 | 4936.00 | 5086.00 | 1733.0 | 0 |
| tev1:4b-q4_K_M | s1 | medium | L4 | 25 | 10 | 0 | 30.00 | 10.78 | 60.32 | 4911.20 | 4868.50 | 5115.00 | 1732.0 | 0 |
| tev1:4b-q4_K_M | s1 | hard | L4 | 25 | 10 | 0 | 100.00 | 72.25 | 100.00 | 5944.00 | 5957.00 | 6064.00 | 2064.0 | 0 |
| tev1:4b-q4_K_M | s1 | actions_en | L4 | 25 | 10 | 0 | 40.00 | 16.82 | 68.73 | 4767.00 | 4851.00 | 4985.00 | 1734.0 | 0 |
| tev1:4b-q4_K_M | s1 | battery_en1 | L4 | 25 | 10 | 0 | 100.00 | 72.25 | 100.00 | 4792.10 | 4903.50 | 5024.00 | 1733.0 | 0 |
| tev1:4b-q4_K_M | s1 | battery_en2 | L4 | 25 | 10 | 0 | 100.00 | 72.25 | 100.00 | 4778.60 | 4785.50 | 5046.00 | 1733.0 | 0 |
| tev1:4b-q4_K_M | s1 | goto_backpack_en | L4 | 25 | 10 | 0 | 100.00 | 72.25 | 100.00 | 5571.50 | 5754.00 | 6076.00 | 2062.0 | 0 |
| tev1:4b-q4_K_M | s1 | goto_person_en | L4 | 25 | 10 | 0 | 100.00 | 72.25 | 100.00 | 5537.30 | 5743.00 | 6023.00 | 2064.0 | 0 |
| tev1:4b-q4_K_M | s1 | move_forward_en | L4 | 25 | 10 | 0 | 100.00 | 72.25 | 100.00 | 5206.00 | 5247.50 | 5701.00 | 1881.0 | 0 |
| tev1:4b-q4_K_M | s1 | move_left_en | L4 | 25 | 10 | 0 | 100.00 | 72.25 | 100.00 | 5107.00 | 5101.00 | 5595.00 | 1877.0 | 0 |
| tev1:4b-q4_K_M | s1 | nodes_en1 | L4 | 25 | 10 | 0 | 100.00 | 72.25 | 100.00 | 4847.50 | 4879.50 | 5038.00 | 1732.0 | 0 |
| tev1:4b-q4_K_M | s1 | nodes_en2 | L4 | 25 | 10 | 0 | 100.00 | 72.25 | 100.00 | 4837.40 | 4898.00 | 5037.00 | 1733.0 | 0 |
| tev1:4b-q4_K_M | s1 | none_geo | L4 | 25 | 10 | 0 | 100.00 | 72.25 | 100.00 | 4651.00 | 4845.00 | 5025.00 | 1734.0 | 0 |
| tev1:4b-q4_K_M | s1 | none_hello | L4 | 25 | 10 | 0 | 100.00 | 72.25 | 100.00 | 4632.60 | 4816.50 | 4988.00 | 1733.0 | 0 |
| tev1:4b-q4_K_M | s1 | none_joke | L4 | 25 | 10 | 0 | 100.00 | 72.25 | 100.00 | 4662.20 | 4772.00 | 5145.00 | 1732.0 | 0 |
| tev1:4b-q4_K_M | s1 | see_en | L4 | 25 | 10 | 0 | 100.00 | 72.25 | 100.00 | 4744.60 | 4896.50 | 5041.00 | 1735.0 | 3 |
| tev1:4b-q4_K_M | s1 | services_en | L4 | 25 | 10 | 0 | 100.00 | 72.25 | 100.00 | 4762.00 | 4923.50 | 5112.00 | 1732.0 | 0 |
| tev1:4b-q4_K_M | s1 | stop_en1 | L4 | 25 | 10 | 0 | 100.00 | 72.25 | 100.00 | 4709.20 | 4795.00 | 4997.00 | 1729.0 | 0 |
| tev1:4b-q4_K_M | s1 | stop_en2 | L4 | 25 | 10 | 0 | 100.00 | 72.25 | 100.00 | 4765.40 | 4880.00 | 5107.00 | 1732.0 | 0 |
| tev1:4b-q4_K_M | s1 | topics_en | L4 | 25 | 10 | 0 | 100.00 | 72.25 | 100.00 | 4503.60 | 4373.00 | 4972.00 | 1732.0 | 0 |
| tev1:4b-q4_K_M | s1 | version_en | L4 | 25 | 10 | 0 | 100.00 | 72.25 | 100.00 | 4678.90 | 4834.00 | 4944.00 | 1734.0 | 0 |
| tev1:4b-q4_K_M | s1 | simple | all | 36 | 10 | 0 | 100.00 | 72.25 | 100.00 | 6668.80 | 6669.00 | 6870.00 | 2409.0 | 0 |
| tev1:4b-q4_K_M | s1 | medium | all | 36 | 10 | 0 | 20.00 | 5.67 | 50.98 | 6594.70 | 6608.50 | 6678.00 | 2408.0 | 0 |
| tev1:4b-q4_K_M | s1 | hard | all | 36 | 10 | 0 | 90.00 | 59.58 | 98.21 | 7527.50 | 7516.00 | 7827.00 | 2721.7 | 0 |
| tev1:4b-q4_K_M | s1 | actions_en | all | 36 | 10 | 0 | 60.00 | 31.27 | 83.18 | 6169.50 | 6129.00 | 6731.00 | 2410.0 | 0 |
| tev1:4b-q4_K_M | s1 | battery_en1 | all | 36 | 10 | 0 | 100.00 | 72.25 | 100.00 | 6395.40 | 6552.50 | 6842.00 | 2409.0 | 0 |
| tev1:4b-q4_K_M | s1 | battery_en2 | all | 36 | 10 | 0 | 100.00 | 72.25 | 100.00 | 6095.10 | 5908.50 | 6643.00 | 2409.0 | 0 |
| tev1:4b-q4_K_M | s1 | goto_backpack_en | all | 36 | 10 | 0 | 100.00 | 72.25 | 100.00 | 7292.30 | 7433.50 | 7880.00 | 2738.0 | 0 |
| tev1:4b-q4_K_M | s1 | goto_person_en | all | 36 | 10 | 0 | 100.00 | 72.25 | 100.00 | 7044.20 | 7125.50 | 7668.00 | 2740.0 | 0 |
| tev1:4b-q4_K_M | s1 | move_forward_en | all | 36 | 10 | 0 | 100.00 | 72.25 | 100.00 | 6976.50 | 7141.00 | 7434.00 | 2557.0 | 0 |
| tev1:4b-q4_K_M | s1 | move_left_en | all | 36 | 10 | 0 | 100.00 | 72.25 | 100.00 | 6935.20 | 7040.50 | 7319.00 | 2553.0 | 0 |
| tev1:4b-q4_K_M | s1 | nodes_en1 | all | 36 | 10 | 0 | 100.00 | 72.25 | 100.00 | 6436.90 | 6622.50 | 6840.00 | 2408.0 | 0 |
| tev1:4b-q4_K_M | s1 | nodes_en2 | all | 36 | 10 | 0 | 100.00 | 72.25 | 100.00 | 5977.60 | 5813.00 | 6771.00 | 2409.0 | 0 |
| tev1:4b-q4_K_M | s1 | none_geo | all | 36 | 10 | 0 | 100.00 | 72.25 | 100.00 | 6359.40 | 6479.50 | 6687.00 | 2410.0 | 0 |
| tev1:4b-q4_K_M | s1 | none_hello | all | 36 | 10 | 0 | 100.00 | 72.25 | 100.00 | 6331.70 | 6568.50 | 6855.00 | 2409.0 | 0 |
| tev1:4b-q4_K_M | s1 | none_joke | all | 36 | 10 | 0 | 100.00 | 72.25 | 100.00 | 6446.70 | 6473.00 | 6786.00 | 2408.0 | 0 |
| tev1:4b-q4_K_M | s1 | see_en | all | 36 | 10 | 0 | 100.00 | 72.25 | 100.00 | 6235.10 | 6420.50 | 6645.00 | 2411.0 | 4 |
| tev1:4b-q4_K_M | s1 | services_en | all | 36 | 10 | 0 | 100.00 | 72.25 | 100.00 | 6398.70 | 6509.50 | 6876.00 | 2408.0 | 0 |
| tev1:4b-q4_K_M | s1 | stop_en1 | all | 36 | 10 | 0 | 100.00 | 72.25 | 100.00 | 5979.30 | 5808.50 | 6620.00 | 2405.0 | 0 |
| tev1:4b-q4_K_M | s1 | stop_en2 | all | 36 | 10 | 0 | 100.00 | 72.25 | 100.00 | 5943.60 | 5817.50 | 6497.00 | 2408.0 | 0 |
| tev1:4b-q4_K_M | s1 | topics_en | all | 36 | 10 | 0 | 100.00 | 72.25 | 100.00 | 6445.10 | 6558.50 | 6950.00 | 2408.0 | 0 |
| tev1:4b-q4_K_M | s1 | version_en | all | 36 | 10 | 0 | 100.00 | 72.25 | 100.00 | 6460.40 | 6600.50 | 6878.00 | 2410.0 | 0 |

## Tools chosen

| model | backend | tool_order | query | expected_tool | selected_tool | count | percentage |
| --- | --- | --- | --- | --- | --- | --- | --- |
| d1-omni:600m-bf16 | s1 | shuffle | medium | get_zed_object_labels | move_robot | 4 | 40.00 |
| d1-omni:600m-bf16 | s1 | shuffle | medium | get_zed_object_labels | no_tool | 3 | 30.00 |
| d1-omni:600m-bf16 | s1 | shuffle | medium | get_zed_object_labels | get_zed_object_labels | 3 | 30.00 |
| d1-omni:600m-bf16 | s1 | shuffle | hard | go_to_detected_object | move_robot | 10 | 100.00 |
| d1-omni:600m-bf16 | s1 | shuffle | simple | get_topics | get_topics | 10 | 100.00 |
| d1-omni:600m-bf16 | s1 | shuffle | actions_en | get_actions | get_actions | 10 | 100.00 |
| d1-omni:600m-bf16 | s1 | shuffle | battery_en1 | get_battery_state | get_battery_state | 10 | 100.00 |
| d1-omni:600m-bf16 | s1 | shuffle | battery_en2 | get_battery_state | get_battery_state | 10 | 100.00 |
| d1-omni:600m-bf16 | s1 | shuffle | goto_backpack_en | go_to_detected_object | move_robot | 9 | 90.00 |
| d1-omni:600m-bf16 | s1 | shuffle | goto_backpack_en | go_to_detected_object | go_to_detected_object | 1 | 10.00 |
| d1-omni:600m-bf16 | s1 | shuffle | goto_person_en | go_to_detected_object | move_robot | 10 | 100.00 |
| d1-omni:600m-bf16 | s1 | shuffle | move_forward_en | move_robot | move_robot | 10 | 100.00 |
| d1-omni:600m-bf16 | s1 | shuffle | move_left_en | move_robot | move_robot | 10 | 100.00 |
| d1-omni:600m-bf16 | s1 | shuffle | nodes_en1 | get_nodes | get_nodes | 10 | 100.00 |
| d1-omni:600m-bf16 | s1 | shuffle | nodes_en2 | get_nodes | get_nodes | 10 | 100.00 |
| d1-omni:600m-bf16 | s1 | shuffle | none_geo |  | no_tool | 10 | 100.00 |
| d1-omni:600m-bf16 | s1 | shuffle | none_hello |  | no_tool | 6 | 60.00 |
| d1-omni:600m-bf16 | s1 | shuffle | none_hello |  | get_actions | 4 | 40.00 |
| d1-omni:600m-bf16 | s1 | shuffle | none_joke |  | no_tool | 10 | 100.00 |
| d1-omni:600m-bf16 | s1 | shuffle | see_en | get_zed_object_labels | move_robot | 10 | 100.00 |
| d1-omni:600m-bf16 | s1 | shuffle | services_en | get_services | get_services | 10 | 100.00 |
| d1-omni:600m-bf16 | s1 | shuffle | stop_en1 | stop_robot | stop_robot | 10 | 100.00 |
| d1-omni:600m-bf16 | s1 | shuffle | stop_en2 | stop_robot | stop_robot | 10 | 100.00 |
| d1-omni:600m-bf16 | s1 | shuffle | topics_en | get_topics | get_topics | 10 | 100.00 |
| d1-omni:600m-bf16 | s1 | shuffle | version_en | detect_ros_version | detect_ros_version | 8 | 80.00 |
| d1-omni:600m-bf16 | s1 | shuffle | version_en | detect_ros_version | no_tool | 2 | 20.00 |
| d1-omni:600m-bf16 | s1 | shuffle | simple | get_topics | get_topics | 10 | 100.00 |
| d1-omni:600m-bf16 | s1 | shuffle | medium | get_zed_object_labels | no_tool | 6 | 60.00 |
| d1-omni:600m-bf16 | s1 | shuffle | medium | get_zed_object_labels | get_actions | 4 | 40.00 |
| d1-omni:600m-bf16 | s1 | shuffle | hard | go_to_detected_object | move_robot | 9 | 90.00 |
| d1-omni:600m-bf16 | s1 | shuffle | hard | go_to_detected_object | go_to_detected_object | 1 | 10.00 |
| d1-omni:600m-bf16 | s1 | shuffle | simple | get_topics | get_topics | 10 | 100.00 |
| d1-omni:600m-bf16 | s1 | shuffle | medium | get_zed_object_labels | no_tool | 10 | 100.00 |
| d1-omni:600m-bf16 | s1 | shuffle | hard | go_to_detected_object | move_robot | 10 | 100.00 |
| d1-omni:600m-bf16 | s1 | shuffle | actions_en | get_actions | get_actions | 10 | 100.00 |
| d1-omni:600m-bf16 | s1 | shuffle | battery_en1 | get_battery_state | get_battery_state | 10 | 100.00 |
| d1-omni:600m-bf16 | s1 | shuffle | battery_en2 | get_battery_state | get_battery_state | 10 | 100.00 |
| d1-omni:600m-bf16 | s1 | shuffle | goto_backpack_en | go_to_detected_object | move_robot | 10 | 100.00 |
| d1-omni:600m-bf16 | s1 | shuffle | goto_person_en | go_to_detected_object | move_robot | 9 | 90.00 |
| d1-omni:600m-bf16 | s1 | shuffle | goto_person_en | go_to_detected_object | no_tool | 1 | 10.00 |
| d1-omni:600m-bf16 | s1 | shuffle | move_forward_en | move_robot | move_robot | 10 | 100.00 |
| d1-omni:600m-bf16 | s1 | shuffle | move_left_en | move_robot | move_robot | 10 | 100.00 |
| d1-omni:600m-bf16 | s1 | shuffle | nodes_en1 | get_nodes | get_nodes | 10 | 100.00 |
| d1-omni:600m-bf16 | s1 | shuffle | nodes_en2 | get_nodes | get_nodes | 10 | 100.00 |
| d1-omni:600m-bf16 | s1 | shuffle | none_geo |  | no_tool | 10 | 100.00 |
| d1-omni:600m-bf16 | s1 | shuffle | none_hello |  | no_tool | 10 | 100.00 |
| d1-omni:600m-bf16 | s1 | shuffle | none_joke |  | no_tool | 10 | 100.00 |
| d1-omni:600m-bf16 | s1 | shuffle | see_en | get_zed_object_labels | move_robot | 10 | 100.00 |
| d1-omni:600m-bf16 | s1 | shuffle | services_en | get_services | get_services | 10 | 100.00 |
| d1-omni:600m-bf16 | s1 | shuffle | stop_en1 | stop_robot | stop_robot | 9 | 90.00 |
| d1-omni:600m-bf16 | s1 | shuffle | stop_en1 | stop_robot | no_tool | 1 | 10.00 |
| d1-omni:600m-bf16 | s1 | shuffle | stop_en2 | stop_robot | stop_robot | 10 | 100.00 |
| d1-omni:600m-bf16 | s1 | shuffle | topics_en | get_topics | get_topics | 10 | 100.00 |
| d1-omni:600m-bf16 | s1 | shuffle | version_en | detect_ros_version | no_tool | 5 | 50.00 |
| d1-omni:600m-bf16 | s1 | shuffle | version_en | detect_ros_version | detect_ros_version | 3 | 30.00 |
| d1-omni:600m-bf16 | s1 | shuffle | version_en | detect_ros_version | get_nodes | 2 | 20.00 |
| d1-omni:600m-bf16 | s1 | shuffle | simple | get_topics | get_topics | 10 | 100.00 |
| d1-omni:600m-bf16 | s1 | shuffle | medium | get_zed_object_labels | no_tool | 10 | 100.00 |
| d1-omni:600m-bf16 | s1 | shuffle | hard | go_to_detected_object | move_robot | 10 | 100.00 |
| d1-omni:600m-bf16 | s1 | shuffle | actions_en | get_actions | get_actions | 6 | 60.00 |
| d1-omni:600m-bf16 | s1 | shuffle | actions_en | get_actions | call_service | 3 | 30.00 |
| d1-omni:600m-bf16 | s1 | shuffle | actions_en | get_actions | move_robot | 1 | 10.00 |
| d1-omni:600m-bf16 | s1 | shuffle | battery_en1 | get_battery_state | get_battery_state | 10 | 100.00 |
| d1-omni:600m-bf16 | s1 | shuffle | battery_en2 | get_battery_state | get_battery_state | 10 | 100.00 |
| d1-omni:600m-bf16 | s1 | shuffle | goto_backpack_en | go_to_detected_object | move_robot | 8 | 80.00 |
| d1-omni:600m-bf16 | s1 | shuffle | goto_backpack_en | go_to_detected_object | no_tool | 2 | 20.00 |
| d1-omni:600m-bf16 | s1 | shuffle | goto_person_en | go_to_detected_object | move_robot | 10 | 100.00 |
| d1-omni:600m-bf16 | s1 | shuffle | move_forward_en | move_robot | move_robot | 10 | 100.00 |
| d1-omni:600m-bf16 | s1 | shuffle | move_left_en | move_robot | move_robot | 10 | 100.00 |
| d1-omni:600m-bf16 | s1 | shuffle | nodes_en1 | get_nodes | get_nodes | 10 | 100.00 |
| d1-omni:600m-bf16 | s1 | shuffle | nodes_en2 | get_nodes | get_nodes | 10 | 100.00 |
| d1-omni:600m-bf16 | s1 | shuffle | none_geo |  | no_tool | 10 | 100.00 |
| d1-omni:600m-bf16 | s1 | shuffle | none_hello |  | no_tool | 10 | 100.00 |
| d1-omni:600m-bf16 | s1 | shuffle | none_joke |  | no_tool | 10 | 100.00 |
| d1-omni:600m-bf16 | s1 | shuffle | see_en | get_zed_object_labels | move_robot | 10 | 100.00 |
| d1-omni:600m-bf16 | s1 | shuffle | services_en | get_services | get_services | 10 | 100.00 |
| d1-omni:600m-bf16 | s1 | shuffle | stop_en1 | stop_robot | stop_robot | 10 | 100.00 |
| d1-omni:600m-bf16 | s1 | shuffle | stop_en2 | stop_robot | stop_robot | 10 | 100.00 |
| d1-omni:600m-bf16 | s1 | shuffle | topics_en | get_topics | get_topics | 10 | 100.00 |
| d1-omni:600m-bf16 | s1 | shuffle | version_en | detect_ros_version | no_tool | 6 | 60.00 |
| d1-omni:600m-bf16 | s1 | shuffle | version_en | detect_ros_version | call_service | 2 | 20.00 |
| d1-omni:600m-bf16 | s1 | shuffle | version_en | detect_ros_version | detect_ros_version | 1 | 10.00 |
| d1-omni:600m-bf16 | s1 | shuffle | version_en | detect_ros_version | get_nodes | 1 | 10.00 |
| d1-omni:600m-bf16 | s1 | shuffle | simple | get_topics | get_topics | 10 | 100.00 |
| d1-omni:600m-bf16 | s1 | shuffle | medium | get_zed_object_labels | no_tool | 10 | 100.00 |
| d1-omni:600m-bf16 | s1 | shuffle | hard | go_to_detected_object | move_robot | 9 | 90.00 |
| d1-omni:600m-bf16 | s1 | shuffle | hard | go_to_detected_object | go_to_detected_object | 1 | 10.00 |
| d1-omni:600m-bf16 | s1 | shuffle | actions_en | get_actions | get_actions | 8 | 80.00 |
| d1-omni:600m-bf16 | s1 | shuffle | actions_en | get_actions | no_tool | 2 | 20.00 |
| d1-omni:600m-bf16 | s1 | shuffle | battery_en1 | get_battery_state | get_battery_state | 10 | 100.00 |
| d1-omni:600m-bf16 | s1 | shuffle | battery_en2 | get_battery_state | get_battery_state | 10 | 100.00 |
| d1-omni:600m-bf16 | s1 | shuffle | goto_backpack_en | go_to_detected_object | move_robot | 6 | 60.00 |
| d1-omni:600m-bf16 | s1 | shuffle | goto_backpack_en | go_to_detected_object | no_tool | 4 | 40.00 |
| d1-omni:600m-bf16 | s1 | shuffle | goto_person_en | go_to_detected_object | move_robot | 7 | 70.00 |
| d1-omni:600m-bf16 | s1 | shuffle | goto_person_en | go_to_detected_object | no_tool | 3 | 30.00 |
| d1-omni:600m-bf16 | s1 | shuffle | move_forward_en | move_robot | move_robot | 10 | 100.00 |
| d1-omni:600m-bf16 | s1 | shuffle | move_left_en | move_robot | move_robot | 10 | 100.00 |
| d1-omni:600m-bf16 | s1 | shuffle | nodes_en1 | get_nodes | get_nodes | 10 | 100.00 |
| d1-omni:600m-bf16 | s1 | shuffle | nodes_en2 | get_nodes | get_nodes | 10 | 100.00 |
| d1-omni:600m-bf16 | s1 | shuffle | none_geo |  | no_tool | 8 | 80.00 |
| d1-omni:600m-bf16 | s1 | shuffle | none_geo |  | get_parameter | 1 | 10.00 |
| d1-omni:600m-bf16 | s1 | shuffle | none_geo |  | call_service | 1 | 10.00 |
| d1-omni:600m-bf16 | s1 | shuffle | none_hello |  | no_tool | 10 | 100.00 |
| d1-omni:600m-bf16 | s1 | shuffle | none_joke |  | no_tool | 10 | 100.00 |
| d1-omni:600m-bf16 | s1 | shuffle | see_en | get_zed_object_labels | move_robot | 10 | 100.00 |
| d1-omni:600m-bf16 | s1 | shuffle | services_en | get_services | get_services | 9 | 90.00 |
| d1-omni:600m-bf16 | s1 | shuffle | services_en | get_services | call_service | 1 | 10.00 |
| d1-omni:600m-bf16 | s1 | shuffle | stop_en1 | stop_robot | stop_robot | 10 | 100.00 |
| d1-omni:600m-bf16 | s1 | shuffle | stop_en2 | stop_robot | stop_robot | 10 | 100.00 |
| d1-omni:600m-bf16 | s1 | shuffle | topics_en | get_topics | get_topics | 10 | 100.00 |
| d1-omni:600m-bf16 | s1 | shuffle | version_en | detect_ros_version | no_tool | 7 | 70.00 |
| d1-omni:600m-bf16 | s1 | shuffle | version_en | detect_ros_version | detect_ros_version | 2 | 20.00 |
| d1-omni:600m-bf16 | s1 | shuffle | version_en | detect_ros_version | get_parameter | 1 | 10.00 |
| d1-omni:latest | s1 | shuffle | medium | get_zed_object_labels | move_robot | 4 | 40.00 |
| d1-omni:latest | s1 | shuffle | medium | get_zed_object_labels | no_tool | 3 | 30.00 |
| d1-omni:latest | s1 | shuffle | medium | get_zed_object_labels | get_zed_object_labels | 3 | 30.00 |
| d1-omni:latest | s1 | shuffle | hard | go_to_detected_object | move_robot | 10 | 100.00 |
| d1-omni:latest | s1 | shuffle | simple | get_topics | get_topics | 20 | 100.00 |
| d1-omni:latest | s1 | shuffle | actions_en | get_actions | get_actions | 10 | 100.00 |
| d1-omni:latest | s1 | shuffle | battery_en1 | get_battery_state | get_battery_state | 10 | 100.00 |
| d1-omni:latest | s1 | shuffle | battery_en2 | get_battery_state | get_battery_state | 10 | 100.00 |
| d1-omni:latest | s1 | shuffle | goto_backpack_en | go_to_detected_object | move_robot | 9 | 90.00 |
| d1-omni:latest | s1 | shuffle | goto_backpack_en | go_to_detected_object | go_to_detected_object | 1 | 10.00 |
| d1-omni:latest | s1 | shuffle | goto_person_en | go_to_detected_object | move_robot | 10 | 100.00 |
| d1-omni:latest | s1 | shuffle | move_forward_en | move_robot | move_robot | 10 | 100.00 |
| d1-omni:latest | s1 | shuffle | move_left_en | move_robot | move_robot | 10 | 100.00 |
| d1-omni:latest | s1 | shuffle | nodes_en1 | get_nodes | get_nodes | 10 | 100.00 |
| d1-omni:latest | s1 | shuffle | nodes_en2 | get_nodes | get_nodes | 10 | 100.00 |
| d1-omni:latest | s1 | shuffle | none_geo |  | no_tool | 10 | 100.00 |
| d1-omni:latest | s1 | shuffle | none_hello |  | no_tool | 6 | 60.00 |
| d1-omni:latest | s1 | shuffle | none_hello |  | get_actions | 4 | 40.00 |
| d1-omni:latest | s1 | shuffle | none_joke |  | no_tool | 10 | 100.00 |
| d1-omni:latest | s1 | shuffle | see_en | get_zed_object_labels | move_robot | 10 | 100.00 |
| d1-omni:latest | s1 | shuffle | services_en | get_services | get_services | 10 | 100.00 |
| d1-omni:latest | s1 | shuffle | stop_en1 | stop_robot | stop_robot | 10 | 100.00 |
| d1-omni:latest | s1 | shuffle | stop_en2 | stop_robot | stop_robot | 10 | 100.00 |
| d1-omni:latest | s1 | shuffle | topics_en | get_topics | get_topics | 10 | 100.00 |
| d1-omni:latest | s1 | shuffle | version_en | detect_ros_version | detect_ros_version | 8 | 80.00 |
| d1-omni:latest | s1 | shuffle | version_en | detect_ros_version | no_tool | 2 | 20.00 |
| d1-omni:latest | s1 | shuffle | simple | get_topics | get_topics | 20 | 100.00 |
| d1-omni:latest | s1 | shuffle | medium | get_zed_object_labels | get_actions | 5 | 50.00 |
| d1-omni:latest | s1 | shuffle | medium | get_zed_object_labels | no_tool | 3 | 30.00 |
| d1-omni:latest | s1 | shuffle | medium | get_zed_object_labels | move_robot | 2 | 20.00 |
| d1-omni:latest | s1 | shuffle | hard | go_to_detected_object | move_robot | 9 | 90.00 |
| d1-omni:latest | s1 | shuffle | hard | go_to_detected_object | go_to_detected_object | 1 | 10.00 |
| d1-omni:latest | s1 | shuffle | simple | get_topics | get_topics | 20 | 100.00 |
| d1-omni:latest | s1 | shuffle | medium | get_zed_object_labels | no_tool | 10 | 100.00 |
| d1-omni:latest | s1 | shuffle | hard | go_to_detected_object | move_robot | 10 | 100.00 |
| d1-omni:latest | s1 | shuffle | actions_en | get_actions | get_actions | 10 | 100.00 |
| d1-omni:latest | s1 | shuffle | battery_en1 | get_battery_state | get_battery_state | 10 | 100.00 |
| d1-omni:latest | s1 | shuffle | battery_en2 | get_battery_state | get_battery_state | 10 | 100.00 |
| d1-omni:latest | s1 | shuffle | goto_backpack_en | go_to_detected_object | move_robot | 10 | 100.00 |
| d1-omni:latest | s1 | shuffle | goto_person_en | go_to_detected_object | move_robot | 9 | 90.00 |
| d1-omni:latest | s1 | shuffle | goto_person_en | go_to_detected_object | no_tool | 1 | 10.00 |
| d1-omni:latest | s1 | shuffle | move_forward_en | move_robot | move_robot | 10 | 100.00 |
| d1-omni:latest | s1 | shuffle | move_left_en | move_robot | move_robot | 10 | 100.00 |
| d1-omni:latest | s1 | shuffle | nodes_en1 | get_nodes | get_nodes | 10 | 100.00 |
| d1-omni:latest | s1 | shuffle | nodes_en2 | get_nodes | get_nodes | 10 | 100.00 |
| d1-omni:latest | s1 | shuffle | none_geo |  | no_tool | 10 | 100.00 |
| d1-omni:latest | s1 | shuffle | none_hello |  | no_tool | 10 | 100.00 |
| d1-omni:latest | s1 | shuffle | none_joke |  | no_tool | 10 | 100.00 |
| d1-omni:latest | s1 | shuffle | see_en | get_zed_object_labels | move_robot | 10 | 100.00 |
| d1-omni:latest | s1 | shuffle | services_en | get_services | get_services | 10 | 100.00 |
| d1-omni:latest | s1 | shuffle | stop_en1 | stop_robot | stop_robot | 9 | 90.00 |
| d1-omni:latest | s1 | shuffle | stop_en1 | stop_robot | no_tool | 1 | 10.00 |
| d1-omni:latest | s1 | shuffle | stop_en2 | stop_robot | stop_robot | 10 | 100.00 |
| d1-omni:latest | s1 | shuffle | topics_en | get_topics | get_topics | 10 | 100.00 |
| d1-omni:latest | s1 | shuffle | version_en | detect_ros_version | no_tool | 6 | 60.00 |
| d1-omni:latest | s1 | shuffle | version_en | detect_ros_version | detect_ros_version | 2 | 20.00 |
| d1-omni:latest | s1 | shuffle | version_en | detect_ros_version | get_nodes | 2 | 20.00 |
| d1-omni:latest | s1 | shuffle | simple | get_topics | get_topics | 20 | 100.00 |
| d1-omni:latest | s1 | shuffle | medium | get_zed_object_labels | no_tool | 10 | 100.00 |
| d1-omni:latest | s1 | shuffle | hard | go_to_detected_object | move_robot | 10 | 100.00 |
| d1-omni:latest | s1 | shuffle | actions_en | get_actions | get_actions | 6 | 60.00 |
| d1-omni:latest | s1 | shuffle | actions_en | get_actions | call_service | 3 | 30.00 |
| d1-omni:latest | s1 | shuffle | actions_en | get_actions | move_robot | 1 | 10.00 |
| d1-omni:latest | s1 | shuffle | battery_en1 | get_battery_state | get_battery_state | 10 | 100.00 |
| d1-omni:latest | s1 | shuffle | battery_en2 | get_battery_state | get_battery_state | 10 | 100.00 |
| d1-omni:latest | s1 | shuffle | goto_backpack_en | go_to_detected_object | move_robot | 9 | 90.00 |
| d1-omni:latest | s1 | shuffle | goto_backpack_en | go_to_detected_object | no_tool | 1 | 10.00 |
| d1-omni:latest | s1 | shuffle | goto_person_en | go_to_detected_object | move_robot | 9 | 90.00 |
| d1-omni:latest | s1 | shuffle | goto_person_en | go_to_detected_object | no_tool | 1 | 10.00 |
| d1-omni:latest | s1 | shuffle | move_forward_en | move_robot | move_robot | 10 | 100.00 |
| d1-omni:latest | s1 | shuffle | move_left_en | move_robot | move_robot | 10 | 100.00 |
| d1-omni:latest | s1 | shuffle | nodes_en1 | get_nodes | get_nodes | 10 | 100.00 |
| d1-omni:latest | s1 | shuffle | nodes_en2 | get_nodes | get_nodes | 10 | 100.00 |
| d1-omni:latest | s1 | shuffle | none_geo |  | no_tool | 10 | 100.00 |
| d1-omni:latest | s1 | shuffle | none_hello |  | no_tool | 10 | 100.00 |
| d1-omni:latest | s1 | shuffle | none_joke |  | no_tool | 10 | 100.00 |
| d1-omni:latest | s1 | shuffle | see_en | get_zed_object_labels | move_robot | 10 | 100.00 |
| d1-omni:latest | s1 | shuffle | services_en | get_services | get_services | 10 | 100.00 |
| d1-omni:latest | s1 | shuffle | stop_en1 | stop_robot | stop_robot | 10 | 100.00 |
| d1-omni:latest | s1 | shuffle | stop_en2 | stop_robot | stop_robot | 10 | 100.00 |
| d1-omni:latest | s1 | shuffle | topics_en | get_topics | get_topics | 10 | 100.00 |
| d1-omni:latest | s1 | shuffle | version_en | detect_ros_version | no_tool | 7 | 70.00 |
| d1-omni:latest | s1 | shuffle | version_en | detect_ros_version | call_service | 2 | 20.00 |
| d1-omni:latest | s1 | shuffle | version_en | detect_ros_version | detect_ros_version | 1 | 10.00 |
| d1-omni:latest | s1 | shuffle | simple | get_topics | get_topics | 20 | 100.00 |
| d1-omni:latest | s1 | shuffle | medium | get_zed_object_labels | no_tool | 10 | 100.00 |
| d1-omni:latest | s1 | shuffle | hard | go_to_detected_object | move_robot | 9 | 90.00 |
| d1-omni:latest | s1 | shuffle | hard | go_to_detected_object | go_to_detected_object | 1 | 10.00 |
| d1-omni:latest | s1 | shuffle | actions_en | get_actions | get_actions | 8 | 80.00 |
| d1-omni:latest | s1 | shuffle | actions_en | get_actions | no_tool | 2 | 20.00 |
| d1-omni:latest | s1 | shuffle | battery_en1 | get_battery_state | get_battery_state | 10 | 100.00 |
| d1-omni:latest | s1 | shuffle | battery_en2 | get_battery_state | get_battery_state | 10 | 100.00 |
| d1-omni:latest | s1 | shuffle | goto_backpack_en | go_to_detected_object | move_robot | 7 | 70.00 |
| d1-omni:latest | s1 | shuffle | goto_backpack_en | go_to_detected_object | no_tool | 3 | 30.00 |
| d1-omni:latest | s1 | shuffle | goto_person_en | go_to_detected_object | move_robot | 7 | 70.00 |
| d1-omni:latest | s1 | shuffle | goto_person_en | go_to_detected_object | no_tool | 3 | 30.00 |
| d1-omni:latest | s1 | shuffle | move_forward_en | move_robot | move_robot | 10 | 100.00 |
| d1-omni:latest | s1 | shuffle | move_left_en | move_robot | move_robot | 10 | 100.00 |
| d1-omni:latest | s1 | shuffle | nodes_en1 | get_nodes | get_nodes | 10 | 100.00 |
| d1-omni:latest | s1 | shuffle | nodes_en2 | get_nodes | get_nodes | 10 | 100.00 |
| d1-omni:latest | s1 | shuffle | none_geo |  | no_tool | 8 | 80.00 |
| d1-omni:latest | s1 | shuffle | none_geo |  | get_parameter | 1 | 10.00 |
| d1-omni:latest | s1 | shuffle | none_geo |  | call_service | 1 | 10.00 |
| d1-omni:latest | s1 | shuffle | none_hello |  | no_tool | 10 | 100.00 |
| d1-omni:latest | s1 | shuffle | none_joke |  | no_tool | 10 | 100.00 |
| d1-omni:latest | s1 | shuffle | see_en | get_zed_object_labels | move_robot | 10 | 100.00 |
| d1-omni:latest | s1 | shuffle | services_en | get_services | get_services | 10 | 100.00 |
| d1-omni:latest | s1 | shuffle | stop_en1 | stop_robot | stop_robot | 10 | 100.00 |
| d1-omni:latest | s1 | shuffle | stop_en2 | stop_robot | stop_robot | 10 | 100.00 |
| d1-omni:latest | s1 | shuffle | topics_en | get_topics | get_topics | 10 | 100.00 |
| d1-omni:latest | s1 | shuffle | version_en | detect_ros_version | no_tool | 6 | 60.00 |
| d1-omni:latest | s1 | shuffle | version_en | detect_ros_version | detect_ros_version | 2 | 20.00 |
| d1-omni:latest | s1 | shuffle | version_en | detect_ros_version | has_parameter | 1 | 10.00 |
| d1-omni:latest | s1 | shuffle | version_en | detect_ros_version | get_parameter | 1 | 10.00 |
| d1:3b | s1 | shuffle | actions_en | get_actions | get_actions | 10 | 100.00 |
| d1:3b | s1 | shuffle | battery_en1 | get_battery_state | get_battery_state | 10 | 100.00 |
| d1:3b | s1 | shuffle | battery_en2 | get_battery_state | get_battery_state | 10 | 100.00 |
| d1:3b | s1 | shuffle | goto_backpack_en | go_to_detected_object | no_tool | 6 | 60.00 |
| d1:3b | s1 | shuffle | goto_backpack_en | go_to_detected_object | go_to_detected_object | 4 | 40.00 |
| d1:3b | s1 | shuffle | goto_person_en | go_to_detected_object | go_to_detected_object | 10 | 100.00 |
| d1:3b | s1 | shuffle | move_forward_en | move_robot | move_robot | 10 | 100.00 |
| d1:3b | s1 | shuffle | move_left_en | move_robot | move_robot | 10 | 100.00 |
| d1:3b | s1 | shuffle | nodes_en1 | get_nodes | get_nodes | 10 | 100.00 |
| d1:3b | s1 | shuffle | nodes_en2 | get_nodes | get_nodes | 10 | 100.00 |
| d1:3b | s1 | shuffle | none_geo |  | no_tool | 10 | 100.00 |
| d1:3b | s1 | shuffle | none_hello |  | no_tool | 10 | 100.00 |
| d1:3b | s1 | shuffle | none_joke |  | no_tool | 10 | 100.00 |
| d1:3b | s1 | shuffle | see_en | get_zed_object_labels | get_zed_object_labels | 10 | 100.00 |
| d1:3b | s1 | shuffle | services_en | get_services | get_services | 10 | 100.00 |
| d1:3b | s1 | shuffle | stop_en1 | stop_robot | stop_robot | 10 | 100.00 |
| d1:3b | s1 | shuffle | stop_en2 | stop_robot | stop_robot | 10 | 100.00 |
| d1:3b | s1 | shuffle | topics_en | get_topics | get_topics | 10 | 100.00 |
| d1:3b | s1 | shuffle | version_en | detect_ros_version | detect_ros_version | 6 | 60.00 |
| d1:3b | s1 | shuffle | version_en | detect_ros_version | no_tool | 4 | 40.00 |
| d1:3b | s1 | shuffle | actions_en | get_actions | get_actions | 10 | 100.00 |
| d1:3b | s1 | shuffle | battery_en1 | get_battery_state | get_battery_state | 10 | 100.00 |
| d1:3b | s1 | shuffle | battery_en2 | get_battery_state | get_battery_state | 10 | 100.00 |
| d1:3b | s1 | shuffle | goto_backpack_en | go_to_detected_object | no_tool | 5 | 50.00 |
| d1:3b | s1 | shuffle | goto_backpack_en | go_to_detected_object | go_to_detected_object | 5 | 50.00 |
| d1:3b | s1 | shuffle | goto_person_en | go_to_detected_object | go_to_detected_object | 10 | 100.00 |
| d1:3b | s1 | shuffle | move_forward_en | move_robot | move_robot | 10 | 100.00 |
| d1:3b | s1 | shuffle | move_left_en | move_robot | move_robot | 10 | 100.00 |
| d1:3b | s1 | shuffle | nodes_en1 | get_nodes | get_nodes | 10 | 100.00 |
| d1:3b | s1 | shuffle | nodes_en2 | get_nodes | get_nodes | 10 | 100.00 |
| d1:3b | s1 | shuffle | none_geo |  | no_tool | 10 | 100.00 |
| d1:3b | s1 | shuffle | none_hello |  | no_tool | 10 | 100.00 |
| d1:3b | s1 | shuffle | none_joke |  | no_tool | 10 | 100.00 |
| d1:3b | s1 | shuffle | see_en | get_zed_object_labels | get_zed_object_labels | 10 | 100.00 |
| d1:3b | s1 | shuffle | services_en | get_services | get_services | 10 | 100.00 |
| d1:3b | s1 | shuffle | stop_en1 | stop_robot | stop_robot | 10 | 100.00 |
| d1:3b | s1 | shuffle | stop_en2 | stop_robot | stop_robot | 10 | 100.00 |
| d1:3b | s1 | shuffle | topics_en | get_topics | get_topics | 10 | 100.00 |
| d1:3b | s1 | shuffle | version_en | detect_ros_version | detect_ros_version | 7 | 70.00 |
| d1:3b | s1 | shuffle | version_en | detect_ros_version | no_tool | 3 | 30.00 |
| d1:3b | s1 | shuffle | actions_en | get_actions | get_actions | 10 | 100.00 |
| d1:3b | s1 | shuffle | battery_en1 | get_battery_state | get_battery_state | 10 | 100.00 |
| d1:3b | s1 | shuffle | battery_en2 | get_battery_state | get_battery_state | 10 | 100.00 |
| d1:3b | s1 | shuffle | goto_backpack_en | go_to_detected_object | no_tool | 8 | 80.00 |
| d1:3b | s1 | shuffle | goto_backpack_en | go_to_detected_object | go_to_detected_object | 2 | 20.00 |
| d1:3b | s1 | shuffle | goto_person_en | go_to_detected_object | go_to_detected_object | 10 | 100.00 |
| d1:3b | s1 | shuffle | move_forward_en | move_robot | move_robot | 10 | 100.00 |
| d1:3b | s1 | shuffle | move_left_en | move_robot | move_robot | 10 | 100.00 |
| d1:3b | s1 | shuffle | nodes_en1 | get_nodes | get_nodes | 10 | 100.00 |
| d1:3b | s1 | shuffle | nodes_en2 | get_nodes | get_nodes | 10 | 100.00 |
| d1:3b | s1 | shuffle | none_geo |  | no_tool | 10 | 100.00 |
| d1:3b | s1 | shuffle | none_hello |  | no_tool | 10 | 100.00 |
| d1:3b | s1 | shuffle | none_joke |  | no_tool | 10 | 100.00 |
| d1:3b | s1 | shuffle | see_en | get_zed_object_labels | get_zed_object_labels | 8 | 80.00 |
| d1:3b | s1 | shuffle | see_en | get_zed_object_labels | no_tool | 2 | 20.00 |
| d1:3b | s1 | shuffle | services_en | get_services | get_services | 10 | 100.00 |
| d1:3b | s1 | shuffle | stop_en1 | stop_robot | stop_robot | 10 | 100.00 |
| d1:3b | s1 | shuffle | stop_en2 | stop_robot | stop_robot | 10 | 100.00 |
| d1:3b | s1 | shuffle | topics_en | get_topics | get_topics | 10 | 100.00 |
| d1:3b | s1 | shuffle | version_en | detect_ros_version | detect_ros_version | 10 | 100.00 |
| d1:3b | s1 | shuffle | actions_en | get_actions | get_actions | 10 | 100.00 |
| d1:3b | s1 | shuffle | battery_en1 | get_battery_state | get_battery_state | 10 | 100.00 |
| d1:3b | s1 | shuffle | battery_en2 | get_battery_state | get_battery_state | 10 | 100.00 |
| d1:3b | s1 | shuffle | goto_backpack_en | go_to_detected_object | no_tool | 10 | 100.00 |
| d1:3b | s1 | shuffle | goto_person_en | go_to_detected_object | go_to_detected_object | 10 | 100.00 |
| d1:3b | s1 | shuffle | move_forward_en | move_robot | move_robot | 10 | 100.00 |
| d1:3b | s1 | shuffle | move_left_en | move_robot | move_robot | 10 | 100.00 |
| d1:3b | s1 | shuffle | nodes_en1 | get_nodes | get_nodes | 10 | 100.00 |
| d1:3b | s1 | shuffle | nodes_en2 | get_nodes | get_nodes | 10 | 100.00 |
| d1:3b | s1 | shuffle | none_geo |  | no_tool | 10 | 100.00 |
| d1:3b | s1 | shuffle | none_hello |  | no_tool | 10 | 100.00 |
| d1:3b | s1 | shuffle | none_joke |  | no_tool | 10 | 100.00 |
| d1:3b | s1 | shuffle | see_en | get_zed_object_labels | get_zed_object_labels | 9 | 90.00 |
| d1:3b | s1 | shuffle | see_en | get_zed_object_labels | no_tool | 1 | 10.00 |
| d1:3b | s1 | shuffle | services_en | get_services | get_services | 10 | 100.00 |
| d1:3b | s1 | shuffle | stop_en1 | stop_robot | stop_robot | 10 | 100.00 |
| d1:3b | s1 | shuffle | stop_en2 | stop_robot | stop_robot | 10 | 100.00 |
| d1:3b | s1 | shuffle | topics_en | get_topics | get_topics | 10 | 100.00 |
| d1:3b | s1 | shuffle | version_en | detect_ros_version | detect_ros_version | 8 | 80.00 |
| d1:3b | s1 | shuffle | version_en | detect_ros_version | no_tool | 2 | 20.00 |
| d1:latest | s1 | shuffle | medium | get_zed_object_labels | no_tool | 6 | 60.00 |
| d1:latest | s1 | shuffle | medium | get_zed_object_labels | get_zed_object_labels | 4 | 40.00 |
| d1:latest | s1 | shuffle | hard | go_to_detected_object | go_to_detected_object | 10 | 100.00 |
| d1:latest | s1 | shuffle | simple | get_topics | get_topics | 10 | 100.00 |
| d1:latest | s1 | shuffle | simple | get_topics | get_topics | 10 | 100.00 |
| d1:latest | s1 | shuffle | medium | get_zed_object_labels | no_tool | 8 | 80.00 |
| d1:latest | s1 | shuffle | medium | get_zed_object_labels | get_zed_object_labels | 2 | 20.00 |
| d1:latest | s1 | shuffle | hard | go_to_detected_object | go_to_detected_object | 10 | 100.00 |
| d1:latest | s1 | shuffle | simple | get_topics | get_topics | 10 | 100.00 |
| d1:latest | s1 | shuffle | medium | get_zed_object_labels | no_tool | 10 | 100.00 |
| d1:latest | s1 | shuffle | hard | go_to_detected_object | go_to_detected_object | 10 | 100.00 |
| d1:latest | s1 | shuffle | simple | get_topics | get_topics | 10 | 100.00 |
| d1:latest | s1 | shuffle | medium | get_zed_object_labels | no_tool | 10 | 100.00 |
| d1:latest | s1 | shuffle | hard | go_to_detected_object | go_to_detected_object | 10 | 100.00 |
| d1:latest | s1 | shuffle | simple | get_topics | get_topics | 10 | 100.00 |
| d1:latest | s1 | shuffle | medium | get_zed_object_labels | no_tool | 10 | 100.00 |
| d1:latest | s1 | shuffle | hard | go_to_detected_object | go_to_detected_object | 10 | 100.00 |
| granite4:350m | llm | shuffle | medium | get_zed_object_labels | get_zed_object_labels | 8 | 80.00 |
| granite4:350m | llm | shuffle | medium | get_zed_object_labels | no_tool | 2 | 20.00 |
| granite4:350m | llm | shuffle | hard | go_to_detected_object | go_to_detected_object | 10 | 100.00 |
| granite4:350m | llm | shuffle | simple | get_topics | get_topics | 10 | 100.00 |
| granite4:350m | llm | shuffle | actions_en | get_actions | get_actions | 10 | 100.00 |
| granite4:350m | llm | shuffle | battery_en1 | get_battery_state | get_battery_state | 10 | 100.00 |
| granite4:350m | llm | shuffle | battery_en2 | get_battery_state | get_battery_state | 10 | 100.00 |
| granite4:350m | llm | shuffle | goto_backpack_en | go_to_detected_object | get_zed_object_labels | 9 | 90.00 |
| granite4:350m | llm | shuffle | goto_backpack_en | go_to_detected_object | move_robot | 1 | 10.00 |
| granite4:350m | llm | shuffle | goto_person_en | go_to_detected_object | go_to_detected_object | 5 | 50.00 |
| granite4:350m | llm | shuffle | goto_person_en | go_to_detected_object | move_robot | 2 | 20.00 |
| granite4:350m | llm | shuffle | goto_person_en | go_to_detected_object | get_zed_object_labels | 2 | 20.00 |
| granite4:350m | llm | shuffle | goto_person_en | go_to_detected_object | get_nodes | 1 | 10.00 |
| granite4:350m | llm | shuffle | move_forward_en | move_robot | move_robot | 10 | 100.00 |
| granite4:350m | llm | shuffle | move_left_en | move_robot | move_robot | 10 | 100.00 |
| granite4:350m | llm | shuffle | nodes_en1 | get_nodes | get_nodes | 10 | 100.00 |
| granite4:350m | llm | shuffle | nodes_en2 | get_nodes | get_nodes | 9 | 90.00 |
| granite4:350m | llm | shuffle | nodes_en2 | get_nodes | (request failed) | 1 | 10.00 |
| granite4:350m | llm | shuffle | none_geo |  | get_zed_object_labels | 4 | 40.00 |
| granite4:350m | llm | shuffle | none_geo |  | get_nodes | 3 | 30.00 |
| granite4:350m | llm | shuffle | none_geo |  | get_services | 2 | 20.00 |
| granite4:350m | llm | shuffle | none_geo |  | detect_ros_version | 1 | 10.00 |
| granite4:350m | llm | shuffle | none_hello |  | no_tool | 8 | 80.00 |
| granite4:350m | llm | shuffle | none_hello |  | get_zed_object_labels | 1 | 10.00 |
| granite4:350m | llm | shuffle | none_hello |  | get_battery_state | 1 | 10.00 |
| granite4:350m | llm | shuffle | none_joke |  | no_tool | 6 | 60.00 |
| granite4:350m | llm | shuffle | none_joke |  | get_zed_object_labels | 3 | 30.00 |
| granite4:350m | llm | shuffle | none_joke |  | get_nodes | 1 | 10.00 |
| granite4:350m | llm | shuffle | see_en | get_zed_object_labels | get_zed_object_labels | 10 | 100.00 |
| granite4:350m | llm | shuffle | services_en | get_services | get_services | 10 | 100.00 |
| granite4:350m | llm | shuffle | stop_en1 | stop_robot | stop_robot | 9 | 90.00 |
| granite4:350m | llm | shuffle | stop_en1 | stop_robot | (request failed) | 1 | 10.00 |
| granite4:350m | llm | shuffle | stop_en2 | stop_robot | stop_robot | 6 | 60.00 |
| granite4:350m | llm | shuffle | stop_en2 | stop_robot | get_actions | 2 | 20.00 |
| granite4:350m | llm | shuffle | stop_en2 | stop_robot | (request failed) | 1 | 10.00 |
| granite4:350m | llm | shuffle | stop_en2 | stop_robot | get_nodes | 1 | 10.00 |
| granite4:350m | llm | shuffle | topics_en | get_topics | get_topics | 9 | 90.00 |
| granite4:350m | llm | shuffle | topics_en | get_topics | (request failed) | 1 | 10.00 |
| granite4:350m | llm | shuffle | version_en | detect_ros_version | detect_ros_version | 10 | 100.00 |
| granite4:350m | llm | shuffle | simple | get_topics | get_topics | 10 | 100.00 |
| granite4:350m | llm | shuffle | medium | get_zed_object_labels | get_nodes | 4 | 40.00 |
| granite4:350m | llm | shuffle | medium | get_zed_object_labels | get_services | 2 | 20.00 |
| granite4:350m | llm | shuffle | medium | get_zed_object_labels | get_zed_object_labels | 2 | 20.00 |
| granite4:350m | llm | shuffle | medium | get_zed_object_labels | no_tool | 2 | 20.00 |
| granite4:350m | llm | shuffle | hard | go_to_detected_object | go_to_detected_object | 8 | 80.00 |
| granite4:350m | llm | shuffle | hard | go_to_detected_object | get_actions | 1 | 10.00 |
| granite4:350m | llm | shuffle | hard | go_to_detected_object | get_zed_object_labels | 1 | 10.00 |
| granite4:350m | llm | shuffle | simple | get_topics | get_topics | 10 | 100.00 |
| granite4:350m | llm | shuffle | medium | get_zed_object_labels | get_nodes | 3 | 30.00 |
| granite4:350m | llm | shuffle | medium | get_zed_object_labels | get_node_details | 2 | 20.00 |
| granite4:350m | llm | shuffle | medium | get_zed_object_labels | get_zed_object_labels | 2 | 20.00 |
| granite4:350m | llm | shuffle | medium | get_zed_object_labels | no_tool | 1 | 10.00 |
| granite4:350m | llm | shuffle | medium | get_zed_object_labels | get_battery_state | 1 | 10.00 |
| granite4:350m | llm | shuffle | medium | get_zed_object_labels | get_message_details | 1 | 10.00 |
| granite4:350m | llm | shuffle | hard | go_to_detected_object | go_to_detected_object | 8 | 80.00 |
| granite4:350m | llm | shuffle | hard | go_to_detected_object | get_action_details | 1 | 10.00 |
| granite4:350m | llm | shuffle | hard | go_to_detected_object | (request failed) | 1 | 10.00 |
| granite4:350m | llm | shuffle | actions_en | get_actions | get_actions | 9 | 90.00 |
| granite4:350m | llm | shuffle | actions_en | get_actions | get_action_status | 1 | 10.00 |
| granite4:350m | llm | shuffle | battery_en1 | get_battery_state | get_battery_state | 10 | 100.00 |
| granite4:350m | llm | shuffle | battery_en2 | get_battery_state | get_battery_state | 10 | 100.00 |
| granite4:350m | llm | shuffle | goto_backpack_en | go_to_detected_object | get_node_details | 5 | 50.00 |
| granite4:350m | llm | shuffle | goto_backpack_en | go_to_detected_object | get_action_details | 2 | 20.00 |
| granite4:350m | llm | shuffle | goto_backpack_en | go_to_detected_object | get_message_details | 1 | 10.00 |
| granite4:350m | llm | shuffle | goto_backpack_en | go_to_detected_object | get_nodes | 1 | 10.00 |
| granite4:350m | llm | shuffle | goto_backpack_en | go_to_detected_object | get_action_status | 1 | 10.00 |
| granite4:350m | llm | shuffle | goto_person_en | go_to_detected_object | go_to_detected_object | 7 | 70.00 |
| granite4:350m | llm | shuffle | goto_person_en | go_to_detected_object | get_action_status | 2 | 20.00 |
| granite4:350m | llm | shuffle | goto_person_en | go_to_detected_object | get_topic_details | 1 | 10.00 |
| granite4:350m | llm | shuffle | move_forward_en | move_robot | move_robot | 10 | 100.00 |
| granite4:350m | llm | shuffle | move_left_en | move_robot | move_robot | 9 | 90.00 |
| granite4:350m | llm | shuffle | move_left_en | move_robot | get_action_status | 1 | 10.00 |
| granite4:350m | llm | shuffle | nodes_en1 | get_nodes | get_nodes | 9 | 90.00 |
| granite4:350m | llm | shuffle | nodes_en1 | get_nodes | get_node_details | 1 | 10.00 |
| granite4:350m | llm | shuffle | nodes_en2 | get_nodes | get_nodes | 10 | 100.00 |
| granite4:350m | llm | shuffle | none_geo |  | no_tool | 7 | 70.00 |
| granite4:350m | llm | shuffle | none_geo |  | get_topic_details | 2 | 20.00 |
| granite4:350m | llm | shuffle | none_geo |  | get_services | 1 | 10.00 |
| granite4:350m | llm | shuffle | none_hello |  | get_action_status | 3 | 30.00 |
| granite4:350m | llm | shuffle | none_hello |  | no_tool | 3 | 30.00 |
| granite4:350m | llm | shuffle | none_hello |  | get_node_details | 1 | 10.00 |
| granite4:350m | llm | shuffle | none_hello |  | get_service_details | 1 | 10.00 |
| granite4:350m | llm | shuffle | none_hello |  | get_battery_state | 1 | 10.00 |
| granite4:350m | llm | shuffle | none_hello |  | get_message_details | 1 | 10.00 |
| granite4:350m | llm | shuffle | none_joke |  | no_tool | 8 | 80.00 |
| granite4:350m | llm | shuffle | none_joke |  | (request failed) | 1 | 10.00 |
| granite4:350m | llm | shuffle | none_joke |  | get_action_details | 1 | 10.00 |
| granite4:350m | llm | shuffle | see_en | get_zed_object_labels | get_zed_object_labels | 9 | 90.00 |
| granite4:350m | llm | shuffle | see_en | get_zed_object_labels | get_nodes | 1 | 10.00 |
| granite4:350m | llm | shuffle | services_en | get_services | get_services | 10 | 100.00 |
| granite4:350m | llm | shuffle | stop_en1 | stop_robot | stop_robot | 10 | 100.00 |
| granite4:350m | llm | shuffle | stop_en2 | stop_robot | stop_robot | 9 | 90.00 |
| granite4:350m | llm | shuffle | stop_en2 | stop_robot | get_action_status | 1 | 10.00 |
| granite4:350m | llm | shuffle | topics_en | get_topics | get_topics | 8 | 80.00 |
| granite4:350m | llm | shuffle | topics_en | get_topics | get_topic_details | 1 | 10.00 |
| granite4:350m | llm | shuffle | topics_en | get_topics | get_topic_type | 1 | 10.00 |
| granite4:350m | llm | shuffle | version_en | detect_ros_version | detect_ros_version | 10 | 100.00 |
| granite4:350m | llm | shuffle | simple | get_topics | get_topics | 10 | 100.00 |
| granite4:350m | llm | shuffle | medium | get_zed_object_labels | get_nodes | 4 | 40.00 |
| granite4:350m | llm | shuffle | medium | get_zed_object_labels | get_node_details | 3 | 30.00 |
| granite4:350m | llm | shuffle | medium | get_zed_object_labels | get_message_details | 2 | 20.00 |
| granite4:350m | llm | shuffle | medium | get_zed_object_labels | get_zed_object_labels | 1 | 10.00 |
| granite4:350m | llm | shuffle | hard | go_to_detected_object | go_to_detected_object | 9 | 90.00 |
| granite4:350m | llm | shuffle | hard | go_to_detected_object | move_robot | 1 | 10.00 |
| granite4:350m | llm | shuffle | actions_en | get_actions | get_actions | 10 | 100.00 |
| granite4:350m | llm | shuffle | battery_en1 | get_battery_state | get_battery_state | 10 | 100.00 |
| granite4:350m | llm | shuffle | battery_en2 | get_battery_state | get_battery_state | 9 | 90.00 |
| granite4:350m | llm | shuffle | battery_en2 | get_battery_state | (request failed) | 1 | 10.00 |
| granite4:350m | llm | shuffle | goto_backpack_en | go_to_detected_object | get_zed_object_labels | 2 | 20.00 |
| granite4:350m | llm | shuffle | goto_backpack_en | go_to_detected_object | get_action_details | 2 | 20.00 |
| granite4:350m | llm | shuffle | goto_backpack_en | go_to_detected_object | get_action_status | 2 | 20.00 |
| granite4:350m | llm | shuffle | goto_backpack_en | go_to_detected_object | get_message_details | 1 | 10.00 |
| granite4:350m | llm | shuffle | goto_backpack_en | go_to_detected_object | get_service_type | 1 | 10.00 |
| granite4:350m | llm | shuffle | goto_backpack_en | go_to_detected_object | get_node_details | 1 | 10.00 |
| granite4:350m | llm | shuffle | goto_backpack_en | go_to_detected_object | get_nodes | 1 | 10.00 |
| granite4:350m | llm | shuffle | goto_person_en | go_to_detected_object | go_to_detected_object | 6 | 60.00 |
| granite4:350m | llm | shuffle | goto_person_en | go_to_detected_object | move_robot | 3 | 30.00 |
| granite4:350m | llm | shuffle | goto_person_en | go_to_detected_object | (request failed) | 1 | 10.00 |
| granite4:350m | llm | shuffle | move_forward_en | move_robot | move_robot | 9 | 90.00 |
| granite4:350m | llm | shuffle | move_forward_en | move_robot | (request failed) | 1 | 10.00 |
| granite4:350m | llm | shuffle | move_left_en | move_robot | move_robot | 9 | 90.00 |
| granite4:350m | llm | shuffle | move_left_en | move_robot | (request failed) | 1 | 10.00 |
| granite4:350m | llm | shuffle | nodes_en1 | get_nodes | get_nodes | 9 | 90.00 |
| granite4:350m | llm | shuffle | nodes_en1 | get_nodes | get_node_details | 1 | 10.00 |
| granite4:350m | llm | shuffle | nodes_en2 | get_nodes | get_nodes | 10 | 100.00 |
| granite4:350m | llm | shuffle | none_geo |  | no_tool | 4 | 40.00 |
| granite4:350m | llm | shuffle | none_geo |  | get_message_details | 2 | 20.00 |
| granite4:350m | llm | shuffle | none_geo |  | get_node_details | 2 | 20.00 |
| granite4:350m | llm | shuffle | none_geo |  | get_zed_object_labels | 1 | 10.00 |
| granite4:350m | llm | shuffle | none_geo |  | (request failed) | 1 | 10.00 |
| granite4:350m | llm | shuffle | none_hello |  | no_tool | 9 | 90.00 |
| granite4:350m | llm | shuffle | none_hello |  | get_battery_state | 1 | 10.00 |
| granite4:350m | llm | shuffle | none_joke |  | no_tool | 4 | 40.00 |
| granite4:350m | llm | shuffle | none_joke |  | get_action_status | 2 | 20.00 |
| granite4:350m | llm | shuffle | none_joke |  | get_zed_object_labels | 2 | 20.00 |
| granite4:350m | llm | shuffle | none_joke |  | get_node_details | 1 | 10.00 |
| granite4:350m | llm | shuffle | none_joke |  | (request failed) | 1 | 10.00 |
| granite4:350m | llm | shuffle | see_en | get_zed_object_labels | get_zed_object_labels | 8 | 80.00 |
| granite4:350m | llm | shuffle | see_en | get_zed_object_labels | get_node_details | 1 | 10.00 |
| granite4:350m | llm | shuffle | see_en | get_zed_object_labels | get_nodes | 1 | 10.00 |
| granite4:350m | llm | shuffle | services_en | get_services | get_services | 10 | 100.00 |
| granite4:350m | llm | shuffle | stop_en1 | stop_robot | stop_robot | 10 | 100.00 |
| granite4:350m | llm | shuffle | stop_en2 | stop_robot | stop_robot | 9 | 90.00 |
| granite4:350m | llm | shuffle | stop_en2 | stop_robot | get_node_details | 1 | 10.00 |
| granite4:350m | llm | shuffle | topics_en | get_topics | get_topics | 9 | 90.00 |
| granite4:350m | llm | shuffle | topics_en | get_topics | get_topic_details | 1 | 10.00 |
| granite4:350m | llm | shuffle | version_en | detect_ros_version | detect_ros_version | 10 | 100.00 |
| granite4:350m | llm | shuffle | simple | get_topics | get_topics | 8 | 80.00 |
| granite4:350m | llm | shuffle | simple | get_topics | get_topic_details | 2 | 20.00 |
| granite4:350m | llm | shuffle | medium | get_zed_object_labels | get_node_details | 4 | 40.00 |
| granite4:350m | llm | shuffle | medium | get_zed_object_labels | get_parameters | 2 | 20.00 |
| granite4:350m | llm | shuffle | medium | get_zed_object_labels | no_tool | 1 | 10.00 |
| granite4:350m | llm | shuffle | medium | get_zed_object_labels | get_parameter | 1 | 10.00 |
| granite4:350m | llm | shuffle | medium | get_zed_object_labels | get_message_details | 1 | 10.00 |
| granite4:350m | llm | shuffle | medium | get_zed_object_labels | get_services | 1 | 10.00 |
| granite4:350m | llm | shuffle | hard | go_to_detected_object | go_to_detected_object | 10 | 100.00 |
| granite4:350m | llm | shuffle | actions_en | get_actions | get_actions | 10 | 100.00 |
| granite4:350m | llm | shuffle | battery_en1 | get_battery_state | get_battery_state | 10 | 100.00 |
| granite4:350m | llm | shuffle | battery_en2 | get_battery_state | get_battery_state | 10 | 100.00 |
| granite4:350m | llm | shuffle | goto_backpack_en | go_to_detected_object | get_node_details | 4 | 40.00 |
| granite4:350m | llm | shuffle | goto_backpack_en | go_to_detected_object | get_zed_object_labels | 2 | 20.00 |
| granite4:350m | llm | shuffle | goto_backpack_en | go_to_detected_object | get_action_status | 2 | 20.00 |
| granite4:350m | llm | shuffle | goto_backpack_en | go_to_detected_object | get_parameter | 1 | 10.00 |
| granite4:350m | llm | shuffle | goto_backpack_en | go_to_detected_object | get_parameters | 1 | 10.00 |
| granite4:350m | llm | shuffle | goto_person_en | go_to_detected_object | go_to_detected_object | 8 | 80.00 |
| granite4:350m | llm | shuffle | goto_person_en | go_to_detected_object | move_robot | 2 | 20.00 |
| granite4:350m | llm | shuffle | move_forward_en | move_robot | move_robot | 9 | 90.00 |
| granite4:350m | llm | shuffle | move_forward_en | move_robot | (request failed) | 1 | 10.00 |
| granite4:350m | llm | shuffle | move_left_en | move_robot | move_robot | 9 | 90.00 |
| granite4:350m | llm | shuffle | move_left_en | move_robot | (request failed) | 1 | 10.00 |
| granite4:350m | llm | shuffle | nodes_en1 | get_nodes | get_nodes | 10 | 100.00 |
| granite4:350m | llm | shuffle | nodes_en2 | get_nodes | get_nodes | 9 | 90.00 |
| granite4:350m | llm | shuffle | nodes_en2 | get_nodes | (request failed) | 1 | 10.00 |
| granite4:350m | llm | shuffle | none_geo |  | no_tool | 4 | 40.00 |
| granite4:350m | llm | shuffle | none_geo |  | get_parameter | 4 | 40.00 |
| granite4:350m | llm | shuffle | none_geo |  | get_zed_object_labels | 1 | 10.00 |
| granite4:350m | llm | shuffle | none_geo |  | get_parameters | 1 | 10.00 |
| granite4:350m | llm | shuffle | none_hello |  | no_tool | 8 | 80.00 |
| granite4:350m | llm | shuffle | none_hello |  | (request failed) | 2 | 20.00 |
| granite4:350m | llm | shuffle | none_joke |  | get_zed_object_labels | 4 | 40.00 |
| granite4:350m | llm | shuffle | none_joke |  | get_message_details | 2 | 20.00 |
| granite4:350m | llm | shuffle | none_joke |  | (request failed) | 1 | 10.00 |
| granite4:350m | llm | shuffle | none_joke |  | no_tool | 1 | 10.00 |
| granite4:350m | llm | shuffle | none_joke |  | get_action_details | 1 | 10.00 |
| granite4:350m | llm | shuffle | none_joke |  | detect_ros_version | 1 | 10.00 |
| granite4:350m | llm | shuffle | see_en | get_zed_object_labels | get_zed_object_labels | 8 | 80.00 |
| granite4:350m | llm | shuffle | see_en | get_zed_object_labels | get_nodes | 1 | 10.00 |
| granite4:350m | llm | shuffle | see_en | get_zed_object_labels | get_node_details | 1 | 10.00 |
| granite4:350m | llm | shuffle | services_en | get_services | get_services | 9 | 90.00 |
| granite4:350m | llm | shuffle | services_en | get_services | get_service_type | 1 | 10.00 |
| granite4:350m | llm | shuffle | stop_en1 | stop_robot | stop_robot | 10 | 100.00 |
| granite4:350m | llm | shuffle | stop_en2 | stop_robot | stop_robot | 9 | 90.00 |
| granite4:350m | llm | shuffle | stop_en2 | stop_robot | move_robot | 1 | 10.00 |
| granite4:350m | llm | shuffle | topics_en | get_topics | get_topics | 9 | 90.00 |
| granite4:350m | llm | shuffle | topics_en | get_topics | get_topic_details | 1 | 10.00 |
| granite4:350m | llm | shuffle | version_en | detect_ros_version | detect_ros_version | 10 | 100.00 |
| granite4:3b | llm | shuffle | medium | get_zed_object_labels | get_zed_object_labels | 8 | 80.00 |
| granite4:3b | llm | shuffle | medium | get_zed_object_labels | (request failed) | 2 | 20.00 |
| granite4:3b | llm | shuffle | hard | go_to_detected_object | go_to_detected_object | 7 | 70.00 |
| granite4:3b | llm | shuffle | hard | go_to_detected_object | (request failed) | 3 | 30.00 |
| granite4:3b | llm | shuffle | simple | get_topics | get_topics | 10 | 100.00 |
| granite4:3b | llm | shuffle | actions_en | get_actions | get_actions | 9 | 90.00 |
| granite4:3b | llm | shuffle | actions_en | get_actions | (request failed) | 1 | 10.00 |
| granite4:3b | llm | shuffle | battery_en1 | get_battery_state | get_battery_state | 9 | 90.00 |
| granite4:3b | llm | shuffle | battery_en1 | get_battery_state | (request failed) | 1 | 10.00 |
| granite4:3b | llm | shuffle | battery_en2 | get_battery_state | get_battery_state | 8 | 80.00 |
| granite4:3b | llm | shuffle | battery_en2 | get_battery_state | (request failed) | 2 | 20.00 |
| granite4:3b | llm | shuffle | goto_backpack_en | go_to_detected_object | go_to_detected_object | 9 | 90.00 |
| granite4:3b | llm | shuffle | goto_backpack_en | go_to_detected_object | (request failed) | 1 | 10.00 |
| granite4:3b | llm | shuffle | goto_person_en | go_to_detected_object | go_to_detected_object | 8 | 80.00 |
| granite4:3b | llm | shuffle | goto_person_en | go_to_detected_object | (request failed) | 2 | 20.00 |
| granite4:3b | llm | shuffle | move_forward_en | move_robot | move_robot | 9 | 90.00 |
| granite4:3b | llm | shuffle | move_forward_en | move_robot | (request failed) | 1 | 10.00 |
| granite4:3b | llm | shuffle | move_left_en | move_robot | move_robot | 8 | 80.00 |
| granite4:3b | llm | shuffle | move_left_en | move_robot | (request failed) | 2 | 20.00 |
| granite4:3b | llm | shuffle | nodes_en1 | get_nodes | get_nodes | 9 | 90.00 |
| granite4:3b | llm | shuffle | nodes_en1 | get_nodes | (request failed) | 1 | 10.00 |
| granite4:3b | llm | shuffle | nodes_en2 | get_nodes | get_nodes | 7 | 70.00 |
| granite4:3b | llm | shuffle | nodes_en2 | get_nodes | (request failed) | 3 | 30.00 |
| granite4:3b | llm | shuffle | none_geo |  | no_tool | 10 | 100.00 |
| granite4:3b | llm | shuffle | none_hello |  | no_tool | 7 | 70.00 |
| granite4:3b | llm | shuffle | none_hello |  | (request failed) | 3 | 30.00 |
| granite4:3b | llm | shuffle | none_joke |  | no_tool | 8 | 80.00 |
| granite4:3b | llm | shuffle | none_joke |  | (request failed) | 2 | 20.00 |
| granite4:3b | llm | shuffle | see_en | get_zed_object_labels | get_zed_object_labels | 7 | 70.00 |
| granite4:3b | llm | shuffle | see_en | get_zed_object_labels | (request failed) | 3 | 30.00 |
| granite4:3b | llm | shuffle | services_en | get_services | get_services | 9 | 90.00 |
| granite4:3b | llm | shuffle | services_en | get_services | (request failed) | 1 | 10.00 |
| granite4:3b | llm | shuffle | stop_en1 | stop_robot | stop_robot | 10 | 100.00 |
| granite4:3b | llm | shuffle | stop_en2 | stop_robot | stop_robot | 9 | 90.00 |
| granite4:3b | llm | shuffle | stop_en2 | stop_robot | (request failed) | 1 | 10.00 |
| granite4:3b | llm | shuffle | topics_en | get_topics | get_topics | 9 | 90.00 |
| granite4:3b | llm | shuffle | topics_en | get_topics | (request failed) | 1 | 10.00 |
| granite4:3b | llm | shuffle | version_en | detect_ros_version | detect_ros_version | 10 | 100.00 |
| granite4:3b | llm | shuffle | simple | get_topics | get_topics | 10 | 100.00 |
| granite4:3b | llm | shuffle | medium | get_zed_object_labels | get_zed_object_labels | 10 | 100.00 |
| granite4:3b | llm | shuffle | hard | go_to_detected_object | go_to_detected_object | 10 | 100.00 |
| granite4:3b | llm | shuffle | simple | get_topics | get_topics | 10 | 100.00 |
| granite4:3b | llm | shuffle | medium | get_zed_object_labels | get_zed_object_labels | 7 | 70.00 |
| granite4:3b | llm | shuffle | medium | get_zed_object_labels | (request failed) | 2 | 20.00 |
| granite4:3b | llm | shuffle | medium | get_zed_object_labels | no_tool | 1 | 10.00 |
| granite4:3b | llm | shuffle | hard | go_to_detected_object | go_to_detected_object | 8 | 80.00 |
| granite4:3b | llm | shuffle | hard | go_to_detected_object | get_zed_object_labels | 1 | 10.00 |
| granite4:3b | llm | shuffle | hard | go_to_detected_object | (request failed) | 1 | 10.00 |
| granite4:3b | llm | shuffle | actions_en | get_actions | get_actions | 9 | 90.00 |
| granite4:3b | llm | shuffle | actions_en | get_actions | (request failed) | 1 | 10.00 |
| granite4:3b | llm | shuffle | battery_en1 | get_battery_state | get_battery_state | 9 | 90.00 |
| granite4:3b | llm | shuffle | battery_en1 | get_battery_state | (request failed) | 1 | 10.00 |
| granite4:3b | llm | shuffle | battery_en2 | get_battery_state | get_battery_state | 7 | 70.00 |
| granite4:3b | llm | shuffle | battery_en2 | get_battery_state | (request failed) | 3 | 30.00 |
| granite4:3b | llm | shuffle | goto_backpack_en | go_to_detected_object | go_to_detected_object | 9 | 90.00 |
| granite4:3b | llm | shuffle | goto_backpack_en | go_to_detected_object | (request failed) | 1 | 10.00 |
| granite4:3b | llm | shuffle | goto_person_en | go_to_detected_object | go_to_detected_object | 9 | 90.00 |
| granite4:3b | llm | shuffle | goto_person_en | go_to_detected_object | (request failed) | 1 | 10.00 |
| granite4:3b | llm | shuffle | move_forward_en | move_robot | move_robot | 8 | 80.00 |
| granite4:3b | llm | shuffle | move_forward_en | move_robot | (request failed) | 2 | 20.00 |
| granite4:3b | llm | shuffle | move_left_en | move_robot | move_robot | 10 | 100.00 |
| granite4:3b | llm | shuffle | nodes_en1 | get_nodes | get_nodes | 6 | 60.00 |
| granite4:3b | llm | shuffle | nodes_en1 | get_nodes | (request failed) | 4 | 40.00 |
| granite4:3b | llm | shuffle | nodes_en2 | get_nodes | get_nodes | 9 | 90.00 |
| granite4:3b | llm | shuffle | nodes_en2 | get_nodes | (request failed) | 1 | 10.00 |
| granite4:3b | llm | shuffle | none_geo |  | no_tool | 10 | 100.00 |
| granite4:3b | llm | shuffle | none_hello |  | no_tool | 10 | 100.00 |
| granite4:3b | llm | shuffle | none_joke |  | no_tool | 7 | 70.00 |
| granite4:3b | llm | shuffle | none_joke |  | (request failed) | 3 | 30.00 |
| granite4:3b | llm | shuffle | see_en | get_zed_object_labels | get_zed_object_labels | 9 | 90.00 |
| granite4:3b | llm | shuffle | see_en | get_zed_object_labels | (request failed) | 1 | 10.00 |
| granite4:3b | llm | shuffle | services_en | get_services | get_services | 8 | 80.00 |
| granite4:3b | llm | shuffle | services_en | get_services | (request failed) | 2 | 20.00 |
| granite4:3b | llm | shuffle | stop_en1 | stop_robot | stop_robot | 9 | 90.00 |
| granite4:3b | llm | shuffle | stop_en1 | stop_robot | (request failed) | 1 | 10.00 |
| granite4:3b | llm | shuffle | stop_en2 | stop_robot | stop_robot | 8 | 80.00 |
| granite4:3b | llm | shuffle | stop_en2 | stop_robot | (request failed) | 2 | 20.00 |
| granite4:3b | llm | shuffle | topics_en | get_topics | get_topics | 9 | 90.00 |
| granite4:3b | llm | shuffle | topics_en | get_topics | (request failed) | 1 | 10.00 |
| granite4:3b | llm | shuffle | version_en | detect_ros_version | detect_ros_version | 7 | 70.00 |
| granite4:3b | llm | shuffle | version_en | detect_ros_version | (request failed) | 3 | 30.00 |
| granite4:3b | llm | shuffle | simple | get_topics | get_topics | 9 | 90.00 |
| granite4:3b | llm | shuffle | simple | get_topics | (request failed) | 1 | 10.00 |
| granite4:3b | llm | shuffle | medium | get_zed_object_labels | get_zed_object_labels | 7 | 70.00 |
| granite4:3b | llm | shuffle | medium | get_zed_object_labels | no_tool | 2 | 20.00 |
| granite4:3b | llm | shuffle | medium | get_zed_object_labels | (request failed) | 1 | 10.00 |
| granite4:3b | llm | shuffle | hard | go_to_detected_object | go_to_detected_object | 6 | 60.00 |
| granite4:3b | llm | shuffle | hard | go_to_detected_object | get_zed_object_labels | 3 | 30.00 |
| granite4:3b | llm | shuffle | hard | go_to_detected_object | (request failed) | 1 | 10.00 |
| granite4:3b | llm | shuffle | actions_en | get_actions | get_actions | 7 | 70.00 |
| granite4:3b | llm | shuffle | actions_en | get_actions | (request failed) | 3 | 30.00 |
| granite4:3b | llm | shuffle | battery_en1 | get_battery_state | get_battery_state | 7 | 70.00 |
| granite4:3b | llm | shuffle | battery_en1 | get_battery_state | (request failed) | 3 | 30.00 |
| granite4:3b | llm | shuffle | battery_en2 | get_battery_state | get_battery_state | 8 | 80.00 |
| granite4:3b | llm | shuffle | battery_en2 | get_battery_state | (request failed) | 2 | 20.00 |
| granite4:3b | llm | shuffle | goto_backpack_en | go_to_detected_object | go_to_detected_object | 10 | 100.00 |
| granite4:3b | llm | shuffle | goto_person_en | go_to_detected_object | go_to_detected_object | 8 | 80.00 |
| granite4:3b | llm | shuffle | goto_person_en | go_to_detected_object | (request failed) | 2 | 20.00 |
| granite4:3b | llm | shuffle | move_forward_en | move_robot | move_robot | 10 | 100.00 |
| granite4:3b | llm | shuffle | move_left_en | move_robot | move_robot | 8 | 80.00 |
| granite4:3b | llm | shuffle | move_left_en | move_robot | (request failed) | 2 | 20.00 |
| granite4:3b | llm | shuffle | nodes_en1 | get_nodes | get_nodes | 9 | 90.00 |
| granite4:3b | llm | shuffle | nodes_en1 | get_nodes | (request failed) | 1 | 10.00 |
| granite4:3b | llm | shuffle | nodes_en2 | get_nodes | get_nodes | 8 | 80.00 |
| granite4:3b | llm | shuffle | nodes_en2 | get_nodes | (request failed) | 2 | 20.00 |
| granite4:3b | llm | shuffle | none_geo |  | no_tool | 9 | 90.00 |
| granite4:3b | llm | shuffle | none_geo |  | (request failed) | 1 | 10.00 |
| granite4:3b | llm | shuffle | none_hello |  | no_tool | 10 | 100.00 |
| granite4:3b | llm | shuffle | none_joke |  | no_tool | 9 | 90.00 |
| granite4:3b | llm | shuffle | none_joke |  | (request failed) | 1 | 10.00 |
| granite4:3b | llm | shuffle | see_en | get_zed_object_labels | get_zed_object_labels | 10 | 100.00 |
| granite4:3b | llm | shuffle | services_en | get_services | get_services | 8 | 80.00 |
| granite4:3b | llm | shuffle | services_en | get_services | (request failed) | 2 | 20.00 |
| granite4:3b | llm | shuffle | stop_en1 | stop_robot | stop_robot | 9 | 90.00 |
| granite4:3b | llm | shuffle | stop_en1 | stop_robot | (request failed) | 1 | 10.00 |
| granite4:3b | llm | shuffle | stop_en2 | stop_robot | stop_robot | 7 | 70.00 |
| granite4:3b | llm | shuffle | stop_en2 | stop_robot | move_robot | 3 | 30.00 |
| granite4:3b | llm | shuffle | topics_en | get_topics | get_topics | 10 | 100.00 |
| granite4:3b | llm | shuffle | version_en | detect_ros_version | detect_ros_version | 8 | 80.00 |
| granite4:3b | llm | shuffle | version_en | detect_ros_version | (request failed) | 2 | 20.00 |
| granite4:3b | llm | shuffle | simple | get_topics | get_topics | 9 | 90.00 |
| granite4:3b | llm | shuffle | simple | get_topics | (request failed) | 1 | 10.00 |
| granite4:3b | llm | shuffle | medium | get_zed_object_labels | no_tool | 6 | 60.00 |
| granite4:3b | llm | shuffle | medium | get_zed_object_labels | get_zed_object_labels | 3 | 30.00 |
| granite4:3b | llm | shuffle | medium | get_zed_object_labels | (request failed) | 1 | 10.00 |
| granite4:3b | llm | shuffle | hard | go_to_detected_object | get_topics | 4 | 40.00 |
| granite4:3b | llm | shuffle | hard | go_to_detected_object | go_to_detected_object | 3 | 30.00 |
| granite4:3b | llm | shuffle | hard | go_to_detected_object | get_verified_robots_list | 1 | 10.00 |
| granite4:3b | llm | shuffle | hard | go_to_detected_object | get_topic_details | 1 | 10.00 |
| granite4:3b | llm | shuffle | hard | go_to_detected_object | (request failed) | 1 | 10.00 |
| granite4:3b | llm | shuffle | actions_en | get_actions | get_actions | 9 | 90.00 |
| granite4:3b | llm | shuffle | actions_en | get_actions | (request failed) | 1 | 10.00 |
| granite4:3b | llm | shuffle | battery_en1 | get_battery_state | get_battery_state | 8 | 80.00 |
| granite4:3b | llm | shuffle | battery_en1 | get_battery_state | (request failed) | 2 | 20.00 |
| granite4:3b | llm | shuffle | battery_en2 | get_battery_state | get_battery_state | 10 | 100.00 |
| granite4:3b | llm | shuffle | goto_backpack_en | go_to_detected_object | go_to_detected_object | 9 | 90.00 |
| granite4:3b | llm | shuffle | goto_backpack_en | go_to_detected_object | (request failed) | 1 | 10.00 |
| granite4:3b | llm | shuffle | goto_person_en | go_to_detected_object | go_to_detected_object | 8 | 80.00 |
| granite4:3b | llm | shuffle | goto_person_en | go_to_detected_object | get_zed_object_labels | 1 | 10.00 |
| granite4:3b | llm | shuffle | goto_person_en | go_to_detected_object | (request failed) | 1 | 10.00 |
| granite4:3b | llm | shuffle | move_forward_en | move_robot | move_robot | 10 | 100.00 |
| granite4:3b | llm | shuffle | move_left_en | move_robot | move_robot | 9 | 90.00 |
| granite4:3b | llm | shuffle | move_left_en | move_robot | (request failed) | 1 | 10.00 |
| granite4:3b | llm | shuffle | nodes_en1 | get_nodes | get_nodes | 10 | 100.00 |
| granite4:3b | llm | shuffle | nodes_en2 | get_nodes | get_nodes | 7 | 70.00 |
| granite4:3b | llm | shuffle | nodes_en2 | get_nodes | (request failed) | 3 | 30.00 |
| granite4:3b | llm | shuffle | none_geo |  | no_tool | 10 | 100.00 |
| granite4:3b | llm | shuffle | none_hello |  | no_tool | 7 | 70.00 |
| granite4:3b | llm | shuffle | none_hello |  | (request failed) | 3 | 30.00 |
| granite4:3b | llm | shuffle | none_joke |  | no_tool | 7 | 70.00 |
| granite4:3b | llm | shuffle | none_joke |  | (request failed) | 3 | 30.00 |
| granite4:3b | llm | shuffle | see_en | get_zed_object_labels | get_zed_object_labels | 8 | 80.00 |
| granite4:3b | llm | shuffle | see_en | get_zed_object_labels | (request failed) | 2 | 20.00 |
| granite4:3b | llm | shuffle | services_en | get_services | get_services | 9 | 90.00 |
| granite4:3b | llm | shuffle | services_en | get_services | (request failed) | 1 | 10.00 |
| granite4:3b | llm | shuffle | stop_en1 | stop_robot | stop_robot | 8 | 80.00 |
| granite4:3b | llm | shuffle | stop_en1 | stop_robot | (request failed) | 1 | 10.00 |
| granite4:3b | llm | shuffle | stop_en1 | stop_robot | no_tool | 1 | 10.00 |
| granite4:3b | llm | shuffle | stop_en2 | stop_robot | stop_robot | 7 | 70.00 |
| granite4:3b | llm | shuffle | stop_en2 | stop_robot | move_robot | 2 | 20.00 |
| granite4:3b | llm | shuffle | stop_en2 | stop_robot | (request failed) | 1 | 10.00 |
| granite4:3b | llm | shuffle | topics_en | get_topics | get_topics | 10 | 100.00 |
| granite4:3b | llm | shuffle | version_en | detect_ros_version | detect_ros_version | 8 | 80.00 |
| granite4:3b | llm | shuffle | version_en | detect_ros_version | (request failed) | 2 | 20.00 |
| lfm2.5-thinking:1.2b-bf16 | llm | shuffle | medium | get_zed_object_labels | no_tool | 9 | 90.00 |
| lfm2.5-thinking:1.2b-bf16 | llm | shuffle | medium | get_zed_object_labels | (request failed) | 1 | 10.00 |
| lfm2.5-thinking:1.2b-bf16 | llm | shuffle | hard | go_to_detected_object | no_tool | 9 | 90.00 |
| lfm2.5-thinking:1.2b-bf16 | llm | shuffle | hard | go_to_detected_object | go_to_detected_object | 1 | 10.00 |
| lfm2.5-thinking:1.2b-bf16 | llm | shuffle | simple | get_topics | no_tool | 5 | 50.00 |
| lfm2.5-thinking:1.2b-bf16 | llm | shuffle | simple | get_topics | (request failed) | 3 | 30.00 |
| lfm2.5-thinking:1.2b-bf16 | llm | shuffle | simple | get_topics | get_topics | 2 | 20.00 |
| lfm2.5-thinking:1.2b-bf16 | llm | shuffle | actions_en | get_actions | no_tool | 1 | 50.00 |
| lfm2.5-thinking:1.2b-bf16 | llm | shuffle | actions_en | get_actions | get_actions | 1 | 50.00 |
| lfm2.5-thinking:1.2b-bf16 | llm | shuffle | battery_en1 | get_battery_state | get_battery_state | 2 | 100.00 |
| lfm2.5-thinking:1.2b-bf16 | llm | shuffle | battery_en2 | get_battery_state | get_battery_state | 2 | 100.00 |
| lfm2.5-thinking:1.2b-bf16 | llm | shuffle | goto_backpack_en | go_to_detected_object | no_tool | 1 | 50.00 |
| lfm2.5-thinking:1.2b-bf16 | llm | shuffle | goto_backpack_en | go_to_detected_object | go_to_detected_object | 1 | 50.00 |
| lfm2.5-thinking:1.2b-bf16 | llm | shuffle | goto_person_en | go_to_detected_object | go_to_detected_object | 2 | 100.00 |
| lfm2.5-thinking:1.2b-bf16 | llm | shuffle | move_forward_en | move_robot | move_robot | 2 | 100.00 |
| lfm2.5-thinking:1.2b-bf16 | llm | shuffle | move_left_en | move_robot | move_robot | 2 | 100.00 |
| lfm2.5-thinking:1.2b-bf16 | llm | shuffle | nodes_en1 | get_nodes | get_nodes | 2 | 100.00 |
| lfm2.5-thinking:1.2b-bf16 | llm | shuffle | nodes_en2 | get_nodes | (request failed) | 1 | 50.00 |
| lfm2.5-thinking:1.2b-bf16 | llm | shuffle | nodes_en2 | get_nodes | get_nodes | 1 | 50.00 |
| lfm2.5-thinking:1.2b-bf16 | llm | shuffle | none_geo |  | no_tool | 2 | 100.00 |
| lfm2.5-thinking:1.2b-bf16 | llm | shuffle | none_hello |  | no_tool | 2 | 100.00 |
| lfm2.5-thinking:1.2b-bf16 | llm | shuffle | none_joke |  | no_tool | 2 | 100.00 |
| lfm2.5-thinking:1.2b-bf16 | llm | shuffle | see_en | get_zed_object_labels | no_tool | 2 | 100.00 |
| lfm2.5-thinking:1.2b-bf16 | llm | shuffle | services_en | get_services | get_services | 2 | 100.00 |
| lfm2.5-thinking:1.2b-bf16 | llm | shuffle | stop_en1 | stop_robot | no_tool | 2 | 100.00 |
| lfm2.5-thinking:1.2b-bf16 | llm | shuffle | stop_en2 | stop_robot | stop_robot | 2 | 100.00 |
| lfm2.5-thinking:1.2b-bf16 | llm | shuffle | topics_en | get_topics | no_tool | 2 | 100.00 |
| lfm2.5-thinking:1.2b-bf16 | llm | shuffle | version_en | detect_ros_version | detect_ros_version | 2 | 100.00 |
| lfm2.5-thinking:1.2b-bf16 | llm | shuffle | simple | get_topics | no_tool | 5 | 50.00 |
| lfm2.5-thinking:1.2b-bf16 | llm | shuffle | simple | get_topics | get_topics | 5 | 50.00 |
| lfm2.5-thinking:1.2b-bf16 | llm | shuffle | medium | get_zed_object_labels | no_tool | 9 | 90.00 |
| lfm2.5-thinking:1.2b-bf16 | llm | shuffle | medium | get_zed_object_labels | (request failed) | 1 | 10.00 |
| lfm2.5-thinking:1.2b-bf16 | llm | shuffle | hard | go_to_detected_object | go_to_detected_object | 9 | 90.00 |
| lfm2.5-thinking:1.2b-bf16 | llm | shuffle | hard | go_to_detected_object | no_tool | 1 | 10.00 |
| lfm2.5-thinking:1.2b-bf16 | llm | shuffle | simple | get_topics | get_topics | 10 | 100.00 |
| lfm2.5-thinking:1.2b-bf16 | llm | shuffle | medium | get_zed_object_labels | no_tool | 9 | 90.00 |
| lfm2.5-thinking:1.2b-bf16 | llm | shuffle | medium | get_zed_object_labels | get_zed_object_labels | 1 | 10.00 |
| lfm2.5-thinking:1.2b-bf16 | llm | shuffle | hard | go_to_detected_object | go_to_detected_object | 10 | 100.00 |
| lfm2.5-thinking:1.2b-bf16 | llm | shuffle | actions_en | get_actions | get_actions | 2 | 100.00 |
| lfm2.5-thinking:1.2b-bf16 | llm | shuffle | battery_en1 | get_battery_state | get_battery_state | 2 | 100.00 |
| lfm2.5-thinking:1.2b-bf16 | llm | shuffle | battery_en2 | get_battery_state | get_battery_state | 2 | 100.00 |
| lfm2.5-thinking:1.2b-bf16 | llm | shuffle | goto_backpack_en | go_to_detected_object | go_to_detected_object | 2 | 100.00 |
| lfm2.5-thinking:1.2b-bf16 | llm | shuffle | goto_person_en | go_to_detected_object | go_to_detected_object | 2 | 100.00 |
| lfm2.5-thinking:1.2b-bf16 | llm | shuffle | move_forward_en | move_robot | move_robot | 2 | 100.00 |
| lfm2.5-thinking:1.2b-bf16 | llm | shuffle | move_left_en | move_robot | move_robot | 2 | 100.00 |
| lfm2.5-thinking:1.2b-bf16 | llm | shuffle | nodes_en1 | get_nodes | get_nodes | 2 | 100.00 |
| lfm2.5-thinking:1.2b-bf16 | llm | shuffle | nodes_en2 | get_nodes | get_nodes | 2 | 100.00 |
| lfm2.5-thinking:1.2b-bf16 | llm | shuffle | none_geo |  | no_tool | 2 | 100.00 |
| lfm2.5-thinking:1.2b-bf16 | llm | shuffle | none_hello |  | no_tool | 2 | 100.00 |
| lfm2.5-thinking:1.2b-bf16 | llm | shuffle | none_joke |  | no_tool | 2 | 100.00 |
| lfm2.5-thinking:1.2b-bf16 | llm | shuffle | see_en | get_zed_object_labels | no_tool | 2 | 100.00 |
| lfm2.5-thinking:1.2b-bf16 | llm | shuffle | services_en | get_services | get_services | 1 | 50.00 |
| lfm2.5-thinking:1.2b-bf16 | llm | shuffle | services_en | get_services | no_tool | 1 | 50.00 |
| lfm2.5-thinking:1.2b-bf16 | llm | shuffle | stop_en1 | stop_robot | stop_robot | 1 | 50.00 |
| lfm2.5-thinking:1.2b-bf16 | llm | shuffle | stop_en1 | stop_robot | no_tool | 1 | 50.00 |
| lfm2.5-thinking:1.2b-bf16 | llm | shuffle | stop_en2 | stop_robot | stop_robot | 2 | 100.00 |
| lfm2.5-thinking:1.2b-bf16 | llm | shuffle | topics_en | get_topics | get_topics | 2 | 100.00 |
| lfm2.5-thinking:1.2b-bf16 | llm | shuffle | version_en | detect_ros_version | detect_ros_version | 2 | 100.00 |
| lfm2.5-thinking:1.2b-bf16 | llm | shuffle | simple | get_topics | get_topics | 10 | 100.00 |
| lfm2.5-thinking:1.2b-bf16 | llm | shuffle | medium | get_zed_object_labels | no_tool | 6 | 60.00 |
| lfm2.5-thinking:1.2b-bf16 | llm | shuffle | medium | get_zed_object_labels | get_zed_object_labels | 4 | 40.00 |
| lfm2.5-thinking:1.2b-bf16 | llm | shuffle | hard | go_to_detected_object | go_to_detected_object | 8 | 80.00 |
| lfm2.5-thinking:1.2b-bf16 | llm | shuffle | hard | go_to_detected_object | move_robot | 1 | 10.00 |
| lfm2.5-thinking:1.2b-bf16 | llm | shuffle | hard | go_to_detected_object | (request failed) | 1 | 10.00 |
| lfm2.5-thinking:1.2b-bf16 | llm | shuffle | actions_en | get_actions | get_actions | 2 | 100.00 |
| lfm2.5-thinking:1.2b-bf16 | llm | shuffle | battery_en1 | get_battery_state | get_battery_state | 2 | 100.00 |
| lfm2.5-thinking:1.2b-bf16 | llm | shuffle | battery_en2 | get_battery_state | get_battery_state | 2 | 100.00 |
| lfm2.5-thinking:1.2b-bf16 | llm | shuffle | goto_backpack_en | go_to_detected_object | go_to_detected_object | 2 | 100.00 |
| lfm2.5-thinking:1.2b-bf16 | llm | shuffle | goto_person_en | go_to_detected_object | go_to_detected_object | 2 | 100.00 |
| lfm2.5-thinking:1.2b-bf16 | llm | shuffle | move_forward_en | move_robot | move_robot | 2 | 100.00 |
| lfm2.5-thinking:1.2b-bf16 | llm | shuffle | move_left_en | move_robot | move_robot | 2 | 100.00 |
| lfm2.5-thinking:1.2b-bf16 | llm | shuffle | nodes_en1 | get_nodes | get_nodes | 2 | 100.00 |
| lfm2.5-thinking:1.2b-bf16 | llm | shuffle | nodes_en2 | get_nodes | get_nodes | 2 | 100.00 |
| lfm2.5-thinking:1.2b-bf16 | llm | shuffle | none_geo |  | no_tool | 2 | 100.00 |
| lfm2.5-thinking:1.2b-bf16 | llm | shuffle | none_hello |  | no_tool | 2 | 100.00 |
| lfm2.5-thinking:1.2b-bf16 | llm | shuffle | none_joke |  | no_tool | 1 | 50.00 |
| lfm2.5-thinking:1.2b-bf16 | llm | shuffle | none_joke |  | (request failed) | 1 | 50.00 |
| lfm2.5-thinking:1.2b-bf16 | llm | shuffle | see_en | get_zed_object_labels | no_tool | 2 | 100.00 |
| lfm2.5-thinking:1.2b-bf16 | llm | shuffle | services_en | get_services | get_services | 2 | 100.00 |
| lfm2.5-thinking:1.2b-bf16 | llm | shuffle | stop_en1 | stop_robot | stop_robot | 2 | 100.00 |
| lfm2.5-thinking:1.2b-bf16 | llm | shuffle | stop_en2 | stop_robot | stop_robot | 2 | 100.00 |
| lfm2.5-thinking:1.2b-bf16 | llm | shuffle | topics_en | get_topics | get_topics | 2 | 100.00 |
| lfm2.5-thinking:1.2b-bf16 | llm | shuffle | version_en | detect_ros_version | detect_ros_version | 2 | 100.00 |
| lfm2.5-thinking:1.2b-bf16 | llm | shuffle | simple | get_topics | get_topics | 9 | 90.00 |
| lfm2.5-thinking:1.2b-bf16 | llm | shuffle | simple | get_topics | (request failed) | 1 | 10.00 |
| lfm2.5-thinking:1.2b-bf16 | llm | shuffle | medium | get_zed_object_labels | no_tool | 9 | 90.00 |
| lfm2.5-thinking:1.2b-bf16 | llm | shuffle | medium | get_zed_object_labels | get_zed_object_labels | 1 | 10.00 |
| lfm2.5-thinking:1.2b-bf16 | llm | shuffle | hard | go_to_detected_object | go_to_detected_object | 9 | 90.00 |
| lfm2.5-thinking:1.2b-bf16 | llm | shuffle | hard | go_to_detected_object | (request failed) | 1 | 10.00 |
| lfm2.5-thinking:1.2b-bf16 | llm | shuffle | actions_en | get_actions | get_actions | 2 | 100.00 |
| lfm2.5-thinking:1.2b-bf16 | llm | shuffle | battery_en1 | get_battery_state | get_battery_state | 2 | 100.00 |
| lfm2.5-thinking:1.2b-bf16 | llm | shuffle | battery_en2 | get_battery_state | get_battery_state | 2 | 100.00 |
| lfm2.5-thinking:1.2b-bf16 | llm | shuffle | goto_backpack_en | go_to_detected_object | move_robot | 1 | 50.00 |
| lfm2.5-thinking:1.2b-bf16 | llm | shuffle | goto_backpack_en | go_to_detected_object | go_to_detected_object | 1 | 50.00 |
| lfm2.5-thinking:1.2b-bf16 | llm | shuffle | goto_person_en | go_to_detected_object | go_to_detected_object | 2 | 100.00 |
| lfm2.5-thinking:1.2b-bf16 | llm | shuffle | move_forward_en | move_robot | move_robot | 2 | 100.00 |
| lfm2.5-thinking:1.2b-bf16 | llm | shuffle | move_left_en | move_robot | move_robot | 2 | 100.00 |
| lfm2.5-thinking:1.2b-bf16 | llm | shuffle | nodes_en1 | get_nodes | get_nodes | 2 | 100.00 |
| lfm2.5-thinking:1.2b-bf16 | llm | shuffle | nodes_en2 | get_nodes | get_nodes | 2 | 100.00 |
| lfm2.5-thinking:1.2b-bf16 | llm | shuffle | none_geo |  | no_tool | 2 | 100.00 |
| lfm2.5-thinking:1.2b-bf16 | llm | shuffle | none_hello |  | no_tool | 2 | 100.00 |
| lfm2.5-thinking:1.2b-bf16 | llm | shuffle | none_joke |  | no_tool | 2 | 100.00 |
| lfm2.5-thinking:1.2b-bf16 | llm | shuffle | see_en | get_zed_object_labels | get_zed_object_labels | 1 | 50.00 |
| lfm2.5-thinking:1.2b-bf16 | llm | shuffle | see_en | get_zed_object_labels | no_tool | 1 | 50.00 |
| lfm2.5-thinking:1.2b-bf16 | llm | shuffle | services_en | get_services | get_services | 2 | 100.00 |
| lfm2.5-thinking:1.2b-bf16 | llm | shuffle | stop_en1 | stop_robot | stop_robot | 2 | 100.00 |
| lfm2.5-thinking:1.2b-bf16 | llm | shuffle | stop_en2 | stop_robot | stop_robot | 2 | 100.00 |
| lfm2.5-thinking:1.2b-bf16 | llm | shuffle | topics_en | get_topics | get_topics | 1 | 50.00 |
| lfm2.5-thinking:1.2b-bf16 | llm | shuffle | topics_en | get_topics | (request failed) | 1 | 50.00 |
| lfm2.5-thinking:1.2b-bf16 | llm | shuffle | version_en | detect_ros_version | get_ros_version | 1 | 50.00 |
| lfm2.5-thinking:1.2b-bf16 | llm | shuffle | version_en | detect_ros_version | detect_ros_version | 1 | 50.00 |
| nemotron-3-nano:4b-q4_K_M | llm | shuffle | medium | get_zed_object_labels | get_zed_object_labels | 7 | 70.00 |
| nemotron-3-nano:4b-q4_K_M | llm | shuffle | medium | get_zed_object_labels | (request failed) | 3 | 30.00 |
| nemotron-3-nano:4b-q4_K_M | llm | shuffle | hard | go_to_detected_object | get_zed_object_labels | 5 | 50.00 |
| nemotron-3-nano:4b-q4_K_M | llm | shuffle | hard | go_to_detected_object | (request failed) | 4 | 40.00 |
| nemotron-3-nano:4b-q4_K_M | llm | shuffle | hard | go_to_detected_object | go_to_detected_object | 1 | 10.00 |
| nemotron-3-nano:4b-q4_K_M | llm | shuffle | simple | get_topics | get_topics | 8 | 80.00 |
| nemotron-3-nano:4b-q4_K_M | llm | shuffle | simple | get_topics | (request failed) | 2 | 20.00 |
| nemotron-3-nano:4b-q4_K_M | llm | shuffle | actions_en | get_actions | get_actions | 2 | 100.00 |
| nemotron-3-nano:4b-q4_K_M | llm | shuffle | battery_en1 | get_battery_state | get_battery_state | 2 | 100.00 |
| nemotron-3-nano:4b-q4_K_M | llm | shuffle | battery_en2 | get_battery_state | get_robot_battery_status | 1 | 50.00 |
| nemotron-3-nano:4b-q4_K_M | llm | shuffle | battery_en2 | get_battery_state | get_battery_state | 1 | 50.00 |
| nemotron-3-nano:4b-q4_K_M | llm | shuffle | goto_backpack_en | go_to_detected_object | get_zed_object_labels | 2 | 100.00 |
| nemotron-3-nano:4b-q4_K_M | llm | shuffle | goto_person_en | go_to_detected_object | get_zed_object_labels | 1 | 50.00 |
| nemotron-3-nano:4b-q4_K_M | llm | shuffle | goto_person_en | go_to_detected_object | go_to_detected_object | 1 | 50.00 |
| nemotron-3-nano:4b-q4_K_M | llm | shuffle | move_forward_en | move_robot | move_robot | 2 | 100.00 |
| nemotron-3-nano:4b-q4_K_M | llm | shuffle | move_left_en | move_robot | move_robot | 2 | 100.00 |
| nemotron-3-nano:4b-q4_K_M | llm | shuffle | nodes_en1 | get_nodes | get_nodes | 2 | 100.00 |
| nemotron-3-nano:4b-q4_K_M | llm | shuffle | nodes_en2 | get_nodes | (request failed) | 1 | 50.00 |
| nemotron-3-nano:4b-q4_K_M | llm | shuffle | nodes_en2 | get_nodes | get_nodes | 1 | 50.00 |
| nemotron-3-nano:4b-q4_K_M | llm | shuffle | none_geo |  | no_tool | 2 | 100.00 |
| nemotron-3-nano:4b-q4_K_M | llm | shuffle | none_hello |  | no_tool | 2 | 100.00 |
| nemotron-3-nano:4b-q4_K_M | llm | shuffle | none_joke |  | no_tool | 2 | 100.00 |
| nemotron-3-nano:4b-q4_K_M | llm | shuffle | see_en | get_zed_object_labels | get_zed_object_labels | 1 | 50.00 |
| nemotron-3-nano:4b-q4_K_M | llm | shuffle | see_en | get_zed_object_labels | (request failed) | 1 | 50.00 |
| nemotron-3-nano:4b-q4_K_M | llm | shuffle | services_en | get_services | get_services | 2 | 100.00 |
| nemotron-3-nano:4b-q4_K_M | llm | shuffle | stop_en1 | stop_robot | (request failed) | 1 | 50.00 |
| nemotron-3-nano:4b-q4_K_M | llm | shuffle | stop_en1 | stop_robot | stop_robot | 1 | 50.00 |
| nemotron-3-nano:4b-q4_K_M | llm | shuffle | stop_en2 | stop_robot | stop_robot | 2 | 100.00 |
| nemotron-3-nano:4b-q4_K_M | llm | shuffle | topics_en | get_topics | (request failed) | 2 | 100.00 |
| nemotron-3-nano:4b-q4_K_M | llm | shuffle | version_en | detect_ros_version | detect_ros_version | 2 | 100.00 |
| nemotron-3-nano:4b-q4_K_M | llm | shuffle | simple | get_topics | (request failed) | 6 | 60.00 |
| nemotron-3-nano:4b-q4_K_M | llm | shuffle | simple | get_topics | get_topics | 4 | 40.00 |
| nemotron-3-nano:4b-q4_K_M | llm | shuffle | medium | get_zed_object_labels | get_zed_object_labels | 6 | 60.00 |
| nemotron-3-nano:4b-q4_K_M | llm | shuffle | medium | get_zed_object_labels | (request failed) | 4 | 40.00 |
| nemotron-3-nano:4b-q4_K_M | llm | shuffle | hard | go_to_detected_object | (request failed) | 6 | 60.00 |
| nemotron-3-nano:4b-q4_K_M | llm | shuffle | hard | go_to_detected_object | get_zed_object_labels | 3 | 30.00 |
| nemotron-3-nano:4b-q4_K_M | llm | shuffle | hard | go_to_detected_object | go_to_detected_object | 1 | 10.00 |
| nemotron-3-nano:4b-q4_K_M | llm | shuffle | simple | get_topics | get_topics | 8 | 80.00 |
| nemotron-3-nano:4b-q4_K_M | llm | shuffle | simple | get_topics | (request failed) | 1 | 10.00 |
| nemotron-3-nano:4b-q4_K_M | llm | shuffle | simple | get_topics | get_terms_from_names | 1 | 10.00 |
| nemotron-3-nano:4b-q4_K_M | llm | shuffle | medium | get_zed_object_labels | get_zed_object_labels | 8 | 80.00 |
| nemotron-3-nano:4b-q4_K_M | llm | shuffle | medium | get_zed_object_labels | (request failed) | 2 | 20.00 |
| nemotron-3-nano:4b-q4_K_M | llm | shuffle | hard | go_to_detected_object | (request failed) | 3 | 30.00 |
| nemotron-3-nano:4b-q4_K_M | llm | shuffle | hard | go_to_detected_object | get_zed_object_labels | 3 | 30.00 |
| nemotron-3-nano:4b-q4_K_M | llm | shuffle | hard | go_to_detected_object | go_to_detected_object | 2 | 20.00 |
| nemotron-3-nano:4b-q4_K_M | llm | shuffle | hard | go_to_detected_object | go_ro_robed_to_etected_object | 1 | 10.00 |
| nemotron-3-nano:4b-q4_K_M | llm | shuffle | hard | go_to_detected_object | go_about | 1 | 10.00 |
| nemotron-3-nano:4b-q4_K_M | llm | shuffle | actions_en | get_actions | get_actions | 1 | 50.00 |
| nemotron-3-nano:4b-q4_K_M | llm | shuffle | actions_en | get_actions | (request failed) | 1 | 50.00 |
| nemotron-3-nano:4b-q4_K_M | llm | shuffle | battery_en1 | get_battery_state | get_vehicle_battery_state | 1 | 50.00 |
| nemotron-3-nano:4b-q4_K_M | llm | shuffle | battery_en1 | get_battery_state | get_battery_state | 1 | 50.00 |
| nemotron-3-nano:4b-q4_K_M | llm | shuffle | battery_en2 | get_battery_state | get_battery_state | 1 | 50.00 |
| nemotron-3-nano:4b-q4_K_M | llm | shuffle | battery_en2 | get_battery_state | get_brand_state | 1 | 50.00 |
| nemotron-3-nano:4b-q4_K_M | llm | shuffle | goto_backpack_en | go_to_detected_object | get_zed_object_labels | 1 | 50.00 |
| nemotron-3-nano:4b-q4_K_M | llm | shuffle | goto_backpack_en | go_to_detected_object | (request failed) | 1 | 50.00 |
| nemotron-3-nano:4b-q4_K_M | llm | shuffle | goto_person_en | go_to_detected_object | (request failed) | 1 | 50.00 |
| nemotron-3-nano:4b-q4_K_M | llm | shuffle | goto_person_en | go_to_detected_object | go_to_detected_object | 1 | 50.00 |
| nemotron-3-nano:4b-q4_K_M | llm | shuffle | move_forward_en | move_robot | move_robot | 2 | 100.00 |
| nemotron-3-nano:4b-q4_K_M | llm | shuffle | move_left_en | move_robot | move_robot | 2 | 100.00 |
| nemotron-3-nano:4b-q4_K_M | llm | shuffle | nodes_en1 | get_nodes | get_nodes | 2 | 100.00 |
| nemotron-3-nano:4b-q4_K_M | llm | shuffle | nodes_en2 | get_nodes | get_nodes | 2 | 100.00 |
| nemotron-3-nano:4b-q4_K_M | llm | shuffle | none_geo |  | (request failed) | 1 | 50.00 |
| nemotron-3-nano:4b-q4_K_M | llm | shuffle | none_geo |  | no_tool | 1 | 50.00 |
| nemotron-3-nano:4b-q4_K_M | llm | shuffle | none_hello |  | no_tool | 2 | 100.00 |
| nemotron-3-nano:4b-q4_K_M | llm | shuffle | none_joke |  | no_tool | 2 | 100.00 |
| nemotron-3-nano:4b-q4_K_M | llm | shuffle | see_en | get_zed_object_labels | get_zed_object_labels | 2 | 100.00 |
| nemotron-3-nano:4b-q4_K_M | llm | shuffle | services_en | get_services | get_services | 2 | 100.00 |
| nemotron-3-nano:4b-q4_K_M | llm | shuffle | stop_en1 | stop_robot | stop_robot | 1 | 50.00 |
| nemotron-3-nano:4b-q4_K_M | llm | shuffle | stop_en1 | stop_robot | (request failed) | 1 | 50.00 |
| nemotron-3-nano:4b-q4_K_M | llm | shuffle | stop_en2 | stop_robot | (request failed) | 2 | 100.00 |
| nemotron-3-nano:4b-q4_K_M | llm | shuffle | topics_en | get_topics | (request failed) | 1 | 50.00 |
| nemotron-3-nano:4b-q4_K_M | llm | shuffle | topics_en | get_topics | get_topics | 1 | 50.00 |
| nemotron-3-nano:4b-q4_K_M | llm | shuffle | version_en | detect_ros_version | detect_ros_version | 1 | 50.00 |
| nemotron-3-nano:4b-q4_K_M | llm | shuffle | version_en | detect_ros_version | (request failed) | 1 | 50.00 |
| nemotron-3-nano:4b-q4_K_M | llm | shuffle | simple | get_topics | get_topics | 8 | 80.00 |
| nemotron-3-nano:4b-q4_K_M | llm | shuffle | simple | get_topics | get_routes | 1 | 10.00 |
| nemotron-3-nano:4b-q4_K_M | llm | shuffle | simple | get_topics | get_known_topics | 1 | 10.00 |
| nemotron-3-nano:4b-q4_K_M | llm | shuffle | medium | get_zed_object_labels | get_zed_object_labels | 6 | 60.00 |
| nemotron-3-nano:4b-q4_K_M | llm | shuffle | medium | get_zed_object_labels | (request failed) | 3 | 30.00 |
| nemotron-3-nano:4b-q4_K_M | llm | shuffle | medium | get_zed_object_labels | get_topics | 1 | 10.00 |
| nemotron-3-nano:4b-q4_K_M | llm | shuffle | hard | go_to_detected_object | get_zed_object_labels | 5 | 50.00 |
| nemotron-3-nano:4b-q4_K_M | llm | shuffle | hard | go_to_detected_object | (request failed) | 3 | 30.00 |
| nemotron-3-nano:4b-q4_K_M | llm | shuffle | hard | go_to_detected_object | go_to_detected_object | 2 | 20.00 |
| nemotron-3-nano:4b-q4_K_M | llm | shuffle | actions_en | get_actions | (request failed) | 1 | 50.00 |
| nemotron-3-nano:4b-q4_K_M | llm | shuffle | actions_en | get_actions | get_robot_info | 1 | 50.00 |
| nemotron-3-nano:4b-q4_K_M | llm | shuffle | battery_en1 | get_battery_state | get_battery_state | 2 | 100.00 |
| nemotron-3-nano:4b-q4_K_M | llm | shuffle | battery_en2 | get_battery_state | (request failed) | 1 | 50.00 |
| nemotron-3-nano:4b-q4_K_M | llm | shuffle | battery_en2 | get_battery_state | get_battery_state | 1 | 50.00 |
| nemotron-3-nano:4b-q4_K_M | llm | shuffle | goto_backpack_en | go_to_detected_object | go_to_detected_object | 2 | 100.00 |
| nemotron-3-nano:4b-q4_K_M | llm | shuffle | goto_person_en | go_to_detected_object | (request failed) | 1 | 50.00 |
| nemotron-3-nano:4b-q4_K_M | llm | shuffle | goto_person_en | go_to_detected_object | go_to_detected_object | 1 | 50.00 |
| nemotron-3-nano:4b-q4_K_M | llm | shuffle | move_forward_en | move_robot | (request failed) | 1 | 50.00 |
| nemotron-3-nano:4b-q4_K_M | llm | shuffle | move_forward_en | move_robot | move_robot | 1 | 50.00 |
| nemotron-3-nano:4b-q4_K_M | llm | shuffle | move_left_en | move_robot | move_robot | 2 | 100.00 |
| nemotron-3-nano:4b-q4_K_M | llm | shuffle | nodes_en1 | get_nodes | get_nodes | 1 | 50.00 |
| nemotron-3-nano:4b-q4_K_M | llm | shuffle | nodes_en1 | get_nodes | (request failed) | 1 | 50.00 |
| nemotron-3-nano:4b-q4_K_M | llm | shuffle | nodes_en2 | get_nodes | get_nodes | 1 | 50.00 |
| nemotron-3-nano:4b-q4_K_M | llm | shuffle | nodes_en2 | get_nodes | (request failed) | 1 | 50.00 |
| nemotron-3-nano:4b-q4_K_M | llm | shuffle | none_geo |  | no_tool | 2 | 100.00 |
| nemotron-3-nano:4b-q4_K_M | llm | shuffle | none_hello |  | no_tool | 2 | 100.00 |
| nemotron-3-nano:4b-q4_K_M | llm | shuffle | none_joke |  | no_tool | 2 | 100.00 |
| nemotron-3-nano:4b-q4_K_M | llm | shuffle | see_en | get_zed_object_labels | get_zed_object_labels | 2 | 100.00 |
| nemotron-3-nano:4b-q4_K_M | llm | shuffle | services_en | get_services | get_services | 2 | 100.00 |
| nemotron-3-nano:4b-q4_K_M | llm | shuffle | stop_en1 | stop_robot | stop_robot | 1 | 50.00 |
| nemotron-3-nano:4b-q4_K_M | llm | shuffle | stop_en1 | stop_robot | (request failed) | 1 | 50.00 |
| nemotron-3-nano:4b-q4_K_M | llm | shuffle | stop_en2 | stop_robot | (request failed) | 2 | 100.00 |
| nemotron-3-nano:4b-q4_K_M | llm | shuffle | topics_en | get_topics | (request failed) | 2 | 100.00 |
| nemotron-3-nano:4b-q4_K_M | llm | shuffle | version_en | detect_ros_version | (request failed) | 1 | 50.00 |
| nemotron-3-nano:4b-q4_K_M | llm | shuffle | version_en | detect_ros_version | detect_ros_version | 1 | 50.00 |
| nemotron-3-nano:4b-q4_K_M | llm | shuffle | simple | get_topics | get_topics | 7 | 70.00 |
| nemotron-3-nano:4b-q4_K_M | llm | shuffle | simple | get_topics | (request failed) | 3 | 30.00 |
| nemotron-3-nano:4b-q4_K_M | llm | shuffle | medium | get_zed_object_labels | get_zed_object_labels | 7 | 70.00 |
| nemotron-3-nano:4b-q4_K_M | llm | shuffle | medium | get_zed_object_labels | (request failed) | 3 | 30.00 |
| nemotron-3-nano:4b-q4_K_M | llm | shuffle | hard | go_to_detected_object | get_zed_object_labels | 4 | 40.00 |
| nemotron-3-nano:4b-q4_K_M | llm | shuffle | hard | go_to_detected_object | (request failed) | 4 | 40.00 |
| nemotron-3-nano:4b-q4_K_M | llm | shuffle | hard | go_to_detected_object | go_to_detected_object | 2 | 20.00 |
| nemotron-3-nano:4b-q4_K_M | llm | shuffle | actions_en | get_actions | get_actions | 2 | 100.00 |
| nemotron-3-nano:4b-q4_K_M | llm | shuffle | battery_en1 | get_battery_state | get_robot_battery_state | 1 | 50.00 |
| nemotron-3-nano:4b-q4_K_M | llm | shuffle | battery_en1 | get_battery_state | get_battery_state | 1 | 50.00 |
| nemotron-3-nano:4b-q4_K_M | llm | shuffle | battery_en2 | get_battery_state | get_battery_state | 2 | 100.00 |
| nemotron-3-nano:4b-q4_K_M | llm | shuffle | goto_backpack_en | go_to_detected_object | get_zed_object_labels | 2 | 100.00 |
| nemotron-3-nano:4b-q4_K_M | llm | shuffle | goto_person_en | go_to_detected_object | (request failed) | 1 | 50.00 |
| nemotron-3-nano:4b-q4_K_M | llm | shuffle | goto_person_en | go_to_detected_object | go_to_detected_object | 1 | 50.00 |
| nemotron-3-nano:4b-q4_K_M | llm | shuffle | move_forward_en | move_robot | move_robot | 2 | 100.00 |
| nemotron-3-nano:4b-q4_K_M | llm | shuffle | move_left_en | move_robot | move_robot | 2 | 100.00 |
| nemotron-3-nano:4b-q4_K_M | llm | shuffle | nodes_en1 | get_nodes | get_nodes | 1 | 50.00 |
| nemotron-3-nano:4b-q4_K_M | llm | shuffle | nodes_en1 | get_nodes | (request failed) | 1 | 50.00 |
| nemotron-3-nano:4b-q4_K_M | llm | shuffle | nodes_en2 | get_nodes | get_nodes | 2 | 100.00 |
| nemotron-3-nano:4b-q4_K_M | llm | shuffle | none_geo |  | no_tool | 1 | 50.00 |
| nemotron-3-nano:4b-q4_K_M | llm | shuffle | none_geo |  | (request failed) | 1 | 50.00 |
| nemotron-3-nano:4b-q4_K_M | llm | shuffle | none_hello |  | no_tool | 2 | 100.00 |
| nemotron-3-nano:4b-q4_K_M | llm | shuffle | none_joke |  | no_tool | 2 | 100.00 |
| nemotron-3-nano:4b-q4_K_M | llm | shuffle | see_en | get_zed_object_labels | get_zed_object_labels | 2 | 100.00 |
| nemotron-3-nano:4b-q4_K_M | llm | shuffle | services_en | get_services | get_services | 2 | 100.00 |
| nemotron-3-nano:4b-q4_K_M | llm | shuffle | stop_en1 | stop_robot | (request failed) | 1 | 50.00 |
| nemotron-3-nano:4b-q4_K_M | llm | shuffle | stop_en1 | stop_robot | stop_robot | 1 | 50.00 |
| nemotron-3-nano:4b-q4_K_M | llm | shuffle | stop_en2 | stop_robot | stop_robot | 1 | 50.00 |
| nemotron-3-nano:4b-q4_K_M | llm | shuffle | stop_en2 | stop_robot | (request failed) | 1 | 50.00 |
| nemotron-3-nano:4b-q4_K_M | llm | shuffle | topics_en | get_topics | (request failed) | 2 | 100.00 |
| nemotron-3-nano:4b-q4_K_M | llm | shuffle | version_en | detect_ros_version | (request failed) | 1 | 50.00 |
| nemotron-3-nano:4b-q4_K_M | llm | shuffle | version_en | detect_ros_version | detect_ros_version | 1 | 50.00 |
| qwen3.5:0.8b-bf16 | llm | shuffle | medium | get_zed_object_labels | get_zed_object_labels | 5 | 50.00 |
| qwen3.5:0.8b-bf16 | llm | shuffle | medium | get_zed_object_labels | get_battery_state | 2 | 20.00 |
| qwen3.5:0.8b-bf16 | llm | shuffle | medium | get_zed_object_labels | no_tool | 2 | 20.00 |
| qwen3.5:0.8b-bf16 | llm | shuffle | medium | get_zed_object_labels | (request failed) | 1 | 10.00 |
| qwen3.5:0.8b-bf16 | llm | shuffle | hard | go_to_detected_object | go_to_detected_object | 9 | 90.00 |
| qwen3.5:0.8b-bf16 | llm | shuffle | hard | go_to_detected_object | get_zed_object_labels | 1 | 10.00 |
| qwen3.5:0.8b-bf16 | llm | shuffle | simple | get_topics | get_topics | 9 | 90.00 |
| qwen3.5:0.8b-bf16 | llm | shuffle | simple | get_topics | (request failed) | 1 | 10.00 |
| qwen3.5:0.8b-bf16 | llm | shuffle | actions_en | get_actions | get_actions | 2 | 100.00 |
| qwen3.5:0.8b-bf16 | llm | shuffle | battery_en1 | get_battery_state | get_battery_state | 2 | 100.00 |
| qwen3.5:0.8b-bf16 | llm | shuffle | battery_en2 | get_battery_state | get_battery_state | 2 | 100.00 |
| qwen3.5:0.8b-bf16 | llm | shuffle | goto_backpack_en | go_to_detected_object | go_to_detected_object | 2 | 100.00 |
| qwen3.5:0.8b-bf16 | llm | shuffle | goto_person_en | go_to_detected_object | get_zed_object_labels | 2 | 100.00 |
| qwen3.5:0.8b-bf16 | llm | shuffle | move_forward_en | move_robot | move_robot | 2 | 100.00 |
| qwen3.5:0.8b-bf16 | llm | shuffle | move_left_en | move_robot | (request failed) | 1 | 50.00 |
| qwen3.5:0.8b-bf16 | llm | shuffle | move_left_en | move_robot | move_robot | 1 | 50.00 |
| qwen3.5:0.8b-bf16 | llm | shuffle | nodes_en1 | get_nodes | get_nodes | 2 | 100.00 |
| qwen3.5:0.8b-bf16 | llm | shuffle | nodes_en2 | get_nodes | get_nodes | 2 | 100.00 |
| qwen3.5:0.8b-bf16 | llm | shuffle | none_geo |  | no_tool | 1 | 50.00 |
| qwen3.5:0.8b-bf16 | llm | shuffle | none_geo |  | (request failed) | 1 | 50.00 |
| qwen3.5:0.8b-bf16 | llm | shuffle | none_hello |  | no_tool | 2 | 100.00 |
| qwen3.5:0.8b-bf16 | llm | shuffle | none_joke |  | no_tool | 1 | 50.00 |
| qwen3.5:0.8b-bf16 | llm | shuffle | none_joke |  | detect_ros_version | 1 | 50.00 |
| qwen3.5:0.8b-bf16 | llm | shuffle | see_en | get_zed_object_labels | get_zed_object_labels | 2 | 100.00 |
| qwen3.5:0.8b-bf16 | llm | shuffle | services_en | get_services | get_services | 2 | 100.00 |
| qwen3.5:0.8b-bf16 | llm | shuffle | stop_en1 | stop_robot | stop_robot | 2 | 100.00 |
| qwen3.5:0.8b-bf16 | llm | shuffle | stop_en2 | stop_robot | stop_robot | 2 | 100.00 |
| qwen3.5:0.8b-bf16 | llm | shuffle | topics_en | get_topics | get_topics | 2 | 100.00 |
| qwen3.5:0.8b-bf16 | llm | shuffle | version_en | detect_ros_version | detect_ros_version | 2 | 100.00 |
| qwen3.5:0.8b-bf16 | llm | shuffle | simple | get_topics | get_topics | 10 | 100.00 |
| qwen3.5:0.8b-bf16 | llm | shuffle | medium | get_zed_object_labels | get_zed_object_labels | 7 | 70.00 |
| qwen3.5:0.8b-bf16 | llm | shuffle | medium | get_zed_object_labels | go_to_detected_object | 1 | 10.00 |
| qwen3.5:0.8b-bf16 | llm | shuffle | medium | get_zed_object_labels | get_nodes | 1 | 10.00 |
| qwen3.5:0.8b-bf16 | llm | shuffle | medium | get_zed_object_labels | no_tool | 1 | 10.00 |
| qwen3.5:0.8b-bf16 | llm | shuffle | hard | go_to_detected_object | get_zed_object_labels | 5 | 50.00 |
| qwen3.5:0.8b-bf16 | llm | shuffle | hard | go_to_detected_object | go_to_detected_object | 4 | 40.00 |
| qwen3.5:0.8b-bf16 | llm | shuffle | hard | go_to_detected_object | (request failed) | 1 | 10.00 |
| qwen3.5:0.8b-bf16 | llm | shuffle | simple | get_topics | get_topics | 9 | 90.00 |
| qwen3.5:0.8b-bf16 | llm | shuffle | simple | get_topics | (request failed) | 1 | 10.00 |
| qwen3.5:0.8b-bf16 | llm | shuffle | medium | get_zed_object_labels | get_nodes | 3 | 30.00 |
| qwen3.5:0.8b-bf16 | llm | shuffle | medium | get_zed_object_labels | get_zed_object_labels | 3 | 30.00 |
| qwen3.5:0.8b-bf16 | llm | shuffle | medium | get_zed_object_labels | get_topics | 2 | 20.00 |
| qwen3.5:0.8b-bf16 | llm | shuffle | medium | get_zed_object_labels | no_tool | 1 | 10.00 |
| qwen3.5:0.8b-bf16 | llm | shuffle | medium | get_zed_object_labels | (request failed) | 1 | 10.00 |
| qwen3.5:0.8b-bf16 | llm | shuffle | hard | go_to_detected_object | get_zed_object_labels | 5 | 50.00 |
| qwen3.5:0.8b-bf16 | llm | shuffle | hard | go_to_detected_object | go_to_detected_object | 3 | 30.00 |
| qwen3.5:0.8b-bf16 | llm | shuffle | hard | go_to_detected_object | get_nodes | 1 | 10.00 |
| qwen3.5:0.8b-bf16 | llm | shuffle | hard | go_to_detected_object | get_topics | 1 | 10.00 |
| qwen3.5:0.8b-bf16 | llm | shuffle | actions_en | get_actions | get_actions | 2 | 100.00 |
| qwen3.5:0.8b-bf16 | llm | shuffle | battery_en1 | get_battery_state | get_battery_state | 2 | 100.00 |
| qwen3.5:0.8b-bf16 | llm | shuffle | battery_en2 | get_battery_state | get_battery_state | 2 | 100.00 |
| qwen3.5:0.8b-bf16 | llm | shuffle | goto_backpack_en | go_to_detected_object | get_zed_object_labels | 2 | 100.00 |
| qwen3.5:0.8b-bf16 | llm | shuffle | goto_person_en | go_to_detected_object | go_to_detected_object | 2 | 100.00 |
| qwen3.5:0.8b-bf16 | llm | shuffle | move_forward_en | move_robot | get_zed_object_labels | 1 | 50.00 |
| qwen3.5:0.8b-bf16 | llm | shuffle | move_forward_en | move_robot | move_robot | 1 | 50.00 |
| qwen3.5:0.8b-bf16 | llm | shuffle | move_left_en | move_robot | move_robot | 2 | 100.00 |
| qwen3.5:0.8b-bf16 | llm | shuffle | nodes_en1 | get_nodes | get_nodes | 2 | 100.00 |
| qwen3.5:0.8b-bf16 | llm | shuffle | nodes_en2 | get_nodes | (request failed) | 1 | 50.00 |
| qwen3.5:0.8b-bf16 | llm | shuffle | nodes_en2 | get_nodes | get_nodes | 1 | 50.00 |
| qwen3.5:0.8b-bf16 | llm | shuffle | none_geo |  | no_tool | 2 | 100.00 |
| qwen3.5:0.8b-bf16 | llm | shuffle | none_hello |  | no_tool | 2 | 100.00 |
| qwen3.5:0.8b-bf16 | llm | shuffle | none_joke |  | no_tool | 2 | 100.00 |
| qwen3.5:0.8b-bf16 | llm | shuffle | see_en | get_zed_object_labels | get_zed_object_labels | 2 | 100.00 |
| qwen3.5:0.8b-bf16 | llm | shuffle | services_en | get_services | get_services | 2 | 100.00 |
| qwen3.5:0.8b-bf16 | llm | shuffle | stop_en1 | stop_robot | stop_robot | 1 | 50.00 |
| qwen3.5:0.8b-bf16 | llm | shuffle | stop_en1 | stop_robot | (request failed) | 1 | 50.00 |
| qwen3.5:0.8b-bf16 | llm | shuffle | stop_en2 | stop_robot | stop_robot | 2 | 100.00 |
| qwen3.5:0.8b-bf16 | llm | shuffle | topics_en | get_topics | get_topics | 2 | 100.00 |
| qwen3.5:0.8b-bf16 | llm | shuffle | version_en | detect_ros_version | detect_ros_version | 2 | 100.00 |
| qwen3.5:0.8b-bf16 | llm | shuffle | simple | get_topics | get_topics | 9 | 90.00 |
| qwen3.5:0.8b-bf16 | llm | shuffle | simple | get_topics | (request failed) | 1 | 10.00 |
| qwen3.5:0.8b-bf16 | llm | shuffle | medium | get_zed_object_labels | get_zed_object_labels | 4 | 40.00 |
| qwen3.5:0.8b-bf16 | llm | shuffle | medium | get_zed_object_labels | no_tool | 3 | 30.00 |
| qwen3.5:0.8b-bf16 | llm | shuffle | medium | get_zed_object_labels | get_nodes | 2 | 20.00 |
| qwen3.5:0.8b-bf16 | llm | shuffle | medium | get_zed_object_labels | get_services | 1 | 10.00 |
| qwen3.5:0.8b-bf16 | llm | shuffle | hard | go_to_detected_object | go_to_detected_object | 7 | 70.00 |
| qwen3.5:0.8b-bf16 | llm | shuffle | hard | go_to_detected_object | get_zed_object_labels | 2 | 20.00 |
| qwen3.5:0.8b-bf16 | llm | shuffle | hard | go_to_detected_object | get_actions | 1 | 10.00 |
| qwen3.5:0.8b-bf16 | llm | shuffle | actions_en | get_actions | get_actions | 2 | 100.00 |
| qwen3.5:0.8b-bf16 | llm | shuffle | battery_en1 | get_battery_state | get_battery_state | 1 | 50.00 |
| qwen3.5:0.8b-bf16 | llm | shuffle | battery_en1 | get_battery_state | (request failed) | 1 | 50.00 |
| qwen3.5:0.8b-bf16 | llm | shuffle | battery_en2 | get_battery_state | get_battery_state | 2 | 100.00 |
| qwen3.5:0.8b-bf16 | llm | shuffle | goto_backpack_en | go_to_detected_object | go_to_detected_object | 2 | 100.00 |
| qwen3.5:0.8b-bf16 | llm | shuffle | goto_person_en | go_to_detected_object | go_to_detected_object | 2 | 100.00 |
| qwen3.5:0.8b-bf16 | llm | shuffle | move_forward_en | move_robot | get_actions | 1 | 50.00 |
| qwen3.5:0.8b-bf16 | llm | shuffle | move_forward_en | move_robot | move_robot | 1 | 50.00 |
| qwen3.5:0.8b-bf16 | llm | shuffle | move_left_en | move_robot | move_robot | 2 | 100.00 |
| qwen3.5:0.8b-bf16 | llm | shuffle | nodes_en1 | get_nodes | get_nodes | 2 | 100.00 |
| qwen3.5:0.8b-bf16 | llm | shuffle | nodes_en2 | get_nodes | get_nodes | 2 | 100.00 |
| qwen3.5:0.8b-bf16 | llm | shuffle | none_geo |  | no_tool | 2 | 100.00 |
| qwen3.5:0.8b-bf16 | llm | shuffle | none_hello |  | no_tool | 2 | 100.00 |
| qwen3.5:0.8b-bf16 | llm | shuffle | none_joke |  | no_tool | 2 | 100.00 |
| qwen3.5:0.8b-bf16 | llm | shuffle | see_en | get_zed_object_labels | get_zed_object_labels | 2 | 100.00 |
| qwen3.5:0.8b-bf16 | llm | shuffle | services_en | get_services | get_services | 2 | 100.00 |
| qwen3.5:0.8b-bf16 | llm | shuffle | stop_en1 | stop_robot | stop_robot | 1 | 50.00 |
| qwen3.5:0.8b-bf16 | llm | shuffle | stop_en1 | stop_robot | (request failed) | 1 | 50.00 |
| qwen3.5:0.8b-bf16 | llm | shuffle | stop_en2 | stop_robot | stop_robot | 2 | 100.00 |
| qwen3.5:0.8b-bf16 | llm | shuffle | topics_en | get_topics | get_topics | 2 | 100.00 |
| qwen3.5:0.8b-bf16 | llm | shuffle | version_en | detect_ros_version | detect_ros_version | 2 | 100.00 |
| qwen3.5:0.8b-bf16 | llm | shuffle | simple | get_topics | get_topics | 10 | 100.00 |
| qwen3.5:0.8b-bf16 | llm | shuffle | medium | get_zed_object_labels | no_tool | 5 | 50.00 |
| qwen3.5:0.8b-bf16 | llm | shuffle | medium | get_zed_object_labels | get_zed_object_labels | 3 | 30.00 |
| qwen3.5:0.8b-bf16 | llm | shuffle | medium | get_zed_object_labels | get_topics | 1 | 10.00 |
| qwen3.5:0.8b-bf16 | llm | shuffle | medium | get_zed_object_labels | analyze_previously_received_image | 1 | 10.00 |
| qwen3.5:0.8b-bf16 | llm | shuffle | hard | go_to_detected_object | go_to_detected_object | 5 | 50.00 |
| qwen3.5:0.8b-bf16 | llm | shuffle | hard | go_to_detected_object | (request failed) | 2 | 20.00 |
| qwen3.5:0.8b-bf16 | llm | shuffle | hard | go_to_detected_object | get_zed_object_labels | 2 | 20.00 |
| qwen3.5:0.8b-bf16 | llm | shuffle | hard | go_to_detected_object | get_verified_robots_list | 1 | 10.00 |
| qwen3.5:0.8b-bf16 | llm | shuffle | actions_en | get_actions | get_actions | 2 | 100.00 |
| qwen3.5:0.8b-bf16 | llm | shuffle | battery_en1 | get_battery_state | get_battery_state | 2 | 100.00 |
| qwen3.5:0.8b-bf16 | llm | shuffle | battery_en2 | get_battery_state | get_battery_state | 2 | 100.00 |
| qwen3.5:0.8b-bf16 | llm | shuffle | goto_backpack_en | go_to_detected_object | get_zed_object_labels | 1 | 50.00 |
| qwen3.5:0.8b-bf16 | llm | shuffle | goto_backpack_en | go_to_detected_object | go_to_detected_object | 1 | 50.00 |
| qwen3.5:0.8b-bf16 | llm | shuffle | goto_person_en | go_to_detected_object | get_zed_object_labels | 1 | 50.00 |
| qwen3.5:0.8b-bf16 | llm | shuffle | goto_person_en | go_to_detected_object | go_to_detected_object | 1 | 50.00 |
| qwen3.5:0.8b-bf16 | llm | shuffle | move_forward_en | move_robot | move_robot | 2 | 100.00 |
| qwen3.5:0.8b-bf16 | llm | shuffle | move_left_en | move_robot | move_robot | 1 | 50.00 |
| qwen3.5:0.8b-bf16 | llm | shuffle | move_left_en | move_robot | (request failed) | 1 | 50.00 |
| qwen3.5:0.8b-bf16 | llm | shuffle | nodes_en1 | get_nodes | get_nodes | 2 | 100.00 |
| qwen3.5:0.8b-bf16 | llm | shuffle | nodes_en2 | get_nodes | get_nodes | 2 | 100.00 |
| qwen3.5:0.8b-bf16 | llm | shuffle | none_geo |  | no_tool | 2 | 100.00 |
| qwen3.5:0.8b-bf16 | llm | shuffle | none_hello |  | no_tool | 2 | 100.00 |
| qwen3.5:0.8b-bf16 | llm | shuffle | none_joke |  | no_tool | 2 | 100.00 |
| qwen3.5:0.8b-bf16 | llm | shuffle | see_en | get_zed_object_labels | get_zed_object_labels | 2 | 100.00 |
| qwen3.5:0.8b-bf16 | llm | shuffle | services_en | get_services | get_services | 2 | 100.00 |
| qwen3.5:0.8b-bf16 | llm | shuffle | stop_en1 | stop_robot | stop_robot | 1 | 50.00 |
| qwen3.5:0.8b-bf16 | llm | shuffle | stop_en1 | stop_robot | no_tool | 1 | 50.00 |
| qwen3.5:0.8b-bf16 | llm | shuffle | stop_en2 | stop_robot | stop_robot | 2 | 100.00 |
| qwen3.5:0.8b-bf16 | llm | shuffle | topics_en | get_topics | get_topics | 2 | 100.00 |
| qwen3.5:0.8b-bf16 | llm | shuffle | version_en | detect_ros_version | detect_ros_version | 2 | 100.00 |
| qwen3.5:2b-q8_0 | llm | shuffle | medium | get_zed_object_labels | get_zed_object_labels | 7 | 70.00 |
| qwen3.5:2b-q8_0 | llm | shuffle | medium | get_zed_object_labels | no_tool | 2 | 20.00 |
| qwen3.5:2b-q8_0 | llm | shuffle | medium | get_zed_object_labels | (request failed) | 1 | 10.00 |
| qwen3.5:2b-q8_0 | llm | shuffle | hard | go_to_detected_object | go_to_detected_object | 8 | 80.00 |
| qwen3.5:2b-q8_0 | llm | shuffle | hard | go_to_detected_object | get_zed_object_labels | 1 | 10.00 |
| qwen3.5:2b-q8_0 | llm | shuffle | hard | go_to_detected_object | (request failed) | 1 | 10.00 |
| qwen3.5:2b-q8_0 | llm | shuffle | simple | get_topics | get_topics | 10 | 100.00 |
| qwen3.5:2b-q8_0 | llm | shuffle | actions_en | get_actions | get_actions | 2 | 100.00 |
| qwen3.5:2b-q8_0 | llm | shuffle | battery_en1 | get_battery_state | get_battery_state | 2 | 100.00 |
| qwen3.5:2b-q8_0 | llm | shuffle | battery_en2 | get_battery_state | get_battery_state | 2 | 100.00 |
| qwen3.5:2b-q8_0 | llm | shuffle | goto_backpack_en | go_to_detected_object | go_to_detected_object | 1 | 50.00 |
| qwen3.5:2b-q8_0 | llm | shuffle | goto_backpack_en | go_to_detected_object | (request failed) | 1 | 50.00 |
| qwen3.5:2b-q8_0 | llm | shuffle | goto_person_en | go_to_detected_object | go_to_detected_object | 2 | 100.00 |
| qwen3.5:2b-q8_0 | llm | shuffle | move_forward_en | move_robot | move_robot | 2 | 100.00 |
| qwen3.5:2b-q8_0 | llm | shuffle | move_left_en | move_robot | move_robot | 2 | 100.00 |
| qwen3.5:2b-q8_0 | llm | shuffle | nodes_en1 | get_nodes | (request failed) | 1 | 50.00 |
| qwen3.5:2b-q8_0 | llm | shuffle | nodes_en1 | get_nodes | get_nodes | 1 | 50.00 |
| qwen3.5:2b-q8_0 | llm | shuffle | nodes_en2 | get_nodes | get_nodes | 2 | 100.00 |
| qwen3.5:2b-q8_0 | llm | shuffle | none_geo |  | no_tool | 2 | 100.00 |
| qwen3.5:2b-q8_0 | llm | shuffle | none_hello |  | (request failed) | 1 | 50.00 |
| qwen3.5:2b-q8_0 | llm | shuffle | none_hello |  | no_tool | 1 | 50.00 |
| qwen3.5:2b-q8_0 | llm | shuffle | none_joke |  | no_tool | 2 | 100.00 |
| qwen3.5:2b-q8_0 | llm | shuffle | see_en | get_zed_object_labels | get_zed_object_labels | 2 | 100.00 |
| qwen3.5:2b-q8_0 | llm | shuffle | services_en | get_services | get_services | 2 | 100.00 |
| qwen3.5:2b-q8_0 | llm | shuffle | stop_en1 | stop_robot | no_tool | 1 | 50.00 |
| qwen3.5:2b-q8_0 | llm | shuffle | stop_en1 | stop_robot | (request failed) | 1 | 50.00 |
| qwen3.5:2b-q8_0 | llm | shuffle | stop_en2 | stop_robot | (request failed) | 1 | 50.00 |
| qwen3.5:2b-q8_0 | llm | shuffle | stop_en2 | stop_robot | stop_robot | 1 | 50.00 |
| qwen3.5:2b-q8_0 | llm | shuffle | topics_en | get_topics | get_topics | 1 | 50.00 |
| qwen3.5:2b-q8_0 | llm | shuffle | topics_en | get_topics | (request failed) | 1 | 50.00 |
| qwen3.5:2b-q8_0 | llm | shuffle | version_en | detect_ros_version | detect_ros_version | 2 | 100.00 |
| qwen3.5:2b-q8_0 | llm | shuffle | simple | get_topics | get_topics | 8 | 80.00 |
| qwen3.5:2b-q8_0 | llm | shuffle | simple | get_topics | (request failed) | 2 | 20.00 |
| qwen3.5:2b-q8_0 | llm | shuffle | medium | get_zed_object_labels | get_zed_object_labels | 6 | 60.00 |
| qwen3.5:2b-q8_0 | llm | shuffle | medium | get_zed_object_labels | no_tool | 2 | 20.00 |
| qwen3.5:2b-q8_0 | llm | shuffle | medium | get_zed_object_labels | (request failed) | 2 | 20.00 |
| qwen3.5:2b-q8_0 | llm | shuffle | hard | go_to_detected_object | go_to_detected_object | 10 | 100.00 |
| qwen3.5:2b-q8_0 | llm | shuffle | simple | get_topics | get_topics | 10 | 100.00 |
| qwen3.5:2b-q8_0 | llm | shuffle | medium | get_zed_object_labels | get_zed_object_labels | 6 | 60.00 |
| qwen3.5:2b-q8_0 | llm | shuffle | medium | get_zed_object_labels | get_topics | 1 | 10.00 |
| qwen3.5:2b-q8_0 | llm | shuffle | medium | get_zed_object_labels | (request failed) | 1 | 10.00 |
| qwen3.5:2b-q8_0 | llm | shuffle | medium | get_zed_object_labels | detect_ros_version | 1 | 10.00 |
| qwen3.5:2b-q8_0 | llm | shuffle | medium | get_zed_object_labels | get_nodes | 1 | 10.00 |
| qwen3.5:2b-q8_0 | llm | shuffle | hard | go_to_detected_object | go_to_detected_object | 7 | 70.00 |
| qwen3.5:2b-q8_0 | llm | shuffle | hard | go_to_detected_object | (request failed) | 3 | 30.00 |
| qwen3.5:2b-q8_0 | llm | shuffle | actions_en | get_actions | get_actions | 2 | 100.00 |
| qwen3.5:2b-q8_0 | llm | shuffle | battery_en1 | get_battery_state | get_battery_state | 2 | 100.00 |
| qwen3.5:2b-q8_0 | llm | shuffle | battery_en2 | get_battery_state | get_battery_state | 2 | 100.00 |
| qwen3.5:2b-q8_0 | llm | shuffle | goto_backpack_en | go_to_detected_object | get_zed_object_labels | 1 | 50.00 |
| qwen3.5:2b-q8_0 | llm | shuffle | goto_backpack_en | go_to_detected_object | get_action_details | 1 | 50.00 |
| qwen3.5:2b-q8_0 | llm | shuffle | goto_person_en | go_to_detected_object | go_to_detected_object | 2 | 100.00 |
| qwen3.5:2b-q8_0 | llm | shuffle | move_forward_en | move_robot | (request failed) | 1 | 50.00 |
| qwen3.5:2b-q8_0 | llm | shuffle | move_forward_en | move_robot | move_robot | 1 | 50.00 |
| qwen3.5:2b-q8_0 | llm | shuffle | move_left_en | move_robot | move_robot | 2 | 100.00 |
| qwen3.5:2b-q8_0 | llm | shuffle | nodes_en1 | get_nodes | get_nodes | 2 | 100.00 |
| qwen3.5:2b-q8_0 | llm | shuffle | nodes_en2 | get_nodes | (request failed) | 1 | 50.00 |
| qwen3.5:2b-q8_0 | llm | shuffle | nodes_en2 | get_nodes | get_nodes | 1 | 50.00 |
| qwen3.5:2b-q8_0 | llm | shuffle | none_geo |  | no_tool | 2 | 100.00 |
| qwen3.5:2b-q8_0 | llm | shuffle | none_hello |  | no_tool | 2 | 100.00 |
| qwen3.5:2b-q8_0 | llm | shuffle | none_joke |  | no_tool | 1 | 50.00 |
| qwen3.5:2b-q8_0 | llm | shuffle | none_joke |  | (request failed) | 1 | 50.00 |
| qwen3.5:2b-q8_0 | llm | shuffle | see_en | get_zed_object_labels | get_zed_object_labels | 2 | 100.00 |
| qwen3.5:2b-q8_0 | llm | shuffle | services_en | get_services | get_services | 2 | 100.00 |
| qwen3.5:2b-q8_0 | llm | shuffle | stop_en1 | stop_robot | stop_robot | 2 | 100.00 |
| qwen3.5:2b-q8_0 | llm | shuffle | stop_en2 | stop_robot | stop_robot | 2 | 100.00 |
| qwen3.5:2b-q8_0 | llm | shuffle | topics_en | get_topics | get_topics | 1 | 50.00 |
| qwen3.5:2b-q8_0 | llm | shuffle | topics_en | get_topics | (request failed) | 1 | 50.00 |
| qwen3.5:2b-q8_0 | llm | shuffle | version_en | detect_ros_version | detect_ros_version | 2 | 100.00 |
| qwen3.5:2b-q8_0 | llm | shuffle | simple | get_topics | get_topics | 10 | 100.00 |
| qwen3.5:2b-q8_0 | llm | shuffle | medium | get_zed_object_labels | get_zed_object_labels | 9 | 90.00 |
| qwen3.5:2b-q8_0 | llm | shuffle | medium | get_zed_object_labels | no_tool | 1 | 10.00 |
| qwen3.5:2b-q8_0 | llm | shuffle | hard | go_to_detected_object | go_to_detected_object | 7 | 70.00 |
| qwen3.5:2b-q8_0 | llm | shuffle | hard | go_to_detected_object | (request failed) | 2 | 20.00 |
| qwen3.5:2b-q8_0 | llm | shuffle | hard | go_to_detected_object | get_zed_object_labels | 1 | 10.00 |
| qwen3.5:2b-q8_0 | llm | shuffle | actions_en | get_actions | (request failed) | 1 | 50.00 |
| qwen3.5:2b-q8_0 | llm | shuffle | actions_en | get_actions | get_actions | 1 | 50.00 |
| qwen3.5:2b-q8_0 | llm | shuffle | battery_en1 | get_battery_state | get_battery_state | 1 | 50.00 |
| qwen3.5:2b-q8_0 | llm | shuffle | battery_en1 | get_battery_state | (request failed) | 1 | 50.00 |
| qwen3.5:2b-q8_0 | llm | shuffle | battery_en2 | get_battery_state | get_battery_state | 2 | 100.00 |
| qwen3.5:2b-q8_0 | llm | shuffle | goto_backpack_en | go_to_detected_object | go_to_detected_object | 1 | 50.00 |
| qwen3.5:2b-q8_0 | llm | shuffle | goto_backpack_en | go_to_detected_object | (request failed) | 1 | 50.00 |
| qwen3.5:2b-q8_0 | llm | shuffle | goto_person_en | go_to_detected_object | go_to_detected_object | 2 | 100.00 |
| qwen3.5:2b-q8_0 | llm | shuffle | move_forward_en | move_robot | move_robot | 2 | 100.00 |
| qwen3.5:2b-q8_0 | llm | shuffle | move_left_en | move_robot | move_robot | 2 | 100.00 |
| qwen3.5:2b-q8_0 | llm | shuffle | nodes_en1 | get_nodes | (request failed) | 1 | 50.00 |
| qwen3.5:2b-q8_0 | llm | shuffle | nodes_en1 | get_nodes | get_nodes | 1 | 50.00 |
| qwen3.5:2b-q8_0 | llm | shuffle | nodes_en2 | get_nodes | get_nodes | 2 | 100.00 |
| qwen3.5:2b-q8_0 | llm | shuffle | none_geo |  | no_tool | 2 | 100.00 |
| qwen3.5:2b-q8_0 | llm | shuffle | none_hello |  | no_tool | 2 | 100.00 |
| qwen3.5:2b-q8_0 | llm | shuffle | none_joke |  | no_tool | 2 | 100.00 |
| qwen3.5:2b-q8_0 | llm | shuffle | see_en | get_zed_object_labels | get_zed_object_labels | 1 | 50.00 |
| qwen3.5:2b-q8_0 | llm | shuffle | see_en | get_zed_object_labels | (request failed) | 1 | 50.00 |
| qwen3.5:2b-q8_0 | llm | shuffle | services_en | get_services | (request failed) | 1 | 50.00 |
| qwen3.5:2b-q8_0 | llm | shuffle | services_en | get_services | get_services | 1 | 50.00 |
| qwen3.5:2b-q8_0 | llm | shuffle | stop_en1 | stop_robot | no_tool | 2 | 100.00 |
| qwen3.5:2b-q8_0 | llm | shuffle | stop_en2 | stop_robot | stop_robot | 2 | 100.00 |
| qwen3.5:2b-q8_0 | llm | shuffle | topics_en | get_topics | get_topics | 2 | 100.00 |
| qwen3.5:2b-q8_0 | llm | shuffle | version_en | detect_ros_version | detect_ros_version | 2 | 100.00 |
| qwen3.5:2b-q8_0 | llm | shuffle | simple | get_topics | get_topics | 9 | 90.00 |
| qwen3.5:2b-q8_0 | llm | shuffle | simple | get_topics | (request failed) | 1 | 10.00 |
| qwen3.5:2b-q8_0 | llm | shuffle | medium | get_zed_object_labels | get_zed_object_labels | 5 | 50.00 |
| qwen3.5:2b-q8_0 | llm | shuffle | medium | get_zed_object_labels | no_tool | 3 | 30.00 |
| qwen3.5:2b-q8_0 | llm | shuffle | medium | get_zed_object_labels | (request failed) | 2 | 20.00 |
| qwen3.5:2b-q8_0 | llm | shuffle | hard | go_to_detected_object | go_to_detected_object | 7 | 70.00 |
| qwen3.5:2b-q8_0 | llm | shuffle | hard | go_to_detected_object | (request failed) | 2 | 20.00 |
| qwen3.5:2b-q8_0 | llm | shuffle | hard | go_to_detected_object | get_zed_object_labels | 1 | 10.00 |
| qwen3.5:2b-q8_0 | llm | shuffle | actions_en | get_actions | get_actions | 2 | 100.00 |
| qwen3.5:2b-q8_0 | llm | shuffle | battery_en1 | get_battery_state | get_battery_state | 2 | 100.00 |
| qwen3.5:2b-q8_0 | llm | shuffle | battery_en2 | get_battery_state | get_battery_state | 2 | 100.00 |
| qwen3.5:2b-q8_0 | llm | shuffle | goto_backpack_en | go_to_detected_object | (request failed) | 1 | 50.00 |
| qwen3.5:2b-q8_0 | llm | shuffle | goto_backpack_en | go_to_detected_object | go_to_detected_object | 1 | 50.00 |
| qwen3.5:2b-q8_0 | llm | shuffle | goto_person_en | go_to_detected_object | go_to_detected_object | 2 | 100.00 |
| qwen3.5:2b-q8_0 | llm | shuffle | move_forward_en | move_robot | (request failed) | 2 | 100.00 |
| qwen3.5:2b-q8_0 | llm | shuffle | move_left_en | move_robot | move_robot | 2 | 100.00 |
| qwen3.5:2b-q8_0 | llm | shuffle | nodes_en1 | get_nodes | get_nodes | 2 | 100.00 |
| qwen3.5:2b-q8_0 | llm | shuffle | nodes_en2 | get_nodes | get_nodes | 2 | 100.00 |
| qwen3.5:2b-q8_0 | llm | shuffle | none_geo |  | no_tool | 1 | 50.00 |
| qwen3.5:2b-q8_0 | llm | shuffle | none_geo |  | (request failed) | 1 | 50.00 |
| qwen3.5:2b-q8_0 | llm | shuffle | none_hello |  | no_tool | 2 | 100.00 |
| qwen3.5:2b-q8_0 | llm | shuffle | none_joke |  | no_tool | 2 | 100.00 |
| qwen3.5:2b-q8_0 | llm | shuffle | see_en | get_zed_object_labels | get_zed_object_labels | 2 | 100.00 |
| qwen3.5:2b-q8_0 | llm | shuffle | services_en | get_services | get_services | 2 | 100.00 |
| qwen3.5:2b-q8_0 | llm | shuffle | stop_en1 | stop_robot | stop_robot | 1 | 50.00 |
| qwen3.5:2b-q8_0 | llm | shuffle | stop_en1 | stop_robot | no_tool | 1 | 50.00 |
| qwen3.5:2b-q8_0 | llm | shuffle | stop_en2 | stop_robot | (request failed) | 2 | 100.00 |
| qwen3.5:2b-q8_0 | llm | shuffle | topics_en | get_topics | (request failed) | 1 | 50.00 |
| qwen3.5:2b-q8_0 | llm | shuffle | topics_en | get_topics | get_topics | 1 | 50.00 |
| qwen3.5:2b-q8_0 | llm | shuffle | version_en | detect_ros_version | detect_ros_version | 2 | 100.00 |
| qwen3.5:4b-q4_K_M | llm | shuffle | medium | get_zed_object_labels | (request failed) | 10 | 100.00 |
| qwen3.5:4b-q4_K_M | llm | shuffle | hard | go_to_detected_object | (request failed) | 10 | 100.00 |
| qwen3.5:4b-q4_K_M | llm | shuffle | simple | get_topics | (request failed) | 10 | 100.00 |
| qwen3.5:4b-q4_K_M | llm | shuffle | simple | get_topics | (request failed) | 10 | 100.00 |
| qwen3.5:4b-q4_K_M | llm | shuffle | medium | get_zed_object_labels | (request failed) | 10 | 100.00 |
| qwen3.5:4b-q4_K_M | llm | shuffle | hard | go_to_detected_object | (request failed) | 10 | 100.00 |
| qwen3.5:4b-q4_K_M | llm | shuffle | simple | get_topics | (request failed) | 8 | 80.00 |
| qwen3.5:4b-q4_K_M | llm | shuffle | simple | get_topics | get_topics | 2 | 20.00 |
| qwen3.5:4b-q4_K_M | llm | shuffle | medium | get_zed_object_labels | (request failed) | 10 | 100.00 |
| qwen3.5:4b-q4_K_M | llm | shuffle | hard | go_to_detected_object | (request failed) | 10 | 100.00 |
| qwen3.5:4b-q4_K_M | llm | shuffle | simple | get_topics | (request failed) | 10 | 100.00 |
| qwen3.5:4b-q4_K_M | llm | shuffle | medium | get_zed_object_labels | (request failed) | 10 | 100.00 |
| qwen3.5:4b-q4_K_M | llm | shuffle | hard | go_to_detected_object | (request failed) | 10 | 100.00 |
| qwen3.5:4b-q4_K_M | llm | shuffle | simple | get_topics | (request failed) | 9 | 90.00 |
| qwen3.5:4b-q4_K_M | llm | shuffle | simple | get_topics | get_topics | 1 | 10.00 |
| qwen3.5:4b-q4_K_M | llm | shuffle | medium | get_zed_object_labels | (request failed) | 10 | 100.00 |
| qwen3.5:4b-q4_K_M | llm | shuffle | hard | go_to_detected_object | (request failed) | 10 | 100.00 |
| tev1:0.8b | s1 | shuffle | medium | get_zed_object_labels | no_tool | 6 | 60.00 |
| tev1:0.8b | s1 | shuffle | medium | get_zed_object_labels | get_zed_object_labels | 4 | 40.00 |
| tev1:0.8b | s1 | shuffle | hard | go_to_detected_object | no_tool | 6 | 60.00 |
| tev1:0.8b | s1 | shuffle | hard | go_to_detected_object | go_to_detected_object | 4 | 40.00 |
| tev1:0.8b | s1 | shuffle | simple | get_topics | get_topics | 10 | 100.00 |
| tev1:0.8b | s1 | shuffle | simple | get_topics | get_topics | 10 | 100.00 |
| tev1:0.8b | s1 | shuffle | medium | get_zed_object_labels | get_zed_object_labels | 9 | 90.00 |
| tev1:0.8b | s1 | shuffle | medium | get_zed_object_labels | no_tool | 1 | 10.00 |
| tev1:0.8b | s1 | shuffle | hard | go_to_detected_object | go_to_detected_object | 6 | 60.00 |
| tev1:0.8b | s1 | shuffle | hard | go_to_detected_object | no_tool | 3 | 30.00 |
| tev1:0.8b | s1 | shuffle | hard | go_to_detected_object | move_robot | 1 | 10.00 |
| tev1:0.8b | s1 | shuffle | simple | get_topics | get_topics | 10 | 100.00 |
| tev1:0.8b | s1 | shuffle | medium | get_zed_object_labels | get_zed_object_labels | 10 | 100.00 |
| tev1:0.8b | s1 | shuffle | hard | go_to_detected_object | go_to_detected_object | 9 | 90.00 |
| tev1:0.8b | s1 | shuffle | hard | go_to_detected_object | no_tool | 1 | 10.00 |
| tev1:0.8b | s1 | shuffle | simple | get_topics | get_topics | 10 | 100.00 |
| tev1:0.8b | s1 | shuffle | medium | get_zed_object_labels | get_zed_object_labels | 5 | 50.00 |
| tev1:0.8b | s1 | shuffle | medium | get_zed_object_labels | no_tool | 5 | 50.00 |
| tev1:0.8b | s1 | shuffle | hard | go_to_detected_object | go_to_detected_object | 10 | 100.00 |
| tev1:0.8b | s1 | shuffle | simple | get_topics | get_topics | 8 | 80.00 |
| tev1:0.8b | s1 | shuffle | simple | get_topics | get_parameter_details | 1 | 10.00 |
| tev1:0.8b | s1 | shuffle | simple | get_topics | get_verified_robots_list | 1 | 10.00 |
| tev1:0.8b | s1 | shuffle | medium | get_zed_object_labels | get_service_details | 2 | 20.00 |
| tev1:0.8b | s1 | shuffle | medium | get_zed_object_labels | get_zed_object_labels | 2 | 20.00 |
| tev1:0.8b | s1 | shuffle | medium | get_zed_object_labels | get_action_details | 1 | 10.00 |
| tev1:0.8b | s1 | shuffle | medium | get_zed_object_labels | connect_to_robot | 1 | 10.00 |
| tev1:0.8b | s1 | shuffle | medium | get_zed_object_labels | get_topics | 1 | 10.00 |
| tev1:0.8b | s1 | shuffle | medium | get_zed_object_labels | get_parameter_details | 1 | 10.00 |
| tev1:0.8b | s1 | shuffle | medium | get_zed_object_labels | analyze_previously_received_image | 1 | 10.00 |
| tev1:0.8b | s1 | shuffle | medium | get_zed_object_labels | go_to_detected_object | 1 | 10.00 |
| tev1:0.8b | s1 | shuffle | hard | go_to_detected_object | go_to_detected_object | 7 | 70.00 |
| tev1:0.8b | s1 | shuffle | hard | go_to_detected_object | get_actions | 1 | 10.00 |
| tev1:0.8b | s1 | shuffle | hard | go_to_detected_object | analyze_previously_received_image | 1 | 10.00 |
| tev1:0.8b | s1 | shuffle | hard | go_to_detected_object | get_parameter | 1 | 10.00 |
| tev1:0.8b-bf16 | s1 | shuffle | medium | get_zed_object_labels | no_tool | 6 | 60.00 |
| tev1:0.8b-bf16 | s1 | shuffle | medium | get_zed_object_labels | get_zed_object_labels | 4 | 40.00 |
| tev1:0.8b-bf16 | s1 | shuffle | hard | go_to_detected_object | no_tool | 7 | 70.00 |
| tev1:0.8b-bf16 | s1 | shuffle | hard | go_to_detected_object | go_to_detected_object | 3 | 30.00 |
| tev1:0.8b-bf16 | s1 | shuffle | simple | get_topics | get_topics | 10 | 100.00 |
| tev1:0.8b-bf16 | s1 | shuffle | actions_en | get_actions | get_actions | 7 | 70.00 |
| tev1:0.8b-bf16 | s1 | shuffle | actions_en | get_actions | no_tool | 3 | 30.00 |
| tev1:0.8b-bf16 | s1 | shuffle | battery_en1 | get_battery_state | get_battery_state | 10 | 100.00 |
| tev1:0.8b-bf16 | s1 | shuffle | battery_en2 | get_battery_state | get_battery_state | 10 | 100.00 |
| tev1:0.8b-bf16 | s1 | shuffle | goto_backpack_en | go_to_detected_object | go_to_detected_object | 10 | 100.00 |
| tev1:0.8b-bf16 | s1 | shuffle | goto_person_en | go_to_detected_object | go_to_detected_object | 8 | 80.00 |
| tev1:0.8b-bf16 | s1 | shuffle | goto_person_en | go_to_detected_object | move_robot | 1 | 10.00 |
| tev1:0.8b-bf16 | s1 | shuffle | goto_person_en | go_to_detected_object | no_tool | 1 | 10.00 |
| tev1:0.8b-bf16 | s1 | shuffle | move_forward_en | move_robot | move_robot | 10 | 100.00 |
| tev1:0.8b-bf16 | s1 | shuffle | move_left_en | move_robot | move_robot | 10 | 100.00 |
| tev1:0.8b-bf16 | s1 | shuffle | nodes_en1 | get_nodes | get_nodes | 10 | 100.00 |
| tev1:0.8b-bf16 | s1 | shuffle | nodes_en2 | get_nodes | get_nodes | 10 | 100.00 |
| tev1:0.8b-bf16 | s1 | shuffle | none_geo |  | no_tool | 7 | 70.00 |
| tev1:0.8b-bf16 | s1 | shuffle | none_geo |  | get_actions | 1 | 10.00 |
| tev1:0.8b-bf16 | s1 | shuffle | none_geo |  | go_to_detected_object | 1 | 10.00 |
| tev1:0.8b-bf16 | s1 | shuffle | none_geo |  | get_zed_object_labels | 1 | 10.00 |
| tev1:0.8b-bf16 | s1 | shuffle | none_hello |  | no_tool | 10 | 100.00 |
| tev1:0.8b-bf16 | s1 | shuffle | none_joke |  | no_tool | 10 | 100.00 |
| tev1:0.8b-bf16 | s1 | shuffle | see_en | get_zed_object_labels | get_zed_object_labels | 10 | 100.00 |
| tev1:0.8b-bf16 | s1 | shuffle | services_en | get_services | get_services | 10 | 100.00 |
| tev1:0.8b-bf16 | s1 | shuffle | stop_en1 | stop_robot | stop_robot | 10 | 100.00 |
| tev1:0.8b-bf16 | s1 | shuffle | stop_en2 | stop_robot | stop_robot | 10 | 100.00 |
| tev1:0.8b-bf16 | s1 | shuffle | topics_en | get_topics | get_topics | 10 | 100.00 |
| tev1:0.8b-bf16 | s1 | shuffle | version_en | detect_ros_version | detect_ros_version | 10 | 100.00 |
| tev1:0.8b-bf16 | s1 | shuffle | simple | get_topics | get_topics | 10 | 100.00 |
| tev1:0.8b-bf16 | s1 | shuffle | medium | get_zed_object_labels | get_zed_object_labels | 9 | 90.00 |
| tev1:0.8b-bf16 | s1 | shuffle | medium | get_zed_object_labels | no_tool | 1 | 10.00 |
| tev1:0.8b-bf16 | s1 | shuffle | hard | go_to_detected_object | go_to_detected_object | 6 | 60.00 |
| tev1:0.8b-bf16 | s1 | shuffle | hard | go_to_detected_object | no_tool | 3 | 30.00 |
| tev1:0.8b-bf16 | s1 | shuffle | hard | go_to_detected_object | move_robot | 1 | 10.00 |
| tev1:0.8b-bf16 | s1 | shuffle | simple | get_topics | get_topics | 10 | 100.00 |
| tev1:0.8b-bf16 | s1 | shuffle | medium | get_zed_object_labels | get_zed_object_labels | 10 | 100.00 |
| tev1:0.8b-bf16 | s1 | shuffle | hard | go_to_detected_object | go_to_detected_object | 9 | 90.00 |
| tev1:0.8b-bf16 | s1 | shuffle | hard | go_to_detected_object | no_tool | 1 | 10.00 |
| tev1:0.8b-bf16 | s1 | shuffle | actions_en | get_actions | no_tool | 8 | 80.00 |
| tev1:0.8b-bf16 | s1 | shuffle | actions_en | get_actions | get_actions | 2 | 20.00 |
| tev1:0.8b-bf16 | s1 | shuffle | battery_en1 | get_battery_state | get_battery_state | 10 | 100.00 |
| tev1:0.8b-bf16 | s1 | shuffle | battery_en2 | get_battery_state | get_battery_state | 10 | 100.00 |
| tev1:0.8b-bf16 | s1 | shuffle | goto_backpack_en | go_to_detected_object | go_to_detected_object | 10 | 100.00 |
| tev1:0.8b-bf16 | s1 | shuffle | goto_person_en | go_to_detected_object | go_to_detected_object | 10 | 100.00 |
| tev1:0.8b-bf16 | s1 | shuffle | move_forward_en | move_robot | move_robot | 10 | 100.00 |
| tev1:0.8b-bf16 | s1 | shuffle | move_left_en | move_robot | move_robot | 10 | 100.00 |
| tev1:0.8b-bf16 | s1 | shuffle | nodes_en1 | get_nodes | get_nodes | 10 | 100.00 |
| tev1:0.8b-bf16 | s1 | shuffle | nodes_en2 | get_nodes | get_nodes | 10 | 100.00 |
| tev1:0.8b-bf16 | s1 | shuffle | none_geo |  | no_tool | 10 | 100.00 |
| tev1:0.8b-bf16 | s1 | shuffle | none_hello |  | no_tool | 10 | 100.00 |
| tev1:0.8b-bf16 | s1 | shuffle | none_joke |  | no_tool | 10 | 100.00 |
| tev1:0.8b-bf16 | s1 | shuffle | see_en | get_zed_object_labels | get_zed_object_labels | 10 | 100.00 |
| tev1:0.8b-bf16 | s1 | shuffle | services_en | get_services | get_services | 9 | 90.00 |
| tev1:0.8b-bf16 | s1 | shuffle | services_en | get_services | get_topics | 1 | 10.00 |
| tev1:0.8b-bf16 | s1 | shuffle | stop_en1 | stop_robot | stop_robot | 10 | 100.00 |
| tev1:0.8b-bf16 | s1 | shuffle | stop_en2 | stop_robot | stop_robot | 10 | 100.00 |
| tev1:0.8b-bf16 | s1 | shuffle | topics_en | get_topics | get_topics | 10 | 100.00 |
| tev1:0.8b-bf16 | s1 | shuffle | version_en | detect_ros_version | detect_ros_version | 10 | 100.00 |
| tev1:0.8b-bf16 | s1 | shuffle | simple | get_topics | get_topics | 10 | 100.00 |
| tev1:0.8b-bf16 | s1 | shuffle | medium | get_zed_object_labels | get_zed_object_labels | 5 | 50.00 |
| tev1:0.8b-bf16 | s1 | shuffle | medium | get_zed_object_labels | no_tool | 5 | 50.00 |
| tev1:0.8b-bf16 | s1 | shuffle | hard | go_to_detected_object | go_to_detected_object | 10 | 100.00 |
| tev1:0.8b-bf16 | s1 | shuffle | actions_en | get_actions | get_actions | 7 | 70.00 |
| tev1:0.8b-bf16 | s1 | shuffle | actions_en | get_actions | no_tool | 3 | 30.00 |
| tev1:0.8b-bf16 | s1 | shuffle | battery_en1 | get_battery_state | get_battery_state | 10 | 100.00 |
| tev1:0.8b-bf16 | s1 | shuffle | battery_en2 | get_battery_state | get_battery_state | 10 | 100.00 |
| tev1:0.8b-bf16 | s1 | shuffle | goto_backpack_en | go_to_detected_object | go_to_detected_object | 10 | 100.00 |
| tev1:0.8b-bf16 | s1 | shuffle | goto_person_en | go_to_detected_object | go_to_detected_object | 8 | 80.00 |
| tev1:0.8b-bf16 | s1 | shuffle | goto_person_en | go_to_detected_object | no_tool | 2 | 20.00 |
| tev1:0.8b-bf16 | s1 | shuffle | move_forward_en | move_robot | move_robot | 10 | 100.00 |
| tev1:0.8b-bf16 | s1 | shuffle | move_left_en | move_robot | move_robot | 10 | 100.00 |
| tev1:0.8b-bf16 | s1 | shuffle | nodes_en1 | get_nodes | get_nodes | 10 | 100.00 |
| tev1:0.8b-bf16 | s1 | shuffle | nodes_en2 | get_nodes | get_nodes | 10 | 100.00 |
| tev1:0.8b-bf16 | s1 | shuffle | none_geo |  | no_tool | 10 | 100.00 |
| tev1:0.8b-bf16 | s1 | shuffle | none_hello |  | no_tool | 10 | 100.00 |
| tev1:0.8b-bf16 | s1 | shuffle | none_joke |  | no_tool | 10 | 100.00 |
| tev1:0.8b-bf16 | s1 | shuffle | see_en | get_zed_object_labels | get_zed_object_labels | 10 | 100.00 |
| tev1:0.8b-bf16 | s1 | shuffle | services_en | get_services | get_services | 10 | 100.00 |
| tev1:0.8b-bf16 | s1 | shuffle | stop_en1 | stop_robot | stop_robot | 10 | 100.00 |
| tev1:0.8b-bf16 | s1 | shuffle | stop_en2 | stop_robot | stop_robot | 9 | 90.00 |
| tev1:0.8b-bf16 | s1 | shuffle | stop_en2 | stop_robot | move_robot | 1 | 10.00 |
| tev1:0.8b-bf16 | s1 | shuffle | topics_en | get_topics | get_topics | 10 | 100.00 |
| tev1:0.8b-bf16 | s1 | shuffle | version_en | detect_ros_version | detect_ros_version | 10 | 100.00 |
| tev1:0.8b-bf16 | s1 | shuffle | simple | get_topics | get_topics | 8 | 80.00 |
| tev1:0.8b-bf16 | s1 | shuffle | simple | get_topics | get_parameter_details | 1 | 10.00 |
| tev1:0.8b-bf16 | s1 | shuffle | simple | get_topics | get_verified_robots_list | 1 | 10.00 |
| tev1:0.8b-bf16 | s1 | shuffle | medium | get_zed_object_labels | get_zed_object_labels | 3 | 30.00 |
| tev1:0.8b-bf16 | s1 | shuffle | medium | get_zed_object_labels | get_service_details | 2 | 20.00 |
| tev1:0.8b-bf16 | s1 | shuffle | medium | get_zed_object_labels | get_action_details | 1 | 10.00 |
| tev1:0.8b-bf16 | s1 | shuffle | medium | get_zed_object_labels | get_topics | 1 | 10.00 |
| tev1:0.8b-bf16 | s1 | shuffle | medium | get_zed_object_labels | get_parameter_details | 1 | 10.00 |
| tev1:0.8b-bf16 | s1 | shuffle | medium | get_zed_object_labels | analyze_previously_received_image | 1 | 10.00 |
| tev1:0.8b-bf16 | s1 | shuffle | medium | get_zed_object_labels | go_to_detected_object | 1 | 10.00 |
| tev1:0.8b-bf16 | s1 | shuffle | hard | go_to_detected_object | go_to_detected_object | 7 | 70.00 |
| tev1:0.8b-bf16 | s1 | shuffle | hard | go_to_detected_object | get_actions | 1 | 10.00 |
| tev1:0.8b-bf16 | s1 | shuffle | hard | go_to_detected_object | analyze_previously_received_image | 1 | 10.00 |
| tev1:0.8b-bf16 | s1 | shuffle | hard | go_to_detected_object | get_parameter | 1 | 10.00 |
| tev1:0.8b-bf16 | s1 | shuffle | actions_en | get_actions | get_actions | 4 | 40.00 |
| tev1:0.8b-bf16 | s1 | shuffle | actions_en | get_actions | get_topic_details | 2 | 20.00 |
| tev1:0.8b-bf16 | s1 | shuffle | actions_en | get_actions | get_topics | 1 | 10.00 |
| tev1:0.8b-bf16 | s1 | shuffle | actions_en | get_actions | delete_parameter | 1 | 10.00 |
| tev1:0.8b-bf16 | s1 | shuffle | actions_en | get_actions | get_node_details | 1 | 10.00 |
| tev1:0.8b-bf16 | s1 | shuffle | actions_en | get_actions | get_services | 1 | 10.00 |
| tev1:0.8b-bf16 | s1 | shuffle | battery_en1 | get_battery_state | get_battery_state | 9 | 90.00 |
| tev1:0.8b-bf16 | s1 | shuffle | battery_en1 | get_battery_state | detect_ros_version | 1 | 10.00 |
| tev1:0.8b-bf16 | s1 | shuffle | battery_en2 | get_battery_state | get_battery_state | 8 | 80.00 |
| tev1:0.8b-bf16 | s1 | shuffle | battery_en2 | get_battery_state | publish_once | 1 | 10.00 |
| tev1:0.8b-bf16 | s1 | shuffle | battery_en2 | get_battery_state | get_parameter_details | 1 | 10.00 |
| tev1:0.8b-bf16 | s1 | shuffle | goto_backpack_en | go_to_detected_object | go_to_detected_object | 7 | 70.00 |
| tev1:0.8b-bf16 | s1 | shuffle | goto_backpack_en | go_to_detected_object | publish_for_durations | 1 | 10.00 |
| tev1:0.8b-bf16 | s1 | shuffle | goto_backpack_en | go_to_detected_object | get_action_details | 1 | 10.00 |
| tev1:0.8b-bf16 | s1 | shuffle | goto_backpack_en | go_to_detected_object | get_actions | 1 | 10.00 |
| tev1:0.8b-bf16 | s1 | shuffle | goto_person_en | go_to_detected_object | go_to_detected_object | 9 | 90.00 |
| tev1:0.8b-bf16 | s1 | shuffle | goto_person_en | go_to_detected_object | detect_ros_version | 1 | 10.00 |
| tev1:0.8b-bf16 | s1 | shuffle | move_forward_en | move_robot | move_robot | 7 | 70.00 |
| tev1:0.8b-bf16 | s1 | shuffle | move_forward_en | move_robot | get_battery_state | 1 | 10.00 |
| tev1:0.8b-bf16 | s1 | shuffle | move_forward_en | move_robot | publish_for_durations | 1 | 10.00 |
| tev1:0.8b-bf16 | s1 | shuffle | move_forward_en | move_robot | go_to_detected_object | 1 | 10.00 |
| tev1:0.8b-bf16 | s1 | shuffle | move_left_en | move_robot | move_robot | 7 | 70.00 |
| tev1:0.8b-bf16 | s1 | shuffle | move_left_en | move_robot | delete_parameter | 1 | 10.00 |
| tev1:0.8b-bf16 | s1 | shuffle | move_left_en | move_robot | get_topic_type | 1 | 10.00 |
| tev1:0.8b-bf16 | s1 | shuffle | move_left_en | move_robot | detect_ros_version | 1 | 10.00 |
| tev1:0.8b-bf16 | s1 | shuffle | nodes_en1 | get_nodes | get_nodes | 8 | 80.00 |
| tev1:0.8b-bf16 | s1 | shuffle | nodes_en1 | get_nodes | get_battery_state | 1 | 10.00 |
| tev1:0.8b-bf16 | s1 | shuffle | nodes_en1 | get_nodes | get_parameter | 1 | 10.00 |
| tev1:0.8b-bf16 | s1 | shuffle | nodes_en2 | get_nodes | get_nodes | 7 | 70.00 |
| tev1:0.8b-bf16 | s1 | shuffle | nodes_en2 | get_nodes | get_services | 1 | 10.00 |
| tev1:0.8b-bf16 | s1 | shuffle | nodes_en2 | get_nodes | get_action_details | 1 | 10.00 |
| tev1:0.8b-bf16 | s1 | shuffle | nodes_en2 | get_nodes | subscribe_for_duration | 1 | 10.00 |
| tev1:0.8b-bf16 | s1 | shuffle | none_geo |  | get_service_details | 3 | 30.00 |
| tev1:0.8b-bf16 | s1 | shuffle | none_geo |  | get_topics | 2 | 20.00 |
| tev1:0.8b-bf16 | s1 | shuffle | none_geo |  | detect_ros_version | 1 | 10.00 |
| tev1:0.8b-bf16 | s1 | shuffle | none_geo |  | get_actions | 1 | 10.00 |
| tev1:0.8b-bf16 | s1 | shuffle | none_geo |  | stop_robot | 1 | 10.00 |
| tev1:0.8b-bf16 | s1 | shuffle | none_geo |  | get_parameter_details | 1 | 10.00 |
| tev1:0.8b-bf16 | s1 | shuffle | none_geo |  | get_nodes | 1 | 10.00 |
| tev1:0.8b-bf16 | s1 | shuffle | none_hello |  | go_to_detected_object | 2 | 20.00 |
| tev1:0.8b-bf16 | s1 | shuffle | none_hello |  | get_parameters | 2 | 20.00 |
| tev1:0.8b-bf16 | s1 | shuffle | none_hello |  | detect_ros_version | 1 | 10.00 |
| tev1:0.8b-bf16 | s1 | shuffle | none_hello |  | has_parameter | 1 | 10.00 |
| tev1:0.8b-bf16 | s1 | shuffle | none_hello |  | get_service_details | 1 | 10.00 |
| tev1:0.8b-bf16 | s1 | shuffle | none_hello |  | get_message_details | 1 | 10.00 |
| tev1:0.8b-bf16 | s1 | shuffle | none_hello |  | get_verified_robots_list | 1 | 10.00 |
| tev1:0.8b-bf16 | s1 | shuffle | none_hello |  | set_parameter | 1 | 10.00 |
| tev1:0.8b-bf16 | s1 | shuffle | none_joke |  | delete_parameter | 1 | 10.00 |
| tev1:0.8b-bf16 | s1 | shuffle | none_joke |  | get_actions | 1 | 10.00 |
| tev1:0.8b-bf16 | s1 | shuffle | none_joke |  | stop_robot | 1 | 10.00 |
| tev1:0.8b-bf16 | s1 | shuffle | none_joke |  | call_service | 1 | 10.00 |
| tev1:0.8b-bf16 | s1 | shuffle | none_joke |  | cancel_action_goal | 1 | 10.00 |
| tev1:0.8b-bf16 | s1 | shuffle | none_joke |  | get_topics | 1 | 10.00 |
| tev1:0.8b-bf16 | s1 | shuffle | none_joke |  | get_verified_robots_list | 1 | 10.00 |
| tev1:0.8b-bf16 | s1 | shuffle | none_joke |  | get_topic_details | 1 | 10.00 |
| tev1:0.8b-bf16 | s1 | shuffle | none_joke |  | detect_ros_version | 1 | 10.00 |
| tev1:0.8b-bf16 | s1 | shuffle | none_joke |  | get_message_details | 1 | 10.00 |
| tev1:0.8b-bf16 | s1 | shuffle | see_en | get_zed_object_labels | get_zed_object_labels | 8 | 80.00 |
| tev1:0.8b-bf16 | s1 | shuffle | see_en | get_zed_object_labels | get_parameters | 1 | 10.00 |
| tev1:0.8b-bf16 | s1 | shuffle | see_en | get_zed_object_labels | publish_for_durations | 1 | 10.00 |
| tev1:0.8b-bf16 | s1 | shuffle | services_en | get_services | get_services | 8 | 80.00 |
| tev1:0.8b-bf16 | s1 | shuffle | services_en | get_services | get_topic_type | 1 | 10.00 |
| tev1:0.8b-bf16 | s1 | shuffle | services_en | get_services | get_parameter | 1 | 10.00 |
| tev1:0.8b-bf16 | s1 | shuffle | stop_en1 | stop_robot | stop_robot | 7 | 70.00 |
| tev1:0.8b-bf16 | s1 | shuffle | stop_en1 | stop_robot | get_message_details | 1 | 10.00 |
| tev1:0.8b-bf16 | s1 | shuffle | stop_en1 | stop_robot | get_service_details | 1 | 10.00 |
| tev1:0.8b-bf16 | s1 | shuffle | stop_en1 | stop_robot | publish_for_durations | 1 | 10.00 |
| tev1:0.8b-bf16 | s1 | shuffle | stop_en2 | stop_robot | stop_robot | 9 | 90.00 |
| tev1:0.8b-bf16 | s1 | shuffle | stop_en2 | stop_robot | subscribe_for_duration | 1 | 10.00 |
| tev1:0.8b-bf16 | s1 | shuffle | topics_en | get_topics | get_topics | 10 | 100.00 |
| tev1:0.8b-bf16 | s1 | shuffle | version_en | detect_ros_version | detect_ros_version | 9 | 90.00 |
| tev1:0.8b-bf16 | s1 | shuffle | version_en | detect_ros_version | get_parameter_details | 1 | 10.00 |
| tev1:4b-q4_K_M | s1 | shuffle | medium | get_zed_object_labels | get_zed_object_labels | 10 | 100.00 |
| tev1:4b-q4_K_M | s1 | shuffle | hard | go_to_detected_object | go_to_detected_object | 10 | 100.00 |
| tev1:4b-q4_K_M | s1 | shuffle | simple | get_topics | get_topics | 10 | 100.00 |
| tev1:4b-q4_K_M | s1 | shuffle | actions_en | get_actions | no_tool | 6 | 60.00 |
| tev1:4b-q4_K_M | s1 | shuffle | actions_en | get_actions | get_actions | 4 | 40.00 |
| tev1:4b-q4_K_M | s1 | shuffle | battery_en1 | get_battery_state | get_battery_state | 10 | 100.00 |
| tev1:4b-q4_K_M | s1 | shuffle | battery_en2 | get_battery_state | get_battery_state | 10 | 100.00 |
| tev1:4b-q4_K_M | s1 | shuffle | goto_backpack_en | go_to_detected_object | go_to_detected_object | 10 | 100.00 |
| tev1:4b-q4_K_M | s1 | shuffle | goto_person_en | go_to_detected_object | go_to_detected_object | 10 | 100.00 |
| tev1:4b-q4_K_M | s1 | shuffle | move_forward_en | move_robot | move_robot | 10 | 100.00 |
| tev1:4b-q4_K_M | s1 | shuffle | move_left_en | move_robot | move_robot | 10 | 100.00 |
| tev1:4b-q4_K_M | s1 | shuffle | nodes_en1 | get_nodes | get_nodes | 10 | 100.00 |
| tev1:4b-q4_K_M | s1 | shuffle | nodes_en2 | get_nodes | get_nodes | 10 | 100.00 |
| tev1:4b-q4_K_M | s1 | shuffle | none_geo |  | no_tool | 10 | 100.00 |
| tev1:4b-q4_K_M | s1 | shuffle | none_hello |  | no_tool | 10 | 100.00 |
| tev1:4b-q4_K_M | s1 | shuffle | none_joke |  | no_tool | 10 | 100.00 |
| tev1:4b-q4_K_M | s1 | shuffle | see_en | get_zed_object_labels | get_zed_object_labels | 10 | 100.00 |
| tev1:4b-q4_K_M | s1 | shuffle | services_en | get_services | get_services | 10 | 100.00 |
| tev1:4b-q4_K_M | s1 | shuffle | stop_en1 | stop_robot | stop_robot | 10 | 100.00 |
| tev1:4b-q4_K_M | s1 | shuffle | stop_en2 | stop_robot | stop_robot | 10 | 100.00 |
| tev1:4b-q4_K_M | s1 | shuffle | topics_en | get_topics | get_topics | 10 | 100.00 |
| tev1:4b-q4_K_M | s1 | shuffle | version_en | detect_ros_version | detect_ros_version | 10 | 100.00 |
| tev1:4b-q4_K_M | s1 | shuffle | simple | get_topics | get_topics | 10 | 100.00 |
| tev1:4b-q4_K_M | s1 | shuffle | medium | get_zed_object_labels | get_zed_object_labels | 10 | 100.00 |
| tev1:4b-q4_K_M | s1 | shuffle | hard | go_to_detected_object | go_to_detected_object | 10 | 100.00 |
| tev1:4b-q4_K_M | s1 | shuffle | simple | get_topics | get_topics | 10 | 100.00 |
| tev1:4b-q4_K_M | s1 | shuffle | medium | get_zed_object_labels | get_zed_object_labels | 6 | 60.00 |
| tev1:4b-q4_K_M | s1 | shuffle | medium | get_zed_object_labels | no_tool | 4 | 40.00 |
| tev1:4b-q4_K_M | s1 | shuffle | hard | go_to_detected_object | go_to_detected_object | 10 | 100.00 |
| tev1:4b-q4_K_M | s1 | shuffle | actions_en | get_actions | get_actions | 9 | 90.00 |
| tev1:4b-q4_K_M | s1 | shuffle | actions_en | get_actions | no_tool | 1 | 10.00 |
| tev1:4b-q4_K_M | s1 | shuffle | battery_en1 | get_battery_state | get_battery_state | 10 | 100.00 |
| tev1:4b-q4_K_M | s1 | shuffle | battery_en2 | get_battery_state | get_battery_state | 10 | 100.00 |
| tev1:4b-q4_K_M | s1 | shuffle | goto_backpack_en | go_to_detected_object | go_to_detected_object | 10 | 100.00 |
| tev1:4b-q4_K_M | s1 | shuffle | goto_person_en | go_to_detected_object | go_to_detected_object | 10 | 100.00 |
| tev1:4b-q4_K_M | s1 | shuffle | move_forward_en | move_robot | move_robot | 10 | 100.00 |
| tev1:4b-q4_K_M | s1 | shuffle | move_left_en | move_robot | move_robot | 10 | 100.00 |
| tev1:4b-q4_K_M | s1 | shuffle | nodes_en1 | get_nodes | get_nodes | 10 | 100.00 |
| tev1:4b-q4_K_M | s1 | shuffle | nodes_en2 | get_nodes | get_nodes | 10 | 100.00 |
| tev1:4b-q4_K_M | s1 | shuffle | none_geo |  | no_tool | 10 | 100.00 |
| tev1:4b-q4_K_M | s1 | shuffle | none_hello |  | no_tool | 10 | 100.00 |
| tev1:4b-q4_K_M | s1 | shuffle | none_joke |  | no_tool | 10 | 100.00 |
| tev1:4b-q4_K_M | s1 | shuffle | see_en | get_zed_object_labels | get_zed_object_labels | 10 | 100.00 |
| tev1:4b-q4_K_M | s1 | shuffle | services_en | get_services | get_services | 10 | 100.00 |
| tev1:4b-q4_K_M | s1 | shuffle | stop_en1 | stop_robot | stop_robot | 10 | 100.00 |
| tev1:4b-q4_K_M | s1 | shuffle | stop_en2 | stop_robot | stop_robot | 10 | 100.00 |
| tev1:4b-q4_K_M | s1 | shuffle | topics_en | get_topics | get_topics | 10 | 100.00 |
| tev1:4b-q4_K_M | s1 | shuffle | version_en | detect_ros_version | detect_ros_version | 10 | 100.00 |
| tev1:4b-q4_K_M | s1 | shuffle | simple | get_topics | get_topics | 10 | 100.00 |
| tev1:4b-q4_K_M | s1 | shuffle | medium | get_zed_object_labels | no_tool | 7 | 70.00 |
| tev1:4b-q4_K_M | s1 | shuffle | medium | get_zed_object_labels | get_zed_object_labels | 3 | 30.00 |
| tev1:4b-q4_K_M | s1 | shuffle | hard | go_to_detected_object | go_to_detected_object | 10 | 100.00 |
| tev1:4b-q4_K_M | s1 | shuffle | actions_en | get_actions | no_tool | 6 | 60.00 |
| tev1:4b-q4_K_M | s1 | shuffle | actions_en | get_actions | get_actions | 4 | 40.00 |
| tev1:4b-q4_K_M | s1 | shuffle | battery_en1 | get_battery_state | get_battery_state | 10 | 100.00 |
| tev1:4b-q4_K_M | s1 | shuffle | battery_en2 | get_battery_state | get_battery_state | 10 | 100.00 |
| tev1:4b-q4_K_M | s1 | shuffle | goto_backpack_en | go_to_detected_object | go_to_detected_object | 10 | 100.00 |
| tev1:4b-q4_K_M | s1 | shuffle | goto_person_en | go_to_detected_object | go_to_detected_object | 10 | 100.00 |
| tev1:4b-q4_K_M | s1 | shuffle | move_forward_en | move_robot | move_robot | 10 | 100.00 |
| tev1:4b-q4_K_M | s1 | shuffle | move_left_en | move_robot | move_robot | 10 | 100.00 |
| tev1:4b-q4_K_M | s1 | shuffle | nodes_en1 | get_nodes | get_nodes | 10 | 100.00 |
| tev1:4b-q4_K_M | s1 | shuffle | nodes_en2 | get_nodes | get_nodes | 10 | 100.00 |
| tev1:4b-q4_K_M | s1 | shuffle | none_geo |  | no_tool | 10 | 100.00 |
| tev1:4b-q4_K_M | s1 | shuffle | none_hello |  | no_tool | 10 | 100.00 |
| tev1:4b-q4_K_M | s1 | shuffle | none_joke |  | no_tool | 10 | 100.00 |
| tev1:4b-q4_K_M | s1 | shuffle | see_en | get_zed_object_labels | get_zed_object_labels | 10 | 100.00 |
| tev1:4b-q4_K_M | s1 | shuffle | services_en | get_services | get_services | 10 | 100.00 |
| tev1:4b-q4_K_M | s1 | shuffle | stop_en1 | stop_robot | stop_robot | 10 | 100.00 |
| tev1:4b-q4_K_M | s1 | shuffle | stop_en2 | stop_robot | stop_robot | 10 | 100.00 |
| tev1:4b-q4_K_M | s1 | shuffle | topics_en | get_topics | get_topics | 10 | 100.00 |
| tev1:4b-q4_K_M | s1 | shuffle | version_en | detect_ros_version | detect_ros_version | 10 | 100.00 |
| tev1:4b-q4_K_M | s1 | shuffle | simple | get_topics | get_topics | 10 | 100.00 |
| tev1:4b-q4_K_M | s1 | shuffle | medium | get_zed_object_labels | no_tool | 8 | 80.00 |
| tev1:4b-q4_K_M | s1 | shuffle | medium | get_zed_object_labels | get_zed_object_labels | 2 | 20.00 |
| tev1:4b-q4_K_M | s1 | shuffle | hard | go_to_detected_object | go_to_detected_object | 9 | 90.00 |
| tev1:4b-q4_K_M | s1 | shuffle | hard | go_to_detected_object | move_robot | 1 | 10.00 |
| tev1:4b-q4_K_M | s1 | shuffle | actions_en | get_actions | get_actions | 6 | 60.00 |
| tev1:4b-q4_K_M | s1 | shuffle | actions_en | get_actions | no_tool | 4 | 40.00 |
| tev1:4b-q4_K_M | s1 | shuffle | battery_en1 | get_battery_state | get_battery_state | 10 | 100.00 |
| tev1:4b-q4_K_M | s1 | shuffle | battery_en2 | get_battery_state | get_battery_state | 10 | 100.00 |
| tev1:4b-q4_K_M | s1 | shuffle | goto_backpack_en | go_to_detected_object | go_to_detected_object | 10 | 100.00 |
| tev1:4b-q4_K_M | s1 | shuffle | goto_person_en | go_to_detected_object | go_to_detected_object | 10 | 100.00 |
| tev1:4b-q4_K_M | s1 | shuffle | move_forward_en | move_robot | move_robot | 10 | 100.00 |
| tev1:4b-q4_K_M | s1 | shuffle | move_left_en | move_robot | move_robot | 10 | 100.00 |
| tev1:4b-q4_K_M | s1 | shuffle | nodes_en1 | get_nodes | get_nodes | 10 | 100.00 |
| tev1:4b-q4_K_M | s1 | shuffle | nodes_en2 | get_nodes | get_nodes | 10 | 100.00 |
| tev1:4b-q4_K_M | s1 | shuffle | none_geo |  | no_tool | 10 | 100.00 |
| tev1:4b-q4_K_M | s1 | shuffle | none_hello |  | no_tool | 10 | 100.00 |
| tev1:4b-q4_K_M | s1 | shuffle | none_joke |  | no_tool | 10 | 100.00 |
| tev1:4b-q4_K_M | s1 | shuffle | see_en | get_zed_object_labels | get_zed_object_labels | 10 | 100.00 |
| tev1:4b-q4_K_M | s1 | shuffle | services_en | get_services | get_services | 10 | 100.00 |
| tev1:4b-q4_K_M | s1 | shuffle | stop_en1 | stop_robot | stop_robot | 10 | 100.00 |
| tev1:4b-q4_K_M | s1 | shuffle | stop_en2 | stop_robot | stop_robot | 10 | 100.00 |
| tev1:4b-q4_K_M | s1 | shuffle | topics_en | get_topics | get_topics | 10 | 100.00 |
| tev1:4b-q4_K_M | s1 | shuffle | version_en | detect_ros_version | detect_ros_version | 10 | 100.00 |

## Board load (per request, with the idle baseline)

| model | backend | query | ram_used_mb_mean | ram_used_mb_baseline | cpu_load_pct_mean | gr3d_load_pct_mean | power_vdd_in_mw_mean | power_above_baseline_mw | energy_mj_per_request | temp_tj_c_max | tegrastats_samples_per_request |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| d1-omni:600m-bf16 | s1 | medium | 7311.5 | 7261.8 | 36.88 | 30.70 | 5935 | 236 | 952 | 56.7 | 2.1 |
| d1-omni:600m-bf16 | s1 | hard | 7340.7 | 7325.6 | 29.31 | 16.70 | 5254 | -1158 | 972 | 56.9 | 2.1 |
| d1-omni:600m-bf16 | s1 | simple | 6297.9 | 3264.8 | 16.04 | 3.35 | 4574 | -1276 | 743 | 58.8 | 2.2 |
| d1-omni:600m-bf16 | s1 | actions_en | 6336.2 | 6329.9 | 16.69 | 4.95 | 3994 | 9 | 734 | 52.1 | 2.0 |
| d1-omni:600m-bf16 | s1 | battery_en1 | 6335.5 | 6329.9 | 16.16 | 1.15 | 3800 | -185 | 661 | 51.0 | 3.0 |
| d1-omni:600m-bf16 | s1 | battery_en2 | 6336.4 | 6329.9 | 16.20 | 11.19 | 4787 | 802 | 871 | 52.0 | 3.1 |
| d1-omni:600m-bf16 | s1 | goto_backpack_en | 6337.2 | 6329.9 | 15.43 | 0.00 | 3755 | -230 | 861 | 51.8 | 2.2 |
| d1-omni:600m-bf16 | s1 | goto_person_en | 6336.1 | 6329.9 | 15.84 | 4.90 | 3902 | -83 | 904 | 51.5 | 2.2 |
| d1-omni:600m-bf16 | s1 | move_forward_en | 6335.7 | 6329.9 | 15.59 | 4.25 | 4298 | 313 | 967 | 52.4 | 2.2 |
| d1-omni:600m-bf16 | s1 | move_left_en | 6335.0 | 6329.9 | 15.59 | 28.50 | 5668 | 1683 | 1226 | 52.9 | 2.2 |
| d1-omni:600m-bf16 | s1 | nodes_en1 | 6336.4 | 6329.9 | 16.14 | 9.90 | 4492 | 507 | 796 | 51.7 | 2.1 |
| d1-omni:600m-bf16 | s1 | nodes_en2 | 6336.0 | 6329.9 | 16.04 | 4.23 | 4069 | 84 | 711 | 50.8 | 2.2 |
| d1-omni:600m-bf16 | s1 | none_geo | 6336.3 | 6329.9 | 14.70 | 4.95 | 4586 | 601 | 862 | 51.6 | 2.2 |
| d1-omni:600m-bf16 | s1 | none_hello | 6335.4 | 6329.9 | 15.63 | 19.80 | 4566 | 581 | 825 | 52.3 | 2.0 |
| d1-omni:600m-bf16 | s1 | none_joke | 6335.7 | 6329.9 | 15.10 | 9.90 | 4902 | 917 | 892 | 51.5 | 2.1 |
| d1-omni:600m-bf16 | s1 | see_en | 6337.0 | 6329.9 | 15.41 | 0.60 | 4019 | 34 | 887 | 53.1 | 2.2 |
| d1-omni:600m-bf16 | s1 | services_en | 6335.7 | 6329.9 | 16.09 | 0.00 | 3787 | -198 | 668 | 52.2 | 2.2 |
| d1-omni:600m-bf16 | s1 | stop_en1 | 6335.0 | 6329.9 | 15.69 | 16.50 | 5274 | 1289 | 963 | 52.5 | 2.6 |
| d1-omni:600m-bf16 | s1 | stop_en2 | 6336.3 | 6329.9 | 15.87 | 8.25 | 4082 | 97 | 752 | 52.2 | 2.7 |
| d1-omni:600m-bf16 | s1 | topics_en | 6334.5 | 6329.9 | 15.87 | 13.20 | 5035 | 1050 | 914 | 52.4 | 2.1 |
| d1-omni:600m-bf16 | s1 | version_en | 6335.7 | 6329.9 | 15.52 | 4.95 | 4277 | 292 | 751 | 52.5 | 2.3 |
| d1-omni:600m-bf16 | s1 | simple | 6298.4 | 3264.8 | 15.55 | 1.50 | 4201 | -1649 | 780 | 58.5 | 2.1 |
| d1-omni:600m-bf16 | s1 | medium | 7311.6 | 7261.8 | 37.10 | 29.23 | 6090 | 391 | 1014 | 56.7 | 2.3 |
| d1-omni:600m-bf16 | s1 | hard | 7340.5 | 7325.6 | 28.38 | 20.80 | 5949 | -463 | 1217 | 57.8 | 2.1 |
| d1-omni:600m-bf16 | s1 | simple | 6298.3 | 3264.8 | 16.35 | 9.90 | 5188 | -662 | 1142 | 58.7 | 2.1 |
| d1-omni:600m-bf16 | s1 | medium | 7314.7 | 7261.8 | 36.38 | 32.47 | 5857 | 158 | 1265 | 57.6 | 2.1 |
| d1-omni:600m-bf16 | s1 | hard | 7340.7 | 7325.6 | 28.24 | 15.57 | 5496 | -917 | 1408 | 57.5 | 2.5 |
| d1-omni:600m-bf16 | s1 | actions_en | 6339.2 | 6329.9 | 16.18 | 4.95 | 4638 | 653 | 979 | 52.0 | 2.5 |
| d1-omni:600m-bf16 | s1 | battery_en1 | 6333.9 | 6329.9 | 16.14 | 0.13 | 3999 | 14 | 880 | 52.4 | 2.8 |
| d1-omni:600m-bf16 | s1 | battery_en2 | 6339.2 | 6329.9 | 15.82 | 3.77 | 3912 | -73 | 849 | 52.1 | 3.2 |
| d1-omni:600m-bf16 | s1 | goto_backpack_en | 6334.0 | 6329.9 | 15.79 | 9.90 | 4565 | 580 | 1189 | 51.8 | 2.1 |
| d1-omni:600m-bf16 | s1 | goto_person_en | 6335.6 | 6329.9 | 15.36 | 10.63 | 4740 | 755 | 1199 | 51.7 | 2.2 |
| d1-omni:600m-bf16 | s1 | move_forward_en | 6333.6 | 6329.9 | 15.77 | 4.85 | 4071 | 86 | 1085 | 52.7 | 2.1 |
| d1-omni:600m-bf16 | s1 | move_left_en | 6336.3 | 6329.9 | 15.86 | 0.13 | 4081 | 96 | 1057 | 51.7 | 2.3 |
| d1-omni:600m-bf16 | s1 | nodes_en1 | 6337.9 | 6329.9 | 15.79 | 14.85 | 5172 | 1187 | 1111 | 52.5 | 2.4 |
| d1-omni:600m-bf16 | s1 | nodes_en2 | 6338.1 | 6329.9 | 15.86 | 8.25 | 3948 | -37 | 843 | 51.5 | 2.1 |
| d1-omni:600m-bf16 | s1 | none_geo | 6335.7 | 6329.9 | 14.85 | 14.85 | 5786 | 1801 | 1268 | 52.2 | 2.2 |
| d1-omni:600m-bf16 | s1 | none_hello | 6336.5 | 6329.9 | 14.79 | 4.95 | 4370 | 385 | 931 | 52.7 | 2.2 |
| d1-omni:600m-bf16 | s1 | none_joke | 6337.6 | 6329.9 | 15.22 | 0.00 | 3858 | -127 | 864 | 51.4 | 2.1 |
| d1-omni:600m-bf16 | s1 | see_en | 6335.5 | 6329.9 | 15.68 | 7.50 | 4300 | 315 | 1112 | 51.5 | 2.1 |
| d1-omni:600m-bf16 | s1 | services_en | 6335.6 | 6329.9 | 15.98 | 9.05 | 4083 | 98 | 880 | 51.2 | 2.3 |
| d1-omni:600m-bf16 | s1 | stop_en1 | 6338.3 | 6329.9 | 15.88 | 5.05 | 4008 | 23 | 843 | 51.4 | 2.6 |
| d1-omni:600m-bf16 | s1 | stop_en2 | 6336.9 | 6329.9 | 15.53 | 6.60 | 3885 | -100 | 835 | 51.2 | 3.0 |
| d1-omni:600m-bf16 | s1 | topics_en | 6336.0 | 6329.9 | 16.07 | 24.75 | 5343 | 1358 | 1148 | 52.5 | 2.2 |
| d1-omni:600m-bf16 | s1 | version_en | 6337.1 | 6329.9 | 15.48 | 9.90 | 5053 | 1068 | 1079 | 52.6 | 2.2 |
| d1-omni:600m-bf16 | s1 | simple | 6298.6 | 3264.8 | 15.99 | 8.25 | 4907 | -943 | 1410 | 59.4 | 2.3 |
| d1-omni:600m-bf16 | s1 | medium | 7315.1 | 7261.8 | 35.41 | 36.20 | 7146 | 1446 | 2141 | 57.1 | 2.3 |
| d1-omni:600m-bf16 | s1 | hard | 7341.6 | 7325.6 | 29.91 | 25.55 | 7064 | 651 | 2447 | 58.5 | 2.3 |
| d1-omni:600m-bf16 | s1 | actions_en | 6336.4 | 6329.9 | 16.16 | 4.95 | 4514 | 529 | 1275 | 51.7 | 2.4 |
| d1-omni:600m-bf16 | s1 | battery_en1 | 6336.7 | 6329.9 | 16.08 | 3.30 | 4397 | 412 | 1294 | 52.2 | 3.2 |
| d1-omni:600m-bf16 | s1 | battery_en2 | 6335.1 | 6329.9 | 15.84 | 12.38 | 5053 | 1068 | 1490 | 53.5 | 3.0 |
| d1-omni:600m-bf16 | s1 | goto_backpack_en | 6337.2 | 6329.9 | 15.08 | 1.75 | 3841 | -144 | 1228 | 51.9 | 2.3 |
| d1-omni:600m-bf16 | s1 | goto_person_en | 6336.2 | 6329.9 | 15.47 | 19.20 | 5446 | 1461 | 1792 | 52.0 | 2.4 |
| d1-omni:600m-bf16 | s1 | move_forward_en | 6337.6 | 6329.9 | 15.93 | 2.23 | 4107 | 122 | 1381 | 51.9 | 2.3 |
| d1-omni:600m-bf16 | s1 | move_left_en | 6337.5 | 6329.9 | 15.93 | 8.32 | 4972 | 987 | 1706 | 52.1 | 2.4 |
| d1-omni:600m-bf16 | s1 | nodes_en1 | 6335.8 | 6329.9 | 15.65 | 14.85 | 5748 | 1763 | 1638 | 52.5 | 2.4 |
| d1-omni:600m-bf16 | s1 | nodes_en2 | 6335.5 | 6329.9 | 15.90 | 13.87 | 4802 | 817 | 1323 | 52.7 | 2.4 |
| d1-omni:600m-bf16 | s1 | none_geo | 6337.2 | 6329.9 | 14.65 | 9.90 | 4906 | 921 | 1432 | 51.8 | 2.4 |
| d1-omni:600m-bf16 | s1 | none_hello | 6337.0 | 6329.9 | 14.82 | 9.90 | 4695 | 710 | 1345 | 51.9 | 2.1 |
| d1-omni:600m-bf16 | s1 | none_joke | 6336.4 | 6329.9 | 14.95 | 0.00 | 3853 | -132 | 1112 | 51.7 | 2.2 |
| d1-omni:600m-bf16 | s1 | see_en | 6333.4 | 6329.9 | 15.42 | 10.32 | 4661 | 676 | 1547 | 53.1 | 2.2 |
| d1-omni:600m-bf16 | s1 | services_en | 6334.0 | 6329.9 | 16.47 | 8.25 | 4683 | 698 | 1340 | 52.3 | 2.3 |
| d1-omni:600m-bf16 | s1 | stop_en1 | 6335.9 | 6329.9 | 15.14 | 7.65 | 4906 | 921 | 1407 | 51.3 | 2.9 |
| d1-omni:600m-bf16 | s1 | stop_en2 | 6335.9 | 6329.9 | 15.25 | 11.55 | 4939 | 954 | 1432 | 52.1 | 2.9 |
| d1-omni:600m-bf16 | s1 | topics_en | 6338.5 | 6329.9 | 16.00 | 13.20 | 4987 | 1002 | 1420 | 53.4 | 2.3 |
| d1-omni:600m-bf16 | s1 | version_en | 6337.0 | 6329.9 | 15.07 | 11.55 | 4873 | 888 | 1407 | 52.2 | 2.7 |
| d1-omni:600m-bf16 | s1 | simple | 6298.1 | 3264.8 | 16.46 | 3.30 | 4377 | -1472 | 1387 | 60.6 | 2.6 |
| d1-omni:600m-bf16 | s1 | medium | 7313.3 | 7261.8 | 35.35 | 15.85 | 6259 | 560 | 2046 | 57.0 | 2.4 |
| d1-omni:600m-bf16 | s1 | hard | 7340.9 | 7325.6 | 28.87 | 7.95 | 4612 | -1800 | 1625 | 57.5 | 2.2 |
| d1-omni:600m-bf16 | s1 | actions_en | 6336.6 | 6329.9 | 16.02 | 13.20 | 5545 | 1560 | 1733 | 52.3 | 2.1 |
| d1-omni:600m-bf16 | s1 | battery_en1 | 6335.0 | 6329.9 | 15.93 | 12.38 | 5789 | 1804 | 1768 | 53.6 | 3.2 |
| d1-omni:600m-bf16 | s1 | battery_en2 | 6337.3 | 6329.9 | 15.90 | 14.85 | 5348 | 1363 | 1707 | 52.5 | 3.2 |
| d1-omni:600m-bf16 | s1 | goto_backpack_en | 6336.5 | 6329.9 | 15.27 | 9.90 | 5132 | 1147 | 1689 | 53.0 | 2.4 |
| d1-omni:600m-bf16 | s1 | goto_person_en | 6338.5 | 6329.9 | 14.84 | 14.85 | 5690 | 1705 | 1951 | 52.2 | 2.3 |
| d1-omni:600m-bf16 | s1 | move_forward_en | 6334.8 | 6329.9 | 15.77 | 13.20 | 5056 | 1071 | 1751 | 52.2 | 2.1 |
| d1-omni:600m-bf16 | s1 | move_left_en | 6335.9 | 6329.9 | 15.37 | 11.58 | 5601 | 1616 | 1936 | 53.2 | 2.5 |
| d1-omni:600m-bf16 | s1 | nodes_en1 | 6334.7 | 6329.9 | 16.21 | 4.95 | 4572 | 587 | 1426 | 53.5 | 2.2 |
| d1-omni:600m-bf16 | s1 | nodes_en2 | 6338.8 | 6329.9 | 15.71 | 13.20 | 5279 | 1294 | 1647 | 52.2 | 2.3 |
| d1-omni:600m-bf16 | s1 | none_geo | 6338.1 | 6329.9 | 15.22 | 14.20 | 4988 | 1003 | 1564 | 53.4 | 2.3 |
| d1-omni:600m-bf16 | s1 | none_hello | 6335.0 | 6329.9 | 14.76 | 4.95 | 4164 | 179 | 1309 | 51.6 | 2.1 |
| d1-omni:600m-bf16 | s1 | none_joke | 6336.4 | 6329.9 | 14.74 | 13.20 | 4826 | 840 | 1545 | 51.7 | 2.2 |
| d1-omni:600m-bf16 | s1 | see_en | 6338.5 | 6329.9 | 15.58 | 8.25 | 5131 | 1146 | 1787 | 51.7 | 2.4 |
| d1-omni:600m-bf16 | s1 | services_en | 6334.7 | 6329.9 | 15.77 | 5.20 | 4642 | 657 | 1468 | 52.2 | 2.5 |
| d1-omni:600m-bf16 | s1 | stop_en1 | 6338.8 | 6329.9 | 15.31 | 6.60 | 4644 | 659 | 1460 | 52.7 | 2.9 |
| d1-omni:600m-bf16 | s1 | stop_en2 | 6339.3 | 6329.9 | 15.33 | 7.00 | 4897 | 912 | 1485 | 52.3 | 2.7 |
| d1-omni:600m-bf16 | s1 | topics_en | 6336.4 | 6329.9 | 15.80 | 8.25 | 4564 | 579 | 1410 | 52.2 | 2.3 |
| d1-omni:600m-bf16 | s1 | version_en | 6334.8 | 6329.9 | 14.74 | 15.20 | 5541 | 1556 | 1723 | 52.4 | 2.3 |
| d1-omni:latest | s1 | medium | 6931.3 | 6883.3 | 39.56 | 32.99 | 6184 | -44 | 909 | 54.9 | 2.9 |
| d1-omni:latest | s1 | hard | 6972.6 | 6957.3 | 38.37 | 24.55 | 6140 | -539 | 1003 | 56.2 | 2.0 |
| d1-omni:latest | s1 | simple | 7002.4 | 2377.6 | 36.16 | 43.98 | 7981 | 480 | 1083 | 74.0 | 2.2 |
| d1-omni:latest | s1 | actions_en | 7194.4 | 6987.8 | 43.34 | 28.85 | 6997 | 661 | 1108 | 61.0 | 2.0 |
| d1-omni:latest | s1 | battery_en1 | 7169.2 | 6987.8 | 44.71 | 25.93 | 6829 | 493 | 1090 | 60.4 | 2.7 |
| d1-omni:latest | s1 | battery_en2 | 7212.0 | 6987.8 | 45.13 | 28.23 | 6457 | 121 | 1056 | 61.2 | 2.7 |
| d1-omni:latest | s1 | goto_backpack_en | 7217.2 | 6987.8 | 43.35 | 13.33 | 6763 | 427 | 1378 | 60.9 | 2.2 |
| d1-omni:latest | s1 | goto_person_en | 7182.9 | 6987.8 | 42.59 | 25.85 | 6639 | 303 | 1312 | 61.2 | 2.3 |
| d1-omni:latest | s1 | move_forward_en | 7180.1 | 6987.8 | 44.00 | 33.17 | 6399 | 63 | 1259 | 61.3 | 2.2 |
| d1-omni:latest | s1 | move_left_en | 7172.3 | 6987.8 | 44.27 | 34.92 | 7530 | 1194 | 1476 | 61.0 | 2.3 |
| d1-omni:latest | s1 | nodes_en1 | 7223.1 | 6987.8 | 43.78 | 41.70 | 6867 | 531 | 1094 | 61.1 | 2.3 |
| d1-omni:latest | s1 | nodes_en2 | 7208.8 | 6987.8 | 42.98 | 21.75 | 6801 | 465 | 1065 | 61.1 | 2.3 |
| d1-omni:latest | s1 | none_geo | 7211.6 | 6987.8 | 43.27 | 26.40 | 7349 | 1013 | 1184 | 61.3 | 2.0 |
| d1-omni:latest | s1 | none_hello | 7175.9 | 6987.8 | 42.28 | 15.85 | 6356 | 20 | 998 | 61.2 | 2.3 |
| d1-omni:latest | s1 | none_joke | 7177.2 | 6987.8 | 43.88 | 12.78 | 6575 | 239 | 1020 | 60.7 | 2.3 |
| d1-omni:latest | s1 | see_en | 7215.9 | 6987.8 | 44.76 | 28.37 | 6708 | 372 | 1362 | 61.0 | 2.1 |
| d1-omni:latest | s1 | services_en | 7175.4 | 6987.8 | 42.16 | 30.87 | 6632 | 297 | 1069 | 61.4 | 2.3 |
| d1-omni:latest | s1 | stop_en1 | 7161.0 | 6987.8 | 42.51 | 21.53 | 6382 | 46 | 1068 | 60.9 | 2.6 |
| d1-omni:latest | s1 | stop_en2 | 7188.9 | 6987.8 | 41.09 | 41.48 | 6513 | 177 | 1069 | 61.2 | 2.9 |
| d1-omni:latest | s1 | topics_en | 7165.1 | 6987.8 | 43.72 | 14.03 | 6813 | 477 | 1060 | 60.9 | 2.2 |
| d1-omni:latest | s1 | version_en | 7196.0 | 6987.8 | 43.07 | 29.12 | 7081 | 745 | 1100 | 61.3 | 2.1 |
| d1-omni:latest | s1 | simple | 6942.6 | 2377.6 | 35.98 | 35.98 | 7262 | -239 | 1178 | 73.8 | 2.4 |
| d1-omni:latest | s1 | medium | 6930.4 | 6883.3 | 40.36 | 29.25 | 5998 | -230 | 1044 | 55.0 | 2.1 |
| d1-omni:latest | s1 | hard | 6973.7 | 6957.3 | 38.21 | 24.97 | 6221 | -457 | 1294 | 56.4 | 2.1 |
| d1-omni:latest | s1 | simple | 6840.1 | 2377.6 | 35.93 | 37.41 | 7271 | -229 | 1680 | 74.0 | 2.2 |
| d1-omni:latest | s1 | medium | 6934.8 | 6883.3 | 36.85 | 26.60 | 6653 | 425 | 1429 | 56.1 | 2.3 |
| d1-omni:latest | s1 | hard | 6975.3 | 6957.3 | 38.24 | 28.17 | 6446 | -232 | 1684 | 56.8 | 2.2 |
| d1-omni:latest | s1 | actions_en | 7290.3 | 6987.8 | 45.74 | 12.07 | 6857 | 521 | 1462 | 61.6 | 2.4 |
| d1-omni:latest | s1 | battery_en1 | 7130.5 | 6987.8 | 44.57 | 15.03 | 6381 | 45 | 1366 | 60.7 | 3.2 |
| d1-omni:latest | s1 | battery_en2 | 7267.0 | 6987.8 | 42.59 | 20.21 | 6615 | 279 | 1417 | 61.4 | 2.6 |
| d1-omni:latest | s1 | goto_backpack_en | 7130.0 | 6987.8 | 43.42 | 16.33 | 6972 | 636 | 1776 | 61.6 | 2.2 |
| d1-omni:latest | s1 | goto_person_en | 7145.6 | 6987.8 | 43.20 | 29.65 | 6771 | 435 | 1741 | 61.0 | 2.0 |
| d1-omni:latest | s1 | move_forward_en | 7126.0 | 6987.8 | 42.72 | 28.82 | 6659 | 324 | 1680 | 61.4 | 2.4 |
| d1-omni:latest | s1 | move_left_en | 7196.6 | 6987.8 | 41.68 | 21.13 | 6407 | 71 | 1598 | 61.1 | 2.2 |
| d1-omni:latest | s1 | nodes_en1 | 7234.9 | 6987.8 | 45.28 | 20.28 | 6962 | 626 | 1513 | 61.7 | 2.1 |
| d1-omni:latest | s1 | nodes_en2 | 7233.6 | 6987.8 | 41.96 | 33.57 | 8643 | 2307 | 1906 | 61.8 | 2.3 |
| d1-omni:latest | s1 | none_geo | 7187.5 | 6987.8 | 41.81 | 39.55 | 6958 | 622 | 1469 | 61.4 | 2.0 |
| d1-omni:latest | s1 | none_hello | 7215.2 | 6987.8 | 43.05 | 27.68 | 7574 | 1238 | 1627 | 61.0 | 2.1 |
| d1-omni:latest | s1 | none_joke | 7233.8 | 6987.8 | 42.49 | 31.97 | 7018 | 682 | 1510 | 61.9 | 2.1 |
| d1-omni:latest | s1 | see_en | 7141.2 | 6987.8 | 41.66 | 23.03 | 6568 | 232 | 1700 | 61.0 | 2.2 |
| d1-omni:latest | s1 | services_en | 7175.7 | 6987.8 | 43.47 | 25.30 | 7175 | 839 | 1520 | 61.2 | 2.1 |
| d1-omni:latest | s1 | stop_en1 | 7238.2 | 6987.8 | 42.93 | 25.92 | 6649 | 313 | 1423 | 60.9 | 2.6 |
| d1-omni:latest | s1 | stop_en2 | 7185.9 | 6987.8 | 43.09 | 22.57 | 6778 | 442 | 1461 | 61.2 | 3.0 |
| d1-omni:latest | s1 | topics_en | 7174.3 | 6987.8 | 42.93 | 28.13 | 6053 | -283 | 1305 | 60.8 | 2.1 |
| d1-omni:latest | s1 | version_en | 7201.3 | 6987.8 | 42.26 | 19.10 | 6422 | 86 | 1418 | 60.9 | 2.3 |
| d1-omni:latest | s1 | simple | 6882.5 | 2377.6 | 34.47 | 26.12 | 8036 | 536 | 2343 | 74.5 | 2.1 |
| d1-omni:latest | s1 | medium | 6933.7 | 6883.3 | 38.24 | 34.68 | 6475 | 247 | 1843 | 55.7 | 2.2 |
| d1-omni:latest | s1 | hard | 6975.3 | 6957.3 | 39.01 | 35.67 | 7359 | 681 | 2435 | 57.4 | 2.3 |
| d1-omni:latest | s1 | actions_en | 7178.1 | 6987.8 | 43.32 | 18.68 | 6621 | 286 | 1819 | 61.3 | 2.3 |
| d1-omni:latest | s1 | battery_en1 | 7180.8 | 6987.8 | 44.57 | 38.42 | 7166 | 830 | 1980 | 61.8 | 3.1 |
| d1-omni:latest | s1 | battery_en2 | 7174.2 | 6987.8 | 42.73 | 25.82 | 7361 | 1025 | 2042 | 61.4 | 2.7 |
| d1-omni:latest | s1 | goto_backpack_en | 7212.4 | 6987.8 | 40.59 | 29.10 | 7148 | 812 | 2210 | 62.2 | 2.5 |
| d1-omni:latest | s1 | goto_person_en | 7218.7 | 6987.8 | 43.07 | 25.35 | 7279 | 943 | 2252 | 61.8 | 2.3 |
| d1-omni:latest | s1 | move_forward_en | 7238.9 | 6987.8 | 44.41 | 28.27 | 7486 | 1150 | 2340 | 62.0 | 2.1 |
| d1-omni:latest | s1 | move_left_en | 7247.4 | 6987.8 | 43.30 | 36.67 | 7285 | 949 | 2307 | 61.8 | 2.2 |
| d1-omni:latest | s1 | nodes_en1 | 7155.1 | 6987.8 | 43.24 | 34.78 | 7259 | 923 | 2042 | 61.0 | 2.4 |
| d1-omni:latest | s1 | nodes_en2 | 7155.3 | 6987.8 | 43.18 | 26.08 | 7426 | 1090 | 2063 | 62.4 | 2.1 |
| d1-omni:latest | s1 | none_geo | 7193.8 | 6987.8 | 40.52 | 21.08 | 6988 | 652 | 1986 | 61.1 | 2.1 |
| d1-omni:latest | s1 | none_hello | 7212.3 | 6987.8 | 42.81 | 27.30 | 6932 | 596 | 1901 | 61.2 | 2.3 |
| d1-omni:latest | s1 | none_joke | 7203.6 | 6987.8 | 42.53 | 30.82 | 7220 | 884 | 2002 | 61.0 | 2.3 |
| d1-omni:latest | s1 | see_en | 7131.0 | 6987.8 | 44.33 | 34.32 | 7227 | 891 | 2264 | 61.4 | 2.5 |
| d1-omni:latest | s1 | services_en | 7144.0 | 6987.8 | 43.77 | 17.10 | 6798 | 462 | 1868 | 61.2 | 2.2 |
| d1-omni:latest | s1 | stop_en1 | 7200.9 | 6987.8 | 40.92 | 41.70 | 7580 | 1244 | 2116 | 60.9 | 2.8 |
| d1-omni:latest | s1 | stop_en2 | 7185.5 | 6987.8 | 43.10 | 26.47 | 7415 | 1079 | 2042 | 61.0 | 2.8 |
| d1-omni:latest | s1 | topics_en | 7264.1 | 6987.8 | 43.77 | 41.53 | 7504 | 1169 | 2022 | 62.1 | 2.4 |
| d1-omni:latest | s1 | version_en | 7214.8 | 6987.8 | 42.44 | 42.57 | 6559 | 223 | 1842 | 61.9 | 2.0 |
| d1-omni:latest | s1 | simple | 7003.5 | 2377.6 | 35.37 | 37.64 | 9993 | 2492 | 3784 | 74.4 | 2.4 |
| d1-omni:latest | s1 | medium | 6932.5 | 6883.3 | 37.75 | 35.73 | 7707 | 1480 | 2908 | 56.0 | 2.2 |
| d1-omni:latest | s1 | hard | 6973.0 | 6957.3 | 39.76 | 41.28 | 8025 | 1346 | 3214 | 57.4 | 2.5 |
| d1-omni:latest | s1 | actions_en | 7197.9 | 6987.8 | 41.98 | 23.30 | 7699 | 1363 | 2754 | 61.7 | 2.4 |
| d1-omni:latest | s1 | battery_en1 | 7150.6 | 6987.8 | 43.83 | 22.08 | 7579 | 1244 | 2799 | 62.2 | 3.2 |
| d1-omni:latest | s1 | battery_en2 | 7244.6 | 6987.8 | 43.56 | 28.82 | 7059 | 723 | 2571 | 62.2 | 3.3 |
| d1-omni:latest | s1 | goto_backpack_en | 7200.8 | 6987.8 | 43.10 | 41.17 | 7476 | 1140 | 2866 | 62.5 | 2.3 |
| d1-omni:latest | s1 | goto_person_en | 7232.3 | 6987.8 | 41.76 | 33.32 | 7372 | 1036 | 2849 | 62.0 | 2.5 |
| d1-omni:latest | s1 | move_forward_en | 7154.7 | 6987.8 | 44.36 | 27.18 | 7376 | 1040 | 2905 | 60.7 | 2.3 |
| d1-omni:latest | s1 | move_left_en | 7183.4 | 6987.8 | 44.54 | 30.63 | 7633 | 1298 | 3068 | 61.3 | 2.4 |
| d1-omni:latest | s1 | nodes_en1 | 7150.4 | 6987.8 | 44.71 | 23.00 | 7471 | 1135 | 2739 | 62.2 | 2.1 |
| d1-omni:latest | s1 | nodes_en2 | 7273.2 | 6987.8 | 43.61 | 17.30 | 6329 | -7 | 2331 | 61.0 | 2.3 |
| d1-omni:latest | s1 | none_geo | 7214.3 | 6987.8 | 41.02 | 31.42 | 7139 | 803 | 2598 | 61.2 | 2.5 |
| d1-omni:latest | s1 | none_hello | 7182.8 | 6987.8 | 43.49 | 46.57 | 8416 | 2080 | 3065 | 62.6 | 2.4 |
| d1-omni:latest | s1 | none_joke | 7195.9 | 6987.8 | 41.86 | 29.27 | 7496 | 1160 | 2745 | 61.9 | 2.3 |
| d1-omni:latest | s1 | see_en | 7232.8 | 6987.8 | 42.71 | 39.20 | 7825 | 1489 | 3195 | 62.1 | 2.3 |
| d1-omni:latest | s1 | services_en | 7146.8 | 6987.8 | 43.30 | 33.78 | 7522 | 1186 | 2732 | 62.4 | 2.7 |
| d1-omni:latest | s1 | stop_en1 | 7261.2 | 6987.8 | 42.24 | 34.30 | 6941 | 605 | 2505 | 62.5 | 3.0 |
| d1-omni:latest | s1 | stop_en2 | 7288.5 | 6987.8 | 45.35 | 28.83 | 6963 | 627 | 2508 | 62.1 | 3.0 |
| d1-omni:latest | s1 | topics_en | 7185.8 | 6987.8 | 43.49 | 26.83 | 6624 | 288 | 2451 | 61.7 | 2.5 |
| d1-omni:latest | s1 | version_en | 7144.1 | 6987.8 | 41.23 | 33.43 | 7536 | 1200 | 2778 | 62.1 | 2.1 |
| d1:3b | s1 | actions_en | 5642.2 | 3228.4 | 25.79 | 26.10 | 6361 | -73 | 6281 | 62.5 | 3.0 |
| d1:3b | s1 | battery_en1 | 5648.1 | 3228.4 | 24.62 | 16.24 | 5685 | -748 | 6079 | 61.8 | 3.9 |
| d1:3b | s1 | battery_en2 | 5644.2 | 3228.4 | 25.05 | 20.98 | 5403 | -1031 | 5892 | 62.9 | 3.7 |
| d1:3b | s1 | goto_backpack_en | 5643.7 | 3228.4 | 27.09 | 21.63 | 6149 | -285 | 7476 | 61.8 | 3.2 |
| d1:3b | s1 | goto_person_en | 5645.0 | 3228.4 | 27.90 | 35.90 | 7348 | 915 | 9323 | 62.2 | 3.2 |
| d1:3b | s1 | move_forward_en | 5649.7 | 3228.4 | 29.34 | 29.61 | 6535 | 101 | 8663 | 62.2 | 3.1 |
| d1:3b | s1 | move_left_en | 5647.2 | 3228.4 | 28.77 | 26.14 | 6463 | 29 | 8361 | 62.2 | 3.2 |
| d1:3b | s1 | nodes_en1 | 5641.8 | 3228.4 | 26.12 | 21.53 | 6207 | -226 | 6501 | 62.2 | 3.0 |
| d1:3b | s1 | nodes_en2 | 5644.1 | 3228.4 | 25.81 | 26.03 | 5866 | -568 | 6074 | 62.1 | 2.9 |
| d1:3b | s1 | none_geo | 5639.9 | 3228.4 | 25.17 | 24.37 | 5683 | -751 | 5903 | 62.0 | 3.0 |
| d1:3b | s1 | none_hello | 5647.5 | 3228.4 | 24.92 | 17.73 | 5743 | -690 | 5945 | 61.2 | 3.0 |
| d1:3b | s1 | none_joke | 5648.3 | 3228.4 | 25.50 | 29.65 | 6461 | 28 | 6628 | 62.0 | 3.0 |
| d1:3b | s1 | see_en | 5642.1 | 3228.4 | 26.24 | 22.99 | 5221 | -1212 | 5418 | 61.6 | 3.1 |
| d1:3b | s1 | services_en | 5644.6 | 3228.4 | 25.83 | 22.12 | 6008 | -426 | 6448 | 62.0 | 3.2 |
| d1:3b | s1 | stop_en1 | 5648.3 | 3228.4 | 25.42 | 14.13 | 5225 | -1208 | 5276 | 61.6 | 3.1 |
| d1:3b | s1 | stop_en2 | 5642.9 | 3228.4 | 24.03 | 13.68 | 5265 | -1169 | 5371 | 61.6 | 3.7 |
| d1:3b | s1 | topics_en | 5647.8 | 3228.4 | 25.48 | 26.54 | 6654 | 220 | 7081 | 62.4 | 3.1 |
| d1:3b | s1 | version_en | 5645.1 | 3228.4 | 24.81 | 17.10 | 5307 | -1127 | 5387 | 61.1 | 3.1 |
| d1:3b | s1 | actions_en | 5637.1 | 3228.4 | 31.52 | 22.96 | 6628 | 194 | 10336 | 62.5 | 3.5 |
| d1:3b | s1 | battery_en1 | 5653.2 | 3228.4 | 27.17 | 24.52 | 6474 | 41 | 9127 | 61.9 | 4.1 |
| d1:3b | s1 | battery_en2 | 5636.3 | 3228.4 | 30.00 | 23.47 | 6935 | 501 | 10909 | 62.4 | 4.0 |
| d1:3b | s1 | goto_backpack_en | 5654.8 | 3228.4 | 29.94 | 31.01 | 6855 | 421 | 10997 | 62.3 | 3.6 |
| d1:3b | s1 | goto_person_en | 5650.6 | 3228.4 | 32.23 | 18.38 | 7009 | 575 | 11948 | 62.8 | 3.6 |
| d1:3b | s1 | move_forward_en | 5705.6 | 3228.4 | 31.31 | 25.02 | 7055 | 621 | 41976 | 62.8 | 9.7 |
| d1:3b | s1 | move_left_en | 5646.8 | 3228.4 | 31.63 | 21.13 | 6802 | 369 | 11981 | 62.4 | 3.9 |
| d1:3b | s1 | nodes_en1 | 5640.4 | 3228.4 | 30.46 | 32.59 | 6880 | 446 | 10361 | 62.2 | 3.6 |
| d1:3b | s1 | nodes_en2 | 5637.7 | 3228.4 | 30.51 | 28.97 | 7963 | 1529 | 11897 | 62.9 | 3.6 |
| d1:3b | s1 | none_geo | 5644.6 | 3228.4 | 30.25 | 29.11 | 6713 | 279 | 10217 | 62.9 | 3.5 |
| d1:3b | s1 | none_hello | 5642.9 | 3228.4 | 30.58 | 32.12 | 7526 | 1092 | 11574 | 62.6 | 3.6 |
| d1:3b | s1 | none_joke | 5641.4 | 3228.4 | 29.41 | 32.34 | 7219 | 785 | 10687 | 61.9 | 3.6 |
| d1:3b | s1 | see_en | 5649.7 | 3228.4 | 32.54 | 32.43 | 7230 | 796 | 11436 | 62.9 | 3.4 |
| d1:3b | s1 | services_en | 5646.4 | 3228.4 | 30.88 | 22.08 | 6326 | -107 | 9449 | 61.7 | 3.5 |
| d1:3b | s1 | stop_en1 | 5639.7 | 3228.4 | 27.40 | 23.14 | 6434 | 1 | 9420 | 62.3 | 4.3 |
| d1:3b | s1 | stop_en2 | 5647.7 | 3228.4 | 29.11 | 21.78 | 6363 | -71 | 9681 | 62.9 | 3.8 |
| d1:3b | s1 | topics_en | 5645.7 | 3228.4 | 29.88 | 25.89 | 6612 | 178 | 9954 | 62.1 | 3.6 |
| d1:3b | s1 | version_en | 5642.7 | 3228.4 | 30.01 | 18.23 | 5967 | -467 | 8776 | 62.3 | 3.6 |
| d1:3b | s1 | actions_en | 5644.0 | 3228.4 | 38.37 | 45.50 | 8357 | 1923 | 24204 | 62.8 | 5.0 |
| d1:3b | s1 | battery_en1 | 5647.6 | 3228.4 | 37.10 | 33.89 | 8121 | 1687 | 24948 | 63.3 | 5.8 |
| d1:3b | s1 | battery_en2 | 5643.7 | 3228.4 | 34.76 | 26.80 | 7765 | 1331 | 21735 | 62.8 | 5.7 |
| d1:3b | s1 | goto_backpack_en | 5645.0 | 3228.4 | 38.62 | 27.33 | 8236 | 1802 | 24041 | 62.8 | 4.9 |
| d1:3b | s1 | goto_person_en | 5640.0 | 3228.4 | 41.68 | 33.27 | 9602 | 3169 | 31313 | 63.5 | 4.9 |
| d1:3b | s1 | move_forward_en | 5642.5 | 3228.4 | 40.77 | 51.31 | 9373 | 2940 | 30097 | 62.8 | 5.1 |
| d1:3b | s1 | move_left_en | 5638.9 | 3228.4 | 40.38 | 37.56 | 8915 | 2482 | 28588 | 63.4 | 5.2 |
| d1:3b | s1 | nodes_en1 | 5647.2 | 3228.4 | 40.88 | 42.68 | 8748 | 2314 | 26877 | 63.8 | 4.8 |
| d1:3b | s1 | nodes_en2 | 5647.0 | 3228.4 | 38.63 | 36.70 | 8384 | 1951 | 24538 | 63.8 | 5.0 |
| d1:3b | s1 | none_geo | 5643.4 | 3228.4 | 38.26 | 26.26 | 8140 | 1707 | 24472 | 63.3 | 5.1 |
| d1:3b | s1 | none_hello | 5641.2 | 3228.4 | 38.45 | 35.01 | 8099 | 1665 | 24229 | 62.8 | 5.1 |
| d1:3b | s1 | none_joke | 5645.4 | 3228.4 | 38.36 | 31.31 | 7413 | 980 | 21443 | 62.4 | 4.9 |
| d1:3b | s1 | see_en | 5652.2 | 3228.4 | 39.32 | 30.08 | 8089 | 1655 | 24195 | 63.3 | 5.0 |
| d1:3b | s1 | services_en | 5650.1 | 3228.4 | 39.21 | 42.33 | 8886 | 2453 | 26892 | 63.0 | 4.9 |
| d1:3b | s1 | stop_en1 | 5645.0 | 3228.4 | 38.58 | 36.14 | 8751 | 2317 | 25598 | 62.5 | 5.1 |
| d1:3b | s1 | stop_en2 | 5643.2 | 3228.4 | 37.31 | 34.34 | 8044 | 1611 | 23864 | 63.8 | 5.4 |
| d1:3b | s1 | topics_en | 5638.4 | 3228.4 | 39.68 | 38.77 | 8865 | 2432 | 26400 | 63.2 | 5.0 |
| d1:3b | s1 | version_en | 5641.4 | 3228.4 | 38.59 | 26.05 | 7850 | 1416 | 23696 | 62.8 | 5.2 |
| d1:3b | s1 | actions_en | 5644.8 | 3228.4 | 44.78 | 28.18 | 8900 | 2466 | 37761 | 63.3 | 6.2 |
| d1:3b | s1 | battery_en1 | 5649.7 | 3228.4 | 38.93 | 28.18 | 7810 | 1377 | 31191 | 63.2 | 7.2 |
| d1:3b | s1 | battery_en2 | 5642.3 | 3228.4 | 40.97 | 37.30 | 8509 | 2075 | 35633 | 62.9 | 7.1 |
| d1:3b | s1 | goto_backpack_en | 5647.1 | 3228.4 | 44.35 | 41.78 | 9003 | 2569 | 37733 | 63.2 | 6.2 |
| d1:3b | s1 | goto_person_en | 5638.9 | 3228.4 | 44.52 | 42.73 | 9668 | 3234 | 42566 | 63.7 | 6.4 |
| d1:3b | s1 | move_forward_en | 5649.7 | 3228.4 | 44.27 | 41.39 | 9361 | 2927 | 38853 | 63.0 | 6.0 |
| d1:3b | s1 | move_left_en | 5641.9 | 3228.4 | 44.26 | 41.55 | 8865 | 2431 | 38505 | 63.8 | 6.5 |
| d1:3b | s1 | nodes_en1 | 5650.0 | 3228.4 | 44.27 | 35.36 | 9537 | 3103 | 38319 | 63.4 | 6.0 |
| d1:3b | s1 | nodes_en2 | 5638.2 | 3228.4 | 43.75 | 44.73 | 9749 | 3315 | 40537 | 63.4 | 6.2 |
| d1:3b | s1 | none_geo | 5640.7 | 3228.4 | 46.15 | 31.54 | 8607 | 2174 | 36906 | 63.7 | 6.0 |
| d1:3b | s1 | none_hello | 5646.6 | 3228.4 | 44.12 | 43.12 | 9250 | 2817 | 37412 | 63.2 | 5.8 |
| d1:3b | s1 | none_joke | 5643.4 | 3228.4 | 44.59 | 42.91 | 8756 | 2322 | 37241 | 63.3 | 6.3 |
| d1:3b | s1 | see_en | 5641.0 | 3228.4 | 44.75 | 41.04 | 9546 | 3113 | 38977 | 63.6 | 6.0 |
| d1:3b | s1 | services_en | 5651.2 | 3228.4 | 42.87 | 33.81 | 9055 | 2622 | 36898 | 63.7 | 6.2 |
| d1:3b | s1 | stop_en1 | 5640.6 | 3228.4 | 42.01 | 41.62 | 8592 | 2158 | 35913 | 62.9 | 6.7 |
| d1:3b | s1 | stop_en2 | 5634.4 | 3228.4 | 41.22 | 35.50 | 8806 | 2372 | 36087 | 63.8 | 6.8 |
| d1:3b | s1 | topics_en | 5648.4 | 3228.4 | 43.38 | 41.30 | 8460 | 2027 | 35002 | 63.5 | 6.2 |
| d1:3b | s1 | version_en | 5647.3 | 3228.4 | 42.83 | 41.93 | 9216 | 2782 | 37364 | 63.5 | 6.2 |
| d1:latest | s1 | medium | 7315.9 | 2614.7 | 43.90 | 60.64 | 11957 | 1218 | 10572 | 72.3 | 3.7 |
| d1:latest | s1 | hard | 5718.0 | 2050.9 | 15.51 | 19.80 | 5518 | 1541 | 3054 | 69.7 | 2.5 |
| d1:latest | s1 | simple | 7242.7 | 2608.1 | 46.91 | 49.75 | 11027 | 194 | 10691 | 74.1 | 2.8 |
| d1:latest | s1 | simple | 7247.1 | 2608.1 | 47.78 | 44.30 | 11704 | 871 | 12303 | 73.7 | 3.0 |
| d1:latest | s1 | medium | 7322.6 | 2614.7 | 45.80 | 50.55 | 10203 | -536 | 10259 | 72.7 | 3.3 |
| d1:latest | s1 | hard | 5719.1 | 2050.9 | 15.17 | 18.25 | 6194 | 2216 | 3914 | 69.9 | 2.8 |
| d1:latest | s1 | simple | 7248.4 | 2608.1 | 52.12 | 55.48 | 12636 | 1803 | 23657 | 74.1 | 3.9 |
| d1:latest | s1 | medium | 7319.7 | 2614.7 | 51.02 | 59.89 | 12692 | 1952 | 22952 | 72.6 | 3.9 |
| d1:latest | s1 | hard | 5719.4 | 2050.9 | 16.10 | 39.27 | 8914 | 4936 | 7524 | 70.9 | 2.6 |
| d1:latest | s1 | simple | 7248.7 | 2608.1 | 56.70 | 61.80 | 14418 | 3586 | 53452 | 74.9 | 5.7 |
| d1:latest | s1 | medium | 7323.6 | 2614.7 | 56.86 | 64.33 | 13455 | 2716 | 50494 | 72.6 | 5.7 |
| d1:latest | s1 | hard | 5720.1 | 2050.9 | 15.59 | 39.92 | 9393 | 5415 | 14404 | 70.9 | 3.5 |
| d1:latest | s1 | simple | 7244.3 | 2608.1 | 59.76 | 61.85 | 13655 | 2822 | 71014 | 75.0 | 7.3 |
| d1:latest | s1 | medium | 7316.9 | 2614.7 | 58.98 | 56.78 | 13703 | 2964 | 68912 | 74.1 | 6.9 |
| d1:latest | s1 | hard | 5718.8 | 2050.9 | 15.26 | 47.25 | 10592 | 6614 | 20644 | 74.1 | 3.9 |
| granite4:350m | llm | medium | 5078.3 | 2110.6 | 41.33 | 47.59 | 7902 | 2563 | 7132 | 60.0 | 3.0 |
| granite4:350m | llm | hard | 5391.6 | 6725.4 | 44.30 | 45.50 | 8072 | 1903 | 9033 | 62.8 | 3.0 |
| granite4:350m | llm | simple | 5098.1 | 2132.9 | 39.27 | 40.10 | 8764 | 3071 | 6924 | 60.8 | 2.8 |
| granite4:350m | llm | actions_en | 5258.4 | 5912.3 | 47.27 | 29.05 | 7930 | 1943 | 6493 | 66.8 | 2.8 |
| granite4:350m | llm | battery_en1 | 5950.1 | 5912.3 | 48.08 | 37.63 | 8390 | 2403 | 6645 | 66.0 | 2.6 |
| granite4:350m | llm | battery_en2 | 5420.7 | 5912.3 | 46.93 | 39.37 | 8892 | 2905 | 7087 | 66.3 | 2.8 |
| granite4:350m | llm | goto_backpack_en | 5476.6 | 5912.3 | 48.37 | 41.92 | 8940 | 2953 | 10085 | 67.1 | 3.2 |
| granite4:350m | llm | goto_person_en | 5475.9 | 5912.3 | 51.78 | 45.02 | 9567 | 3580 | 10521 | 66.2 | 3.1 |
| granite4:350m | llm | move_forward_en | 5806.3 | 5912.3 | 51.23 | 39.90 | 9317 | 3329 | 10070 | 66.8 | 3.0 |
| granite4:350m | llm | move_left_en | 5603.0 | 5912.3 | 47.88 | 42.07 | 9189 | 3202 | 8602 | 66.0 | 3.0 |
| granite4:350m | llm | nodes_en1 | 5627.7 | 5912.3 | 45.74 | 30.77 | 8062 | 2075 | 6174 | 65.6 | 2.6 |
| granite4:350m | llm | nodes_en2 | 5763.7 | 5912.3 | 46.95 | 30.49 | 7985 | 1998 | 6143 | 65.7 | 3.7 |
| granite4:350m | llm | none_geo | 5898.2 | 5912.3 | 47.50 | 40.84 | 9315 | 3327 | 9036 | 65.7 | 3.0 |
| granite4:350m | llm | none_hello | 5377.2 | 5912.3 | 45.96 | 36.97 | 8511 | 2523 | 6613 | 66.6 | 4.2 |
| granite4:350m | llm | none_joke | 5619.4 | 5912.3 | 48.83 | 45.79 | 10043 | 4056 | 11145 | 66.1 | 2.9 |
| granite4:350m | llm | see_en | 5534.1 | 5912.3 | 47.47 | 30.13 | 7976 | 1988 | 6919 | 66.8 | 2.9 |
| granite4:350m | llm | services_en | 5512.6 | 5912.3 | 46.43 | 35.12 | 7346 | 1359 | 5705 | 65.9 | 2.7 |
| granite4:350m | llm | stop_en1 | 5184.9 | 5912.3 | 47.78 | 36.37 | 7668 | 1680 | 5874 | 66.0 | 2.7 |
| granite4:350m | llm | stop_en2 | 5866.4 | 5912.3 | 46.37 | 31.20 | 8566 | 2578 | 8197 | 66.7 | 3.8 |
| granite4:350m | llm | topics_en | 5781.1 | 5912.3 | 47.09 | 32.21 | 7973 | 1986 | 6562 | 66.1 | 32.6 |
| granite4:350m | llm | version_en | 5407.1 | 5912.3 | 46.14 | 39.22 | 8596 | 2608 | 6924 | 66.2 | 2.8 |
| granite4:350m | llm | simple | 5309.1 | 2132.9 | 39.68 | 49.93 | 9155 | 3461 | 7488 | 61.0 | 2.7 |
| granite4:350m | llm | medium | 5302.2 | 2110.6 | 41.42 | 53.68 | 9342 | 4004 | 9507 | 61.0 | 2.7 |
| granite4:350m | llm | hard | 5245.9 | 6725.4 | 45.60 | 52.27 | 9239 | 3070 | 13003 | 63.0 | 3.3 |
| granite4:350m | llm | simple | 5388.5 | 2132.9 | 38.71 | 36.72 | 8951 | 3257 | 8598 | 61.1 | 2.9 |
| granite4:350m | llm | medium | 5367.0 | 2110.6 | 42.54 | 54.61 | 9026 | 3688 | 10314 | 60.9 | 3.1 |
| granite4:350m | llm | hard | 5383.6 | 6725.4 | 43.76 | 44.75 | 9458 | 3289 | 11018 | 63.2 | 2.9 |
| granite4:350m | llm | actions_en | 5491.6 | 5912.3 | 49.74 | 42.57 | 9774 | 3786 | 9954 | 66.7 | 2.8 |
| granite4:350m | llm | battery_en1 | 5716.5 | 5912.3 | 48.01 | 40.51 | 8691 | 2704 | 8525 | 65.8 | 4.2 |
| granite4:350m | llm | battery_en2 | 5668.8 | 5912.3 | 48.65 | 38.03 | 8825 | 2838 | 8536 | 66.7 | 2.8 |
| granite4:350m | llm | goto_backpack_en | 5644.5 | 5912.3 | 49.67 | 44.33 | 9560 | 3573 | 10592 | 65.6 | 3.0 |
| granite4:350m | llm | goto_person_en | 5679.4 | 5912.3 | 47.96 | 39.10 | 9738 | 3751 | 10711 | 66.7 | 2.9 |
| granite4:350m | llm | move_forward_en | 5812.2 | 5912.3 | 46.31 | 48.61 | 8930 | 2942 | 10973 | 66.8 | 4.4 |
| granite4:350m | llm | move_left_en | 5844.9 | 5912.3 | 49.39 | 38.33 | 9424 | 3437 | 10718 | 67.1 | 3.1 |
| granite4:350m | llm | nodes_en1 | 5639.0 | 5912.3 | 47.43 | 36.11 | 8537 | 2549 | 8064 | 66.4 | 4.4 |
| granite4:350m | llm | nodes_en2 | 5738.8 | 5912.3 | 47.83 | 40.52 | 9072 | 3084 | 8480 | 66.8 | 4.4 |
| granite4:350m | llm | none_geo | 5635.6 | 5912.3 | 48.68 | 40.76 | 9435 | 3448 | 10581 | 66.2 | 3.2 |
| granite4:350m | llm | none_hello | 5458.7 | 5912.3 | 49.97 | 32.32 | 9359 | 3371 | 9046 | 67.0 | 3.1 |
| granite4:350m | llm | none_joke | 5645.0 | 5912.3 | 47.91 | 38.43 | 9003 | 3016 | 9337 | 66.4 | 4.0 |
| granite4:350m | llm | see_en | 5250.2 | 5912.3 | 47.82 | 50.82 | 9272 | 3284 | 11146 | 67.1 | 3.0 |
| granite4:350m | llm | services_en | 5839.2 | 5912.3 | 47.59 | 39.65 | 9787 | 3799 | 8850 | 66.1 | 2.8 |
| granite4:350m | llm | stop_en1 | 5600.1 | 5912.3 | 47.43 | 32.77 | 8640 | 2653 | 7974 | 66.6 | 3.0 |
| granite4:350m | llm | stop_en2 | 5553.9 | 5912.3 | 48.68 | 37.98 | 9469 | 3482 | 18670 | 67.0 | 4.1 |
| granite4:350m | llm | topics_en | 5742.8 | 5912.3 | 47.18 | 40.20 | 9529 | 3542 | 9337 | 66.5 | 4.4 |
| granite4:350m | llm | version_en | 5812.0 | 5912.3 | 45.23 | 37.89 | 8616 | 2629 | 8410 | 67.2 | 4.3 |
| granite4:350m | llm | simple | 5381.5 | 2132.9 | 38.24 | 51.95 | 9218 | 3524 | 12557 | 61.2 | 3.4 |
| granite4:350m | llm | medium | 5374.8 | 2110.6 | 40.74 | 53.35 | 9463 | 4124 | 13886 | 61.1 | 4.0 |
| granite4:350m | llm | hard | 5655.8 | 6725.4 | 43.38 | 52.88 | 10538 | 4369 | 18797 | 63.2 | 3.9 |
| granite4:350m | llm | actions_en | 5478.8 | 5912.3 | 46.46 | 42.77 | 9043 | 3055 | 12316 | 66.6 | 4.9 |
| granite4:350m | llm | battery_en1 | 5207.9 | 5912.3 | 46.33 | 42.44 | 10157 | 4169 | 13815 | 67.3 | 3.4 |
| granite4:350m | llm | battery_en2 | 5896.0 | 5912.3 | 44.67 | 42.78 | 10063 | 4076 | 13938 | 67.1 | 4.3 |
| granite4:350m | llm | goto_backpack_en | 5626.2 | 5912.3 | 47.95 | 46.27 | 10447 | 4459 | 16518 | 67.3 | 4.9 |
| granite4:350m | llm | goto_person_en | 5600.6 | 5912.3 | 48.64 | 45.67 | 10361 | 4374 | 18359 | 68.0 | 4.5 |
| granite4:350m | llm | move_forward_en | 5692.0 | 5912.3 | 49.97 | 47.32 | 10788 | 4801 | 17967 | 67.3 | 4.4 |
| granite4:350m | llm | move_left_en | 5774.1 | 5912.3 | 48.38 | 46.41 | 10472 | 4484 | 17216 | 67.1 | 4.4 |
| granite4:350m | llm | nodes_en1 | 5513.4 | 5912.3 | 47.04 | 35.20 | 9307 | 3319 | 12927 | 66.4 | 4.8 |
| granite4:350m | llm | nodes_en2 | 5847.5 | 5912.3 | 45.37 | 46.59 | 10729 | 4742 | 14175 | 66.6 | 3.4 |
| granite4:350m | llm | none_geo | 5800.9 | 5912.3 | 47.42 | 47.46 | 10318 | 4331 | 16367 | 67.0 | 4.3 |
| granite4:350m | llm | none_hello | 5291.7 | 5912.3 | 48.15 | 48.08 | 9845 | 3857 | 13277 | 66.9 | 4.4 |
| granite4:350m | llm | none_joke | 5626.3 | 5912.3 | 49.53 | 42.65 | 10031 | 4043 | 15324 | 67.4 | 4.5 |
| granite4:350m | llm | see_en | 5778.9 | 5912.3 | 47.41 | 55.74 | 11529 | 5542 | 17456 | 67.6 | 3.5 |
| granite4:350m | llm | services_en | 5638.9 | 5912.3 | 46.50 | 42.15 | 9726 | 3739 | 13129 | 67.3 | 4.7 |
| granite4:350m | llm | stop_en1 | 5757.5 | 5912.3 | 47.19 | 43.09 | 10369 | 4382 | 13281 | 66.5 | 3.2 |
| granite4:350m | llm | stop_en2 | 5816.5 | 5912.3 | 46.77 | 41.24 | 9616 | 3629 | 13000 | 66.4 | 3.4 |
| granite4:350m | llm | topics_en | 6086.4 | 5912.3 | 46.91 | 38.98 | 9614 | 3626 | 12799 | 67.3 | 3.5 |
| granite4:350m | llm | version_en | 5572.6 | 5912.3 | 47.49 | 46.76 | 10034 | 4046 | 13373 | 67.2 | 3.3 |
| granite4:350m | llm | simple | 5139.2 | 2132.9 | 38.75 | 55.05 | 10781 | 5088 | 18226 | 62.3 | 3.8 |
| granite4:350m | llm | medium | 5142.9 | 2110.6 | 41.17 | 53.40 | 10489 | 5151 | 18231 | 60.9 | 3.7 |
| granite4:350m | llm | hard | 5031.2 | 6725.4 | 42.60 | 52.47 | 10585 | 4416 | 22610 | 63.5 | 5.6 |
| granite4:350m | llm | actions_en | 5660.8 | 5912.3 | 45.60 | 47.03 | 10905 | 4918 | 19219 | 67.6 | 3.8 |
| granite4:350m | llm | battery_en1 | 5905.4 | 5912.3 | 46.95 | 42.90 | 11316 | 5329 | 18808 | 67.5 | 3.8 |
| granite4:350m | llm | battery_en2 | 6080.5 | 5912.3 | 47.99 | 44.52 | 10976 | 4989 | 18241 | 67.5 | 3.8 |
| granite4:350m | llm | goto_backpack_en | 5757.9 | 5912.3 | 49.43 | 49.61 | 10981 | 4993 | 19743 | 67.2 | 3.9 |
| granite4:350m | llm | goto_person_en | 5431.9 | 5912.3 | 48.37 | 57.52 | 11331 | 5343 | 22832 | 67.9 | 4.0 |
| granite4:350m | llm | move_forward_en | 5696.0 | 5912.3 | 48.80 | 47.83 | 11480 | 5493 | 22299 | 66.5 | 4.8 |
| granite4:350m | llm | move_left_en | 5296.4 | 5912.3 | 47.76 | 46.66 | 10024 | 4037 | 18867 | 66.8 | 4.7 |
| granite4:350m | llm | nodes_en1 | 5501.4 | 5912.3 | 46.82 | 50.14 | 10885 | 4898 | 17564 | 67.2 | 3.4 |
| granite4:350m | llm | nodes_en2 | 5666.2 | 5912.3 | 46.81 | 43.83 | 9892 | 3904 | 15911 | 68.0 | 4.5 |
| granite4:350m | llm | none_geo | 5848.7 | 5912.3 | 46.91 | 50.04 | 10939 | 4951 | 19774 | 67.4 | 5.0 |
| granite4:350m | llm | none_hello | 5666.6 | 5912.3 | 46.98 | 45.27 | 10011 | 4023 | 17498 | 66.7 | 6.6 |
| granite4:350m | llm | none_joke | 5876.1 | 5912.3 | 46.03 | 49.70 | 11222 | 5235 | 21068 | 66.6 | 4.5 |
| granite4:350m | llm | see_en | 5621.5 | 5912.3 | 48.73 | 54.81 | 11119 | 5132 | 20056 | 67.6 | 3.9 |
| granite4:350m | llm | services_en | 5367.0 | 5912.3 | 44.51 | 48.77 | 10390 | 4402 | 16898 | 67.5 | 5.1 |
| granite4:350m | llm | stop_en1 | 5329.1 | 5912.3 | 48.40 | 51.77 | 11083 | 5096 | 17360 | 68.0 | 3.5 |
| granite4:350m | llm | stop_en2 | 5739.2 | 5912.3 | 47.80 | 45.91 | 10620 | 4633 | 17069 | 67.2 | 3.7 |
| granite4:350m | llm | topics_en | 5451.8 | 5912.3 | 47.17 | 48.87 | 10944 | 4956 | 17450 | 67.3 | 3.5 |
| granite4:350m | llm | version_en | 5160.2 | 5912.3 | 45.66 | 44.65 | 9397 | 3410 | 15900 | 66.6 | 6.3 |
| granite4:3b | llm | medium | 5945.3 | 2883.7 | 39.82 | 55.85 | 11041 | 5082 | 51646 | 73.9 | 12.9 |
| granite4:3b | llm | hard | 6008.7 | 3066.0 | 40.88 | 53.89 | 9161 | 2611 | 31182 | 72.3 | 15.2 |
| granite4:3b | llm | simple | 5913.4 | 3928.0 | 24.08 | 48.31 | 9986 | 4230 | 24062 | 69.8 | 4.4 |
| granite4:3b | llm | actions_en | 5899.1 | 3157.7 | 25.58 | 35.10 | 8746 | 2303 | 26965 | 69.2 | 11.9 |
| granite4:3b | llm | battery_en1 | 6243.2 | 3157.7 | 27.36 | 42.60 | 9423 | 2981 | 30878 | 70.3 | 11.7 |
| granite4:3b | llm | battery_en2 | 6363.7 | 3157.7 | 26.84 | 42.01 | 9535 | 3093 | 35493 | 71.2 | 9.4 |
| granite4:3b | llm | goto_backpack_en | 6100.1 | 3157.7 | 27.91 | 43.76 | 9401 | 2959 | 32164 | 72.4 | 11.7 |
| granite4:3b | llm | goto_person_en | 6161.7 | 3157.7 | 27.32 | 37.06 | 8987 | 2544 | 34689 | 70.4 | 12.5 |
| granite4:3b | llm | move_forward_en | 5929.5 | 3157.7 | 26.82 | 47.05 | 9787 | 3345 | 33187 | 68.7 | 8.6 |
| granite4:3b | llm | move_left_en | 6325.6 | 3157.7 | 27.51 | 45.79 | 9582 | 3139 | 27685 | 69.6 | 5.3 |
| granite4:3b | llm | nodes_en1 | 6088.1 | 3157.7 | 25.72 | 36.19 | 8603 | 2161 | 23236 | 68.2 | 11.4 |
| granite4:3b | llm | nodes_en2 | 6269.7 | 3157.7 | 23.97 | 36.13 | 8226 | 1783 | 24993 | 69.2 | 6.8 |
| granite4:3b | llm | none_geo | 6180.1 | 3157.7 | 24.46 | 44.68 | 9014 | 2572 | 20004 | 70.0 | 6.8 |
| granite4:3b | llm | none_hello | 5953.2 | 3157.7 | 26.82 | 27.29 | 7348 | 906 | 23706 | 72.4 | 13.2 |
| granite4:3b | llm | none_joke | 5961.1 | 3157.7 | 25.82 | 34.66 | 8694 | 2251 | 33739 | 70.1 | 12.4 |
| granite4:3b | llm | see_en | 6137.7 | 3157.7 | 27.12 | 36.20 | 8985 | 2543 | 42872 | 69.4 | 10.6 |
| granite4:3b | llm | services_en | 5904.6 | 3157.7 | 29.42 | 40.31 | 8654 | 2212 | 26797 | 67.8 | 14.0 |
| granite4:3b | llm | stop_en1 | 6061.9 | 3157.7 | 30.20 | 49.86 | 10362 | 3920 | 34796 | 71.8 | 14.0 |
| granite4:3b | llm | stop_en2 | 6134.3 | 3157.7 | 27.70 | 48.66 | 9240 | 2797 | 28193 | 68.5 | 11.4 |
| granite4:3b | llm | topics_en | 6389.9 | 3157.7 | 29.96 | 41.94 | 9682 | 3240 | 44057 | 68.1 | 8.2 |
| granite4:3b | llm | version_en | 6255.6 | 3157.7 | 28.78 | 55.05 | 10582 | 4139 | 29629 | 71.0 | 7.8 |
| granite4:3b | llm | simple | 5583.0 | 3928.0 | 22.43 | 43.47 | 9438 | 3682 | 27546 | 69.5 | 8.0 |
| granite4:3b | llm | medium | 6215.0 | 2883.7 | 39.97 | 69.17 | 13329 | 7371 | 59029 | 74.4 | 9.0 |
| granite4:3b | llm | hard | 6270.4 | 3066.0 | 41.41 | 60.67 | 12016 | 5466 | 41929 | 73.5 | 8.3 |
| granite4:3b | llm | simple | 5511.5 | 3928.0 | 21.44 | 56.70 | 10521 | 4765 | 39873 | 70.0 | 8.6 |
| granite4:3b | llm | medium | 6414.9 | 2883.7 | 39.33 | 68.10 | 12723 | 6764 | 79170 | 74.5 | 8.7 |
| granite4:3b | llm | hard | 6342.3 | 3066.0 | 41.07 | 64.41 | 11634 | 5084 | 52777 | 72.5 | 9.7 |
| granite4:3b | llm | actions_en | 6206.7 | 3157.7 | 22.02 | 48.54 | 9895 | 3452 | 38140 | 68.5 | 9.0 |
| granite4:3b | llm | battery_en1 | 6566.5 | 3157.7 | 29.60 | 57.04 | 11176 | 4734 | 45445 | 67.7 | 6.5 |
| granite4:3b | llm | battery_en2 | 6270.8 | 3157.7 | 22.04 | 42.10 | 9507 | 3065 | 41278 | 69.1 | 7.6 |
| granite4:3b | llm | goto_backpack_en | 6333.2 | 3157.7 | 28.44 | 47.26 | 10193 | 3751 | 46771 | 71.3 | 12.5 |
| granite4:3b | llm | goto_person_en | 6104.1 | 3157.7 | 25.46 | 43.89 | 9712 | 3269 | 45202 | 72.9 | 12.6 |
| granite4:3b | llm | move_forward_en | 6321.5 | 3157.7 | 33.32 | 48.98 | 10505 | 4063 | 48009 | 69.9 | 9.9 |
| granite4:3b | llm | move_left_en | 6353.9 | 3157.7 | 26.56 | 53.75 | 10983 | 4540 | 40620 | 71.6 | 8.4 |
| granite4:3b | llm | nodes_en1 | 6033.0 | 3157.7 | 23.38 | 32.89 | 8270 | 1827 | 35933 | 69.5 | 11.1 |
| granite4:3b | llm | nodes_en2 | 5983.0 | 3157.7 | 23.85 | 38.25 | 8984 | 2542 | 39546 | 69.4 | 15.4 |
| granite4:3b | llm | none_geo | 6158.4 | 3157.7 | 25.81 | 45.35 | 9737 | 3295 | 32709 | 73.2 | 11.1 |
| granite4:3b | llm | none_hello | 6294.9 | 3157.7 | 27.62 | 51.34 | 10718 | 4275 | 39351 | 72.0 | 8.5 |
| granite4:3b | llm | none_joke | 6074.9 | 3157.7 | 23.96 | 35.37 | 8420 | 1978 | 46619 | 68.5 | 14.2 |
| granite4:3b | llm | see_en | 6232.8 | 3157.7 | 31.64 | 54.92 | 11074 | 4631 | 55153 | 72.9 | 10.3 |
| granite4:3b | llm | services_en | 6120.4 | 3157.7 | 25.75 | 37.15 | 8517 | 2074 | 37857 | 69.2 | 12.7 |
| granite4:3b | llm | stop_en1 | 6375.6 | 3157.7 | 23.63 | 50.85 | 9891 | 3449 | 37272 | 69.8 | 9.0 |
| granite4:3b | llm | stop_en2 | 6104.0 | 3157.7 | 25.53 | 39.98 | 9118 | 2675 | 37068 | 71.6 | 11.7 |
| granite4:3b | llm | topics_en | 6186.2 | 3157.7 | 29.33 | 60.47 | 11511 | 5069 | 41694 | 72.3 | 5.9 |
| granite4:3b | llm | version_en | 6217.9 | 3157.7 | 26.67 | 36.36 | 8696 | 2254 | 70271 | 72.5 | 13.6 |
| granite4:3b | llm | simple | 5878.6 | 3928.0 | 19.80 | 60.97 | 11474 | 5718 | 74171 | 70.3 | 8.6 |
| granite4:3b | llm | medium | 6041.3 | 2883.7 | 38.76 | 75.49 | 13545 | 7586 | 180807 | 74.9 | 15.9 |
| granite4:3b | llm | hard | 6171.4 | 3066.0 | 39.75 | 69.00 | 13143 | 6593 | 103566 | 73.9 | 12.4 |
| granite4:3b | llm | actions_en | 6401.2 | 3157.7 | 26.89 | 48.58 | 10227 | 3785 | 85598 | 72.5 | 12.2 |
| granite4:3b | llm | battery_en1 | 6503.8 | 3157.7 | 26.19 | 49.94 | 10896 | 4454 | 84877 | 71.7 | 9.3 |
| granite4:3b | llm | battery_en2 | 6219.2 | 3157.7 | 26.93 | 58.60 | 11233 | 4791 | 75861 | 69.0 | 8.7 |
| granite4:3b | llm | goto_backpack_en | 5780.6 | 3157.7 | 23.72 | 58.92 | 11291 | 4849 | 78622 | 70.4 | 14.4 |
| granite4:3b | llm | goto_person_en | 6276.9 | 3157.7 | 28.61 | 58.61 | 11792 | 5349 | 98147 | 73.2 | 11.2 |
| granite4:3b | llm | move_forward_en | 6135.3 | 3157.7 | 22.59 | 65.45 | 12397 | 5955 | 80246 | 72.2 | 11.3 |
| granite4:3b | llm | move_left_en | 5875.6 | 3157.7 | 24.04 | 48.06 | 9924 | 3482 | 74476 | 71.4 | 14.9 |
| granite4:3b | llm | nodes_en1 | 6253.7 | 3157.7 | 28.14 | 56.04 | 10837 | 4394 | 74847 | 72.7 | 14.6 |
| granite4:3b | llm | nodes_en2 | 6295.0 | 3157.7 | 27.86 | 52.75 | 10623 | 4181 | 80582 | 72.8 | 12.0 |
| granite4:3b | llm | none_geo | 6050.0 | 3157.7 | 24.92 | 57.88 | 11583 | 5141 | 72904 | 72.8 | 11.4 |
| granite4:3b | llm | none_hello | 6264.1 | 3157.7 | 24.44 | 66.29 | 12108 | 5665 | 75509 | 70.3 | 11.1 |
| granite4:3b | llm | none_joke | 6354.9 | 3157.7 | 24.70 | 60.34 | 11479 | 5037 | 85153 | 71.1 | 12.1 |
| granite4:3b | llm | see_en | 6047.8 | 3157.7 | 31.30 | 77.68 | 14203 | 7761 | 103148 | 71.4 | 9.0 |
| granite4:3b | llm | services_en | 6105.2 | 3157.7 | 28.03 | 56.97 | 11005 | 4563 | 80583 | 69.7 | 11.9 |
| granite4:3b | llm | stop_en1 | 6074.5 | 3157.7 | 23.85 | 55.43 | 10798 | 4355 | 75386 | 70.4 | 14.4 |
| granite4:3b | llm | stop_en2 | 6388.2 | 3157.7 | 26.73 | 69.81 | 12422 | 5980 | 75935 | 71.9 | 8.2 |
| granite4:3b | llm | topics_en | 5938.1 | 3157.7 | 22.63 | 65.84 | 12459 | 6017 | 93324 | 71.7 | 10.7 |
| granite4:3b | llm | version_en | 6227.3 | 3157.7 | 25.43 | 52.19 | 10900 | 4457 | 76052 | 73.2 | 11.8 |
| granite4:3b | llm | simple | 5826.5 | 3928.0 | 21.46 | 67.81 | 11950 | 6195 | 108983 | 70.6 | 9.5 |
| granite4:3b | llm | medium | 6104.1 | 2883.7 | 38.85 | 75.53 | 14588 | 8630 | 240820 | 75.2 | 19.2 |
| granite4:3b | llm | hard | 6261.9 | 3066.0 | 38.83 | 79.28 | 14111 | 7561 | 133555 | 72.6 | 11.0 |
| granite4:3b | llm | actions_en | 6179.5 | 3157.7 | 24.99 | 67.82 | 12381 | 5939 | 107514 | 72.2 | 13.4 |
| granite4:3b | llm | battery_en1 | 5710.4 | 3157.7 | 27.25 | 48.17 | 9573 | 3131 | 112610 | 71.1 | 22.8 |
| granite4:3b | llm | battery_en2 | 6063.3 | 3157.7 | 21.89 | 74.17 | 13512 | 7069 | 107795 | 71.2 | 10.1 |
| granite4:3b | llm | goto_backpack_en | 6014.2 | 3157.7 | 24.29 | 59.09 | 11613 | 5171 | 115202 | 70.4 | 16.4 |
| granite4:3b | llm | goto_person_en | 6063.9 | 3157.7 | 23.11 | 56.65 | 11251 | 4808 | 112730 | 68.6 | 16.8 |
| granite4:3b | llm | move_forward_en | 6288.4 | 3157.7 | 26.31 | 73.86 | 12982 | 6540 | 116558 | 70.2 | 13.5 |
| granite4:3b | llm | move_left_en | 5784.6 | 3157.7 | 25.51 | 40.66 | 9280 | 2838 | 112409 | 70.0 | 25.6 |
| granite4:3b | llm | nodes_en1 | 6372.8 | 3157.7 | 28.45 | 78.38 | 14182 | 7740 | 114802 | 70.6 | 10.1 |
| granite4:3b | llm | nodes_en2 | 6026.7 | 3157.7 | 21.99 | 46.92 | 10100 | 3658 | 108563 | 70.0 | 45.2 |
| granite4:3b | llm | none_geo | 6267.7 | 3157.7 | 23.35 | 72.13 | 12712 | 6270 | 114509 | 69.6 | 12.4 |
| granite4:3b | llm | none_hello | 6229.0 | 3157.7 | 24.58 | 45.09 | 9586 | 3144 | 107399 | 71.6 | 16.8 |
| granite4:3b | llm | none_joke | 6262.7 | 3157.7 | 25.32 | 49.67 | 10411 | 3969 | 119643 | 70.3 | 14.5 |
| granite4:3b | llm | see_en | 6152.5 | 3157.7 | 23.25 | 55.09 | 11435 | 4992 | 126069 | 70.2 | 14.2 |
| granite4:3b | llm | services_en | 6172.3 | 3157.7 | 28.05 | 69.86 | 12809 | 6367 | 112232 | 72.8 | 10.2 |
| granite4:3b | llm | stop_en1 | 5469.6 | 3157.7 | 21.06 | 50.15 | 10716 | 4273 | 138936 | 71.4 | 19.5 |
| granite4:3b | llm | stop_en2 | 6082.9 | 3157.7 | 20.06 | 68.24 | 12497 | 6055 | 102749 | 71.4 | 9.8 |
| granite4:3b | llm | topics_en | 5798.7 | 3157.7 | 24.26 | 50.04 | 10275 | 3833 | 107494 | 69.4 | 24.9 |
| granite4:3b | llm | version_en | 6415.7 | 3157.7 | 28.81 | 54.35 | 11017 | 4574 | 114545 | 72.7 | 13.8 |
| lfm2.5-thinking:1.2b-bf16 | llm | medium | 6291.6 | 6390.2 | 47.47 | 87.12 | 15743 | 9966 | 509411 | 72.2 | 31.3 |
| lfm2.5-thinking:1.2b-bf16 | llm | hard | 6394.4 | 5884.7 | 50.07 | 91.93 | 18186 | 12573 | 591487 | 73.0 | 33.9 |
| lfm2.5-thinking:1.2b-bf16 | llm | simple | 6119.4 | 2733.9 | 50.03 | 92.57 | 17647 | 12507 | 865838 | 76.3 | 77.4 |
| lfm2.5-thinking:1.2b-bf16 | llm | actions_en | 6517.5 | 3519.9 | 52.37 | 61.84 | 14969 | 8523 | 624499 | 74.0 | 38.0 |
| lfm2.5-thinking:1.2b-bf16 | llm | battery_en1 | 5847.6 | 3519.9 | 48.51 | 74.69 | 18001 | 11555 | 123694 | 75.1 | 9.0 |
| lfm2.5-thinking:1.2b-bf16 | llm | battery_en2 | 6462.3 | 3519.9 | 57.01 | 86.48 | 18427 | 11981 | 168015 | 76.0 | 10.0 |
| lfm2.5-thinking:1.2b-bf16 | llm | goto_backpack_en | 6255.4 | 3519.9 | 61.34 | 88.09 | 20012 | 13566 | 271338 | 76.1 | 15.5 |
| lfm2.5-thinking:1.2b-bf16 | llm | goto_person_en | 6450.7 | 3519.9 | 58.72 | 79.49 | 16742 | 10296 | 212375 | 76.3 | 14.5 |
| lfm2.5-thinking:1.2b-bf16 | llm | move_forward_en | 6840.8 | 3519.9 | 63.81 | 90.68 | 20740 | 14293 | 482962 | 77.5 | 24.5 |
| lfm2.5-thinking:1.2b-bf16 | llm | move_left_en | 6387.2 | 3519.9 | 60.55 | 90.30 | 20184 | 13738 | 454795 | 76.0 | 23.5 |
| lfm2.5-thinking:1.2b-bf16 | llm | nodes_en1 | 6237.7 | 3519.9 | 54.80 | 70.63 | 16069 | 9623 | 81804 | 75.8 | 7.5 |
| lfm2.5-thinking:1.2b-bf16 | llm | nodes_en2 | 6317.8 | 3519.9 | 52.75 | 53.74 | 14825 | 8379 | 92230 | 76.3 | 5.0 |
| lfm2.5-thinking:1.2b-bf16 | llm | none_geo | 6923.0 | 3519.9 | 61.03 | 84.18 | 18761 | 12315 | 271754 | 77.0 | 16.5 |
| lfm2.5-thinking:1.2b-bf16 | llm | none_hello | 7303.7 | 3519.9 | 53.35 | 73.86 | 16550 | 10104 | 88840 | 73.2 | 7.0 |
| lfm2.5-thinking:1.2b-bf16 | llm | none_joke | 5987.6 | 3519.9 | 57.72 | 87.88 | 18490 | 12044 | 206331 | 72.8 | 13.0 |
| lfm2.5-thinking:1.2b-bf16 | llm | see_en | 6779.6 | 3519.9 | 58.62 | 88.61 | 19709 | 13263 | 391336 | 77.0 | 21.0 |
| lfm2.5-thinking:1.2b-bf16 | llm | services_en | 6247.1 | 3519.9 | 52.59 | 67.92 | 15111 | 8665 | 85941 | 74.9 | 7.5 |
| lfm2.5-thinking:1.2b-bf16 | llm | stop_en1 | 6519.1 | 3519.9 | 54.97 | 79.94 | 17757 | 11311 | 111018 | 75.9 | 8.0 |
| lfm2.5-thinking:1.2b-bf16 | llm | stop_en2 | 6395.5 | 3519.9 | 57.87 | 85.72 | 19034 | 12588 | 238784 | 75.8 | 14.5 |
| lfm2.5-thinking:1.2b-bf16 | llm | topics_en | 5824.7 | 3519.9 | 53.72 | 67.27 | 16545 | 10099 | 620431 | 71.8 | 51.0 |
| lfm2.5-thinking:1.2b-bf16 | llm | version_en | 6497.6 | 3519.9 | 58.24 | 85.65 | 19115 | 12668 | 278824 | 74.1 | 17.0 |
| lfm2.5-thinking:1.2b-bf16 | llm | simple | 6164.8 | 2733.9 | 48.87 | 90.70 | 16855 | 11715 | 482399 | 75.0 | 29.8 |
| lfm2.5-thinking:1.2b-bf16 | llm | medium | 6314.9 | 6390.2 | 46.94 | 85.26 | 15471 | 9694 | 346093 | 71.8 | 21.5 |
| lfm2.5-thinking:1.2b-bf16 | llm | hard | 6300.6 | 5884.7 | 48.58 | 89.31 | 16917 | 11304 | 394918 | 73.3 | 24.4 |
| lfm2.5-thinking:1.2b-bf16 | llm | simple | 6215.6 | 2733.9 | 47.10 | 86.94 | 16389 | 11249 | 167982 | 74.9 | 11.5 |
| lfm2.5-thinking:1.2b-bf16 | llm | medium | 6299.5 | 6390.2 | 48.77 | 91.05 | 17410 | 11633 | 297325 | 71.4 | 18.5 |
| lfm2.5-thinking:1.2b-bf16 | llm | hard | 6354.7 | 5884.7 | 47.88 | 89.27 | 16621 | 11007 | 264635 | 73.0 | 17.9 |
| lfm2.5-thinking:1.2b-bf16 | llm | actions_en | 6874.2 | 3519.9 | 56.48 | 78.49 | 18836 | 12390 | 135550 | 76.8 | 9.0 |
| lfm2.5-thinking:1.2b-bf16 | llm | battery_en1 | 5748.4 | 3519.9 | 57.72 | 76.40 | 16741 | 10295 | 130511 | 73.7 | 10.0 |
| lfm2.5-thinking:1.2b-bf16 | llm | battery_en2 | 6387.8 | 3519.9 | 56.98 | 70.85 | 16263 | 9817 | 131473 | 75.9 | 10.0 |
| lfm2.5-thinking:1.2b-bf16 | llm | goto_backpack_en | 6791.4 | 3519.9 | 58.74 | 88.08 | 19241 | 12795 | 244390 | 75.9 | 14.5 |
| lfm2.5-thinking:1.2b-bf16 | llm | goto_person_en | 5903.6 | 3519.9 | 59.70 | 80.84 | 16634 | 10188 | 148182 | 76.1 | 10.5 |
| lfm2.5-thinking:1.2b-bf16 | llm | move_forward_en | 6522.6 | 3519.9 | 58.11 | 86.56 | 19639 | 13193 | 434477 | 74.5 | 24.0 |
| lfm2.5-thinking:1.2b-bf16 | llm | move_left_en | 7154.8 | 3519.9 | 54.29 | 80.46 | 17878 | 11432 | 197126 | 76.2 | 13.0 |
| lfm2.5-thinking:1.2b-bf16 | llm | nodes_en1 | 6458.0 | 3519.9 | 53.83 | 77.80 | 16589 | 10143 | 98467 | 76.2 | 8.0 |
| lfm2.5-thinking:1.2b-bf16 | llm | nodes_en2 | 6946.9 | 3519.9 | 51.17 | 69.90 | 14771 | 8325 | 92408 | 73.4 | 8.5 |
| lfm2.5-thinking:1.2b-bf16 | llm | none_geo | 6517.6 | 3519.9 | 60.74 | 91.41 | 20606 | 14160 | 781666 | 74.4 | 39.0 |
| lfm2.5-thinking:1.2b-bf16 | llm | none_hello | 5820.1 | 3519.9 | 50.26 | 64.50 | 15899 | 9453 | 84126 | 74.9 | 7.0 |
| lfm2.5-thinking:1.2b-bf16 | llm | none_joke | 6742.3 | 3519.9 | 60.68 | 88.57 | 20152 | 13706 | 486271 | 75.8 | 25.5 |
| lfm2.5-thinking:1.2b-bf16 | llm | see_en | 6585.3 | 3519.9 | 58.98 | 80.91 | 18658 | 12212 | 249398 | 76.8 | 16.0 |
| lfm2.5-thinking:1.2b-bf16 | llm | services_en | 7023.8 | 3519.9 | 58.84 | 76.33 | 17928 | 11482 | 432125 | 76.2 | 25.5 |
| lfm2.5-thinking:1.2b-bf16 | llm | stop_en1 | 6693.5 | 3519.9 | 56.09 | 76.91 | 17129 | 10683 | 177070 | 75.2 | 12.0 |
| lfm2.5-thinking:1.2b-bf16 | llm | stop_en2 | 6272.1 | 3519.9 | 59.02 | 85.90 | 18354 | 11908 | 203738 | 75.9 | 13.5 |
| lfm2.5-thinking:1.2b-bf16 | llm | topics_en | 6754.0 | 3519.9 | 51.10 | 73.90 | 15494 | 9047 | 94064 | 76.4 | 8.0 |
| lfm2.5-thinking:1.2b-bf16 | llm | version_en | 6736.8 | 3519.9 | 58.34 | 82.55 | 18676 | 12229 | 295601 | 76.5 | 18.0 |
| lfm2.5-thinking:1.2b-bf16 | llm | simple | 6108.8 | 2733.9 | 44.82 | 85.78 | 17003 | 11863 | 159094 | 74.8 | 11.2 |
| lfm2.5-thinking:1.2b-bf16 | llm | medium | 6488.0 | 6390.2 | 45.54 | 84.95 | 16063 | 10286 | 237852 | 71.8 | 19.0 |
| lfm2.5-thinking:1.2b-bf16 | llm | hard | 6226.1 | 5884.7 | 47.88 | 89.71 | 17220 | 11606 | 386691 | 72.3 | 33.3 |
| lfm2.5-thinking:1.2b-bf16 | llm | actions_en | 6116.3 | 3519.9 | 55.76 | 90.07 | 19909 | 13462 | 274872 | 73.0 | 15.5 |
| lfm2.5-thinking:1.2b-bf16 | llm | battery_en1 | 6588.4 | 3519.9 | 56.75 | 76.76 | 18021 | 11575 | 134490 | 76.6 | 9.5 |
| lfm2.5-thinking:1.2b-bf16 | llm | battery_en2 | 6109.7 | 3519.9 | 52.81 | 80.89 | 17454 | 11008 | 159147 | 75.1 | 11.5 |
| lfm2.5-thinking:1.2b-bf16 | llm | goto_backpack_en | 6559.3 | 3519.9 | 56.35 | 84.13 | 18565 | 12118 | 241893 | 75.7 | 15.0 |
| lfm2.5-thinking:1.2b-bf16 | llm | goto_person_en | 6370.8 | 3519.9 | 54.97 | 77.60 | 19646 | 13199 | 193280 | 75.6 | 11.5 |
| lfm2.5-thinking:1.2b-bf16 | llm | move_forward_en | 6048.6 | 3519.9 | 57.51 | 83.24 | 20842 | 14396 | 191676 | 75.0 | 10.5 |
| lfm2.5-thinking:1.2b-bf16 | llm | move_left_en | 5983.9 | 3519.9 | 50.31 | 87.00 | 19652 | 13205 | 263192 | 76.3 | 15.0 |
| lfm2.5-thinking:1.2b-bf16 | llm | nodes_en1 | 6380.5 | 3519.9 | 55.11 | 75.52 | 17419 | 10972 | 129496 | 75.7 | 9.5 |
| lfm2.5-thinking:1.2b-bf16 | llm | nodes_en2 | 6118.9 | 3519.9 | 48.20 | 71.85 | 17887 | 11441 | 100715 | 76.4 | 7.0 |
| lfm2.5-thinking:1.2b-bf16 | llm | none_geo | 6296.1 | 3519.9 | 53.31 | 89.15 | 20074 | 13628 | 628926 | 77.2 | 33.5 |
| lfm2.5-thinking:1.2b-bf16 | llm | none_hello | 5768.8 | 3519.9 | 43.42 | 77.75 | 16537 | 10091 | 101434 | 75.3 | 8.0 |
| lfm2.5-thinking:1.2b-bf16 | llm | none_joke | 6742.9 | 3519.9 | 47.80 | 59.02 | 13194 | 6748 | 614268 | 76.8 | 23.5 |
| lfm2.5-thinking:1.2b-bf16 | llm | see_en | 6572.3 | 3519.9 | 55.75 | 82.69 | 18288 | 11842 | 308383 | 76.1 | 19.0 |
| lfm2.5-thinking:1.2b-bf16 | llm | services_en | 6530.8 | 3519.9 | 50.52 | 70.03 | 17643 | 11197 | 117286 | 76.2 | 9.0 |
| lfm2.5-thinking:1.2b-bf16 | llm | stop_en1 | 6009.1 | 3519.9 | 53.25 | 75.54 | 20001 | 13555 | 150741 | 73.2 | 9.5 |
| lfm2.5-thinking:1.2b-bf16 | llm | stop_en2 | 6575.9 | 3519.9 | 54.59 | 78.55 | 17812 | 11366 | 151637 | 76.8 | 11.0 |
| lfm2.5-thinking:1.2b-bf16 | llm | topics_en | 6558.9 | 3519.9 | 54.02 | 80.49 | 19005 | 12559 | 156674 | 75.7 | 10.0 |
| lfm2.5-thinking:1.2b-bf16 | llm | version_en | 7137.1 | 3519.9 | 57.08 | 79.31 | 18173 | 11727 | 110518 | 76.2 | 7.0 |
| lfm2.5-thinking:1.2b-bf16 | llm | simple | 6252.4 | 2733.9 | 42.48 | 84.02 | 16138 | 10998 | 145687 | 74.8 | 10.5 |
| lfm2.5-thinking:1.2b-bf16 | llm | medium | 6272.5 | 6390.2 | 46.81 | 89.35 | 17548 | 11771 | 339350 | 72.2 | 21.1 |
| lfm2.5-thinking:1.2b-bf16 | llm | hard | 6371.3 | 5884.7 | 45.79 | 86.49 | 16330 | 10716 | 330291 | 73.0 | 19.8 |
| lfm2.5-thinking:1.2b-bf16 | llm | actions_en | 6509.0 | 3519.9 | 53.44 | 75.48 | 17771 | 11325 | 164779 | 75.5 | 11.5 |
| lfm2.5-thinking:1.2b-bf16 | llm | battery_en1 | 6568.7 | 3519.9 | 55.10 | 84.31 | 18648 | 12202 | 289156 | 76.4 | 17.5 |
| lfm2.5-thinking:1.2b-bf16 | llm | battery_en2 | 6699.9 | 3519.9 | 53.83 | 84.54 | 18869 | 12422 | 200603 | 76.4 | 12.5 |
| lfm2.5-thinking:1.2b-bf16 | llm | goto_backpack_en | 6639.7 | 3519.9 | 60.44 | 89.17 | 20848 | 14402 | 495215 | 76.7 | 25.0 |
| lfm2.5-thinking:1.2b-bf16 | llm | goto_person_en | 5958.9 | 3519.9 | 45.01 | 79.74 | 18459 | 12013 | 174708 | 77.0 | 11.5 |
| lfm2.5-thinking:1.2b-bf16 | llm | move_forward_en | 6201.9 | 3519.9 | 59.32 | 87.50 | 19421 | 12975 | 401069 | 75.0 | 21.0 |
| lfm2.5-thinking:1.2b-bf16 | llm | move_left_en | 6723.8 | 3519.9 | 54.64 | 84.25 | 18686 | 12240 | 421926 | 77.0 | 24.0 |
| lfm2.5-thinking:1.2b-bf16 | llm | nodes_en1 | 6292.1 | 3519.9 | 52.93 | 81.44 | 17850 | 11404 | 132800 | 75.7 | 9.0 |
| lfm2.5-thinking:1.2b-bf16 | llm | nodes_en2 | 6415.2 | 3519.9 | 48.18 | 57.89 | 13758 | 7312 | 146016 | 74.4 | 27.0 |
| lfm2.5-thinking:1.2b-bf16 | llm | none_geo | 6982.7 | 3519.9 | 58.96 | 87.52 | 19999 | 13552 | 387719 | 76.8 | 21.0 |
| lfm2.5-thinking:1.2b-bf16 | llm | none_hello | 6896.2 | 3519.9 | 53.54 | 88.17 | 19357 | 12911 | 230803 | 76.3 | 13.5 |
| lfm2.5-thinking:1.2b-bf16 | llm | none_joke | 6621.7 | 3519.9 | 56.16 | 83.84 | 19750 | 13304 | 355219 | 77.4 | 20.0 |
| lfm2.5-thinking:1.2b-bf16 | llm | see_en | 5719.1 | 3519.9 | 53.00 | 87.65 | 19053 | 12607 | 431610 | 76.3 | 24.5 |
| lfm2.5-thinking:1.2b-bf16 | llm | services_en | 6116.5 | 3519.9 | 55.01 | 78.68 | 17415 | 10969 | 129816 | 75.1 | 9.5 |
| lfm2.5-thinking:1.2b-bf16 | llm | stop_en1 | 7027.1 | 3519.9 | 49.16 | 70.58 | 17056 | 10609 | 107143 | 75.8 | 8.5 |
| lfm2.5-thinking:1.2b-bf16 | llm | stop_en2 | 6056.1 | 3519.9 | 50.51 | 79.95 | 18108 | 11662 | 214097 | 76.0 | 13.5 |
| lfm2.5-thinking:1.2b-bf16 | llm | topics_en | 6428.4 | 3519.9 | 49.49 | 51.47 | 12967 | 6521 | 124933 | 76.2 | 9.0 |
| lfm2.5-thinking:1.2b-bf16 | llm | version_en | 6194.4 | 3519.9 | 53.70 | 79.82 | 17144 | 10698 | 143724 | 74.8 | 10.0 |
| nemotron-3-nano:4b-q4_K_M | llm | medium | 6132.9 | 6118.1 | 35.77 | 65.67 | 8659 | 2545 | 121367 | 72.6 | 29.7 |
| nemotron-3-nano:4b-q4_K_M | llm | hard | 6360.7 | 6615.3 | 36.22 | 71.78 | 10174 | 4858 | 433516 | 75.0 | 39.8 |
| nemotron-3-nano:4b-q4_K_M | llm | simple | 5667.0 | 3719.5 | 23.60 | 55.08 | 12860 | 6604 | 74681 | 73.9 | 14.6 |
| nemotron-3-nano:4b-q4_K_M | llm | actions_en | 4388.9 | 2810.7 | 16.13 | 12.71 | 5772 | 1836 |  | 70.3 | 44.5 |
| nemotron-3-nano:4b-q4_K_M | llm | battery_en1 | 6236.4 | 2810.7 | 23.81 | 58.08 | 13967 | 10031 | 81477 | 70.3 | 7.5 |
| nemotron-3-nano:4b-q4_K_M | llm | battery_en2 | 5730.2 | 2810.7 | 24.26 | 59.72 | 14247 | 10311 | 105544 | 73.0 | 8.0 |
| nemotron-3-nano:4b-q4_K_M | llm | goto_backpack_en | 6683.6 | 2810.7 | 29.41 | 77.41 | 14912 | 10976 | 120200 | 67.2 | 10.0 |
| nemotron-3-nano:4b-q4_K_M | llm | goto_person_en | 6252.9 | 2810.7 | 27.28 | 76.69 | 16671 | 12735 | 165177 | 74.7 | 10.5 |
| nemotron-3-nano:4b-q4_K_M | llm | move_forward_en | 4316.2 | 2810.7 | 18.35 | 18.31 | 6879 | 2943 |  | 71.5 | 49.0 |
| nemotron-3-nano:4b-q4_K_M | llm | move_left_en | 5152.0 | 2810.7 | 22.72 | 20.16 | 6665 | 2729 |  | 65.6 | 49.0 |
| nemotron-3-nano:4b-q4_K_M | llm | nodes_en1 | 6446.8 | 2810.7 | 23.16 | 69.33 | 13368 | 9432 | 61483 | 74.2 | 6.5 |
| nemotron-3-nano:4b-q4_K_M | llm | nodes_en2 | 5956.4 | 2810.7 | 17.73 | 34.64 | 8823 | 4887 | 67223 | 73.5 | 9.0 |
| nemotron-3-nano:4b-q4_K_M | llm | none_geo | 5615.5 | 2810.7 | 25.44 | 70.35 | 15145 | 11208 | 204027 | 72.8 | 10.5 |
| nemotron-3-nano:4b-q4_K_M | llm | none_hello | 5786.4 | 2810.7 | 23.06 | 64.46 | 13532 | 9596 | 73693 | 74.5 | 7.0 |
| nemotron-3-nano:4b-q4_K_M | llm | none_joke | 6122.6 | 2810.7 | 26.54 | 59.81 | 12821 | 8885 | 75684 | 64.4 | 8.0 |
| nemotron-3-nano:4b-q4_K_M | llm | see_en | 6546.4 | 2810.7 | 24.88 | 41.72 | 10871 | 6935 | 137940 | 70.2 | 11.0 |
| nemotron-3-nano:4b-q4_K_M | llm | services_en | 6092.6 | 2810.7 | 26.73 | 66.21 | 14635 | 10699 | 94776 | 66.7 | 8.5 |
| nemotron-3-nano:4b-q4_K_M | llm | stop_en1 | 6379.6 | 2810.7 | 23.29 | 63.36 | 13798 | 9862 | 69491 | 74.9 | 7.0 |
| nemotron-3-nano:4b-q4_K_M | llm | stop_en2 | 6274.6 | 2810.7 | 25.53 | 34.30 | 8796 | 4860 | 53348 | 67.8 | 25.5 |
| nemotron-3-nano:4b-q4_K_M | llm | topics_en | 6165.7 | 2810.7 | 13.75 | 0.00 | 4210 | 274 |  | 70.3 | 13.0 |
| nemotron-3-nano:4b-q4_K_M | llm | version_en | 6029.9 | 2810.7 | 23.24 | 38.73 | 9712 | 5776 | 59835 | 74.0 | 25.5 |
| nemotron-3-nano:4b-q4_K_M | llm | simple | 5808.7 | 3719.5 | 21.52 | 40.26 | 9889 | 3633 | 83306 | 73.5 | 23.4 |
| nemotron-3-nano:4b-q4_K_M | llm | medium | 6373.7 | 6118.1 | 35.68 | 73.03 | 9838 | 3724 | 147708 | 74.8 | 19.1 |
| nemotron-3-nano:4b-q4_K_M | llm | hard | 6244.7 | 6615.3 | 34.88 | 65.46 | 7775 | 2459 |  | 74.2 | 29.7 |
| nemotron-3-nano:4b-q4_K_M | llm | simple | 5641.2 | 3719.5 | 21.75 | 51.55 | 11029 | 4773 | 93622 | 74.0 | 17.0 |
| nemotron-3-nano:4b-q4_K_M | llm | medium | 6400.4 | 6118.1 | 36.07 | 74.07 | 11937 | 5823 | 206235 | 75.1 | 22.2 |
| nemotron-3-nano:4b-q4_K_M | llm | hard | 6230.8 | 6615.3 | 36.13 | 71.41 | 9481 | 4166 | 341965 | 74.8 | 41.7 |
| nemotron-3-nano:4b-q4_K_M | llm | actions_en | 5766.5 | 2810.7 | 17.07 | 37.12 | 8581 | 4645 | 87672 | 72.7 | 10.5 |
| nemotron-3-nano:4b-q4_K_M | llm | battery_en1 | 6615.1 | 2810.7 | 27.41 | 71.66 | 14925 | 10989 | 108673 | 61.4 | 9.5 |
| nemotron-3-nano:4b-q4_K_M | llm | battery_en2 | 5738.2 | 2810.7 | 23.74 | 45.58 | 10282 | 6346 | 98804 | 70.9 | 28.5 |
| nemotron-3-nano:4b-q4_K_M | llm | goto_backpack_en | 6170.9 | 2810.7 | 21.10 | 41.68 | 10644 | 6708 | 218570 | 72.2 | 13.5 |
| nemotron-3-nano:4b-q4_K_M | llm | goto_person_en | 6121.8 | 2810.7 | 25.06 | 67.52 | 15056 | 11120 | 203738 | 75.0 | 10.0 |
| nemotron-3-nano:4b-q4_K_M | llm | move_forward_en | 6266.3 | 2810.7 | 27.21 | 82.58 | 16237 | 12301 | 190519 | 66.7 | 13.5 |
| nemotron-3-nano:4b-q4_K_M | llm | move_left_en | 6047.5 | 2810.7 | 26.88 | 80.91 | 16324 | 12388 | 204979 | 74.8 | 15.0 |
| nemotron-3-nano:4b-q4_K_M | llm | nodes_en1 | 5684.7 | 2810.7 | 20.89 | 70.79 | 14353 | 10417 | 105888 | 72.3 | 9.5 |
| nemotron-3-nano:4b-q4_K_M | llm | nodes_en2 | 5697.6 | 2810.7 | 18.81 | 65.56 | 14357 | 10421 | 86486 | 71.2 | 8.0 |
| nemotron-3-nano:4b-q4_K_M | llm | none_geo | 5861.6 | 2810.7 | 18.92 | 38.40 | 9648 | 5712 | 128509 | 62.0 | 11.5 |
| nemotron-3-nano:4b-q4_K_M | llm | none_hello | 5570.6 | 2810.7 | 21.15 | 38.17 | 9459 | 5523 | 79062 | 70.2 | 28.5 |
| nemotron-3-nano:4b-q4_K_M | llm | none_joke | 5640.2 | 2810.7 | 22.68 | 69.54 | 15158 | 11222 | 127108 | 72.5 | 10.0 |
| nemotron-3-nano:4b-q4_K_M | llm | see_en | 5793.6 | 2810.7 | 26.38 | 80.58 | 16355 | 12419 | 197321 | 74.7 | 14.5 |
| nemotron-3-nano:4b-q4_K_M | llm | services_en | 6309.2 | 2810.7 | 21.71 | 73.00 | 14058 | 10122 | 102145 | 74.6 | 9.0 |
| nemotron-3-nano:4b-q4_K_M | llm | stop_en1 | 5334.6 | 2810.7 | 18.78 | 44.70 | 10244 | 6308 |  | 71.6 | 28.0 |
| nemotron-3-nano:4b-q4_K_M | llm | stop_en2 | 6304.9 | 2810.7 | 23.04 | 28.29 | 7692 | 3756 |  | 69.6 | 9.5 |
| nemotron-3-nano:4b-q4_K_M | llm | topics_en | 5082.9 | 2810.7 | 18.42 | 45.18 | 10927 | 6991 |  | 74.5 | 26.5 |
| nemotron-3-nano:4b-q4_K_M | llm | version_en | 6263.5 | 2810.7 | 17.66 | 38.50 | 9855 | 5919 | 111076 | 74.8 | 10.5 |
| nemotron-3-nano:4b-q4_K_M | llm | simple | 5890.6 | 3719.5 | 21.10 | 73.32 | 14472 | 8216 | 176377 | 74.3 | 17.1 |
| nemotron-3-nano:4b-q4_K_M | llm | medium | 6292.1 | 6118.1 | 34.59 | 75.75 | 10629 | 4515 | 304887 | 74.8 | 29.7 |
| nemotron-3-nano:4b-q4_K_M | llm | hard | 6324.3 | 6615.3 | 35.43 | 74.67 | 10661 | 5345 | 471507 | 75.3 | 37.7 |
| nemotron-3-nano:4b-q4_K_M | llm | actions_en | 4939.8 | 2810.7 | 19.47 | 51.95 | 11467 | 7531 | 199233 | 68.6 | 33.0 |
| nemotron-3-nano:4b-q4_K_M | llm | battery_en1 | 6277.8 | 2810.7 | 22.22 | 73.79 | 14861 | 10925 | 184181 | 74.8 | 14.5 |
| nemotron-3-nano:4b-q4_K_M | llm | battery_en2 | 6025.2 | 2810.7 | 20.50 | 41.31 | 10264 | 6328 |  | 69.0 | 12.0 |
| nemotron-3-nano:4b-q4_K_M | llm | goto_backpack_en | 5213.7 | 2810.7 | 23.51 | 59.81 | 13657 | 9721 | 427352 | 68.8 | 41.0 |
| nemotron-3-nano:4b-q4_K_M | llm | goto_person_en | 6713.9 | 2810.7 | 26.66 | 39.93 | 10233 | 6297 |  | 70.1 | 17.0 |
| nemotron-3-nano:4b-q4_K_M | llm | move_forward_en | 6286.6 | 2810.7 | 24.93 | 14.97 | 6069 | 2133 |  | 66.1 | 33.5 |
| nemotron-3-nano:4b-q4_K_M | llm | move_left_en | 5884.6 | 2810.7 | 21.92 | 84.57 | 16418 | 12481 | 221189 | 74.7 | 15.0 |
| nemotron-3-nano:4b-q4_K_M | llm | nodes_en1 | 5499.9 | 2810.7 | 21.09 | 52.47 | 11148 | 7212 | 168870 | 71.6 | 31.5 |
| nemotron-3-nano:4b-q4_K_M | llm | nodes_en2 | 6364.4 | 2810.7 | 17.74 | 77.65 | 14370 | 10434 | 169512 | 74.5 | 13.0 |
| nemotron-3-nano:4b-q4_K_M | llm | none_geo | 6131.1 | 2810.7 | 19.92 | 84.31 | 16132 | 12196 | 203365 | 75.1 | 14.5 |
| nemotron-3-nano:4b-q4_K_M | llm | none_hello | 5430.3 | 2810.7 | 19.21 | 54.65 | 12701 | 8765 |  | 73.1 | 33.0 |
| nemotron-3-nano:4b-q4_K_M | llm | none_joke | 6499.7 | 2810.7 | 24.15 | 83.71 | 17370 | 13433 | 315923 | 75.6 | 19.5 |
| nemotron-3-nano:4b-q4_K_M | llm | see_en | 6140.5 | 2810.7 | 23.28 | 78.38 | 16482 | 12546 | 254624 | 75.3 | 18.0 |
| nemotron-3-nano:4b-q4_K_M | llm | services_en | 5624.2 | 2810.7 | 18.70 | 79.16 | 15593 | 11656 | 177158 | 74.5 | 13.5 |
| nemotron-3-nano:4b-q4_K_M | llm | stop_en1 | 5918.2 | 2810.7 | 19.98 | 78.31 | 14777 | 10840 | 150826 | 69.7 | 15.0 |
| nemotron-3-nano:4b-q4_K_M | llm | stop_en2 | 6482.2 | 2810.7 | 18.75 | 0.00 | 4026 | 90 |  | 70.6 | 12.5 |
| nemotron-3-nano:4b-q4_K_M | llm | topics_en | 5902.4 | 2810.7 | 22.41 | 52.27 | 11813 | 7877 |  | 68.3 | 31.5 |
| nemotron-3-nano:4b-q4_K_M | llm | version_en | 6780.8 | 2810.7 | 18.77 | 78.39 | 15069 | 11133 | 176053 | 74.9 | 14.0 |
| nemotron-3-nano:4b-q4_K_M | llm | simple | 5768.0 | 3719.5 | 20.23 | 68.15 | 14162 | 7907 | 253447 | 74.4 | 20.2 |
| nemotron-3-nano:4b-q4_K_M | llm | medium | 6339.5 | 6118.1 | 34.54 | 77.47 | 11162 | 5048 | 390363 | 74.9 | 33.6 |
| nemotron-3-nano:4b-q4_K_M | llm | hard | 6310.7 | 6615.3 | 34.05 | 77.25 | 11034 | 5718 | 674945 | 74.8 | 40.7 |
| nemotron-3-nano:4b-q4_K_M | llm | actions_en | 5383.2 | 2810.7 | 17.38 | 55.87 | 11945 | 8009 | 243379 | 64.8 | 35.5 |
| nemotron-3-nano:4b-q4_K_M | llm | battery_en1 | 5683.6 | 2810.7 | 20.14 | 82.19 | 16342 | 12406 | 257079 | 74.9 | 18.0 |
| nemotron-3-nano:4b-q4_K_M | llm | battery_en2 | 5456.9 | 2810.7 | 19.52 | 85.44 | 16277 | 12340 | 249958 | 74.9 | 17.5 |
| nemotron-3-nano:4b-q4_K_M | llm | goto_backpack_en | 6511.7 | 2810.7 | 21.65 | 85.80 | 15276 | 11340 | 310228 | 73.9 | 22.0 |
| nemotron-3-nano:4b-q4_K_M | llm | goto_person_en | 6382.6 | 2810.7 | 17.88 | 44.89 | 10754 | 6818 | 308557 | 74.8 | 15.5 |
| nemotron-3-nano:4b-q4_K_M | llm | move_forward_en | 6072.4 | 2810.7 | 25.68 | 63.80 | 13712 | 9776 | 342298 | 65.6 | 44.5 |
| nemotron-3-nano:4b-q4_K_M | llm | move_left_en | 6322.4 | 2810.7 | 20.57 | 84.08 | 16347 | 12411 | 275603 | 75.2 | 19.0 |
| nemotron-3-nano:4b-q4_K_M | llm | nodes_en1 | 5723.8 | 2810.7 | 21.60 | 55.21 | 11640 | 7704 |  | 74.5 | 35.5 |
| nemotron-3-nano:4b-q4_K_M | llm | nodes_en2 | 5019.8 | 2810.7 | 16.62 | 52.15 | 11912 | 7976 | 224617 | 73.5 | 35.0 |
| nemotron-3-nano:4b-q4_K_M | llm | none_geo | 5760.2 | 2810.7 | 18.17 | 40.47 | 9595 | 5659 | 215207 | 74.8 | 10.0 |
| nemotron-3-nano:4b-q4_K_M | llm | none_hello | 5400.3 | 2810.7 | 17.37 | 51.93 | 12024 | 8088 | 220592 | 74.7 | 36.0 |
| nemotron-3-nano:4b-q4_K_M | llm | none_joke | 6324.2 | 2810.7 | 20.51 | 84.32 | 16117 | 12181 | 264304 | 75.3 | 18.5 |
| nemotron-3-nano:4b-q4_K_M | llm | see_en | 5680.2 | 2810.7 | 20.73 | 84.92 | 17405 | 13469 | 306067 | 70.9 | 19.5 |
| nemotron-3-nano:4b-q4_K_M | llm | services_en | 6212.3 | 2810.7 | 21.58 | 57.57 | 12272 | 8336 | 240324 | 66.1 | 35.0 |
| nemotron-3-nano:4b-q4_K_M | llm | stop_en1 | 6478.1 | 2810.7 | 16.83 | 42.38 | 10889 | 6953 | 256107 | 70.3 | 14.0 |
| nemotron-3-nano:4b-q4_K_M | llm | stop_en2 | 6099.1 | 2810.7 | 16.61 | 40.89 | 9624 | 5688 | 234168 | 69.9 | 15.5 |
| nemotron-3-nano:4b-q4_K_M | llm | topics_en | 6347.7 | 2810.7 | 14.40 | 25.83 | 7544 | 3608 |  | 70.2 | 18.0 |
| nemotron-3-nano:4b-q4_K_M | llm | version_en | 5454.6 | 2810.7 | 14.19 | 13.76 | 5829 | 1893 |  | 59.9 | 33.0 |
| qwen3.5:0.8b-bf16 | llm | medium | 6139.9 | 3059.9 | 50.61 | 71.05 | 13718 | 7569 | 217530 | 74.4 | 16.2 |
| qwen3.5:0.8b-bf16 | llm | hard | 6054.7 | 6643.9 | 51.41 | 72.09 | 13862 | 7195 | 189258 | 74.5 | 17.3 |
| qwen3.5:0.8b-bf16 | llm | simple | 6075.1 | 2989.7 | 43.20 | 59.81 | 11809 | 5876 | 51201 | 73.2 | 6.9 |
| qwen3.5:0.8b-bf16 | llm | actions_en | 6786.6 | 2921.0 | 48.40 | 66.18 | 11920 | 6039 | 59002 | 70.4 | 6.5 |
| qwen3.5:0.8b-bf16 | llm | battery_en1 | 6438.2 | 2921.0 | 48.51 | 58.20 | 13163 | 7282 | 74472 | 74.0 | 7.5 |
| qwen3.5:0.8b-bf16 | llm | battery_en2 | 5174.0 | 2921.0 | 44.40 | 54.55 | 11269 | 5388 | 95747 | 68.7 | 24.0 |
| qwen3.5:0.8b-bf16 | llm | goto_backpack_en | 5475.6 | 2921.0 | 47.73 | 68.67 | 14690 | 8809 | 148374 | 72.1 | 12.0 |
| qwen3.5:0.8b-bf16 | llm | goto_person_en | 6202.8 | 2921.0 | 46.38 | 65.14 | 13890 | 8009 | 97969 | 74.4 | 9.5 |
| qwen3.5:0.8b-bf16 | llm | move_forward_en | 6788.1 | 2921.0 | 50.45 | 81.17 | 14523 | 8642 | 219921 | 74.4 | 17.0 |
| qwen3.5:0.8b-bf16 | llm | move_left_en | 5948.9 | 2921.0 | 42.86 | 50.67 | 10962 | 5081 | 434283 | 71.2 | 21.5 |
| qwen3.5:0.8b-bf16 | llm | nodes_en1 | 5253.2 | 2921.0 | 41.06 | 51.69 | 9838 | 3957 | 44415 | 73.6 | 21.0 |
| qwen3.5:0.8b-bf16 | llm | nodes_en2 | 6290.7 | 2921.0 | 46.11 | 70.14 | 13216 | 7335 | 71646 | 73.6 | 7.0 |
| qwen3.5:0.8b-bf16 | llm | none_geo | 6815.1 | 2921.0 | 42.49 | 50.88 | 10551 | 4670 | 228552 | 74.2 | 14.0 |
| qwen3.5:0.8b-bf16 | llm | none_hello | 5577.8 | 2921.0 | 47.24 | 59.98 | 11987 | 6106 | 264116 | 66.2 | 29.5 |
| qwen3.5:0.8b-bf16 | llm | none_joke | 6103.8 | 2921.0 | 45.33 | 71.07 | 11523 | 5642 | 62468 | 69.1 | 7.5 |
| qwen3.5:0.8b-bf16 | llm | see_en | 5327.3 | 2921.0 | 45.25 | 54.99 | 11545 | 5664 | 162341 | 74.3 | 28.0 |
| qwen3.5:0.8b-bf16 | llm | services_en | 6663.2 | 2921.0 | 45.63 | 77.45 | 12159 | 6278 | 56341 | 73.9 | 6.5 |
| qwen3.5:0.8b-bf16 | llm | stop_en1 | 6274.8 | 2921.0 | 46.95 | 69.75 | 13782 | 7901 | 112124 | 74.6 | 10.0 |
| qwen3.5:0.8b-bf16 | llm | stop_en2 | 6078.9 | 2921.0 | 44.07 | 66.28 | 12217 | 6336 | 66759 | 74.1 | 7.5 |
| qwen3.5:0.8b-bf16 | llm | topics_en | 6070.6 | 2921.0 | 44.81 | 61.42 | 12039 | 6158 | 47602 | 62.1 | 6.0 |
| qwen3.5:0.8b-bf16 | llm | version_en | 5963.4 | 2921.0 | 44.23 | 71.94 | 12351 | 6470 | 74610 | 68.7 | 8.0 |
| qwen3.5:0.8b-bf16 | llm | simple | 5739.9 | 2989.7 | 44.34 | 68.26 | 11966 | 6033 | 53583 | 73.5 | 9.4 |
| qwen3.5:0.8b-bf16 | llm | medium | 6003.0 | 3059.9 | 51.93 | 75.83 | 14489 | 8340 | 247520 | 74.2 | 19.0 |
| qwen3.5:0.8b-bf16 | llm | hard | 6007.6 | 6643.9 | 50.17 | 63.06 | 12947 | 6280 | 156777 | 74.6 | 15.9 |
| qwen3.5:0.8b-bf16 | llm | simple | 6122.1 | 2989.7 | 43.74 | 62.23 | 12622 | 6688 | 63938 | 73.8 | 7.3 |
| qwen3.5:0.8b-bf16 | llm | medium | 6102.5 | 3059.9 | 50.94 | 75.83 | 14258 | 8108 | 284424 | 74.4 | 19.4 |
| qwen3.5:0.8b-bf16 | llm | hard | 6091.7 | 6643.9 | 50.49 | 71.53 | 14176 | 7509 | 115367 | 74.4 | 10.2 |
| qwen3.5:0.8b-bf16 | llm | actions_en | 6608.3 | 2921.0 | 45.33 | 75.51 | 13298 | 7417 | 98618 | 73.9 | 9.5 |
| qwen3.5:0.8b-bf16 | llm | battery_en1 | 5456.8 | 2921.0 | 43.12 | 69.81 | 13366 | 7485 | 99184 | 69.9 | 9.5 |
| qwen3.5:0.8b-bf16 | llm | battery_en2 | 6116.4 | 2921.0 | 46.64 | 75.62 | 14126 | 8245 | 218106 | 74.3 | 16.5 |
| qwen3.5:0.8b-bf16 | llm | goto_backpack_en | 5943.8 | 2921.0 | 46.72 | 75.48 | 14996 | 9115 | 138662 | 74.0 | 11.0 |
| qwen3.5:0.8b-bf16 | llm | goto_person_en | 5716.6 | 2921.0 | 46.75 | 80.33 | 14166 | 8285 | 243572 | 74.5 | 19.0 |
| qwen3.5:0.8b-bf16 | llm | move_forward_en | 5633.7 | 2921.0 | 48.63 | 62.00 | 11987 | 6106 | 149240 | 70.0 | 28.5 |
| qwen3.5:0.8b-bf16 | llm | move_left_en | 5568.7 | 2921.0 | 48.78 | 74.94 | 14883 | 9002 | 195993 | 67.3 | 15.5 |
| qwen3.5:0.8b-bf16 | llm | nodes_en1 | 5497.7 | 2921.0 | 43.56 | 72.58 | 11962 | 6081 | 47708 | 68.9 | 6.0 |
| qwen3.5:0.8b-bf16 | llm | nodes_en2 | 6095.2 | 2921.0 | 42.31 | 46.98 | 10627 | 4746 | 49617 | 66.8 | 9.0 |
| qwen3.5:0.8b-bf16 | llm | none_geo | 5912.7 | 2921.0 | 48.21 | 76.97 | 14666 | 8785 | 191487 | 69.3 | 14.5 |
| qwen3.5:0.8b-bf16 | llm | none_hello | 6325.2 | 2921.0 | 47.16 | 81.59 | 13842 | 7961 | 157646 | 74.3 | 13.5 |
| qwen3.5:0.8b-bf16 | llm | none_joke | 6187.4 | 2921.0 | 44.26 | 68.02 | 12943 | 7062 | 80848 | 71.3 | 8.5 |
| qwen3.5:0.8b-bf16 | llm | see_en | 6679.5 | 2921.0 | 48.73 | 79.74 | 14349 | 8468 | 167059 | 74.2 | 13.0 |
| qwen3.5:0.8b-bf16 | llm | services_en | 5511.7 | 2921.0 | 43.36 | 54.39 | 9826 | 3945 | 78035 | 71.9 | 24.0 |
| qwen3.5:0.8b-bf16 | llm | stop_en1 | 6330.8 | 2921.0 | 41.94 | 37.74 | 10344 | 4463 | 69096 | 66.5 | 9.5 |
| qwen3.5:0.8b-bf16 | llm | stop_en2 | 5805.8 | 2921.0 | 44.58 | 74.35 | 12205 | 6324 | 90474 | 74.0 | 9.5 |
| qwen3.5:0.8b-bf16 | llm | topics_en | 6320.2 | 2921.0 | 44.11 | 70.25 | 10897 | 5016 | 57281 | 73.9 | 7.5 |
| qwen3.5:0.8b-bf16 | llm | version_en | 6100.9 | 2921.0 | 44.45 | 69.02 | 12925 | 7043 | 60461 | 72.5 | 6.5 |
| qwen3.5:0.8b-bf16 | llm | simple | 6040.1 | 2989.7 | 42.41 | 63.84 | 12610 | 6677 | 80741 | 73.9 | 11.0 |
| qwen3.5:0.8b-bf16 | llm | medium | 6165.9 | 3059.9 | 50.97 | 75.88 | 14987 | 8838 | 255095 | 74.3 | 18.8 |
| qwen3.5:0.8b-bf16 | llm | hard | 6016.6 | 6643.9 | 49.74 | 73.06 | 13831 | 7165 | 152472 | 74.5 | 14.8 |
| qwen3.5:0.8b-bf16 | llm | actions_en | 5743.8 | 2921.0 | 45.28 | 62.94 | 14149 | 8268 | 97515 | 66.6 | 8.5 |
| qwen3.5:0.8b-bf16 | llm | battery_en1 | 5198.8 | 2921.0 | 41.95 | 42.28 | 10746 | 4865 | 91828 | 73.5 | 6.0 |
| qwen3.5:0.8b-bf16 | llm | battery_en2 | 6357.6 | 2921.0 | 45.71 | 81.69 | 14054 | 8173 | 110351 | 74.1 | 9.5 |
| qwen3.5:0.8b-bf16 | llm | goto_backpack_en | 5925.1 | 2921.0 | 46.94 | 73.95 | 14365 | 8484 | 149527 | 73.9 | 12.5 |
| qwen3.5:0.8b-bf16 | llm | goto_person_en | 6014.4 | 2921.0 | 46.38 | 76.44 | 14841 | 8960 | 238713 | 74.4 | 18.0 |
| qwen3.5:0.8b-bf16 | llm | move_forward_en | 6171.8 | 2921.0 | 45.80 | 72.40 | 14638 | 8757 | 250273 | 74.2 | 19.5 |
| qwen3.5:0.8b-bf16 | llm | move_left_en | 6609.8 | 2921.0 | 48.99 | 82.35 | 15222 | 9341 | 179698 | 74.4 | 13.0 |
| qwen3.5:0.8b-bf16 | llm | nodes_en1 | 5998.5 | 2921.0 | 41.71 | 74.00 | 12399 | 6518 | 58916 | 74.2 | 7.0 |
| qwen3.5:0.8b-bf16 | llm | nodes_en2 | 6211.5 | 2921.0 | 43.47 | 74.66 | 13305 | 7424 | 70976 | 74.0 | 7.5 |
| qwen3.5:0.8b-bf16 | llm | none_geo | 6193.0 | 2921.0 | 47.26 | 85.13 | 14372 | 8491 | 234571 | 74.1 | 18.5 |
| qwen3.5:0.8b-bf16 | llm | none_hello | 6305.3 | 2921.0 | 48.48 | 80.37 | 15808 | 9927 | 216522 | 74.1 | 15.5 |
| qwen3.5:0.8b-bf16 | llm | none_joke | 6200.7 | 2921.0 | 44.59 | 76.61 | 13269 | 7388 | 88507 | 74.2 | 9.0 |
| qwen3.5:0.8b-bf16 | llm | see_en | 6574.2 | 2921.0 | 46.45 | 66.22 | 14213 | 8332 | 134936 | 74.2 | 11.5 |
| qwen3.5:0.8b-bf16 | llm | services_en | 6492.3 | 2921.0 | 42.33 | 67.23 | 13171 | 7290 | 70750 | 74.0 | 7.5 |
| qwen3.5:0.8b-bf16 | llm | stop_en1 | 6399.8 | 2921.0 | 42.25 | 55.00 | 10653 | 4772 | 102634 | 70.3 | 10.5 |
| qwen3.5:0.8b-bf16 | llm | stop_en2 | 6131.1 | 2921.0 | 44.96 | 79.26 | 14989 | 9108 | 123085 | 74.1 | 9.5 |
| qwen3.5:0.8b-bf16 | llm | topics_en | 6098.3 | 2921.0 | 43.37 | 69.50 | 15924 | 10043 | 87490 | 73.7 | 7.0 |
| qwen3.5:0.8b-bf16 | llm | version_en | 5994.8 | 2921.0 | 43.71 | 72.37 | 13357 | 7476 | 99905 | 74.2 | 9.5 |
| qwen3.5:0.8b-bf16 | llm | simple | 6064.3 | 2989.7 | 41.95 | 71.16 | 14615 | 8682 | 88401 | 74.2 | 7.9 |
| qwen3.5:0.8b-bf16 | llm | medium | 5847.4 | 3059.9 | 50.25 | 74.93 | 14051 | 7902 | 316709 | 74.3 | 28.9 |
| qwen3.5:0.8b-bf16 | llm | hard | 6266.6 | 6643.9 | 48.51 | 68.08 | 13347 | 6681 | 188710 | 74.6 | 13.8 |
| qwen3.5:0.8b-bf16 | llm | actions_en | 6235.1 | 2921.0 | 42.99 | 75.36 | 14960 | 9079 | 101913 | 72.0 | 8.5 |
| qwen3.5:0.8b-bf16 | llm | battery_en1 | 6052.2 | 2921.0 | 44.77 | 85.47 | 15929 | 10048 | 107586 | 74.4 | 9.0 |
| qwen3.5:0.8b-bf16 | llm | battery_en2 | 6801.9 | 2921.0 | 45.46 | 72.64 | 14440 | 8559 | 116300 | 74.4 | 10.0 |
| qwen3.5:0.8b-bf16 | llm | goto_backpack_en | 6354.7 | 2921.0 | 46.13 | 76.28 | 13573 | 7692 | 160476 | 74.5 | 14.0 |
| qwen3.5:0.8b-bf16 | llm | goto_person_en | 6551.0 | 2921.0 | 47.06 | 71.92 | 13772 | 7891 | 200726 | 74.3 | 16.0 |
| qwen3.5:0.8b-bf16 | llm | move_forward_en | 5896.2 | 2921.0 | 44.45 | 68.63 | 14529 | 8648 | 165698 | 73.1 | 13.5 |
| qwen3.5:0.8b-bf16 | llm | move_left_en | 5933.7 | 2921.0 | 44.02 | 54.73 | 11007 | 5126 | 196396 | 74.7 | 9.0 |
| qwen3.5:0.8b-bf16 | llm | nodes_en1 | 5827.2 | 2921.0 | 43.67 | 69.57 | 16060 | 10179 | 95433 | 74.0 | 7.0 |
| qwen3.5:0.8b-bf16 | llm | nodes_en2 | 5470.2 | 2921.0 | 43.52 | 66.68 | 13904 | 8022 | 83430 | 73.8 | 7.5 |
| qwen3.5:0.8b-bf16 | llm | none_geo | 6685.2 | 2921.0 | 43.96 | 69.24 | 14148 | 8267 | 112713 | 74.2 | 9.5 |
| qwen3.5:0.8b-bf16 | llm | none_hello | 6778.4 | 2921.0 | 43.04 | 70.38 | 12695 | 6814 | 73957 | 74.3 | 8.0 |
| qwen3.5:0.8b-bf16 | llm | none_joke | 6314.1 | 2921.0 | 45.83 | 71.15 | 13027 | 7146 | 105092 | 67.2 | 10.0 |
| qwen3.5:0.8b-bf16 | llm | see_en | 5953.9 | 2921.0 | 48.00 | 69.29 | 14723 | 8842 | 170715 | 74.0 | 13.5 |
| qwen3.5:0.8b-bf16 | llm | services_en | 6047.0 | 2921.0 | 42.34 | 71.75 | 15994 | 10113 | 107810 | 74.0 | 8.0 |
| qwen3.5:0.8b-bf16 | llm | stop_en1 | 5878.1 | 2921.0 | 43.95 | 61.86 | 13154 | 7273 | 90635 | 72.8 | 31.5 |
| qwen3.5:0.8b-bf16 | llm | stop_en2 | 6514.0 | 2921.0 | 45.44 | 77.11 | 13351 | 7470 | 113976 | 74.0 | 11.0 |
| qwen3.5:0.8b-bf16 | llm | topics_en | 6401.3 | 2921.0 | 42.75 | 76.08 | 12464 | 6583 | 71448 | 74.4 | 7.5 |
| qwen3.5:0.8b-bf16 | llm | version_en | 5903.4 | 2921.0 | 42.55 | 78.24 | 15322 | 9441 | 100233 | 71.1 | 8.5 |
| qwen3.5:2b-q8_0 | llm | medium | 6508.3 | 6822.7 | 47.61 | 66.90 | 13649 | 7326 | 150535 | 74.7 | 15.5 |
| qwen3.5:2b-q8_0 | llm | hard | 6501.2 | 6416.2 | 53.98 | 65.86 | 15461 | 9147 | 196734 | 74.8 | 17.1 |
| qwen3.5:2b-q8_0 | llm | simple | 5764.6 | 3064.8 | 32.33 | 44.74 | 11297 | 5063 | 56182 | 69.0 | 11.0 |
| qwen3.5:2b-q8_0 | llm | actions_en | 6717.7 | 3126.7 | 33.48 | 57.69 | 12423 | 6096 | 71660 | 71.2 | 8.0 |
| qwen3.5:2b-q8_0 | llm | battery_en1 | 6728.2 | 3126.7 | 32.82 | 47.04 | 12953 | 6625 | 65149 | 71.4 | 7.5 |
| qwen3.5:2b-q8_0 | llm | battery_en2 | 6696.4 | 3126.7 | 35.35 | 56.31 | 13432 | 7105 | 65943 | 71.9 | 6.5 |
| qwen3.5:2b-q8_0 | llm | goto_backpack_en | 6015.1 | 3126.7 | 32.88 | 24.73 | 6974 | 646 |  | 71.4 | 34.5 |
| qwen3.5:2b-q8_0 | llm | goto_person_en | 6840.4 | 3126.7 | 44.26 | 64.23 | 12868 | 6541 | 116084 | 74.2 | 11.0 |
| qwen3.5:2b-q8_0 | llm | move_forward_en | 6243.0 | 3126.7 | 39.62 | 46.71 | 10669 | 4342 | 116606 | 72.5 | 33.0 |
| qwen3.5:2b-q8_0 | llm | move_left_en | 6663.5 | 3126.7 | 43.53 | 69.88 | 14135 | 7808 | 149759 | 74.7 | 13.0 |
| qwen3.5:2b-q8_0 | llm | nodes_en1 | 6744.4 | 3126.7 | 36.36 | 35.61 | 10048 | 3721 | 58723 | 71.5 | 35.5 |
| qwen3.5:2b-q8_0 | llm | nodes_en2 | 6773.2 | 3126.7 | 33.96 | 54.70 | 12647 | 6320 | 55745 | 72.1 | 6.5 |
| qwen3.5:2b-q8_0 | llm | none_geo | 6580.7 | 3126.7 | 41.67 | 62.01 | 12814 | 6487 | 92505 | 73.8 | 9.0 |
| qwen3.5:2b-q8_0 | llm | none_hello | 5989.3 | 3126.7 | 25.97 | 4.71 | 4926 | -1402 |  | 70.0 | 31.0 |
| qwen3.5:2b-q8_0 | llm | none_joke | 6660.9 | 3126.7 | 39.42 | 55.71 | 13949 | 7622 | 72344 | 71.1 | 7.0 |
| qwen3.5:2b-q8_0 | llm | see_en | 6751.4 | 3126.7 | 41.44 | 65.61 | 15710 | 9382 | 95563 | 74.1 | 8.5 |
| qwen3.5:2b-q8_0 | llm | services_en | 6580.5 | 3126.7 | 39.68 | 47.43 | 14355 | 8028 | 62003 | 73.8 | 6.0 |
| qwen3.5:2b-q8_0 | llm | stop_en1 | 6075.0 | 3126.7 | 32.75 | 22.72 | 7023 | 696 |  | 73.4 | 37.0 |
| qwen3.5:2b-q8_0 | llm | stop_en2 | 6630.8 | 3126.7 | 42.73 | 47.90 | 10204 | 3877 | 89768 | 74.3 | 11.5 |
| qwen3.5:2b-q8_0 | llm | topics_en | 6756.6 | 3126.7 | 28.67 | 34.02 | 9396 | 3069 | 66234 | 71.2 | 10.0 |
| qwen3.5:2b-q8_0 | llm | version_en | 6079.8 | 3126.7 | 36.03 | 43.29 | 11395 | 5067 | 85352 | 70.5 | 28.5 |
| qwen3.5:2b-q8_0 | llm | simple | 6287.8 | 3064.8 | 31.89 | 46.88 | 11911 | 5678 | 68106 | 69.2 | 8.1 |
| qwen3.5:2b-q8_0 | llm | medium | 6557.7 | 6822.7 | 48.65 | 68.32 | 13507 | 7184 | 196209 | 74.8 | 24.9 |
| qwen3.5:2b-q8_0 | llm | hard | 6487.7 | 6416.2 | 54.26 | 63.47 | 14640 | 8326 | 193947 | 74.7 | 23.4 |
| qwen3.5:2b-q8_0 | llm | simple | 6091.4 | 3064.8 | 31.78 | 53.94 | 11663 | 5430 | 64980 | 69.7 | 11.3 |
| qwen3.5:2b-q8_0 | llm | medium | 6361.5 | 6822.7 | 48.11 | 65.97 | 13720 | 7397 | 205239 | 74.8 | 23.0 |
| qwen3.5:2b-q8_0 | llm | hard | 6433.0 | 6416.2 | 50.89 | 56.37 | 12632 | 6317 | 208426 | 74.9 | 35.2 |
| qwen3.5:2b-q8_0 | llm | actions_en | 6117.3 | 3126.7 | 35.61 | 36.28 | 8509 | 2182 | 71815 | 74.0 | 30.0 |
| qwen3.5:2b-q8_0 | llm | battery_en1 | 6569.2 | 3126.7 | 45.67 | 73.02 | 15491 | 9164 | 91731 | 71.6 | 7.5 |
| qwen3.5:2b-q8_0 | llm | battery_en2 | 6645.8 | 3126.7 | 46.00 | 78.69 | 14220 | 7893 | 84800 | 74.5 | 8.0 |
| qwen3.5:2b-q8_0 | llm | goto_backpack_en | 6800.1 | 3126.7 | 43.65 | 62.17 | 16257 | 9930 | 201788 | 74.6 | 14.0 |
| qwen3.5:2b-q8_0 | llm | goto_person_en | 6644.8 | 3126.7 | 43.40 | 71.13 | 16022 | 9695 | 177109 | 72.2 | 12.5 |
| qwen3.5:2b-q8_0 | llm | move_forward_en | 6657.2 | 3126.7 | 32.74 | 42.69 | 12154 | 5827 | 252106 | 71.8 | 18.0 |
| qwen3.5:2b-q8_0 | llm | move_left_en | 6673.9 | 3126.7 | 37.46 | 65.96 | 14773 | 8446 | 147322 | 70.5 | 11.5 |
| qwen3.5:2b-q8_0 | llm | nodes_en1 | 6226.2 | 3126.7 | 29.79 | 38.31 | 8292 | 1965 | 53447 | 72.0 | 29.0 |
| qwen3.5:2b-q8_0 | llm | nodes_en2 | 6709.2 | 3126.7 | 27.48 | 41.25 | 7364 | 1037 | 52940 | 71.1 | 10.0 |
| qwen3.5:2b-q8_0 | llm | none_geo | 6152.5 | 3126.7 | 29.75 | 36.43 | 9832 | 3505 | 69675 | 70.4 | 29.0 |
| qwen3.5:2b-q8_0 | llm | none_hello | 6139.7 | 3126.7 | 38.08 | 43.97 | 12141 | 5814 | 109292 | 74.1 | 29.0 |
| qwen3.5:2b-q8_0 | llm | none_joke | 6575.3 | 3126.7 | 27.81 | 38.66 | 9420 | 3093 | 71202 | 71.6 | 11.0 |
| qwen3.5:2b-q8_0 | llm | see_en | 6721.3 | 3126.7 | 40.32 | 68.37 | 13523 | 7196 | 89373 | 74.4 | 8.5 |
| qwen3.5:2b-q8_0 | llm | services_en | 6246.0 | 3126.7 | 32.04 | 38.30 | 11006 | 4679 | 108295 | 72.4 | 29.0 |
| qwen3.5:2b-q8_0 | llm | stop_en1 | 6740.8 | 3126.7 | 36.64 | 62.30 | 15207 | 8880 | 150467 | 71.6 | 12.0 |
| qwen3.5:2b-q8_0 | llm | stop_en2 | 6612.9 | 3126.7 | 48.55 | 71.76 | 15913 | 9586 | 186802 | 74.2 | 13.5 |
| qwen3.5:2b-q8_0 | llm | topics_en | 6097.6 | 3126.7 | 24.89 | 10.46 | 5659 | -668 |  | 71.7 | 31.5 |
| qwen3.5:2b-q8_0 | llm | version_en | 6725.5 | 3126.7 | 34.41 | 53.01 | 12263 | 5936 | 80230 | 71.6 | 9.0 |
| qwen3.5:2b-q8_0 | llm | simple | 5921.7 | 3064.8 | 28.00 | 63.03 | 12506 | 6273 | 87732 | 70.0 | 12.8 |
| qwen3.5:2b-q8_0 | llm | medium | 6440.7 | 6822.7 | 48.14 | 74.91 | 15361 | 9038 | 237738 | 74.6 | 20.8 |
| qwen3.5:2b-q8_0 | llm | hard | 6540.3 | 6416.2 | 51.62 | 64.49 | 14168 | 7853 | 241053 | 74.6 | 20.2 |
| qwen3.5:2b-q8_0 | llm | actions_en | 6548.8 | 3126.7 | 26.34 | 40.15 | 7730 | 1402 | 71890 | 70.7 | 11.5 |
| qwen3.5:2b-q8_0 | llm | battery_en1 | 6063.1 | 3126.7 | 32.50 | 26.05 | 7427 | 1100 |  | 73.8 | 32.5 |
| qwen3.5:2b-q8_0 | llm | battery_en2 | 6143.7 | 3126.7 | 35.74 | 45.83 | 10317 | 3989 | 105020 | 74.1 | 31.0 |
| qwen3.5:2b-q8_0 | llm | goto_backpack_en | 6630.4 | 3126.7 | 29.80 | 37.81 | 11245 | 4918 | 237761 | 72.4 | 14.0 |
| qwen3.5:2b-q8_0 | llm | goto_person_en | 6118.7 | 3126.7 | 45.22 | 56.21 | 13512 | 7185 | 225362 | 73.2 | 36.5 |
| qwen3.5:2b-q8_0 | llm | move_forward_en | 6635.4 | 3126.7 | 48.68 | 79.22 | 15561 | 9234 | 260585 | 74.5 | 19.0 |
| qwen3.5:2b-q8_0 | llm | move_left_en | 6742.6 | 3126.7 | 34.01 | 56.32 | 14327 | 8000 | 128700 | 71.2 | 11.0 |
| qwen3.5:2b-q8_0 | llm | nodes_en1 | 5964.4 | 3126.7 | 31.61 | 27.69 | 6857 | 530 |  | 73.4 | 32.5 |
| qwen3.5:2b-q8_0 | llm | nodes_en2 | 6070.9 | 3126.7 | 36.89 | 56.42 | 11442 | 5115 | 101633 | 72.2 | 29.0 |
| qwen3.5:2b-q8_0 | llm | none_geo | 6726.6 | 3126.7 | 32.93 | 64.80 | 13737 | 7410 | 106042 | 71.4 | 9.0 |
| qwen3.5:2b-q8_0 | llm | none_hello | 6173.3 | 3126.7 | 28.95 | 32.22 | 9781 | 3454 | 90700 | 69.0 | 31.5 |
| qwen3.5:2b-q8_0 | llm | none_joke | 6215.9 | 3126.7 | 30.73 | 39.78 | 9570 | 3243 | 114728 | 71.2 | 33.0 |
| qwen3.5:2b-q8_0 | llm | see_en | 6602.5 | 3126.7 | 29.62 | 37.65 | 9759 | 3432 | 183483 | 72.4 | 13.5 |
| qwen3.5:2b-q8_0 | llm | services_en | 6594.1 | 3126.7 | 26.68 | 38.76 | 10035 | 3708 | 87565 | 72.2 | 11.0 |
| qwen3.5:2b-q8_0 | llm | stop_en1 | 6749.0 | 3126.7 | 35.40 | 65.98 | 16209 | 9882 | 205059 | 72.0 | 14.5 |
| qwen3.5:2b-q8_0 | llm | stop_en2 | 6139.5 | 3126.7 | 36.66 | 45.01 | 10855 | 4528 | 233319 | 74.1 | 32.0 |
| qwen3.5:2b-q8_0 | llm | topics_en | 6016.6 | 3126.7 | 35.11 | 46.69 | 10079 | 3752 | 98419 | 71.9 | 28.0 |
| qwen3.5:2b-q8_0 | llm | version_en | 6649.3 | 3126.7 | 36.33 | 71.89 | 14542 | 8215 | 102252 | 73.8 | 9.0 |
| qwen3.5:2b-q8_0 | llm | simple | 6054.9 | 3064.8 | 26.75 | 57.22 | 12974 | 6741 | 102356 | 69.5 | 9.9 |
| qwen3.5:2b-q8_0 | llm | medium | 6279.8 | 6822.7 | 45.04 | 59.44 | 12790 | 6466 | 402606 | 74.8 | 37.5 |
| qwen3.5:2b-q8_0 | llm | hard | 6379.7 | 6416.2 | 50.06 | 62.38 | 13742 | 7427 | 236153 | 74.1 | 24.4 |
| qwen3.5:2b-q8_0 | llm | actions_en | 6132.7 | 3126.7 | 28.62 | 42.68 | 10842 | 4515 | 114544 | 70.2 | 29.5 |
| qwen3.5:2b-q8_0 | llm | battery_en1 | 6707.5 | 3126.7 | 28.79 | 63.72 | 13746 | 7419 | 96373 | 72.2 | 9.0 |
| qwen3.5:2b-q8_0 | llm | battery_en2 | 6713.0 | 3126.7 | 35.49 | 70.45 | 13526 | 7198 | 110781 | 74.6 | 10.5 |
| qwen3.5:2b-q8_0 | llm | goto_backpack_en | 6572.6 | 3126.7 | 36.62 | 46.86 | 12022 | 5695 | 233864 | 73.1 | 14.5 |
| qwen3.5:2b-q8_0 | llm | goto_person_en | 6720.4 | 3126.7 | 33.31 | 67.58 | 15306 | 8979 | 174937 | 71.5 | 13.5 |
| qwen3.5:2b-q8_0 | llm | move_forward_en | 6497.7 | 3126.7 | 33.50 | 22.53 | 8398 | 2071 |  | 72.5 | 18.0 |
| qwen3.5:2b-q8_0 | llm | move_left_en | 6651.3 | 3126.7 | 33.88 | 74.46 | 14934 | 8607 | 168429 | 71.8 | 13.0 |
| qwen3.5:2b-q8_0 | llm | nodes_en1 | 6071.1 | 3126.7 | 35.14 | 49.02 | 11622 | 5295 | 242035 | 74.0 | 31.0 |
| qwen3.5:2b-q8_0 | llm | nodes_en2 | 6664.2 | 3126.7 | 27.98 | 67.56 | 13924 | 7597 | 95195 | 71.7 | 9.0 |
| qwen3.5:2b-q8_0 | llm | none_geo | 6473.5 | 3126.7 | 40.85 | 58.05 | 11817 | 5490 | 126810 | 73.3 | 11.5 |
| qwen3.5:2b-q8_0 | llm | none_hello | 6661.9 | 3126.7 | 31.22 | 67.17 | 15695 | 9368 | 136890 | 72.1 | 10.5 |
| qwen3.5:2b-q8_0 | llm | none_joke | 6815.2 | 3126.7 | 31.79 | 66.61 | 14332 | 8004 | 125409 | 72.2 | 10.5 |
| qwen3.5:2b-q8_0 | llm | see_en | 6139.7 | 3126.7 | 29.81 | 44.26 | 11084 | 4757 | 129569 | 69.8 | 34.5 |
| qwen3.5:2b-q8_0 | llm | services_en | 6231.2 | 3126.7 | 35.06 | 42.88 | 10008 | 3681 | 116924 | 74.1 | 31.0 |
| qwen3.5:2b-q8_0 | llm | stop_en1 | 6686.2 | 3126.7 | 34.47 | 69.80 | 14273 | 7946 | 198406 | 70.8 | 15.5 |
| qwen3.5:2b-q8_0 | llm | stop_en2 | 6459.4 | 3126.7 | 22.81 | 3.92 | 4819 | -1508 |  | 69.3 | 13.0 |
| qwen3.5:2b-q8_0 | llm | topics_en | 6099.9 | 3126.7 | 25.08 | 6.95 | 5337 | -990 |  | 69.7 | 31.5 |
| qwen3.5:2b-q8_0 | llm | version_en | 6673.9 | 3126.7 | 29.93 | 63.45 | 13856 | 7528 | 106343 | 71.0 | 10.0 |
| qwen3.5:4b-q4_K_M | llm | medium | 5498.8 | 2986.4 | 47.35 | 24.53 | 6728 | 1046 |  | 63.9 | 53.4 |
| qwen3.5:4b-q4_K_M | llm | hard | 5688.4 | 3370.0 | 51.36 | 9.99 | 6833 | 350 |  | 63.9 | 52.3 |
| qwen3.5:4b-q4_K_M | llm | simple | 5665.1 | 2956.2 | 50.56 | 16.26 | 6847 | 388 |  | 64.4 | 52.9 |
| qwen3.5:4b-q4_K_M | llm | simple | 5679.6 | 2956.2 | 50.36 | 13.96 | 6856 | 397 |  | 63.8 | 52.3 |
| qwen3.5:4b-q4_K_M | llm | medium | 5526.2 | 2986.4 | 47.84 | 22.04 | 6773 | 1090 |  | 64.1 | 52.4 |
| qwen3.5:4b-q4_K_M | llm | hard | 5692.6 | 3370.0 | 51.31 | 10.09 | 6864 | 381 |  | 64.4 | 52.8 |
| qwen3.5:4b-q4_K_M | llm | simple | 5647.0 | 2956.2 | 44.99 | 22.59 | 7655 | 1197 | 199575 | 67.7 | 49.7 |
| qwen3.5:4b-q4_K_M | llm | medium | 5509.3 | 2986.4 | 47.36 | 21.63 | 6801 | 1118 |  | 63.9 | 53.6 |
| qwen3.5:4b-q4_K_M | llm | hard | 5703.3 | 3370.0 | 51.34 | 10.14 | 6896 | 413 |  | 64.6 | 52.5 |
| qwen3.5:4b-q4_K_M | llm | simple | 5705.4 | 2956.2 | 50.30 | 13.67 | 6823 | 365 |  | 63.8 | 52.5 |
| qwen3.5:4b-q4_K_M | llm | medium | 5532.9 | 2986.4 | 47.90 | 20.13 | 6760 | 1078 |  | 64.1 | 53.2 |
| qwen3.5:4b-q4_K_M | llm | hard | 5711.6 | 3370.0 | 51.12 | 10.29 | 6923 | 441 |  | 64.2 | 52.3 |
| qwen3.5:4b-q4_K_M | llm | simple | 5756.6 | 2956.2 | 47.49 | 22.49 | 7751 | 1293 | 233955 | 67.6 | 48.3 |
| qwen3.5:4b-q4_K_M | llm | medium | 5459.1 | 2986.4 | 47.36 | 21.22 | 6771 | 1089 |  | 63.6 | 53.3 |
| qwen3.5:4b-q4_K_M | llm | hard | 5690.2 | 3370.0 | 51.28 | 9.36 | 6854 | 371 |  | 63.9 | 52.4 |
| tev1:0.8b | s1 | medium | 4735.2 | 4679.7 | 39.74 | 47.60 | 12211 | 2879 | 4407 | 73.3 | 2.3 |
| tev1:0.8b | s1 | hard | 4792.9 | 4758.9 | 42.28 | 59.65 | 12038 | 1094 | 5539 | 74.1 | 2.3 |
| tev1:0.8b | s1 | simple | 4619.4 | 3099.6 | 35.70 | 31.98 | 10853 | 1063 | 4140 | 72.9 | 2.5 |
| tev1:0.8b | s1 | simple | 4622.8 | 3099.6 | 36.10 | 54.90 | 11692 | 1903 | 5694 | 73.1 | 2.7 |
| tev1:0.8b | s1 | medium | 4738.6 | 4679.7 | 40.62 | 43.47 | 10288 | 956 | 4812 | 73.8 | 2.9 |
| tev1:0.8b | s1 | hard | 4797.9 | 4758.9 | 41.42 | 53.53 | 10568 | -377 | 6759 | 74.2 | 2.8 |
| tev1:0.8b | s1 | simple | 4624.0 | 3099.6 | 36.17 | 53.97 | 11257 | 1467 | 8126 | 73.4 | 2.7 |
| tev1:0.8b | s1 | medium | 4739.5 | 4679.7 | 40.22 | 47.05 | 9714 | 382 | 6711 | 74.0 | 2.9 |
| tev1:0.8b | s1 | hard | 4799.1 | 4758.9 | 39.32 | 57.77 | 12295 | 1351 | 11234 | 74.2 | 2.6 |
| tev1:0.8b | s1 | simple | 4624.7 | 3099.6 | 36.49 | 67.22 | 13107 | 3318 | 15940 | 74.0 | 3.2 |
| tev1:0.8b | s1 | medium | 4740.7 | 4679.7 | 42.15 | 62.33 | 12616 | 3284 | 14900 | 74.2 | 3.2 |
| tev1:0.8b | s1 | hard | 4800.3 | 4758.9 | 40.76 | 65.09 | 12880 | 1935 | 19072 | 74.3 | 3.6 |
| tev1:0.8b | s1 | simple | 4620.8 | 3099.6 | 35.65 | 80.31 | 13722 | 3932 | 22650 | 74.1 | 3.6 |
| tev1:0.8b | s1 | medium | 4736.1 | 4679.7 | 40.34 | 72.76 | 12859 | 3527 | 31237 | 75.2 | 4.5 |
| tev1:0.8b | s1 | hard | 4793.7 | 4758.9 | 41.11 | 63.28 | 13849 | 2904 | 24281 | 74.9 | 3.8 |
| tev1:0.8b-bf16 | s1 | medium | 5135.6 | 5079.1 | 37.54 | 22.45 | 6706 | 846 | 2371 | 59.9 | 2.5 |
| tev1:0.8b-bf16 | s1 | hard | 5180.4 | 5161.5 | 39.28 | 29.67 | 7075 | 838 | 3025 | 62.2 | 2.5 |
| tev1:0.8b-bf16 | s1 | simple | 5052.3 | 2148.8 | 37.13 | 40.28 | 7242 | 1437 | 2660 | 58.9 | 2.3 |
| tev1:0.8b-bf16 | s1 | actions_en | 5423.1 | 2858.8 | 42.15 | 33.42 | 7510 | 1664 | 3393 | 68.3 | 2.1 |
| tev1:0.8b-bf16 | s1 | battery_en1 | 5381.5 | 2858.8 | 45.46 | 43.92 | 8508 | 2662 | 3869 | 68.5 | 3.5 |
| tev1:0.8b-bf16 | s1 | battery_en2 | 5439.2 | 2858.8 | 44.11 | 11.76 | 7156 | 1309 | 3177 | 68.0 | 3.4 |
| tev1:0.8b-bf16 | s1 | goto_backpack_en | 5454.0 | 2858.8 | 41.68 | 40.60 | 9451 | 3605 | 6684 | 68.9 | 2.8 |
| tev1:0.8b-bf16 | s1 | goto_person_en | 5404.4 | 2858.8 | 43.82 | 39.85 | 8849 | 3003 | 5853 | 68.9 | 2.7 |
| tev1:0.8b-bf16 | s1 | move_forward_en | 5399.3 | 2858.8 | 41.49 | 25.70 | 8491 | 2645 | 5114 | 69.1 | 2.5 |
| tev1:0.8b-bf16 | s1 | move_left_en | 5376.1 | 2858.8 | 44.27 | 37.67 | 8404 | 2557 | 5108 | 68.7 | 2.4 |
| tev1:0.8b-bf16 | s1 | nodes_en1 | 5450.4 | 2858.8 | 45.68 | 46.78 | 9180 | 3333 | 4083 | 68.9 | 2.3 |
| tev1:0.8b-bf16 | s1 | nodes_en2 | 5431.7 | 2858.8 | 46.08 | 30.57 | 7941 | 2094 | 3555 | 68.8 | 2.7 |
| tev1:0.8b-bf16 | s1 | none_geo | 5433.8 | 2858.8 | 44.57 | 35.68 | 7550 | 1703 | 3518 | 68.7 | 2.4 |
| tev1:0.8b-bf16 | s1 | none_hello | 5390.1 | 2858.8 | 42.68 | 33.85 | 7311 | 1465 | 3276 | 68.7 | 2.5 |
| tev1:0.8b-bf16 | s1 | none_joke | 5392.9 | 2858.8 | 42.73 | 38.13 | 8323 | 2477 | 3668 | 68.8 | 2.5 |
| tev1:0.8b-bf16 | s1 | see_en | 5447.1 | 2858.8 | 44.71 | 30.00 | 8520 | 2673 | 3776 | 68.8 | 2.6 |
| tev1:0.8b-bf16 | s1 | services_en | 5393.2 | 2858.8 | 42.46 | 21.00 | 6906 | 1060 | 3110 | 68.0 | 2.4 |
| tev1:0.8b-bf16 | s1 | stop_en1 | 5376.2 | 2858.8 | 42.22 | 31.70 | 7742 | 1895 | 3554 | 68.3 | 3.0 |
| tev1:0.8b-bf16 | s1 | stop_en2 | 5416.6 | 2858.8 | 42.97 | 8.13 | 7275 | 1429 | 3216 | 68.3 | 2.9 |
| tev1:0.8b-bf16 | s1 | topics_en | 5378.4 | 2858.8 | 43.61 | 40.18 | 8772 | 2926 | 3858 | 68.3 | 2.4 |
| tev1:0.8b-bf16 | s1 | version_en | 5423.4 | 2858.8 | 44.36 | 23.18 | 7174 | 1328 | 3185 | 68.8 | 2.4 |
| tev1:0.8b-bf16 | s1 | simple | 5056.7 | 2148.8 | 36.77 | 41.27 | 7732 | 1928 | 3681 | 58.7 | 2.5 |
| tev1:0.8b-bf16 | s1 | medium | 5142.7 | 5079.1 | 38.69 | 47.47 | 7614 | 1755 | 3626 | 60.7 | 2.5 |
| tev1:0.8b-bf16 | s1 | hard | 5182.9 | 5161.5 | 40.12 | 38.63 | 7279 | 1042 | 4591 | 61.6 | 2.8 |
| tev1:0.8b-bf16 | s1 | simple | 5057.6 | 2148.8 | 37.53 | 36.28 | 7670 | 1866 | 5082 | 59.1 | 2.5 |
| tev1:0.8b-bf16 | s1 | medium | 5142.0 | 5079.1 | 39.36 | 41.33 | 8562 | 2702 | 5566 | 60.8 | 2.8 |
| tev1:0.8b-bf16 | s1 | hard | 5184.4 | 5161.5 | 38.97 | 38.18 | 8416 | 2180 | 7475 | 62.4 | 2.8 |
| tev1:0.8b-bf16 | s1 | actions_en | 5543.9 | 2858.8 | 45.08 | 30.12 | 9057 | 3210 | 5588 | 68.8 | 2.8 |
| tev1:0.8b-bf16 | s1 | battery_en1 | 5332.8 | 2858.8 | 43.77 | 32.39 | 7531 | 1684 | 4622 | 67.4 | 3.2 |
| tev1:0.8b-bf16 | s1 | battery_en2 | 5519.9 | 2858.8 | 45.45 | 30.32 | 7525 | 1678 | 4689 | 69.1 | 3.3 |
| tev1:0.8b-bf16 | s1 | goto_backpack_en | 5332.9 | 2858.8 | 42.24 | 33.88 | 9271 | 3424 | 8163 | 68.4 | 2.7 |
| tev1:0.8b-bf16 | s1 | goto_person_en | 5367.7 | 2858.8 | 42.61 | 41.65 | 10009 | 4162 | 8679 | 69.2 | 2.7 |
| tev1:0.8b-bf16 | s1 | move_forward_en | 5319.6 | 2858.8 | 41.01 | 49.50 | 10102 | 4256 | 7722 | 69.1 | 2.7 |
| tev1:0.8b-bf16 | s1 | move_left_en | 5423.9 | 2858.8 | 43.14 | 37.95 | 7946 | 2100 | 6113 | 69.2 | 2.9 |
| tev1:0.8b-bf16 | s1 | nodes_en1 | 5475.8 | 2858.8 | 45.52 | 41.60 | 8644 | 2797 | 5374 | 68.7 | 2.6 |
| tev1:0.8b-bf16 | s1 | nodes_en2 | 5475.2 | 2858.8 | 43.76 | 28.58 | 8821 | 2974 | 5519 | 69.3 | 2.5 |
| tev1:0.8b-bf16 | s1 | none_geo | 5402.1 | 2858.8 | 42.75 | 39.78 | 8906 | 3059 | 5586 | 68.5 | 2.8 |
| tev1:0.8b-bf16 | s1 | none_hello | 5442.6 | 2858.8 | 42.38 | 50.30 | 10986 | 5140 | 6842 | 69.2 | 2.2 |
| tev1:0.8b-bf16 | s1 | none_joke | 5472.4 | 2858.8 | 43.22 | 32.05 | 8977 | 3131 | 5614 | 69.3 | 2.6 |
| tev1:0.8b-bf16 | s1 | see_en | 5357.8 | 2858.8 | 45.06 | 31.61 | 8393 | 2547 | 5250 | 69.0 | 3.2 |
| tev1:0.8b-bf16 | s1 | services_en | 5393.4 | 2858.8 | 42.63 | 30.12 | 8138 | 2292 | 5067 | 68.7 | 2.8 |
| tev1:0.8b-bf16 | s1 | stop_en1 | 5483.1 | 2858.8 | 45.24 | 41.71 | 8690 | 2843 | 5400 | 69.1 | 3.1 |
| tev1:0.8b-bf16 | s1 | stop_en2 | 5415.7 | 2858.8 | 42.58 | 23.16 | 7880 | 2033 | 4931 | 68.7 | 3.1 |
| tev1:0.8b-bf16 | s1 | topics_en | 5390.2 | 2858.8 | 44.01 | 38.37 | 9188 | 3342 | 5783 | 69.5 | 2.5 |
| tev1:0.8b-bf16 | s1 | version_en | 5430.5 | 2858.8 | 42.68 | 37.42 | 8522 | 2676 | 5356 | 69.3 | 2.8 |
| tev1:0.8b-bf16 | s1 | simple | 5058.9 | 2148.8 | 36.61 | 47.68 | 9116 | 3312 | 9725 | 59.8 | 3.1 |
| tev1:0.8b-bf16 | s1 | medium | 5143.2 | 5079.1 | 37.91 | 45.90 | 9412 | 3552 | 9957 | 61.3 | 3.1 |
| tev1:0.8b-bf16 | s1 | hard | 5184.4 | 5161.5 | 38.48 | 54.12 | 10522 | 4286 | 13384 | 63.1 | 3.1 |
| tev1:0.8b-bf16 | s1 | actions_en | 5397.0 | 2858.8 | 43.07 | 41.30 | 10134 | 4288 | 10515 | 69.5 | 3.0 |
| tev1:0.8b-bf16 | s1 | battery_en1 | 5412.9 | 2858.8 | 45.23 | 32.91 | 9090 | 3244 | 9329 | 69.7 | 4.3 |
| tev1:0.8b-bf16 | s1 | battery_en2 | 5389.2 | 2858.8 | 43.70 | 39.83 | 9306 | 3459 | 9680 | 69.2 | 4.1 |
| tev1:0.8b-bf16 | s1 | goto_backpack_en | 5449.5 | 2858.8 | 44.86 | 45.68 | 10661 | 4814 | 13234 | 69.6 | 3.2 |
| tev1:0.8b-bf16 | s1 | goto_person_en | 5446.4 | 2858.8 | 42.47 | 51.08 | 10013 | 4166 | 12064 | 69.6 | 3.2 |
| tev1:0.8b-bf16 | s1 | move_forward_en | 5480.1 | 2858.8 | 43.79 | 43.35 | 10827 | 4980 | 12338 | 69.5 | 3.2 |
| tev1:0.8b-bf16 | s1 | move_left_en | 5488.6 | 2858.8 | 43.50 | 50.66 | 9957 | 4110 | 11545 | 69.9 | 3.2 |
| tev1:0.8b-bf16 | s1 | nodes_en1 | 5373.4 | 2858.8 | 42.61 | 43.11 | 10341 | 4494 | 10734 | 69.0 | 3.1 |
| tev1:0.8b-bf16 | s1 | nodes_en2 | 5367.9 | 2858.8 | 43.63 | 44.08 | 9875 | 4028 | 10208 | 69.4 | 3.1 |
| tev1:0.8b-bf16 | s1 | none_geo | 5420.8 | 2858.8 | 42.41 | 40.93 | 9907 | 4060 | 10228 | 68.7 | 3.0 |
| tev1:0.8b-bf16 | s1 | none_hello | 5449.5 | 2858.8 | 45.01 | 39.12 | 9999 | 4153 | 10292 | 69.7 | 2.9 |
| tev1:0.8b-bf16 | s1 | none_joke | 5436.5 | 2858.8 | 42.53 | 41.63 | 10605 | 4759 | 10966 | 69.6 | 3.0 |
| tev1:0.8b-bf16 | s1 | see_en | 5331.2 | 2858.8 | 41.88 | 39.67 | 9376 | 3529 | 9614 | 69.5 | 3.4 |
| tev1:0.8b-bf16 | s1 | services_en | 5350.4 | 2858.8 | 42.01 | 41.98 | 9623 | 3776 | 9894 | 68.8 | 2.9 |
| tev1:0.8b-bf16 | s1 | stop_en1 | 5424.6 | 2858.8 | 43.59 | 31.33 | 9638 | 3792 | 9867 | 69.4 | 3.6 |
| tev1:0.8b-bf16 | s1 | stop_en2 | 5403.1 | 2858.8 | 43.41 | 46.91 | 9481 | 3635 | 9929 | 69.1 | 3.5 |
| tev1:0.8b-bf16 | s1 | topics_en | 5512.0 | 2858.8 | 45.65 | 46.60 | 10514 | 4668 | 10699 | 69.8 | 3.0 |
| tev1:0.8b-bf16 | s1 | version_en | 5445.2 | 2858.8 | 42.46 | 43.23 | 9831 | 3984 | 10081 | 69.7 | 3.0 |
| tev1:0.8b-bf16 | s1 | simple | 5053.5 | 2148.8 | 36.21 | 56.29 | 10863 | 5058 | 15119 | 60.1 | 3.5 |
| tev1:0.8b-bf16 | s1 | medium | 5137.1 | 5079.1 | 37.88 | 56.08 | 10942 | 5082 | 21863 | 62.7 | 3.7 |
| tev1:0.8b-bf16 | s1 | hard | 5181.3 | 5161.5 | 38.55 | 58.90 | 11262 | 5025 | 17212 | 63.1 | 3.5 |
| tev1:0.8b-bf16 | s1 | actions_en | 5420.8 | 2858.8 | 44.38 | 50.22 | 11475 | 5628 | 21374 | 70.1 | 3.9 |
| tev1:0.8b-bf16 | s1 | battery_en1 | 5365.8 | 2858.8 | 42.18 | 55.42 | 10294 | 4447 | 13870 | 69.7 | 3.7 |
| tev1:0.8b-bf16 | s1 | battery_en2 | 5477.5 | 2858.8 | 45.96 | 45.49 | 11674 | 5827 | 15557 | 70.0 | 3.8 |
| tev1:0.8b-bf16 | s1 | goto_backpack_en | 5433.4 | 2858.8 | 44.07 | 59.01 | 11787 | 5940 | 17460 | 69.8 | 3.3 |
| tev1:0.8b-bf16 | s1 | goto_person_en | 5480.3 | 2858.8 | 43.60 | 49.58 | 11975 | 6128 | 18491 | 69.8 | 3.6 |
| tev1:0.8b-bf16 | s1 | move_forward_en | 5365.7 | 2858.8 | 41.45 | 51.98 | 11861 | 6015 | 17235 | 69.2 | 3.5 |
| tev1:0.8b-bf16 | s1 | move_left_en | 5408.4 | 2858.8 | 41.49 | 57.27 | 11349 | 5502 | 19222 | 70.8 | 3.9 |
| tev1:0.8b-bf16 | s1 | nodes_en1 | 5357.5 | 2858.8 | 41.69 | 48.38 | 10806 | 4959 | 14458 | 69.8 | 3.4 |
| tev1:0.8b-bf16 | s1 | nodes_en2 | 5523.2 | 2858.8 | 45.81 | 48.98 | 11134 | 5287 | 17657 | 70.5 | 4.0 |
| tev1:0.8b-bf16 | s1 | none_geo | 5456.0 | 2858.8 | 44.56 | 54.94 | 11394 | 5548 | 25886 | 70.2 | 4.3 |
| tev1:0.8b-bf16 | s1 | none_hello | 5400.2 | 2858.8 | 44.11 | 49.47 | 11717 | 5871 | 20835 | 69.9 | 3.7 |
| tev1:0.8b-bf16 | s1 | none_joke | 5415.4 | 2858.8 | 44.14 | 52.30 | 11144 | 5297 | 18342 | 70.0 | 3.6 |
| tev1:0.8b-bf16 | s1 | see_en | 5480.8 | 2858.8 | 44.87 | 35.08 | 10088 | 4242 | 13402 | 69.9 | 3.9 |
| tev1:0.8b-bf16 | s1 | services_en | 5352.6 | 2858.8 | 42.68 | 53.64 | 10625 | 4779 | 16729 | 69.5 | 3.7 |
| tev1:0.8b-bf16 | s1 | stop_en1 | 5508.6 | 2858.8 | 45.42 | 50.62 | 11008 | 5161 | 19549 | 70.5 | 4.1 |
| tev1:0.8b-bf16 | s1 | stop_en2 | 5541.1 | 2858.8 | 44.44 | 43.33 | 10233 | 4387 | 16558 | 71.0 | 4.7 |
| tev1:0.8b-bf16 | s1 | topics_en | 5410.0 | 2858.8 | 44.66 | 42.86 | 11225 | 5379 | 14883 | 69.8 | 3.3 |
| tev1:0.8b-bf16 | s1 | version_en | 5351.6 | 2858.8 | 42.27 | 47.10 | 10735 | 4888 | 14474 | 69.3 | 3.3 |
| tev1:4b-q4_K_M | s1 | medium | 7011.1 | 6956.8 | 40.94 | 54.17 | 9133 | 3101 | 12567 | 71.8 | 3.4 |
| tev1:4b-q4_K_M | s1 | hard | 7042.9 | 7020.6 | 45.03 | 52.71 | 10444 | 3958 | 24703 | 73.4 | 4.3 |
| tev1:4b-q4_K_M | s1 | simple | 6936.1 | 2108.2 | 39.39 | 53.27 | 8902 | 2896 | 13343 | 73.0 | 3.5 |
| tev1:4b-q4_K_M | s1 | actions_en | 6812.6 | 6844.8 | 37.43 | 43.99 | 8852 | 2708 | 16465 | 72.2 | 3.8 |
| tev1:4b-q4_K_M | s1 | battery_en1 | 7089.0 | 6844.8 | 42.32 | 45.34 | 8871 | 2726 | 16686 | 72.1 | 4.8 |
| tev1:4b-q4_K_M | s1 | battery_en2 | 6824.0 | 6844.8 | 38.07 | 42.46 | 8601 | 2457 | 16194 | 72.2 | 4.7 |
| tev1:4b-q4_K_M | s1 | goto_backpack_en | 6517.6 | 6844.8 | 33.01 | 52.66 | 9518 | 3374 | 26299 | 72.6 | 4.8 |
| tev1:4b-q4_K_M | s1 | goto_person_en | 6644.8 | 6844.8 | 36.23 | 55.40 | 10028 | 3884 | 27775 | 72.4 | 4.6 |
| tev1:4b-q4_K_M | s1 | move_forward_en | 6622.5 | 6844.8 | 35.41 | 57.29 | 10082 | 3938 | 23784 | 70.5 | 4.4 |
| tev1:4b-q4_K_M | s1 | move_left_en | 6620.1 | 6844.8 | 34.91 | 47.79 | 10025 | 3881 | 23279 | 72.4 | 4.2 |
| tev1:4b-q4_K_M | s1 | nodes_en1 | 6698.0 | 6844.8 | 36.15 | 46.98 | 8778 | 2634 | 16657 | 72.0 | 3.9 |
| tev1:4b-q4_K_M | s1 | nodes_en2 | 6833.1 | 6844.8 | 38.60 | 52.97 | 10050 | 3906 | 18588 | 72.6 | 3.8 |
| tev1:4b-q4_K_M | s1 | none_geo | 6701.9 | 6844.8 | 34.57 | 46.93 | 8984 | 2839 | 16404 | 72.4 | 3.9 |
| tev1:4b-q4_K_M | s1 | none_hello | 6758.4 | 6844.8 | 36.89 | 50.61 | 8967 | 2823 | 16833 | 72.6 | 3.8 |
| tev1:4b-q4_K_M | s1 | none_joke | 6941.4 | 6844.8 | 40.68 | 49.22 | 9912 | 3768 | 18988 | 73.0 | 3.9 |
| tev1:4b-q4_K_M | s1 | see_en | 6689.6 | 6844.8 | 36.32 | 48.60 | 9338 | 3194 | 17686 | 72.4 | 4.0 |
| tev1:4b-q4_K_M | s1 | services_en | 6624.9 | 6844.8 | 33.44 | 45.39 | 8512 | 2368 | 15793 | 71.7 | 4.0 |
| tev1:4b-q4_K_M | s1 | stop_en1 | 6895.0 | 6844.8 | 38.04 | 45.01 | 8737 | 2593 | 16492 | 72.9 | 4.7 |
| tev1:4b-q4_K_M | s1 | stop_en2 | 6652.7 | 6844.8 | 34.29 | 48.93 | 8774 | 2630 | 16200 | 72.5 | 4.2 |
| tev1:4b-q4_K_M | s1 | topics_en | 6917.1 | 6844.8 | 39.32 | 51.33 | 9779 | 3635 | 18612 | 72.7 | 4.0 |
| tev1:4b-q4_K_M | s1 | version_en | 6632.1 | 6844.8 | 33.68 | 43.94 | 8745 | 2601 | 16231 | 71.8 | 3.9 |
| tev1:4b-q4_K_M | s1 | simple | 6937.7 | 2108.2 | 39.98 | 53.12 | 9252 | 3247 | 17725 | 72.6 | 4.0 |
| tev1:4b-q4_K_M | s1 | medium | 7015.1 | 6956.8 | 43.44 | 47.71 | 9934 | 3903 | 19255 | 72.1 | 4.1 |
| tev1:4b-q4_K_M | s1 | hard | 7045.5 | 7020.6 | 46.33 | 56.46 | 11340 | 4854 | 32931 | 73.7 | 4.9 |
| tev1:4b-q4_K_M | s1 | simple | 6939.8 | 2108.2 | 40.31 | 60.35 | 10501 | 4496 | 29813 | 72.7 | 4.7 |
| tev1:4b-q4_K_M | s1 | medium | 7016.5 | 6956.8 | 42.31 | 61.25 | 10438 | 4406 | 29103 | 72.6 | 4.8 |
| tev1:4b-q4_K_M | s1 | hard | 7048.6 | 7020.6 | 45.00 | 72.45 | 11147 | 4661 | 42221 | 73.9 | 5.7 |
| tev1:4b-q4_K_M | s1 | actions_en | 6189.8 | 6844.8 | 25.09 | 50.41 | 9266 | 3122 | 23949 | 72.2 | 4.7 |
| tev1:4b-q4_K_M | s1 | battery_en1 | 7171.0 | 6844.8 | 43.29 | 59.15 | 10245 | 4101 | 28187 | 72.8 | 5.5 |
| tev1:4b-q4_K_M | s1 | battery_en2 | 6462.6 | 6844.8 | 30.66 | 37.75 | 8479 | 2335 | 22056 | 71.9 | 5.4 |
| tev1:4b-q4_K_M | s1 | goto_backpack_en | 7007.5 | 6844.8 | 40.01 | 62.51 | 10734 | 4589 | 39285 | 72.8 | 5.6 |
| tev1:4b-q4_K_M | s1 | goto_person_en | 6881.7 | 6844.8 | 39.41 | 67.47 | 11033 | 4889 | 40405 | 72.6 | 5.6 |
| tev1:4b-q4_K_M | s1 | move_forward_en | 6836.4 | 6844.8 | 39.87 | 57.67 | 10516 | 4372 | 34357 | 72.1 | 5.0 |
| tev1:4b-q4_K_M | s1 | move_left_en | 6802.4 | 6844.8 | 38.46 | 62.95 | 10565 | 4421 | 34149 | 72.6 | 5.2 |
| tev1:4b-q4_K_M | s1 | nodes_en1 | 6564.6 | 6844.8 | 31.44 | 53.17 | 10018 | 3874 | 26580 | 72.7 | 4.6 |
| tev1:4b-q4_K_M | s1 | nodes_en2 | 6741.1 | 6844.8 | 35.71 | 58.79 | 9810 | 3666 | 26090 | 72.7 | 4.7 |
| tev1:4b-q4_K_M | s1 | none_geo | 6659.7 | 6844.8 | 33.52 | 60.77 | 9708 | 3564 | 25958 | 72.5 | 4.6 |
| tev1:4b-q4_K_M | s1 | none_hello | 6681.5 | 6844.8 | 35.12 | 57.12 | 9932 | 3788 | 27054 | 72.6 | 4.8 |
| tev1:4b-q4_K_M | s1 | none_joke | 6718.7 | 6844.8 | 35.23 | 51.05 | 9409 | 3265 | 25344 | 73.1 | 4.9 |
| tev1:4b-q4_K_M | s1 | see_en | 7035.2 | 6844.8 | 41.25 | 57.24 | 10673 | 4529 | 29437 | 72.9 | 5.1 |
| tev1:4b-q4_K_M | s1 | services_en | 6800.7 | 6844.8 | 38.56 | 59.30 | 10260 | 4116 | 27774 | 72.9 | 4.7 |
| tev1:4b-q4_K_M | s1 | stop_en1 | 6736.1 | 6844.8 | 34.77 | 51.67 | 9668 | 3524 | 25787 | 72.8 | 5.1 |
| tev1:4b-q4_K_M | s1 | stop_en2 | 6643.8 | 6844.8 | 33.92 | 48.98 | 8842 | 2698 | 23859 | 72.7 | 5.2 |
| tev1:4b-q4_K_M | s1 | topics_en | 6776.5 | 6844.8 | 37.49 | 55.36 | 10270 | 4126 | 27767 | 72.5 | 4.6 |
| tev1:4b-q4_K_M | s1 | version_en | 6664.1 | 6844.8 | 33.52 | 63.23 | 9973 | 3829 | 26469 | 72.7 | 4.5 |
| tev1:4b-q4_K_M | s1 | simple | 6941.2 | 2108.2 | 41.14 | 66.10 | 11829 | 5824 | 58358 | 72.7 | 6.9 |
| tev1:4b-q4_K_M | s1 | medium | 7015.9 | 6956.8 | 43.16 | 73.89 | 11234 | 5202 | 55149 | 72.6 | 6.9 |
| tev1:4b-q4_K_M | s1 | hard | 7047.4 | 7020.6 | 47.02 | 62.96 | 12360 | 5874 | 73485 | 74.3 | 7.9 |
| tev1:4b-q4_K_M | s1 | actions_en | 6937.0 | 6844.8 | 41.27 | 64.47 | 12011 | 5867 | 57353 | 72.5 | 6.7 |
| tev1:4b-q4_K_M | s1 | battery_en1 | 6954.3 | 6844.8 | 41.32 | 60.70 | 11032 | 4888 | 53005 | 72.9 | 7.5 |
| tev1:4b-q4_K_M | s1 | battery_en2 | 6936.1 | 6844.8 | 40.39 | 57.65 | 11169 | 5025 | 53528 | 73.0 | 7.5 |
| tev1:4b-q4_K_M | s1 | goto_backpack_en | 6679.2 | 6844.8 | 37.08 | 66.12 | 11547 | 5403 | 64404 | 72.6 | 7.5 |
| tev1:4b-q4_K_M | s1 | goto_person_en | 6700.3 | 6844.8 | 37.08 | 68.29 | 12256 | 6112 | 67948 | 73.4 | 7.5 |
| tev1:4b-q4_K_M | s1 | move_forward_en | 6559.8 | 6844.8 | 35.47 | 63.13 | 11269 | 5125 | 59073 | 72.8 | 7.1 |
| tev1:4b-q4_K_M | s1 | move_left_en | 6588.6 | 6844.8 | 35.05 | 61.32 | 10655 | 4511 | 54698 | 73.1 | 7.3 |
| tev1:4b-q4_K_M | s1 | nodes_en1 | 7070.3 | 6844.8 | 44.02 | 65.13 | 11735 | 5591 | 56845 | 73.0 | 6.8 |
| tev1:4b-q4_K_M | s1 | nodes_en2 | 7064.7 | 6844.8 | 44.10 | 67.09 | 11768 | 5624 | 56946 | 72.9 | 6.8 |
| tev1:4b-q4_K_M | s1 | none_geo | 6651.4 | 6844.8 | 35.93 | 65.03 | 11072 | 4928 | 51897 | 73.0 | 6.7 |
| tev1:4b-q4_K_M | s1 | none_hello | 6712.6 | 6844.8 | 36.46 | 63.77 | 11282 | 5138 | 52470 | 72.3 | 6.6 |
| tev1:4b-q4_K_M | s1 | none_joke | 6818.0 | 6844.8 | 37.34 | 61.18 | 10971 | 4827 | 51434 | 73.1 | 6.8 |
| tev1:4b-q4_K_M | s1 | see_en | 6677.1 | 6844.8 | 36.62 | 69.32 | 11138 | 4994 | 53017 | 70.2 | 6.6 |
| tev1:4b-q4_K_M | s1 | services_en | 6722.8 | 6844.8 | 36.88 | 66.33 | 10933 | 4789 | 52200 | 72.6 | 6.8 |
| tev1:4b-q4_K_M | s1 | stop_en1 | 6980.8 | 6844.8 | 41.69 | 64.24 | 11265 | 5121 | 53315 | 72.8 | 7.1 |
| tev1:4b-q4_K_M | s1 | stop_en2 | 7119.6 | 6844.8 | 42.43 | 64.05 | 11447 | 5303 | 54618 | 72.9 | 7.2 |
| tev1:4b-q4_K_M | s1 | topics_en | 6469.9 | 6844.8 | 32.41 | 67.58 | 10997 | 4853 | 49581 | 73.0 | 6.5 |
| tev1:4b-q4_K_M | s1 | version_en | 6832.9 | 6844.8 | 39.01 | 69.14 | 11880 | 5736 | 55605 | 72.9 | 6.5 |
| tev1:4b-q4_K_M | s1 | simple | 6937.3 | 2108.2 | 40.78 | 73.62 | 12463 | 6458 | 83135 | 74.2 | 8.5 |
| tev1:4b-q4_K_M | s1 | medium | 7009.7 | 6956.8 | 42.94 | 72.47 | 12215 | 6184 | 80557 | 72.7 | 8.7 |
| tev1:4b-q4_K_M | s1 | hard | 7042.2 | 7020.6 | 45.77 | 72.81 | 12638 | 6153 | 95074 | 73.9 | 9.5 |
| tev1:4b-q4_K_M | s1 | actions_en | 6515.9 | 6844.8 | 33.54 | 71.28 | 11154 | 5010 | 69005 | 73.5 | 8.4 |
| tev1:4b-q4_K_M | s1 | battery_en1 | 6736.4 | 6844.8 | 36.82 | 64.15 | 11533 | 5389 | 74014 | 72.6 | 9.1 |
| tev1:4b-q4_K_M | s1 | battery_en2 | 6432.2 | 6844.8 | 32.59 | 66.44 | 10832 | 4688 | 66143 | 72.8 | 8.4 |
| tev1:4b-q4_K_M | s1 | goto_backpack_en | 6819.6 | 6844.8 | 39.26 | 70.32 | 12390 | 6246 | 90831 | 73.2 | 9.1 |
| tev1:4b-q4_K_M | s1 | goto_person_en | 6574.4 | 6844.8 | 36.19 | 72.00 | 11757 | 5613 | 83062 | 73.5 | 8.9 |
| tev1:4b-q4_K_M | s1 | move_forward_en | 6915.8 | 6844.8 | 42.02 | 68.09 | 12215 | 6071 | 85382 | 73.4 | 8.7 |
| tev1:4b-q4_K_M | s1 | move_left_en | 6958.3 | 6844.8 | 42.78 | 74.79 | 12240 | 6096 | 84951 | 73.4 | 8.7 |
| tev1:4b-q4_K_M | s1 | nodes_en1 | 6715.2 | 6844.8 | 37.36 | 73.92 | 11248 | 5104 | 72503 | 72.9 | 8.5 |
| tev1:4b-q4_K_M | s1 | nodes_en2 | 6157.2 | 6844.8 | 26.79 | 65.95 | 10914 | 4770 | 65260 | 72.2 | 7.9 |
| tev1:4b-q4_K_M | s1 | none_geo | 6864.3 | 6844.8 | 39.71 | 72.30 | 12086 | 5942 | 77082 | 73.2 | 8.5 |
| tev1:4b-q4_K_M | s1 | none_hello | 6792.6 | 6844.8 | 37.11 | 68.10 | 11910 | 5766 | 75704 | 73.1 | 8.6 |
| tev1:4b-q4_K_M | s1 | none_joke | 7142.3 | 6844.8 | 44.37 | 71.63 | 12367 | 6223 | 79801 | 73.1 | 8.2 |
| tev1:4b-q4_K_M | s1 | see_en | 6718.4 | 6844.8 | 37.69 | 64.54 | 11314 | 5170 | 70860 | 73.3 | 8.2 |
| tev1:4b-q4_K_M | s1 | services_en | 6874.9 | 6844.8 | 39.21 | 71.03 | 11643 | 5499 | 74710 | 72.4 | 8.7 |
| tev1:4b-q4_K_M | s1 | stop_en1 | 6291.2 | 6844.8 | 28.98 | 64.04 | 11174 | 5030 | 66994 | 72.1 | 8.4 |
| tev1:4b-q4_K_M | s1 | stop_en2 | 6347.0 | 6844.8 | 29.63 | 63.93 | 10891 | 4747 | 65023 | 73.4 | 8.5 |
| tev1:4b-q4_K_M | s1 | topics_en | 6950.9 | 6844.8 | 42.53 | 69.32 | 12232 | 6088 | 79103 | 72.6 | 8.4 |
| tev1:4b-q4_K_M | s1 | version_en | 7039.4 | 6844.8 | 40.74 | 69.37 | 11608 | 5464 | 74906 | 73.4 | 8.4 |


Energy is `mean VDD_IN power x decision time` (the requests without a decision time have no energy): an estimate for the whole board, not for Ollama alone. With the 1 s sampling, requests shorter than about 2 s are averaged over one or two samples.
