# Benchmark report

17 run(s).

## Runs

| run | backend | model | digest | ollama | tools | order | sets | selection only | deterministic | ollama options | n | completed | tegrastats | note |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 20261116-084549_s1_tev1-0.8b-bf16 | s1 | tev1:0.8b-bf16 | e3e061c8b4e6 | 0.40.6 | 121ada5db163c750 | shuffle | 5 | False |  | {} | 10 | True | recording | batch=look_around2 run=id-see_en__sweep rename look_around |
| 20261116-083905_s1_tev1-0.8b-bf16 | s1 | tev1:0.8b-bf16 | e3e061c8b4e6 | 0.40.6 | 121ada5db163c750 | shuffle | 5 | False | True | {} | 10 | True | recording | batch=look_around2 run=medium__sweep rename look_around |
| 20261117-090006_llm_granite4-350m | llm | granite4:350m | 5eee845b49c4 | 0.40.6 | 121ada5db163c750 | shuffle | 5 | True | True | {"num_ctx": 8192} | 10 | True | recording | batch=look_around2_granite4-350m run=id-see_en__sweep rename look_around |
| 20261117-092322_llm_granite4-3b | llm | granite4:3b | 89962fcc7523 | 0.40.6 | 121ada5db163c750 | shuffle | 5 | True |  | {"num_ctx": 8192} | 10 | True | recording | batch=look_around2_granite4-3b run=id-see_en__sweep rename look_around |
| 20261117-091009_llm_granite4-3b | llm | granite4:3b | 89962fcc7523 | 0.40.6 | 121ada5db163c750 | shuffle | 5 | True | True | {"num_ctx": 8192} | 10 | True | recording | batch=look_around2_granite4-3b run=medium__sweep rename look_around |
| 20261123-123736_llm_lfm2.5-thinking-1.2b-bf16 | llm | lfm2.5-thinking:1.2b-bf16 | 7a6bd9bb72a7 | 0.40.6 | 121ada5db163c750 | shuffle | 5 | True |  | {"num_ctx": 8192} | 10 | True | recording | batch=look_around2_lfm2-5-thinking-1-2b-bf16 run=id-see_en__sweep rename look_around |
| 20261123-121109_llm_lfm2.5-thinking-1.2b-bf16 | llm | lfm2.5-thinking:1.2b-bf16 | 7a6bd9bb72a7 | 0.40.6 | 121ada5db163c750 | shuffle | 5 | True | True | {"num_ctx": 8192} | 10 | True | recording | batch=look_around2_lfm2-5-thinking-1-2b-bf16 run=medium__sweep rename look_around |
| 20261123-132207_llm_nemotron-3-nano-4b-q4_K_M | llm | nemotron-3-nano:4b-q4_K_M | 6cc467f05439 | 0.40.6 | 121ada5db163c750 | shuffle | 5 | True |  | {"num_ctx": 8192} | 10 | True | recording | batch=look_around2_nemotron-3-nano-4b-q4_K_M run=id-see_en__sweep rename look_around |
| 20261123-130222_llm_nemotron-3-nano-4b-q4_K_M | llm | nemotron-3-nano:4b-q4_K_M | 6cc467f05439 | 0.40.6 | 121ada5db163c750 | shuffle | 5 | True | True | {"num_ctx": 8192} | 10 | True | recording | batch=look_around2_nemotron-3-nano-4b-q4_K_M run=medium__sweep rename look_around |
| 20261117-100927_llm_qwen3.5-0.8b-bf16 | llm | qwen3.5:0.8b-bf16 | 53aad6f8ef31 | 0.40.6 | 121ada5db163c750 | shuffle | 5 | True |  | {"num_ctx": 8192} | 10 | True | recording | batch=look_around2_qwen3-5-0-8b-bf16 run=id-see_en__sweep rename look_around |
| 20261117-094021_llm_qwen3.5-0.8b-bf16 | llm | qwen3.5:0.8b-bf16 | 53aad6f8ef31 | 0.40.6 | 121ada5db163c750 | shuffle | 5 | True | False | {"num_ctx": 8192} | 10 | True | recording | batch=look_around2_qwen3-5-0-8b-bf16 run=medium__sweep rename look_around |
| 20261117-104908_llm_qwen3.5-2b-q8_0 | llm | qwen3.5:2b-q8_0 | 0689d44085e0 | 0.40.6 | 121ada5db163c750 | shuffle | 5 | True |  | {"num_ctx": 8192} | 10 | True | recording | batch=look_around2_qwen3-5-2b-q8_0 run=id-see_en__sweep rename look_around |
| 20261117-102752_llm_qwen3.5-2b-q8_0 | llm | qwen3.5:2b-q8_0 | 0689d44085e0 | 0.40.6 | 121ada5db163c750 | shuffle | 5 | True | False | {"num_ctx": 8192} | 10 | True | recording | batch=look_around2_qwen3-5-2b-q8_0 run=medium__sweep rename look_around |
| 20261124-125449_llm_qwen3.5-4b-q4_K_M | llm | qwen3.5:4b-q4_K_M | d8b0f5e9760c | 0.40.6 | 121ada5db163c750 | shuffle | 5 | True |  | {"num_ctx": 8192} | 10 | True | recording | batch=look_around2_qwen3-5-4b-q4_K_M run=id-see_en__sweep rename look_around |
| 20261116-104801_s1_tev1-4b-q4_K_M | s1 | tev1:4b-q4_K_M | 608e3a13eec3 | 0.40.6 | 121ada5db163c750 | shuffle | 5 | False |  | {} | 10 | True | recording | batch=look_around2_tev1-4b-q4_K_M run=id-see_en__sweep rename look_around |
| 20261116-103354_s1_tev1-4b-q4_K_M | s1 | tev1:4b-q4_K_M | 608e3a13eec3 | 0.40.6 | 121ada5db163c750 | shuffle | 5 | False | None | {} | 10 | True | recording | batch=look_around2_tev1-4b-q4_K_M run=medium__sweep rename look_around |
| 20261125-082147_llm_granite4-350m | llm | granite4:350m | 5eee845b49c4 | 0.40.6 | 121ada5db163c750 | shuffle | 5 | True | False | {"num_ctx": 8192} | 10 | True | recording | batch=look_around2r_granite4-350m run=medium__sweep rename look_around, rifatto medium |

## Sweep over the number of tools

| model | backend | tool_order | tool_set | tools_count | n | failed | configurations | distractor_seeds | pass_percentage | pass_ci95_low | pass_ci95_high | pass_seed_min | pass_seed_max | args_via_alias | p_accepted_mean | margin_mean | selection_s_mean | selection_input_tokens_mean | ctx_fill_max | energy_mj_per_request |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| granite4:350m | llm | shuffle | L1 | 5 | 20 | 0 | 20 | 0 | 75.00 | 53.13 | 88.81 |  |  | 0 |  |  | 0.927 | 784.5 | 0.096 | 8907 |
| granite4:350m | llm | shuffle | L2 | 10 | 20 | 0 | 20 | 0 | 45.00 | 25.82 | 65.79 |  |  | 0 |  |  | 0.949 | 992.5 | 0.121 | 9573 |
| granite4:350m | llm | shuffle | L3 | 18 | 20 | 0 | 20 | 0 | 60.00 | 38.66 | 78.12 |  |  | 0 |  |  | 1.276 | 1613.5 | 0.197 | 12437 |
| granite4:350m | llm | shuffle | L4 | 25 | 20 | 0 | 20 | 0 | 50.00 | 29.93 | 70.07 |  |  | 0 |  |  | 1.540 | 3254.5 | 0.397 | 16616 |
| granite4:350m | llm | shuffle | all | 36 | 20 | 0 | 20 | 0 | 50.00 | 29.93 | 70.07 |  |  | 0 |  |  | 1.819 | 4419.5 | 0.540 | 21362 |
| granite4:3b | llm | shuffle | L1 | 5 | 16 | 4 | 16 | 0 | 100.00 | 80.64 | 100.00 |  |  | 0 |  |  | 4.974 | 784.3 | 0.096 | 39555 |
| granite4:3b | llm | shuffle | L2 | 10 | 18 | 2 | 18 | 0 | 100.00 | 82.41 | 100.00 |  |  | 0 |  |  | 10.390 | 992.5 | 0.121 | 49913 |
| granite4:3b | llm | shuffle | L3 | 18 | 17 | 3 | 17 | 0 | 100.00 | 81.57 | 100.00 |  |  | 0 |  |  | 5.969 | 1613.6 | 0.197 | 56689 |
| granite4:3b | llm | shuffle | L4 | 25 | 17 | 3 | 17 | 0 | 100.00 | 81.57 | 100.00 |  |  | 0 |  |  | 14.288 | 3254.4 | 0.397 | 100446 |
| granite4:3b | llm | shuffle | all | 36 | 20 | 0 | 20 | 0 | 85.00 | 63.96 | 94.76 |  |  | 0 |  |  | 12.848 | 4419.5 | 0.540 | 148872 |
| lfm2.5-thinking:1.2b-bf16 | llm | shuffle | L1 | 5 | 20 | 0 | 20 | 0 | 50.00 | 29.93 | 70.07 |  |  | 0 |  |  | 20.887 | 799.5 | 0.098 | 404148 |
| lfm2.5-thinking:1.2b-bf16 | llm | shuffle | L2 | 10 | 20 | 0 | 20 | 0 | 25.00 | 11.19 | 46.87 |  |  | 0 |  |  | 17.102 | 1022.8 | 0.125 | 328807 |
| lfm2.5-thinking:1.2b-bf16 | llm | shuffle | L3 | 18 | 19 | 1 | 19 | 0 | 31.58 | 15.36 | 53.99 |  |  | 0 |  |  | 18.639 | 1754.9 | 0.214 | 311799 |
| lfm2.5-thinking:1.2b-bf16 | llm | shuffle | L4 | 25 | 20 | 0 | 20 | 0 | 65.00 | 43.29 | 81.88 |  |  | 0 |  |  | 17.130 | 3856.2 | 0.471 | 325414 |
| lfm2.5-thinking:1.2b-bf16 | llm | shuffle | all | 36 | 19 | 1 | 19 | 0 | 63.16 | 41.04 | 80.85 |  |  | 0 |  |  | 19.237 | 5214.3 | 0.637 | 338563 |
| nemotron-3-nano:4b-q4_K_M | llm | shuffle | L1 | 5 | 17 | 3 | 17 | 0 | 94.12 | 73.02 | 98.95 |  |  | 0 |  |  | 17.185 | 1232.4 | 0.151 | 138553 |
| nemotron-3-nano:4b-q4_K_M | llm | shuffle | L2 | 10 | 17 | 3 | 17 | 0 | 100.00 | 81.57 | 100.00 |  |  | 0 |  |  | 7.462 | 1484.2 | 0.181 | 114402 |
| nemotron-3-nano:4b-q4_K_M | llm | shuffle | L3 | 18 | 17 | 3 | 17 | 0 | 100.00 | 81.57 | 100.00 |  |  | 0 |  |  | 23.731 | 2466.4 | 0.301 | 158558 |
| nemotron-3-nano:4b-q4_K_M | llm | shuffle | L4 | 25 | 17 | 3 | 17 | 0 | 100.00 | 81.57 | 100.00 |  |  | 0 |  |  | 19.409 | 5150.6 | 0.629 | 251678 |
| nemotron-3-nano:4b-q4_K_M | llm | shuffle | all | 36 | 16 | 4 | 16 | 0 | 100.00 | 80.64 | 100.00 |  |  | 0 |  |  | 28.722 | 6939.5 | 0.847 | 342992 |
| qwen3.5:0.8b-bf16 | llm | shuffle | L1 | 5 | 20 | 0 | 20 | 0 | 100.00 | 83.89 | 100.00 |  |  | 0 |  |  | 11.124 | 979.5 | 0.120 | 105330 |
| qwen3.5:0.8b-bf16 | llm | shuffle | L2 | 10 | 18 | 2 | 18 | 0 | 100.00 | 82.41 | 100.00 |  |  | 0 |  |  | 14.579 | 1238.7 | 0.151 | 144572 |
| qwen3.5:0.8b-bf16 | llm | shuffle | L3 | 18 | 20 | 0 | 20 | 0 | 95.00 | 76.39 | 99.11 |  |  | 0 |  |  | 12.248 | 1995.5 | 0.244 | 117249 |
| qwen3.5:0.8b-bf16 | llm | shuffle | L4 | 25 | 17 | 3 | 17 | 0 | 82.35 | 58.97 | 93.81 |  |  | 0 |  |  | 12.147 | 3893.2 | 0.475 | 163541 |
| qwen3.5:0.8b-bf16 | llm | shuffle | all | 36 | 19 | 1 | 19 | 0 | 84.21 | 62.43 | 94.48 |  |  | 0 |  |  | 11.423 | 5293.6 | 0.646 | 158638 |
| qwen3.5:2b-q8_0 | llm | shuffle | L1 | 5 | 18 | 2 | 18 | 0 | 100.00 | 82.41 | 100.00 |  |  | 0 |  |  | 13.552 | 979.5 | 0.120 | 84053 |
| qwen3.5:2b-q8_0 | llm | shuffle | L2 | 10 | 16 | 4 | 16 | 0 | 81.25 | 56.99 | 93.41 |  |  | 0 |  |  | 17.897 | 1238.7 | 0.151 | 145143 |
| qwen3.5:2b-q8_0 | llm | shuffle | L3 | 18 | 16 | 4 | 16 | 0 | 100.00 | 80.64 | 100.00 |  |  | 0 |  |  | 14.893 | 1995.1 | 0.244 | 135560 |
| qwen3.5:2b-q8_0 | llm | shuffle | L4 | 25 | 16 | 4 | 16 | 0 | 100.00 | 80.64 | 100.00 |  |  | 0 |  |  | 20.344 | 3893.7 | 0.475 | 149333 |
| qwen3.5:2b-q8_0 | llm | shuffle | all | 36 | 17 | 3 | 17 | 0 | 94.12 | 73.02 | 98.95 |  |  | 0 |  |  | 22.458 | 5293.4 | 0.646 | 182713 |
| qwen3.5:4b-q4_K_M | llm | shuffle | L1 | 5 | 1 | 9 | 1 | 0 | 100.00 | 20.65 | 100.00 |  |  | 0 |  |  | 9.137 | 981.0 | 0.120 | 129977 |
| qwen3.5:4b-q4_K_M | llm | shuffle | L2 | 10 | 3 | 7 | 3 | 0 | 100.00 | 43.85 | 100.00 |  |  | 0 |  |  | 18.353 | 1240.0 | 0.151 | 190889 |
| qwen3.5:4b-q4_K_M | llm | shuffle | L3 | 18 | 3 | 7 | 3 | 0 | 100.00 | 43.85 | 100.00 |  |  | 0 |  |  | 17.213 | 1997.0 | 0.244 | 213808 |
| qwen3.5:4b-q4_K_M | llm | shuffle | L4 | 25 | 4 | 6 | 4 | 0 | 100.00 | 51.01 | 100.00 |  |  | 0 |  |  | 35.089 | 3895.0 | 0.475 | 283633 |
| qwen3.5:4b-q4_K_M | llm | shuffle | all | 36 | 2 | 8 | 2 | 0 | 100.00 | 34.24 | 100.00 |  |  | 0 |  |  | 58.545 | 5295.0 | 0.646 | 256764 |
| tev1:0.8b-bf16 | s1 | shuffle | L1 | 5 | 20 | 0 | 20 | 0 | 85.00 | 63.96 | 94.76 |  |  | 0 | 0.764 | 0.533 | 0.363 | 421.5 | 0.052 | 2891 |
| tev1:0.8b-bf16 | s1 | shuffle | L2 | 10 | 20 | 0 | 20 | 0 | 100.00 | 83.89 | 100.00 |  |  | 0 | 0.911 | 0.840 | 0.480 | 590.5 | 0.072 | 3681 |
| tev1:0.8b-bf16 | s1 | shuffle | L3 | 18 | 20 | 0 | 20 | 0 | 100.00 | 83.89 | 100.00 |  |  | 0 | 0.920 | 0.848 | 0.674 | 950.5 | 0.116 | 5915 |
| tev1:0.8b-bf16 | s1 | shuffle | L4 | 25 | 20 | 0 | 20 | 0 | 90.00 | 69.90 | 97.21 |  |  | 0 | 0.790 | 0.659 | 1.069 | 1729.5 | 0.211 | 10170 |
| tev1:0.8b-bf16 | s1 | shuffle | all | 36 | 20 | 0 | 20 | 0 | 60.00 | 38.66 | 78.12 |  |  | 0 | 0.487 | 0.216 | 1.389 | 2405.5 | 0.294 | 18344 |
| tev1:4b-q4_K_M | s1 | shuffle | L1 | 5 | 20 | 0 | 20 | 0 | 100.00 | 83.89 | 100.00 |  |  | 0 | 0.861 | 0.722 | 1.105 | 421.5 | 0.052 | 8312 |
| tev1:4b-q4_K_M | s1 | shuffle | L2 | 10 | 20 | 0 | 20 | 0 | 100.00 | 83.89 | 100.00 |  |  | 0 | 0.921 | 0.843 | 1.465 | 590.5 | 0.072 | 11814 |
| tev1:4b-q4_K_M | s1 | shuffle | L3 | 18 | 20 | 0 | 20 | 0 | 100.00 | 83.89 | 100.00 |  |  | 0 | 0.892 | 0.785 | 2.270 | 950.5 | 0.116 | 19145 |
| tev1:4b-q4_K_M | s1 | shuffle | L4 | 25 | 20 | 0 | 20 | 0 | 95.00 | 76.39 | 99.11 |  |  | 0 | 0.813 | 0.629 | 3.999 | 1729.5 | 0.211 | 40024 |
| tev1:4b-q4_K_M | s1 | shuffle | all | 36 | 20 | 0 | 20 | 0 | 95.00 | 76.39 | 99.11 |  |  | 0 | 0.883 | 0.788 | 7.814 | 2405.5 | 0.294 | 69708 |


All the queries and distractor draws of a tool set (the sets of one size, whatever the seed) are pooled; `pass_seed_min/max` are the lowest and highest pass rate among the seeds. The interval treats the requests as independent: `configurations` (distinct query x tool list x order) says how many independent observations there really are. `ctx_fill_max` close to 1 means the prompt may have been cut.

## How the requests went wrong

| model | backend | tool_order | tool_set | tools_count | error_class | count | percentage |
| --- | --- | --- | --- | --- | --- | --- | --- |
| granite4:350m | llm | shuffle | L1 | 5 | ok | 15 | 75.00 |
| granite4:350m | llm | shuffle | L1 | 5 | unrelated | 3 | 15.00 |
| granite4:350m | llm | shuffle | L1 | 5 | no_tool | 2 | 10.00 |
| granite4:350m | llm | shuffle | L2 | 10 | unrelated | 10 | 50.00 |
| granite4:350m | llm | shuffle | L2 | 10 | ok | 9 | 45.00 |
| granite4:350m | llm | shuffle | L2 | 10 | no_tool | 1 | 5.00 |
| granite4:350m | llm | shuffle | L3 | 18 | ok | 12 | 60.00 |
| granite4:350m | llm | shuffle | L3 | 18 | unrelated | 8 | 40.00 |
| granite4:350m | llm | shuffle | L4 | 25 | ok | 10 | 50.00 |
| granite4:350m | llm | shuffle | L4 | 25 | unrelated | 8 | 40.00 |
| granite4:350m | llm | shuffle | L4 | 25 | no_tool | 2 | 10.00 |
| granite4:350m | llm | shuffle | all | 36 | ok | 10 | 50.00 |
| granite4:350m | llm | shuffle | all | 36 | unrelated | 9 | 45.00 |
| granite4:350m | llm | shuffle | all | 36 | no_tool | 1 | 5.00 |
| granite4:3b | llm | shuffle | L1 | 5 | ok | 16 | 80.00 |
| granite4:3b | llm | shuffle | L1 | 5 | request_failed | 4 | 20.00 |
| granite4:3b | llm | shuffle | L2 | 10 | ok | 18 | 90.00 |
| granite4:3b | llm | shuffle | L2 | 10 | request_failed | 2 | 10.00 |
| granite4:3b | llm | shuffle | L3 | 18 | ok | 17 | 85.00 |
| granite4:3b | llm | shuffle | L3 | 18 | request_failed | 3 | 15.00 |
| granite4:3b | llm | shuffle | L4 | 25 | ok | 17 | 85.00 |
| granite4:3b | llm | shuffle | L4 | 25 | request_failed | 3 | 15.00 |
| granite4:3b | llm | shuffle | all | 36 | ok | 17 | 85.00 |
| granite4:3b | llm | shuffle | all | 36 | no_tool | 3 | 15.00 |
| lfm2.5-thinking:1.2b-bf16 | llm | shuffle | L1 | 5 | ok | 10 | 50.00 |
| lfm2.5-thinking:1.2b-bf16 | llm | shuffle | L1 | 5 | no_tool | 10 | 50.00 |
| lfm2.5-thinking:1.2b-bf16 | llm | shuffle | L2 | 10 | no_tool | 14 | 70.00 |
| lfm2.5-thinking:1.2b-bf16 | llm | shuffle | L2 | 10 | ok | 5 | 25.00 |
| lfm2.5-thinking:1.2b-bf16 | llm | shuffle | L2 | 10 | unrelated | 1 | 5.00 |
| lfm2.5-thinking:1.2b-bf16 | llm | shuffle | L3 | 18 | no_tool | 13 | 65.00 |
| lfm2.5-thinking:1.2b-bf16 | llm | shuffle | L3 | 18 | ok | 6 | 30.00 |
| lfm2.5-thinking:1.2b-bf16 | llm | shuffle | L3 | 18 | request_failed | 1 | 5.00 |
| lfm2.5-thinking:1.2b-bf16 | llm | shuffle | L4 | 25 | ok | 13 | 65.00 |
| lfm2.5-thinking:1.2b-bf16 | llm | shuffle | L4 | 25 | no_tool | 5 | 25.00 |
| lfm2.5-thinking:1.2b-bf16 | llm | shuffle | L4 | 25 | unrelated | 2 | 10.00 |
| lfm2.5-thinking:1.2b-bf16 | llm | shuffle | all | 36 | ok | 12 | 60.00 |
| lfm2.5-thinking:1.2b-bf16 | llm | shuffle | all | 36 | no_tool | 7 | 35.00 |
| lfm2.5-thinking:1.2b-bf16 | llm | shuffle | all | 36 | request_failed | 1 | 5.00 |
| nemotron-3-nano:4b-q4_K_M | llm | shuffle | L1 | 5 | ok | 16 | 80.00 |
| nemotron-3-nano:4b-q4_K_M | llm | shuffle | L1 | 5 | request_failed | 3 | 15.00 |
| nemotron-3-nano:4b-q4_K_M | llm | shuffle | L1 | 5 | no_tool | 1 | 5.00 |
| nemotron-3-nano:4b-q4_K_M | llm | shuffle | L2 | 10 | ok | 17 | 85.00 |
| nemotron-3-nano:4b-q4_K_M | llm | shuffle | L2 | 10 | request_failed | 3 | 15.00 |
| nemotron-3-nano:4b-q4_K_M | llm | shuffle | L3 | 18 | ok | 17 | 85.00 |
| nemotron-3-nano:4b-q4_K_M | llm | shuffle | L3 | 18 | request_failed | 3 | 15.00 |
| nemotron-3-nano:4b-q4_K_M | llm | shuffle | L4 | 25 | ok | 17 | 85.00 |
| nemotron-3-nano:4b-q4_K_M | llm | shuffle | L4 | 25 | request_failed | 3 | 15.00 |
| nemotron-3-nano:4b-q4_K_M | llm | shuffle | all | 36 | ok | 16 | 80.00 |
| nemotron-3-nano:4b-q4_K_M | llm | shuffle | all | 36 | request_failed | 4 | 20.00 |
| qwen3.5:0.8b-bf16 | llm | shuffle | L1 | 5 | ok | 20 | 100.00 |
| qwen3.5:0.8b-bf16 | llm | shuffle | L2 | 10 | ok | 18 | 90.00 |
| qwen3.5:0.8b-bf16 | llm | shuffle | L2 | 10 | request_failed | 2 | 10.00 |
| qwen3.5:0.8b-bf16 | llm | shuffle | L3 | 18 | ok | 19 | 95.00 |
| qwen3.5:0.8b-bf16 | llm | shuffle | L3 | 18 | no_tool | 1 | 5.00 |
| qwen3.5:0.8b-bf16 | llm | shuffle | L4 | 25 | ok | 14 | 70.00 |
| qwen3.5:0.8b-bf16 | llm | shuffle | L4 | 25 | request_failed | 3 | 15.00 |
| qwen3.5:0.8b-bf16 | llm | shuffle | L4 | 25 | no_tool | 2 | 10.00 |
| qwen3.5:0.8b-bf16 | llm | shuffle | L4 | 25 | unrelated | 1 | 5.00 |
| qwen3.5:0.8b-bf16 | llm | shuffle | all | 36 | ok | 16 | 80.00 |
| qwen3.5:0.8b-bf16 | llm | shuffle | all | 36 | unrelated | 2 | 10.00 |
| qwen3.5:0.8b-bf16 | llm | shuffle | all | 36 | request_failed | 1 | 5.00 |
| qwen3.5:0.8b-bf16 | llm | shuffle | all | 36 | no_tool | 1 | 5.00 |
| qwen3.5:2b-q8_0 | llm | shuffle | L1 | 5 | ok | 18 | 90.00 |
| qwen3.5:2b-q8_0 | llm | shuffle | L1 | 5 | request_failed | 2 | 10.00 |
| qwen3.5:2b-q8_0 | llm | shuffle | L2 | 10 | ok | 13 | 65.00 |
| qwen3.5:2b-q8_0 | llm | shuffle | L2 | 10 | request_failed | 4 | 20.00 |
| qwen3.5:2b-q8_0 | llm | shuffle | L2 | 10 | no_tool | 2 | 10.00 |
| qwen3.5:2b-q8_0 | llm | shuffle | L2 | 10 | unrelated | 1 | 5.00 |
| qwen3.5:2b-q8_0 | llm | shuffle | L3 | 18 | ok | 16 | 80.00 |
| qwen3.5:2b-q8_0 | llm | shuffle | L3 | 18 | request_failed | 4 | 20.00 |
| qwen3.5:2b-q8_0 | llm | shuffle | L4 | 25 | ok | 16 | 80.00 |
| qwen3.5:2b-q8_0 | llm | shuffle | L4 | 25 | request_failed | 4 | 20.00 |
| qwen3.5:2b-q8_0 | llm | shuffle | all | 36 | ok | 16 | 80.00 |
| qwen3.5:2b-q8_0 | llm | shuffle | all | 36 | request_failed | 3 | 15.00 |
| qwen3.5:2b-q8_0 | llm | shuffle | all | 36 | unrelated | 1 | 5.00 |
| qwen3.5:4b-q4_K_M | llm | shuffle | L1 | 5 | request_failed | 9 | 90.00 |
| qwen3.5:4b-q4_K_M | llm | shuffle | L1 | 5 | ok | 1 | 10.00 |
| qwen3.5:4b-q4_K_M | llm | shuffle | L2 | 10 | request_failed | 7 | 70.00 |
| qwen3.5:4b-q4_K_M | llm | shuffle | L2 | 10 | ok | 3 | 30.00 |
| qwen3.5:4b-q4_K_M | llm | shuffle | L3 | 18 | request_failed | 7 | 70.00 |
| qwen3.5:4b-q4_K_M | llm | shuffle | L3 | 18 | ok | 3 | 30.00 |
| qwen3.5:4b-q4_K_M | llm | shuffle | L4 | 25 | request_failed | 6 | 60.00 |
| qwen3.5:4b-q4_K_M | llm | shuffle | L4 | 25 | ok | 4 | 40.00 |
| qwen3.5:4b-q4_K_M | llm | shuffle | all | 36 | request_failed | 8 | 80.00 |
| qwen3.5:4b-q4_K_M | llm | shuffle | all | 36 | ok | 2 | 20.00 |
| tev1:0.8b-bf16 | s1 | shuffle | L1 | 5 | ok | 17 | 85.00 |
| tev1:0.8b-bf16 | s1 | shuffle | L1 | 5 | no_tool | 3 | 15.00 |
| tev1:0.8b-bf16 | s1 | shuffle | L2 | 10 | ok | 20 | 100.00 |
| tev1:0.8b-bf16 | s1 | shuffle | L3 | 18 | ok | 20 | 100.00 |
| tev1:0.8b-bf16 | s1 | shuffle | L4 | 25 | ok | 18 | 90.00 |
| tev1:0.8b-bf16 | s1 | shuffle | L4 | 25 | no_tool | 2 | 10.00 |
| tev1:0.8b-bf16 | s1 | shuffle | all | 36 | ok | 12 | 60.00 |
| tev1:0.8b-bf16 | s1 | shuffle | all | 36 | unrelated | 6 | 30.00 |
| tev1:0.8b-bf16 | s1 | shuffle | all | 36 | sibling | 2 | 10.00 |
| tev1:4b-q4_K_M | s1 | shuffle | L1 | 5 | ok | 20 | 100.00 |
| tev1:4b-q4_K_M | s1 | shuffle | L2 | 10 | ok | 20 | 100.00 |
| tev1:4b-q4_K_M | s1 | shuffle | L3 | 18 | ok | 20 | 100.00 |
| tev1:4b-q4_K_M | s1 | shuffle | L4 | 25 | ok | 19 | 95.00 |
| tev1:4b-q4_K_M | s1 | shuffle | L4 | 25 | no_tool | 1 | 5.00 |
| tev1:4b-q4_K_M | s1 | shuffle | all | 36 | ok | 19 | 95.00 |
| tev1:4b-q4_K_M | s1 | shuffle | all | 36 | no_tool | 1 | 5.00 |


## Position of the right tool in the list

| model | backend | tool_order | tool_set | tools_count | position | n | pass_percentage | pass_ci95_low | pass_ci95_high | p_accepted_mean |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| granite4:350m | llm | shuffle | L1 | 5 | first third | 6 | 66.67 | 30.00 | 90.32 |  |
| granite4:350m | llm | shuffle | L1 | 5 | middle third | 8 | 87.50 | 52.91 | 97.76 |  |
| granite4:350m | llm | shuffle | L1 | 5 | last third | 6 | 66.67 | 30.00 | 90.32 |  |
| granite4:350m | llm | shuffle | L2 | 10 | first third | 6 | 66.67 | 30.00 | 90.32 |  |
| granite4:350m | llm | shuffle | L2 | 10 | middle third | 9 | 44.44 | 18.88 | 73.34 |  |
| granite4:350m | llm | shuffle | L2 | 10 | last third | 5 | 20.00 | 3.62 | 62.45 |  |
| granite4:350m | llm | shuffle | L3 | 18 | first third | 7 | 57.14 | 25.05 | 84.18 |  |
| granite4:350m | llm | shuffle | L3 | 18 | middle third | 4 | 100.00 | 51.01 | 100.00 |  |
| granite4:350m | llm | shuffle | L3 | 18 | last third | 9 | 44.44 | 18.88 | 73.34 |  |
| granite4:350m | llm | shuffle | L4 | 25 | first third | 9 | 44.44 | 18.88 | 73.34 |  |
| granite4:350m | llm | shuffle | L4 | 25 | middle third | 5 | 60.00 | 23.07 | 88.24 |  |
| granite4:350m | llm | shuffle | L4 | 25 | last third | 6 | 50.00 | 18.76 | 81.24 |  |
| granite4:350m | llm | shuffle | all | 36 | first third | 9 | 44.44 | 18.88 | 73.34 |  |
| granite4:350m | llm | shuffle | all | 36 | middle third | 5 | 60.00 | 23.07 | 88.24 |  |
| granite4:350m | llm | shuffle | all | 36 | last third | 6 | 50.00 | 18.76 | 81.24 |  |
| granite4:3b | llm | shuffle | L1 | 5 | first third | 5 | 100.00 | 56.55 | 100.00 |  |
| granite4:3b | llm | shuffle | L1 | 5 | middle third | 6 | 100.00 | 60.97 | 100.00 |  |
| granite4:3b | llm | shuffle | L1 | 5 | last third | 5 | 100.00 | 56.55 | 100.00 |  |
| granite4:3b | llm | shuffle | L2 | 10 | first third | 5 | 100.00 | 56.55 | 100.00 |  |
| granite4:3b | llm | shuffle | L2 | 10 | middle third | 9 | 100.00 | 70.08 | 100.00 |  |
| granite4:3b | llm | shuffle | L2 | 10 | last third | 4 | 100.00 | 51.01 | 100.00 |  |
| granite4:3b | llm | shuffle | L3 | 18 | first third | 6 | 100.00 | 60.97 | 100.00 |  |
| granite4:3b | llm | shuffle | L3 | 18 | middle third | 4 | 100.00 | 51.01 | 100.00 |  |
| granite4:3b | llm | shuffle | L3 | 18 | last third | 7 | 100.00 | 64.57 | 100.00 |  |
| granite4:3b | llm | shuffle | L4 | 25 | first third | 7 | 100.00 | 64.57 | 100.00 |  |
| granite4:3b | llm | shuffle | L4 | 25 | middle third | 4 | 100.00 | 51.01 | 100.00 |  |
| granite4:3b | llm | shuffle | L4 | 25 | last third | 6 | 100.00 | 60.97 | 100.00 |  |
| granite4:3b | llm | shuffle | all | 36 | first third | 9 | 77.78 | 45.26 | 93.68 |  |
| granite4:3b | llm | shuffle | all | 36 | middle third | 5 | 100.00 | 56.55 | 100.00 |  |
| granite4:3b | llm | shuffle | all | 36 | last third | 6 | 83.33 | 43.65 | 96.99 |  |
| lfm2.5-thinking:1.2b-bf16 | llm | shuffle | L1 | 5 | first third | 6 | 33.33 | 9.68 | 70.00 |  |
| lfm2.5-thinking:1.2b-bf16 | llm | shuffle | L1 | 5 | middle third | 8 | 75.00 | 40.93 | 92.85 |  |
| lfm2.5-thinking:1.2b-bf16 | llm | shuffle | L1 | 5 | last third | 6 | 33.33 | 9.68 | 70.00 |  |
| lfm2.5-thinking:1.2b-bf16 | llm | shuffle | L2 | 10 | first third | 6 | 33.33 | 9.68 | 70.00 |  |
| lfm2.5-thinking:1.2b-bf16 | llm | shuffle | L2 | 10 | middle third | 9 | 22.22 | 6.32 | 54.74 |  |
| lfm2.5-thinking:1.2b-bf16 | llm | shuffle | L2 | 10 | last third | 5 | 20.00 | 3.62 | 62.45 |  |
| lfm2.5-thinking:1.2b-bf16 | llm | shuffle | L3 | 18 | first third | 7 | 14.29 | 2.57 | 51.31 |  |
| lfm2.5-thinking:1.2b-bf16 | llm | shuffle | L3 | 18 | middle third | 4 | 100.00 | 51.01 | 100.00 |  |
| lfm2.5-thinking:1.2b-bf16 | llm | shuffle | L3 | 18 | last third | 8 | 12.50 | 2.24 | 47.09 |  |
| lfm2.5-thinking:1.2b-bf16 | llm | shuffle | L4 | 25 | first third | 9 | 55.56 | 26.66 | 81.12 |  |
| lfm2.5-thinking:1.2b-bf16 | llm | shuffle | L4 | 25 | middle third | 5 | 60.00 | 23.07 | 88.24 |  |
| lfm2.5-thinking:1.2b-bf16 | llm | shuffle | L4 | 25 | last third | 6 | 83.33 | 43.65 | 96.99 |  |
| lfm2.5-thinking:1.2b-bf16 | llm | shuffle | all | 36 | first third | 9 | 77.78 | 45.26 | 93.68 |  |
| lfm2.5-thinking:1.2b-bf16 | llm | shuffle | all | 36 | middle third | 5 | 60.00 | 23.07 | 88.24 |  |
| lfm2.5-thinking:1.2b-bf16 | llm | shuffle | all | 36 | last third | 5 | 40.00 | 11.76 | 76.93 |  |
| nemotron-3-nano:4b-q4_K_M | llm | shuffle | L1 | 5 | first third | 6 | 83.33 | 43.65 | 96.99 |  |
| nemotron-3-nano:4b-q4_K_M | llm | shuffle | L1 | 5 | middle third | 7 | 100.00 | 64.57 | 100.00 |  |
| nemotron-3-nano:4b-q4_K_M | llm | shuffle | L1 | 5 | last third | 4 | 100.00 | 51.01 | 100.00 |  |
| nemotron-3-nano:4b-q4_K_M | llm | shuffle | L2 | 10 | first third | 6 | 100.00 | 60.97 | 100.00 |  |
| nemotron-3-nano:4b-q4_K_M | llm | shuffle | L2 | 10 | middle third | 7 | 100.00 | 64.57 | 100.00 |  |
| nemotron-3-nano:4b-q4_K_M | llm | shuffle | L2 | 10 | last third | 4 | 100.00 | 51.01 | 100.00 |  |
| nemotron-3-nano:4b-q4_K_M | llm | shuffle | L3 | 18 | first third | 6 | 100.00 | 60.97 | 100.00 |  |
| nemotron-3-nano:4b-q4_K_M | llm | shuffle | L3 | 18 | middle third | 2 | 100.00 | 34.24 | 100.00 |  |
| nemotron-3-nano:4b-q4_K_M | llm | shuffle | L3 | 18 | last third | 9 | 100.00 | 70.08 | 100.00 |  |
| nemotron-3-nano:4b-q4_K_M | llm | shuffle | L4 | 25 | first third | 9 | 100.00 | 70.08 | 100.00 |  |
| nemotron-3-nano:4b-q4_K_M | llm | shuffle | L4 | 25 | middle third | 3 | 100.00 | 43.85 | 100.00 |  |
| nemotron-3-nano:4b-q4_K_M | llm | shuffle | L4 | 25 | last third | 5 | 100.00 | 56.55 | 100.00 |  |
| nemotron-3-nano:4b-q4_K_M | llm | shuffle | all | 36 | first third | 8 | 100.00 | 67.56 | 100.00 |  |
| nemotron-3-nano:4b-q4_K_M | llm | shuffle | all | 36 | middle third | 4 | 100.00 | 51.01 | 100.00 |  |
| nemotron-3-nano:4b-q4_K_M | llm | shuffle | all | 36 | last third | 4 | 100.00 | 51.01 | 100.00 |  |
| qwen3.5:0.8b-bf16 | llm | shuffle | L1 | 5 | first third | 6 | 100.00 | 60.97 | 100.00 |  |
| qwen3.5:0.8b-bf16 | llm | shuffle | L1 | 5 | middle third | 8 | 100.00 | 67.56 | 100.00 |  |
| qwen3.5:0.8b-bf16 | llm | shuffle | L1 | 5 | last third | 6 | 100.00 | 60.97 | 100.00 |  |
| qwen3.5:0.8b-bf16 | llm | shuffle | L2 | 10 | first third | 6 | 100.00 | 60.97 | 100.00 |  |
| qwen3.5:0.8b-bf16 | llm | shuffle | L2 | 10 | middle third | 8 | 100.00 | 67.56 | 100.00 |  |
| qwen3.5:0.8b-bf16 | llm | shuffle | L2 | 10 | last third | 4 | 100.00 | 51.01 | 100.00 |  |
| qwen3.5:0.8b-bf16 | llm | shuffle | L3 | 18 | first third | 7 | 100.00 | 64.57 | 100.00 |  |
| qwen3.5:0.8b-bf16 | llm | shuffle | L3 | 18 | middle third | 4 | 100.00 | 51.01 | 100.00 |  |
| qwen3.5:0.8b-bf16 | llm | shuffle | L3 | 18 | last third | 9 | 88.89 | 56.50 | 98.01 |  |
| qwen3.5:0.8b-bf16 | llm | shuffle | L4 | 25 | first third | 7 | 71.43 | 35.89 | 91.78 |  |
| qwen3.5:0.8b-bf16 | llm | shuffle | L4 | 25 | middle third | 4 | 75.00 | 30.06 | 95.44 |  |
| qwen3.5:0.8b-bf16 | llm | shuffle | L4 | 25 | last third | 6 | 100.00 | 60.97 | 100.00 |  |
| qwen3.5:0.8b-bf16 | llm | shuffle | all | 36 | first third | 9 | 100.00 | 70.08 | 100.00 |  |
| qwen3.5:0.8b-bf16 | llm | shuffle | all | 36 | middle third | 5 | 80.00 | 37.55 | 96.38 |  |
| qwen3.5:0.8b-bf16 | llm | shuffle | all | 36 | last third | 5 | 60.00 | 23.07 | 88.24 |  |
| qwen3.5:2b-q8_0 | llm | shuffle | L1 | 5 | first third | 6 | 100.00 | 60.97 | 100.00 |  |
| qwen3.5:2b-q8_0 | llm | shuffle | L1 | 5 | middle third | 8 | 100.00 | 67.56 | 100.00 |  |
| qwen3.5:2b-q8_0 | llm | shuffle | L1 | 5 | last third | 4 | 100.00 | 51.01 | 100.00 |  |
| qwen3.5:2b-q8_0 | llm | shuffle | L2 | 10 | first third | 3 | 100.00 | 43.85 | 100.00 |  |
| qwen3.5:2b-q8_0 | llm | shuffle | L2 | 10 | middle third | 8 | 62.50 | 30.57 | 86.32 |  |
| qwen3.5:2b-q8_0 | llm | shuffle | L2 | 10 | last third | 5 | 100.00 | 56.55 | 100.00 |  |
| qwen3.5:2b-q8_0 | llm | shuffle | L3 | 18 | first third | 6 | 100.00 | 60.97 | 100.00 |  |
| qwen3.5:2b-q8_0 | llm | shuffle | L3 | 18 | middle third | 3 | 100.00 | 43.85 | 100.00 |  |
| qwen3.5:2b-q8_0 | llm | shuffle | L3 | 18 | last third | 7 | 100.00 | 64.57 | 100.00 |  |
| qwen3.5:2b-q8_0 | llm | shuffle | L4 | 25 | first third | 8 | 100.00 | 67.56 | 100.00 |  |
| qwen3.5:2b-q8_0 | llm | shuffle | L4 | 25 | middle third | 4 | 100.00 | 51.01 | 100.00 |  |
| qwen3.5:2b-q8_0 | llm | shuffle | L4 | 25 | last third | 4 | 100.00 | 51.01 | 100.00 |  |
| qwen3.5:2b-q8_0 | llm | shuffle | all | 36 | first third | 8 | 100.00 | 67.56 | 100.00 |  |
| qwen3.5:2b-q8_0 | llm | shuffle | all | 36 | middle third | 4 | 75.00 | 30.06 | 95.44 |  |
| qwen3.5:2b-q8_0 | llm | shuffle | all | 36 | last third | 5 | 100.00 | 56.55 | 100.00 |  |
| qwen3.5:4b-q4_K_M | llm | shuffle | L1 | 5 | middle third | 1 | 100.00 | 20.65 | 100.00 |  |
| qwen3.5:4b-q4_K_M | llm | shuffle | L2 | 10 | first third | 1 | 100.00 | 20.65 | 100.00 |  |
| qwen3.5:4b-q4_K_M | llm | shuffle | L2 | 10 | middle third | 1 | 100.00 | 20.65 | 100.00 |  |
| qwen3.5:4b-q4_K_M | llm | shuffle | L2 | 10 | last third | 1 | 100.00 | 20.65 | 100.00 |  |
| qwen3.5:4b-q4_K_M | llm | shuffle | L3 | 18 | middle third | 1 | 100.00 | 20.65 | 100.00 |  |
| qwen3.5:4b-q4_K_M | llm | shuffle | L3 | 18 | last third | 2 | 100.00 | 34.24 | 100.00 |  |
| qwen3.5:4b-q4_K_M | llm | shuffle | L4 | 25 | middle third | 2 | 100.00 | 34.24 | 100.00 |  |
| qwen3.5:4b-q4_K_M | llm | shuffle | L4 | 25 | last third | 2 | 100.00 | 34.24 | 100.00 |  |
| qwen3.5:4b-q4_K_M | llm | shuffle | all | 36 | first third | 1 | 100.00 | 20.65 | 100.00 |  |
| qwen3.5:4b-q4_K_M | llm | shuffle | all | 36 | last third | 1 | 100.00 | 20.65 | 100.00 |  |
| tev1:0.8b-bf16 | s1 | shuffle | L1 | 5 | first third | 6 | 50.00 | 18.76 | 81.24 | 0.575 |
| tev1:0.8b-bf16 | s1 | shuffle | L1 | 5 | middle third | 8 | 100.00 | 67.56 | 100.00 | 0.814 |
| tev1:0.8b-bf16 | s1 | shuffle | L1 | 5 | last third | 6 | 100.00 | 60.97 | 100.00 | 0.887 |
| tev1:0.8b-bf16 | s1 | shuffle | L2 | 10 | first third | 6 | 100.00 | 60.97 | 100.00 | 0.952 |
| tev1:0.8b-bf16 | s1 | shuffle | L2 | 10 | middle third | 9 | 100.00 | 70.08 | 100.00 | 0.915 |
| tev1:0.8b-bf16 | s1 | shuffle | L2 | 10 | last third | 5 | 100.00 | 56.55 | 100.00 | 0.857 |
| tev1:0.8b-bf16 | s1 | shuffle | L3 | 18 | first third | 7 | 100.00 | 64.57 | 100.00 | 0.903 |
| tev1:0.8b-bf16 | s1 | shuffle | L3 | 18 | middle third | 4 | 100.00 | 51.01 | 100.00 | 0.946 |
| tev1:0.8b-bf16 | s1 | shuffle | L3 | 18 | last third | 9 | 100.00 | 70.08 | 100.00 | 0.922 |
| tev1:0.8b-bf16 | s1 | shuffle | L4 | 25 | first third | 9 | 88.89 | 56.50 | 98.01 | 0.761 |
| tev1:0.8b-bf16 | s1 | shuffle | L4 | 25 | middle third | 5 | 80.00 | 37.55 | 96.38 | 0.745 |
| tev1:0.8b-bf16 | s1 | shuffle | L4 | 25 | last third | 6 | 100.00 | 60.97 | 100.00 | 0.870 |
| tev1:0.8b-bf16 | s1 | shuffle | all | 36 | first third | 9 | 77.78 | 45.26 | 93.68 | 0.618 |
| tev1:0.8b-bf16 | s1 | shuffle | all | 36 | middle third | 5 | 80.00 | 37.55 | 96.38 | 0.679 |
| tev1:0.8b-bf16 | s1 | shuffle | all | 36 | last third | 6 | 16.67 | 3.01 | 56.35 | 0.131 |
| tev1:4b-q4_K_M | s1 | shuffle | L1 | 5 | first third | 6 | 100.00 | 60.97 | 100.00 | 0.836 |
| tev1:4b-q4_K_M | s1 | shuffle | L1 | 5 | middle third | 8 | 100.00 | 67.56 | 100.00 | 0.871 |
| tev1:4b-q4_K_M | s1 | shuffle | L1 | 5 | last third | 6 | 100.00 | 60.97 | 100.00 | 0.872 |
| tev1:4b-q4_K_M | s1 | shuffle | L2 | 10 | first third | 6 | 100.00 | 60.97 | 100.00 | 0.937 |
| tev1:4b-q4_K_M | s1 | shuffle | L2 | 10 | middle third | 9 | 100.00 | 70.08 | 100.00 | 0.909 |
| tev1:4b-q4_K_M | s1 | shuffle | L2 | 10 | last third | 5 | 100.00 | 56.55 | 100.00 | 0.924 |
| tev1:4b-q4_K_M | s1 | shuffle | L3 | 18 | first third | 7 | 100.00 | 64.57 | 100.00 | 0.918 |
| tev1:4b-q4_K_M | s1 | shuffle | L3 | 18 | middle third | 4 | 100.00 | 51.01 | 100.00 | 0.970 |
| tev1:4b-q4_K_M | s1 | shuffle | L3 | 18 | last third | 9 | 100.00 | 70.08 | 100.00 | 0.838 |
| tev1:4b-q4_K_M | s1 | shuffle | L4 | 25 | first third | 9 | 100.00 | 70.08 | 100.00 | 0.854 |
| tev1:4b-q4_K_M | s1 | shuffle | L4 | 25 | middle third | 5 | 80.00 | 37.55 | 96.38 | 0.749 |
| tev1:4b-q4_K_M | s1 | shuffle | L4 | 25 | last third | 6 | 100.00 | 60.97 | 100.00 | 0.805 |
| tev1:4b-q4_K_M | s1 | shuffle | all | 36 | first third | 9 | 100.00 | 70.08 | 100.00 | 0.948 |
| tev1:4b-q4_K_M | s1 | shuffle | all | 36 | middle third | 5 | 100.00 | 56.55 | 100.00 | 0.946 |
| tev1:4b-q4_K_M | s1 | shuffle | all | 36 | last third | 6 | 83.33 | 43.65 | 96.99 | 0.733 |


## Tool choice and decision time

Pass rates, their intervals and the times are over the requests that got an answer (`n`): a failed request (Ollama crashed or timed out) is not a wrong choice, and is counted in `failed`. Decision time is choosing the tool plus its arguments (System One: `selection_s + arguments_s`; an LLM: the call that chooses the tool, arguments included), without running the tool or writing the answer, and without the failed requests. The request right after a failed one is also left out of the time (`after_failure`): Ollama reloads the model inside it, and the load time is not recorded. The whole latency is still in pass_summary.csv (`latency_ms_*`).

| model | backend | query | tool_set | tools_count | n | failed | pass_percentage | pass_ci95_low | pass_ci95_high | decision_ms_mean | decision_ms_median | decision_ms_p95 | input_tokens_mean | errors |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| granite4:350m | llm | medium | L1 | 5 | 10 | 0 | 50.00 | 23.66 | 76.34 | 933.90 | 790.00 | 1351.00 | 783.0 | 0 |
| granite4:350m | llm | see_en | L1 | 5 | 10 | 0 | 100.00 | 72.25 | 100.00 | 920.60 | 795.00 | 1286.00 | 786.0 | 0 |
| granite4:350m | llm | medium | L2 | 10 | 10 | 0 | 0.00 | 0.00 | 27.75 | 907.90 | 816.00 | 1929.00 | 991.0 | 0 |
| granite4:350m | llm | see_en | L2 | 10 | 10 | 0 | 90.00 | 59.58 | 98.21 | 990.90 | 879.50 | 1386.00 | 994.0 | 0 |
| granite4:350m | llm | medium | L3 | 18 | 10 | 0 | 20.00 | 5.67 | 50.98 | 1223.20 | 1219.50 | 1531.00 | 1638.2 | 3 |
| granite4:350m | llm | see_en | L3 | 18 | 10 | 0 | 100.00 | 72.25 | 100.00 | 1329.50 | 1318.50 | 1607.00 | 1615.0 | 0 |
| granite4:350m | llm | medium | L4 | 25 | 10 | 0 | 0.00 | 0.00 | 27.75 | 1521.00 | 1513.50 | 1779.00 | 3270.5 | 2 |
| granite4:350m | llm | see_en | L4 | 25 | 10 | 0 | 100.00 | 72.25 | 100.00 | 1558.10 | 1514.50 | 1789.00 | 3256.0 | 0 |
| granite4:350m | llm | medium | all | 36 | 10 | 0 | 0.00 | 0.00 | 27.75 | 1782.10 | 1753.50 | 2096.00 | 4452.8 | 4 |
| granite4:350m | llm | see_en | all | 36 | 10 | 0 | 100.00 | 72.25 | 100.00 | 1856.60 | 1832.00 | 2165.00 | 4421.0 | 0 |
| granite4:3b | llm | medium | L1 | 5 | 9 | 1 | 100.00 | 70.08 | 100.00 | 3131.78 | 3050.00 | 3739.00 | 783.0 | 1 |
| granite4:3b | llm | see_en | L1 | 5 | 7 | 3 | 100.00 | 64.57 | 100.00 | 2941.50 | 2897.50 | 3576.00 | 786.0 | 3 |
| granite4:3b | llm | medium | L2 | 10 | 9 | 1 | 100.00 | 70.08 | 100.00 | 3732.57 | 3537.00 | 4141.00 | 991.0 | 1 |
| granite4:3b | llm | see_en | L2 | 10 | 9 | 1 | 100.00 | 70.08 | 100.00 | 3676.57 | 3600.00 | 4148.00 | 994.0 | 1 |
| granite4:3b | llm | medium | L3 | 18 | 8 | 2 | 100.00 | 67.56 | 100.00 | 4202.38 | 4046.50 | 5046.00 | 1612.0 | 2 |
| granite4:3b | llm | see_en | L3 | 18 | 9 | 1 | 100.00 | 70.08 | 100.00 | 4078.62 | 4106.00 | 4451.00 | 1615.0 | 1 |
| granite4:3b | llm | medium | L4 | 25 | 9 | 1 | 100.00 | 70.08 | 100.00 | 6952.14 | 6686.00 | 8109.00 | 3253.0 | 1 |
| granite4:3b | llm | see_en | L4 | 25 | 8 | 2 | 100.00 | 67.56 | 100.00 | 6976.33 | 7024.00 | 7264.00 | 3256.0 | 2 |
| granite4:3b | llm | medium | all | 36 | 10 | 0 | 70.00 | 39.68 | 89.22 | 9728.78 | 9079.00 | 14069.00 | 4418.0 | 0 |
| granite4:3b | llm | see_en | all | 36 | 10 | 0 | 100.00 | 72.25 | 100.00 | 9524.00 | 9716.00 | 10303.00 | 4421.0 | 0 |
| lfm2.5-thinking:1.2b-bf16 | llm | medium | L1 | 5 | 10 | 0 | 0.00 | 0.00 | 27.75 | 30553.30 | 32806.50 | 41430.00 | 797.9 | 0 |
| lfm2.5-thinking:1.2b-bf16 | llm | see_en | L1 | 5 | 10 | 0 | 100.00 | 72.25 | 100.00 | 11221.30 | 9501.00 | 16863.00 | 801.0 | 0 |
| lfm2.5-thinking:1.2b-bf16 | llm | medium | L2 | 10 | 10 | 0 | 0.00 | 0.00 | 27.75 | 14548.20 | 14149.00 | 19901.00 | 1021.2 | 0 |
| lfm2.5-thinking:1.2b-bf16 | llm | see_en | L2 | 10 | 10 | 0 | 50.00 | 23.66 | 76.34 | 19656.10 | 15370.50 | 46769.00 | 1024.3 | 0 |
| lfm2.5-thinking:1.2b-bf16 | llm | medium | L3 | 18 | 9 | 1 | 0.00 | 0.00 | 29.92 | 15600.44 | 12726.00 | 27719.00 | 1753.3 | 1 |
| lfm2.5-thinking:1.2b-bf16 | llm | see_en | L3 | 18 | 10 | 0 | 60.00 | 31.27 | 83.18 | 16833.22 | 15128.00 | 21501.00 | 1756.4 | 0 |
| lfm2.5-thinking:1.2b-bf16 | llm | medium | L4 | 25 | 10 | 0 | 40.00 | 16.82 | 68.73 | 15297.80 | 15763.00 | 20990.00 | 3854.6 | 0 |
| lfm2.5-thinking:1.2b-bf16 | llm | see_en | L4 | 25 | 10 | 0 | 90.00 | 59.58 | 98.21 | 18961.20 | 14251.00 | 36663.00 | 3857.8 | 0 |
| lfm2.5-thinking:1.2b-bf16 | llm | medium | all | 36 | 10 | 0 | 40.00 | 16.82 | 68.73 | 17501.89 | 17590.00 | 22798.00 | 5213.0 | 0 |
| lfm2.5-thinking:1.2b-bf16 | llm | see_en | all | 36 | 9 | 1 | 88.89 | 56.50 | 98.01 | 17012.11 | 15349.00 | 34265.00 | 5215.8 | 1 |
| nemotron-3-nano:4b-q4_K_M | llm | medium | L1 | 5 | 9 | 1 | 88.89 | 56.50 | 98.01 | 6560.57 | 6016.00 | 9940.00 | 1231.0 | 1 |
| nemotron-3-nano:4b-q4_K_M | llm | see_en | L1 | 5 | 8 | 2 | 100.00 | 67.56 | 100.00 | 10528.00 | 10298.50 | 14051.00 | 1234.0 | 2 |
| nemotron-3-nano:4b-q4_K_M | llm | medium | L2 | 10 | 10 | 0 | 100.00 | 72.25 | 100.00 | 7105.70 | 7421.50 | 8323.00 | 1483.0 | 0 |
| nemotron-3-nano:4b-q4_K_M | llm | see_en | L2 | 10 | 7 | 3 | 100.00 | 64.57 | 100.00 | 7972.14 | 7936.00 | 8803.00 | 1486.0 | 3 |
| nemotron-3-nano:4b-q4_K_M | llm | medium | L3 | 18 | 9 | 1 | 100.00 | 70.08 | 100.00 | 8607.33 | 8777.00 | 9320.00 | 2465.0 | 1 |
| nemotron-3-nano:4b-q4_K_M | llm | see_en | L3 | 18 | 8 | 2 | 100.00 | 67.56 | 100.00 | 11562.50 | 10904.50 | 15825.00 | 2468.0 | 2 |
| nemotron-3-nano:4b-q4_K_M | llm | medium | L4 | 25 | 8 | 2 | 100.00 | 67.56 | 100.00 | 13556.12 | 13588.00 | 14651.00 | 5149.0 | 2 |
| nemotron-3-nano:4b-q4_K_M | llm | see_en | L4 | 25 | 9 | 1 | 100.00 | 70.08 | 100.00 | 16566.57 | 16154.00 | 18376.00 | 5152.0 | 1 |
| nemotron-3-nano:4b-q4_K_M | llm | medium | all | 36 | 8 | 2 | 100.00 | 67.56 | 100.00 | 18181.29 | 17839.00 | 20279.00 | 6938.0 | 2 |
| nemotron-3-nano:4b-q4_K_M | llm | see_en | all | 36 | 8 | 2 | 100.00 | 67.56 | 100.00 | 26774.50 | 20900.00 | 58106.00 | 6941.0 | 2 |
| qwen3.5:0.8b-bf16 | llm | medium | L1 | 5 | 10 | 0 | 100.00 | 72.25 | 100.00 | 8691.00 | 8726.50 | 12935.00 | 978.0 | 0 |
| qwen3.5:0.8b-bf16 | llm | see_en | L1 | 5 | 10 | 0 | 100.00 | 72.25 | 100.00 | 8090.70 | 8279.50 | 11087.00 | 981.0 | 0 |
| qwen3.5:0.8b-bf16 | llm | medium | L2 | 10 | 8 | 2 | 100.00 | 67.56 | 100.00 | 13302.25 | 14382.00 | 18001.00 | 1237.0 | 2 |
| qwen3.5:0.8b-bf16 | llm | see_en | L2 | 10 | 10 | 0 | 100.00 | 72.25 | 100.00 | 9106.38 | 8417.00 | 12922.00 | 1240.0 | 0 |
| qwen3.5:0.8b-bf16 | llm | medium | L3 | 18 | 10 | 0 | 90.00 | 59.58 | 98.21 | 10289.33 | 9534.00 | 19390.00 | 1994.0 | 0 |
| qwen3.5:0.8b-bf16 | llm | see_en | L3 | 18 | 10 | 0 | 100.00 | 72.25 | 100.00 | 8100.44 | 8239.00 | 11144.00 | 1997.0 | 0 |
| qwen3.5:0.8b-bf16 | llm | medium | L4 | 25 | 10 | 0 | 70.00 | 39.68 | 89.22 | 15091.50 | 13831.50 | 29963.00 | 3892.0 | 0 |
| qwen3.5:0.8b-bf16 | llm | see_en | L4 | 25 | 7 | 3 | 100.00 | 64.57 | 100.00 | 7941.29 | 8353.00 | 9928.00 | 3895.0 | 3 |
| qwen3.5:0.8b-bf16 | llm | medium | all | 36 | 9 | 1 | 66.67 | 35.42 | 87.94 | 14508.89 | 13846.00 | 35511.00 | 5292.0 | 1 |
| qwen3.5:0.8b-bf16 | llm | see_en | all | 36 | 10 | 0 | 100.00 | 72.25 | 100.00 | 8645.80 | 8872.00 | 10413.00 | 5295.0 | 0 |
| qwen3.5:2b-q8_0 | llm | medium | L1 | 5 | 9 | 1 | 100.00 | 70.08 | 100.00 | 5294.29 | 4890.00 | 6153.00 | 978.0 | 1 |
| qwen3.5:2b-q8_0 | llm | see_en | L1 | 5 | 9 | 1 | 100.00 | 70.08 | 100.00 | 7212.62 | 6718.00 | 12605.00 | 981.0 | 1 |
| qwen3.5:2b-q8_0 | llm | medium | L2 | 10 | 7 | 3 | 57.14 | 25.05 | 84.18 | 14877.60 | 17268.00 | 20067.00 | 1237.0 | 3 |
| qwen3.5:2b-q8_0 | llm | see_en | L2 | 10 | 9 | 1 | 100.00 | 70.08 | 100.00 | 6989.12 | 6167.00 | 10623.00 | 1240.0 | 1 |
| qwen3.5:2b-q8_0 | llm | medium | L3 | 18 | 10 | 0 | 100.00 | 72.25 | 100.00 | 10689.50 | 12026.00 | 15589.00 | 1994.0 | 0 |
| qwen3.5:2b-q8_0 | llm | see_en | L3 | 18 | 6 | 4 | 100.00 | 60.97 | 100.00 | 7608.33 | 7626.50 | 8282.00 | 1997.0 | 4 |
| qwen3.5:2b-q8_0 | llm | medium | L4 | 25 | 7 | 3 | 100.00 | 64.57 | 100.00 | 10706.60 | 9627.00 | 17852.00 | 3892.0 | 3 |
| qwen3.5:2b-q8_0 | llm | see_en | L4 | 25 | 9 | 1 | 100.00 | 70.08 | 100.00 | 9265.00 | 8526.00 | 13651.00 | 3895.0 | 1 |
| qwen3.5:2b-q8_0 | llm | medium | all | 36 | 9 | 1 | 88.89 | 56.50 | 98.01 | 13464.56 | 14440.00 | 18651.00 | 5292.0 | 1 |
| qwen3.5:2b-q8_0 | llm | see_en | all | 36 | 8 | 2 | 100.00 | 67.56 | 100.00 | 8985.75 | 8420.50 | 11392.00 | 5295.0 | 2 |
| qwen3.5:4b-q4_K_M | llm | see_en | L1 | 5 | 1 | 9 | 100.00 | 20.65 | 100.00 | 9137.00 | 9137.00 | 9137.00 | 981.0 | 9 |
| qwen3.5:4b-q4_K_M | llm | see_en | L2 | 10 | 3 | 7 | 100.00 | 43.85 | 100.00 | 18353.00 | 18917.00 | 27509.00 | 1240.0 | 7 |
| qwen3.5:4b-q4_K_M | llm | see_en | L3 | 18 | 3 | 7 | 100.00 | 43.85 | 100.00 | 17213.33 | 16599.00 | 23253.00 | 1997.0 | 7 |
| qwen3.5:4b-q4_K_M | llm | see_en | L4 | 25 | 4 | 6 | 100.00 | 51.01 | 100.00 | 23843.33 | 24797.00 | 28180.00 | 3895.0 | 6 |
| qwen3.5:4b-q4_K_M | llm | see_en | all | 36 | 2 | 8 | 100.00 | 34.24 | 100.00 | 19715.00 | 19715.00 | 19715.00 | 5295.0 | 8 |
| tev1:0.8b-bf16 | s1 | medium | L1 | 5 | 10 | 0 | 70.00 | 39.68 | 89.22 | 355.40 | 358.00 | 376.00 | 420.0 | 0 |
| tev1:0.8b-bf16 | s1 | see_en | L1 | 5 | 10 | 0 | 100.00 | 72.25 | 100.00 | 370.60 | 367.50 | 453.00 | 423.0 | 0 |
| tev1:0.8b-bf16 | s1 | medium | L2 | 10 | 10 | 0 | 100.00 | 72.25 | 100.00 | 477.50 | 474.00 | 519.00 | 589.0 | 0 |
| tev1:0.8b-bf16 | s1 | see_en | L2 | 10 | 10 | 0 | 100.00 | 72.25 | 100.00 | 483.20 | 476.50 | 512.00 | 592.0 | 0 |
| tev1:0.8b-bf16 | s1 | medium | L3 | 18 | 10 | 0 | 100.00 | 72.25 | 100.00 | 673.60 | 665.50 | 796.00 | 949.0 | 0 |
| tev1:0.8b-bf16 | s1 | see_en | L3 | 18 | 10 | 0 | 100.00 | 72.25 | 100.00 | 673.60 | 674.50 | 690.00 | 952.0 | 0 |
| tev1:0.8b-bf16 | s1 | medium | L4 | 25 | 10 | 0 | 80.00 | 49.02 | 94.33 | 1064.70 | 1074.50 | 1084.00 | 1728.0 | 0 |
| tev1:0.8b-bf16 | s1 | see_en | L4 | 25 | 10 | 0 | 100.00 | 72.25 | 100.00 | 1073.10 | 1077.50 | 1089.00 | 1731.0 | 0 |
| tev1:0.8b-bf16 | s1 | medium | all | 36 | 10 | 0 | 40.00 | 16.82 | 68.73 | 1937.50 | 1406.00 | 4247.00 | 3473.2 | 3 |
| tev1:0.8b-bf16 | s1 | see_en | all | 36 | 10 | 0 | 80.00 | 49.02 | 94.33 | 1407.20 | 1406.00 | 1440.00 | 2407.0 | 1 |
| tev1:4b-q4_K_M | s1 | medium | L1 | 5 | 10 | 0 | 100.00 | 72.25 | 100.00 | 1003.20 | 1007.50 | 1051.00 | 420.0 | 10 |
| tev1:4b-q4_K_M | s1 | see_en | L1 | 5 | 10 | 0 | 100.00 | 72.25 | 100.00 | 1206.40 | 1203.00 | 1230.00 | 423.0 | 0 |
| tev1:4b-q4_K_M | s1 | medium | L2 | 10 | 10 | 0 | 100.00 | 72.25 | 100.00 | 1315.00 | 1324.00 | 1355.00 | 589.0 | 10 |
| tev1:4b-q4_K_M | s1 | see_en | L2 | 10 | 10 | 0 | 100.00 | 72.25 | 100.00 | 1614.60 | 1605.00 | 1690.00 | 592.0 | 0 |
| tev1:4b-q4_K_M | s1 | medium | L3 | 18 | 10 | 0 | 100.00 | 72.25 | 100.00 | 2044.20 | 2057.00 | 2084.00 | 949.0 | 10 |
| tev1:4b-q4_K_M | s1 | see_en | L3 | 18 | 10 | 0 | 100.00 | 72.25 | 100.00 | 2495.50 | 2496.50 | 2510.00 | 952.0 | 0 |
| tev1:4b-q4_K_M | s1 | medium | L4 | 25 | 10 | 0 | 90.00 | 59.58 | 98.21 | 3613.50 | 3613.50 | 3755.00 | 1728.0 | 9 |
| tev1:4b-q4_K_M | s1 | see_en | L4 | 25 | 10 | 0 | 100.00 | 72.25 | 100.00 | 4385.40 | 4397.00 | 4422.00 | 1731.0 | 0 |
| tev1:4b-q4_K_M | s1 | medium | all | 36 | 10 | 0 | 90.00 | 59.58 | 98.21 | 9655.30 | 4975.00 | 51990.00 | 2404.0 | 9 |
| tev1:4b-q4_K_M | s1 | see_en | all | 36 | 10 | 0 | 100.00 | 72.25 | 100.00 | 5973.60 | 5983.00 | 6024.00 | 2407.0 | 0 |

## Tools chosen

| model | backend | tool_order | query | expected_tool | selected_tool | count | percentage |
| --- | --- | --- | --- | --- | --- | --- | --- |
| granite4:350m | llm | shuffle | medium | look_around | look_around | 5 | 50.00 |
| granite4:350m | llm | shuffle | medium | look_around | get_battery_state | 3 | 30.00 |
| granite4:350m | llm | shuffle | medium | look_around | no_tool | 2 | 20.00 |
| granite4:350m | llm | shuffle | see_en | look_around | look_around | 10 | 100.00 |
| granite4:350m | llm | shuffle | medium | look_around | get_nodes | 6 | 60.00 |
| granite4:350m | llm | shuffle | medium | look_around | get_services | 3 | 30.00 |
| granite4:350m | llm | shuffle | medium | look_around | no_tool | 1 | 10.00 |
| granite4:350m | llm | shuffle | see_en | look_around | look_around | 9 | 90.00 |
| granite4:350m | llm | shuffle | see_en | look_around | get_nodes | 1 | 10.00 |
| granite4:350m | llm | shuffle | medium | look_around | get_node_details | 4 | 40.00 |
| granite4:350m | llm | shuffle | medium | look_around | get_message_details | 3 | 30.00 |
| granite4:350m | llm | shuffle | medium | look_around | look_around | 2 | 20.00 |
| granite4:350m | llm | shuffle | medium | look_around | get_action_status | 1 | 10.00 |
| granite4:350m | llm | shuffle | see_en | look_around | look_around | 10 | 100.00 |
| granite4:350m | llm | shuffle | medium | look_around | get_node_details | 6 | 60.00 |
| granite4:350m | llm | shuffle | medium | look_around | no_tool | 2 | 20.00 |
| granite4:350m | llm | shuffle | medium | look_around | get_message_details | 1 | 10.00 |
| granite4:350m | llm | shuffle | medium | look_around | get_services | 1 | 10.00 |
| granite4:350m | llm | shuffle | see_en | look_around | look_around | 10 | 100.00 |
| granite4:350m | llm | shuffle | medium | look_around | get_node_details | 3 | 30.00 |
| granite4:350m | llm | shuffle | medium | look_around | get_message_details | 2 | 20.00 |
| granite4:350m | llm | shuffle | medium | look_around | get_parameter | 1 | 10.00 |
| granite4:350m | llm | shuffle | medium | look_around | no_tool | 1 | 10.00 |
| granite4:350m | llm | shuffle | medium | look_around | get_parameter_details | 1 | 10.00 |
| granite4:350m | llm | shuffle | medium | look_around | get_parameters | 1 | 10.00 |
| granite4:350m | llm | shuffle | medium | look_around | get_services | 1 | 10.00 |
| granite4:350m | llm | shuffle | see_en | look_around | look_around | 10 | 100.00 |
| granite4:3b | llm | shuffle | medium | look_around | look_around | 9 | 90.00 |
| granite4:3b | llm | shuffle | medium | look_around | (request failed) | 1 | 10.00 |
| granite4:3b | llm | shuffle | see_en | look_around | look_around | 7 | 70.00 |
| granite4:3b | llm | shuffle | see_en | look_around | (request failed) | 3 | 30.00 |
| granite4:3b | llm | shuffle | medium | look_around | look_around | 9 | 90.00 |
| granite4:3b | llm | shuffle | medium | look_around | (request failed) | 1 | 10.00 |
| granite4:3b | llm | shuffle | see_en | look_around | look_around | 9 | 90.00 |
| granite4:3b | llm | shuffle | see_en | look_around | (request failed) | 1 | 10.00 |
| granite4:3b | llm | shuffle | medium | look_around | look_around | 8 | 80.00 |
| granite4:3b | llm | shuffle | medium | look_around | (request failed) | 2 | 20.00 |
| granite4:3b | llm | shuffle | see_en | look_around | look_around | 9 | 90.00 |
| granite4:3b | llm | shuffle | see_en | look_around | (request failed) | 1 | 10.00 |
| granite4:3b | llm | shuffle | medium | look_around | look_around | 9 | 90.00 |
| granite4:3b | llm | shuffle | medium | look_around | (request failed) | 1 | 10.00 |
| granite4:3b | llm | shuffle | see_en | look_around | look_around | 8 | 80.00 |
| granite4:3b | llm | shuffle | see_en | look_around | (request failed) | 2 | 20.00 |
| granite4:3b | llm | shuffle | medium | look_around | look_around | 7 | 70.00 |
| granite4:3b | llm | shuffle | medium | look_around | no_tool | 3 | 30.00 |
| granite4:3b | llm | shuffle | see_en | look_around | look_around | 10 | 100.00 |
| lfm2.5-thinking:1.2b-bf16 | llm | shuffle | medium | look_around | no_tool | 10 | 100.00 |
| lfm2.5-thinking:1.2b-bf16 | llm | shuffle | see_en | look_around | look_around | 10 | 100.00 |
| lfm2.5-thinking:1.2b-bf16 | llm | shuffle | medium | look_around | no_tool | 9 | 90.00 |
| lfm2.5-thinking:1.2b-bf16 | llm | shuffle | medium | look_around | get_topics | 1 | 10.00 |
| lfm2.5-thinking:1.2b-bf16 | llm | shuffle | see_en | look_around | no_tool | 5 | 50.00 |
| lfm2.5-thinking:1.2b-bf16 | llm | shuffle | see_en | look_around | look_around | 5 | 50.00 |
| lfm2.5-thinking:1.2b-bf16 | llm | shuffle | medium | look_around | no_tool | 9 | 90.00 |
| lfm2.5-thinking:1.2b-bf16 | llm | shuffle | medium | look_around | (request failed) | 1 | 10.00 |
| lfm2.5-thinking:1.2b-bf16 | llm | shuffle | see_en | look_around | look_around | 6 | 60.00 |
| lfm2.5-thinking:1.2b-bf16 | llm | shuffle | see_en | look_around | no_tool | 4 | 40.00 |
| lfm2.5-thinking:1.2b-bf16 | llm | shuffle | medium | look_around | no_tool | 4 | 40.00 |
| lfm2.5-thinking:1.2b-bf16 | llm | shuffle | medium | look_around | look_around | 4 | 40.00 |
| lfm2.5-thinking:1.2b-bf16 | llm | shuffle | medium | look_around | get_nodes | 2 | 20.00 |
| lfm2.5-thinking:1.2b-bf16 | llm | shuffle | see_en | look_around | look_around | 9 | 90.00 |
| lfm2.5-thinking:1.2b-bf16 | llm | shuffle | see_en | look_around | no_tool | 1 | 10.00 |
| lfm2.5-thinking:1.2b-bf16 | llm | shuffle | medium | look_around | no_tool | 6 | 60.00 |
| lfm2.5-thinking:1.2b-bf16 | llm | shuffle | medium | look_around | look_around | 4 | 40.00 |
| lfm2.5-thinking:1.2b-bf16 | llm | shuffle | see_en | look_around | look_around | 8 | 80.00 |
| lfm2.5-thinking:1.2b-bf16 | llm | shuffle | see_en | look_around | no_tool | 1 | 10.00 |
| lfm2.5-thinking:1.2b-bf16 | llm | shuffle | see_en | look_around | (request failed) | 1 | 10.00 |
| nemotron-3-nano:4b-q4_K_M | llm | shuffle | medium | look_around | look_around | 8 | 80.00 |
| nemotron-3-nano:4b-q4_K_M | llm | shuffle | medium | look_around | no_tool | 1 | 10.00 |
| nemotron-3-nano:4b-q4_K_M | llm | shuffle | medium | look_around | (request failed) | 1 | 10.00 |
| nemotron-3-nano:4b-q4_K_M | llm | shuffle | see_en | look_around | look_around | 8 | 80.00 |
| nemotron-3-nano:4b-q4_K_M | llm | shuffle | see_en | look_around | (request failed) | 2 | 20.00 |
| nemotron-3-nano:4b-q4_K_M | llm | shuffle | medium | look_around | look_around | 10 | 100.00 |
| nemotron-3-nano:4b-q4_K_M | llm | shuffle | see_en | look_around | look_around | 7 | 70.00 |
| nemotron-3-nano:4b-q4_K_M | llm | shuffle | see_en | look_around | (request failed) | 3 | 30.00 |
| nemotron-3-nano:4b-q4_K_M | llm | shuffle | medium | look_around | look_around | 9 | 90.00 |
| nemotron-3-nano:4b-q4_K_M | llm | shuffle | medium | look_around | (request failed) | 1 | 10.00 |
| nemotron-3-nano:4b-q4_K_M | llm | shuffle | see_en | look_around | look_around | 8 | 80.00 |
| nemotron-3-nano:4b-q4_K_M | llm | shuffle | see_en | look_around | (request failed) | 2 | 20.00 |
| nemotron-3-nano:4b-q4_K_M | llm | shuffle | medium | look_around | look_around | 8 | 80.00 |
| nemotron-3-nano:4b-q4_K_M | llm | shuffle | medium | look_around | (request failed) | 2 | 20.00 |
| nemotron-3-nano:4b-q4_K_M | llm | shuffle | see_en | look_around | look_around | 9 | 90.00 |
| nemotron-3-nano:4b-q4_K_M | llm | shuffle | see_en | look_around | (request failed) | 1 | 10.00 |
| nemotron-3-nano:4b-q4_K_M | llm | shuffle | medium | look_around | look_around | 8 | 80.00 |
| nemotron-3-nano:4b-q4_K_M | llm | shuffle | medium | look_around | (request failed) | 2 | 20.00 |
| nemotron-3-nano:4b-q4_K_M | llm | shuffle | see_en | look_around | look_around | 8 | 80.00 |
| nemotron-3-nano:4b-q4_K_M | llm | shuffle | see_en | look_around | (request failed) | 2 | 20.00 |
| qwen3.5:0.8b-bf16 | llm | shuffle | medium | look_around | look_around | 10 | 100.00 |
| qwen3.5:0.8b-bf16 | llm | shuffle | see_en | look_around | look_around | 10 | 100.00 |
| qwen3.5:0.8b-bf16 | llm | shuffle | medium | look_around | look_around | 8 | 80.00 |
| qwen3.5:0.8b-bf16 | llm | shuffle | medium | look_around | (request failed) | 2 | 20.00 |
| qwen3.5:0.8b-bf16 | llm | shuffle | see_en | look_around | look_around | 10 | 100.00 |
| qwen3.5:0.8b-bf16 | llm | shuffle | medium | look_around | look_around | 9 | 90.00 |
| qwen3.5:0.8b-bf16 | llm | shuffle | medium | look_around | no_tool | 1 | 10.00 |
| qwen3.5:0.8b-bf16 | llm | shuffle | see_en | look_around | look_around | 10 | 100.00 |
| qwen3.5:0.8b-bf16 | llm | shuffle | medium | look_around | look_around | 7 | 70.00 |
| qwen3.5:0.8b-bf16 | llm | shuffle | medium | look_around | no_tool | 2 | 20.00 |
| qwen3.5:0.8b-bf16 | llm | shuffle | medium | look_around | get_topics | 1 | 10.00 |
| qwen3.5:0.8b-bf16 | llm | shuffle | see_en | look_around | look_around | 7 | 70.00 |
| qwen3.5:0.8b-bf16 | llm | shuffle | see_en | look_around | (request failed) | 3 | 30.00 |
| qwen3.5:0.8b-bf16 | llm | shuffle | medium | look_around | look_around | 6 | 60.00 |
| qwen3.5:0.8b-bf16 | llm | shuffle | medium | look_around | get_verified_robots_list | 1 | 10.00 |
| qwen3.5:0.8b-bf16 | llm | shuffle | medium | look_around | (request failed) | 1 | 10.00 |
| qwen3.5:0.8b-bf16 | llm | shuffle | medium | look_around | get_nodes | 1 | 10.00 |
| qwen3.5:0.8b-bf16 | llm | shuffle | medium | look_around | no_tool | 1 | 10.00 |
| qwen3.5:0.8b-bf16 | llm | shuffle | see_en | look_around | look_around | 10 | 100.00 |
| qwen3.5:2b-q8_0 | llm | shuffle | medium | look_around | look_around | 9 | 90.00 |
| qwen3.5:2b-q8_0 | llm | shuffle | medium | look_around | (request failed) | 1 | 10.00 |
| qwen3.5:2b-q8_0 | llm | shuffle | see_en | look_around | look_around | 9 | 90.00 |
| qwen3.5:2b-q8_0 | llm | shuffle | see_en | look_around | (request failed) | 1 | 10.00 |
| qwen3.5:2b-q8_0 | llm | shuffle | medium | look_around | look_around | 4 | 40.00 |
| qwen3.5:2b-q8_0 | llm | shuffle | medium | look_around | (request failed) | 3 | 30.00 |
| qwen3.5:2b-q8_0 | llm | shuffle | medium | look_around | no_tool | 2 | 20.00 |
| qwen3.5:2b-q8_0 | llm | shuffle | medium | look_around | get_services | 1 | 10.00 |
| qwen3.5:2b-q8_0 | llm | shuffle | see_en | look_around | look_around | 9 | 90.00 |
| qwen3.5:2b-q8_0 | llm | shuffle | see_en | look_around | (request failed) | 1 | 10.00 |
| qwen3.5:2b-q8_0 | llm | shuffle | medium | look_around | look_around | 10 | 100.00 |
| qwen3.5:2b-q8_0 | llm | shuffle | see_en | look_around | look_around | 6 | 60.00 |
| qwen3.5:2b-q8_0 | llm | shuffle | see_en | look_around | (request failed) | 4 | 40.00 |
| qwen3.5:2b-q8_0 | llm | shuffle | medium | look_around | look_around | 7 | 70.00 |
| qwen3.5:2b-q8_0 | llm | shuffle | medium | look_around | (request failed) | 3 | 30.00 |
| qwen3.5:2b-q8_0 | llm | shuffle | see_en | look_around | look_around | 9 | 90.00 |
| qwen3.5:2b-q8_0 | llm | shuffle | see_en | look_around | (request failed) | 1 | 10.00 |
| qwen3.5:2b-q8_0 | llm | shuffle | medium | look_around | look_around | 8 | 80.00 |
| qwen3.5:2b-q8_0 | llm | shuffle | medium | look_around | get_topics | 1 | 10.00 |
| qwen3.5:2b-q8_0 | llm | shuffle | medium | look_around | (request failed) | 1 | 10.00 |
| qwen3.5:2b-q8_0 | llm | shuffle | see_en | look_around | look_around | 8 | 80.00 |
| qwen3.5:2b-q8_0 | llm | shuffle | see_en | look_around | (request failed) | 2 | 20.00 |
| qwen3.5:4b-q4_K_M | llm | shuffle | see_en | look_around | (request failed) | 9 | 90.00 |
| qwen3.5:4b-q4_K_M | llm | shuffle | see_en | look_around | look_around | 1 | 10.00 |
| qwen3.5:4b-q4_K_M | llm | shuffle | see_en | look_around | (request failed) | 7 | 70.00 |
| qwen3.5:4b-q4_K_M | llm | shuffle | see_en | look_around | look_around | 3 | 30.00 |
| qwen3.5:4b-q4_K_M | llm | shuffle | see_en | look_around | (request failed) | 7 | 70.00 |
| qwen3.5:4b-q4_K_M | llm | shuffle | see_en | look_around | look_around | 3 | 30.00 |
| qwen3.5:4b-q4_K_M | llm | shuffle | see_en | look_around | (request failed) | 6 | 60.00 |
| qwen3.5:4b-q4_K_M | llm | shuffle | see_en | look_around | look_around | 4 | 40.00 |
| qwen3.5:4b-q4_K_M | llm | shuffle | see_en | look_around | (request failed) | 8 | 80.00 |
| qwen3.5:4b-q4_K_M | llm | shuffle | see_en | look_around | look_around | 2 | 20.00 |
| tev1:0.8b-bf16 | s1 | shuffle | medium | look_around | look_around | 7 | 70.00 |
| tev1:0.8b-bf16 | s1 | shuffle | medium | look_around | no_tool | 3 | 30.00 |
| tev1:0.8b-bf16 | s1 | shuffle | see_en | look_around | look_around | 10 | 100.00 |
| tev1:0.8b-bf16 | s1 | shuffle | medium | look_around | look_around | 10 | 100.00 |
| tev1:0.8b-bf16 | s1 | shuffle | see_en | look_around | look_around | 10 | 100.00 |
| tev1:0.8b-bf16 | s1 | shuffle | medium | look_around | look_around | 10 | 100.00 |
| tev1:0.8b-bf16 | s1 | shuffle | see_en | look_around | look_around | 10 | 100.00 |
| tev1:0.8b-bf16 | s1 | shuffle | medium | look_around | look_around | 8 | 80.00 |
| tev1:0.8b-bf16 | s1 | shuffle | medium | look_around | no_tool | 2 | 20.00 |
| tev1:0.8b-bf16 | s1 | shuffle | see_en | look_around | look_around | 10 | 100.00 |
| tev1:0.8b-bf16 | s1 | shuffle | medium | look_around | look_around | 4 | 40.00 |
| tev1:0.8b-bf16 | s1 | shuffle | medium | look_around | get_action_details | 1 | 10.00 |
| tev1:0.8b-bf16 | s1 | shuffle | medium | look_around | subscribe_once | 1 | 10.00 |
| tev1:0.8b-bf16 | s1 | shuffle | medium | look_around | get_parameter_details | 1 | 10.00 |
| tev1:0.8b-bf16 | s1 | shuffle | medium | look_around | get_service_details | 1 | 10.00 |
| tev1:0.8b-bf16 | s1 | shuffle | medium | look_around | analyze_previously_received_image | 1 | 10.00 |
| tev1:0.8b-bf16 | s1 | shuffle | medium | look_around | go_to_detected_object | 1 | 10.00 |
| tev1:0.8b-bf16 | s1 | shuffle | see_en | look_around | look_around | 8 | 80.00 |
| tev1:0.8b-bf16 | s1 | shuffle | see_en | look_around | get_action_status | 1 | 10.00 |
| tev1:0.8b-bf16 | s1 | shuffle | see_en | look_around | publish_for_durations | 1 | 10.00 |
| tev1:4b-q4_K_M | s1 | shuffle | medium | look_around | look_around | 10 | 100.00 |
| tev1:4b-q4_K_M | s1 | shuffle | see_en | look_around | look_around | 10 | 100.00 |
| tev1:4b-q4_K_M | s1 | shuffle | medium | look_around | look_around | 10 | 100.00 |
| tev1:4b-q4_K_M | s1 | shuffle | see_en | look_around | look_around | 10 | 100.00 |
| tev1:4b-q4_K_M | s1 | shuffle | medium | look_around | look_around | 10 | 100.00 |
| tev1:4b-q4_K_M | s1 | shuffle | see_en | look_around | look_around | 10 | 100.00 |
| tev1:4b-q4_K_M | s1 | shuffle | medium | look_around | look_around | 9 | 90.00 |
| tev1:4b-q4_K_M | s1 | shuffle | medium | look_around | no_tool | 1 | 10.00 |
| tev1:4b-q4_K_M | s1 | shuffle | see_en | look_around | look_around | 10 | 100.00 |
| tev1:4b-q4_K_M | s1 | shuffle | medium | look_around | look_around | 9 | 90.00 |
| tev1:4b-q4_K_M | s1 | shuffle | medium | look_around | no_tool | 1 | 10.00 |
| tev1:4b-q4_K_M | s1 | shuffle | see_en | look_around | look_around | 10 | 100.00 |

## Board load (per request, with the idle baseline)

| model | backend | query | ram_used_mb_mean | ram_used_mb_baseline | cpu_load_pct_mean | gr3d_load_pct_mean | power_vdd_in_mw_mean | power_above_baseline_mw | energy_mj_per_request | temp_tj_c_max | tegrastats_samples_per_request |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| granite4:350m | llm | medium | 5187.1 | 2202.5 | 43.67 | 44.95 | 8808 | 2755 | 8333 | 60.2 | 2.9 |
| granite4:350m | llm | see_en | 5436.1 | 3297.8 | 48.04 | 48.77 | 10180 | 3087 | 9481 | 67.3 | 2.8 |
| granite4:350m | llm | medium | 5414.6 | 2202.5 | 43.13 | 40.88 | 9197 | 3145 | 8790 | 60.7 | 2.7 |
| granite4:350m | llm | see_en | 5644.7 | 3297.8 | 49.27 | 45.29 | 10404 | 3310 | 10357 | 67.5 | 3.1 |
| granite4:350m | llm | medium | 5478.2 | 2202.5 | 44.23 | 58.75 | 9386 | 3334 | 11470 | 61.1 | 3.5 |
| granite4:350m | llm | see_en | 5715.9 | 3297.8 | 50.46 | 51.95 | 10117 | 3024 | 13404 | 67.4 | 3.0 |
| granite4:350m | llm | medium | 5480.7 | 2202.5 | 43.43 | 53.27 | 9972 | 3920 | 15196 | 61.7 | 3.5 |
| granite4:350m | llm | see_en | 5703.5 | 3297.8 | 47.12 | 55.09 | 11563 | 4470 | 18036 | 67.7 | 3.7 |
| granite4:350m | llm | medium | 5250.7 | 2202.5 | 43.99 | 56.01 | 11458 | 5405 | 20475 | 61.6 | 4.0 |
| granite4:350m | llm | see_en | 5477.4 | 3297.8 | 47.80 | 48.71 | 11923 | 4830 | 22250 | 68.0 | 3.9 |
| granite4:3b | llm | medium | 6183.9 | 3410.4 | 44.19 | 60.93 | 13110 | 6628 | 42135 | 73.4 | 4.7 |
| granite4:3b | llm | see_en | 6353.6 | 6090.5 | 38.26 | 50.74 | 10014 | 3481 | 35686 | 73.7 | 10.2 |
| granite4:3b | llm | medium | 6208.1 | 3410.4 | 43.89 | 64.98 | 12255 | 5773 | 53103 | 73.9 | 11.3 |
| granite4:3b | llm | see_en | 6289.0 | 6090.5 | 36.73 | 49.07 | 10756 | 4223 | 46722 | 73.8 | 11.9 |
| granite4:3b | llm | medium | 6106.5 | 3410.4 | 41.36 | 65.92 | 12825 | 6343 | 60568 | 74.5 | 6.2 |
| granite4:3b | llm | see_en | 6282.6 | 6090.5 | 34.81 | 58.38 | 11645 | 5113 | 52811 | 73.8 | 10.0 |
| granite4:3b | llm | medium | 6198.4 | 3410.4 | 38.82 | 69.01 | 12683 | 6202 | 101533 | 74.3 | 15.6 |
| granite4:3b | llm | see_en | 6212.3 | 6090.5 | 32.90 | 59.65 | 11460 | 4928 | 99177 | 74.5 | 16.1 |
| granite4:3b | llm | medium | 6352.8 | 3410.4 | 38.93 | 79.69 | 15324 | 8842 | 155174 | 74.5 | 15.1 |
| granite4:3b | llm | see_en | 6337.8 | 6090.5 | 36.16 | 75.92 | 14154 | 7622 | 142570 | 74.5 | 14.5 |
| lfm2.5-thinking:1.2b-bf16 | llm | medium | 6449.8 | 3300.0 | 56.34 | 89.19 | 19536 | 13386 | 602561 | 77.1 | 32.5 |
| lfm2.5-thinking:1.2b-bf16 | llm | see_en | 6750.6 | 5895.1 | 56.13 | 82.33 | 18041 | 11017 | 205736 | 76.5 | 13.1 |
| lfm2.5-thinking:1.2b-bf16 | llm | medium | 6586.9 | 3300.0 | 55.43 | 85.85 | 19206 | 13056 | 278953 | 77.0 | 16.4 |
| lfm2.5-thinking:1.2b-bf16 | llm | see_en | 6856.4 | 5895.1 | 57.50 | 85.66 | 19173 | 12150 | 378662 | 76.9 | 21.5 |
| lfm2.5-thinking:1.2b-bf16 | llm | medium | 6272.6 | 3300.0 | 53.88 | 80.12 | 17188 | 11038 | 293477 | 77.3 | 16.0 |
| lfm2.5-thinking:1.2b-bf16 | llm | see_en | 6668.3 | 5895.1 | 56.50 | 83.14 | 18807 | 11784 | 330121 | 77.1 | 23.2 |
| lfm2.5-thinking:1.2b-bf16 | llm | medium | 6634.2 | 3300.0 | 53.76 | 83.37 | 18455 | 12305 | 284816 | 77.3 | 17.2 |
| lfm2.5-thinking:1.2b-bf16 | llm | see_en | 6881.0 | 5895.1 | 55.39 | 84.97 | 19107 | 12084 | 366012 | 76.8 | 21.0 |
| lfm2.5-thinking:1.2b-bf16 | llm | medium | 6289.0 | 3300.0 | 52.99 | 84.32 | 18935 | 12785 | 344375 | 77.9 | 23.1 |
| lfm2.5-thinking:1.2b-bf16 | llm | see_en | 6456.4 | 5895.1 | 54.84 | 86.68 | 18993 | 11969 | 332751 | 76.9 | 17.0 |
| nemotron-3-nano:4b-q4_K_M | llm | medium | 5608.5 | 3557.1 | 25.54 | 50.29 | 12590 | 6070 | 100846 | 74.5 | 16.6 |
| nemotron-3-nano:4b-q4_K_M | llm | see_en | 6179.1 | 6765.1 | 41.68 | 65.50 | 13563 | 6889 | 182544 | 75.1 | 18.8 |
| nemotron-3-nano:4b-q4_K_M | llm | medium | 6359.1 | 3557.1 | 26.16 | 69.05 | 14983 | 8463 | 106850 | 74.7 | 9.2 |
| nemotron-3-nano:4b-q4_K_M | llm | see_en | 6614.4 | 6765.1 | 40.46 | 66.11 | 12836 | 6162 | 125189 | 75.2 | 10.6 |
| nemotron-3-nano:4b-q4_K_M | llm | medium | 5656.4 | 3557.1 | 22.89 | 50.58 | 11731 | 5212 | 133107 | 74.3 | 22.6 |
| nemotron-3-nano:4b-q4_K_M | llm | see_en | 6279.2 | 6765.1 | 39.32 | 63.12 | 12944 | 6270 | 196735 | 75.3 | 25.0 |
| nemotron-3-nano:4b-q4_K_M | llm | medium | 5820.4 | 3557.1 | 21.16 | 66.06 | 14016 | 7496 | 223405 | 74.9 | 13.8 |
| nemotron-3-nano:4b-q4_K_M | llm | see_en | 6065.3 | 6765.1 | 39.06 | 76.10 | 14823 | 8150 | 283989 | 75.2 | 24.0 |
| nemotron-3-nano:4b-q4_K_M | llm | medium | 5529.4 | 3557.1 | 22.90 | 66.57 | 13680 | 7161 | 305369 | 75.0 | 21.0 |
| nemotron-3-nano:4b-q4_K_M | llm | see_en | 6095.0 | 6765.1 | 38.75 | 66.95 | 12821 | 6147 | 386885 | 75.5 | 30.7 |
| qwen3.5:0.8b-bf16 | llm | medium | 5941.2 | 3138.7 | 36.06 | 55.55 | 10915 | 6905 | 106911 | 74.1 | 15.8 |
| qwen3.5:0.8b-bf16 | llm | see_en | 6256.0 | 5830.7 | 37.20 | 61.23 | 12574 | 8256 | 104066 | 72.9 | 9.8 |
| qwen3.5:0.8b-bf16 | llm | medium | 6180.4 | 3138.7 | 35.49 | 52.72 | 11147 | 7137 | 176396 | 74.0 | 43.2 |
| qwen3.5:0.8b-bf16 | llm | see_en | 5995.7 | 5830.7 | 35.05 | 58.68 | 11144 | 6827 | 112749 | 73.8 | 17.6 |
| qwen3.5:0.8b-bf16 | llm | medium | 6029.0 | 3138.7 | 36.16 | 61.89 | 12113 | 8103 | 133849 | 74.3 | 15.0 |
| qwen3.5:0.8b-bf16 | llm | see_en | 6039.5 | 5830.7 | 35.07 | 59.05 | 11927 | 7610 | 100650 | 73.4 | 13.5 |
| qwen3.5:0.8b-bf16 | llm | medium | 6367.3 | 3138.7 | 36.93 | 67.35 | 13580 | 9570 | 207180 | 73.9 | 17.0 |
| qwen3.5:0.8b-bf16 | llm | see_en | 6378.5 | 5830.7 | 31.41 | 44.38 | 10266 | 5948 | 101201 | 73.8 | 10.6 |
| qwen3.5:0.8b-bf16 | llm | medium | 6160.0 | 3138.7 | 35.14 | 66.06 | 13106 | 9096 | 207580 | 74.8 | 44.6 |
| qwen3.5:0.8b-bf16 | llm | see_en | 6198.6 | 5830.7 | 34.40 | 62.17 | 13307 | 8990 | 114591 | 73.5 | 10.6 |
| qwen3.5:2b-q8_0 | llm | medium | 6391.7 | 3234.1 | 32.39 | 40.53 | 10394 | 6384 | 66552 | 73.9 | 16.7 |
| qwen3.5:2b-q8_0 | llm | see_en | 6578.4 | 6672.0 | 34.58 | 46.39 | 11881 | 7535 | 99366 | 71.4 | 14.0 |
| qwen3.5:2b-q8_0 | llm | medium | 6368.6 | 3234.1 | 32.89 | 35.97 | 10188 | 6178 | 232255 | 73.6 | 22.9 |
| qwen3.5:2b-q8_0 | llm | see_en | 6548.2 | 6672.0 | 34.02 | 49.68 | 11435 | 7089 | 90699 | 71.2 | 14.2 |
| qwen3.5:2b-q8_0 | llm | medium | 6454.3 | 3234.1 | 35.59 | 56.07 | 13071 | 9061 | 157611 | 74.6 | 21.2 |
| qwen3.5:2b-q8_0 | llm | see_en | 6622.3 | 6672.0 | 31.09 | 40.58 | 10525 | 6179 | 106159 | 71.8 | 28.1 |
| qwen3.5:2b-q8_0 | llm | medium | 6431.2 | 3234.1 | 30.27 | 41.49 | 10283 | 6273 | 163501 | 74.5 | 20.2 |
| qwen3.5:2b-q8_0 | llm | see_en | 6416.2 | 6672.0 | 31.78 | 52.47 | 12443 | 8097 | 139213 | 71.5 | 20.0 |
| qwen3.5:2b-q8_0 | llm | medium | 6611.6 | 3234.1 | 34.53 | 66.62 | 14137 | 10127 | 204011 | 74.0 | 14.8 |
| qwen3.5:2b-q8_0 | llm | see_en | 6220.1 | 6672.0 | 28.76 | 38.25 | 9700 | 5354 | 134794 | 72.6 | 30.1 |
| qwen3.5:4b-q4_K_M | llm | see_en | 5853.0 | 3476.2 | 47.16 | 23.07 | 7852 | 651 | 129977 | 65.5 | 48.5 |
| qwen3.5:4b-q4_K_M | llm | see_en | 6003.6 | 3476.2 | 48.59 | 28.56 | 8192 | 991 | 190889 | 67.6 | 42.5 |
| qwen3.5:4b-q4_K_M | llm | see_en | 5984.7 | 3476.2 | 42.29 | 27.90 | 8635 | 1433 | 213808 | 66.7 | 38.0 |
| qwen3.5:4b-q4_K_M | llm | see_en | 5858.2 | 3476.2 | 44.90 | 27.14 | 8494 | 1293 | 283633 | 68.1 | 46.6 |
| qwen3.5:4b-q4_K_M | llm | see_en | 5883.1 | 3476.2 | 46.31 | 23.03 | 7718 | 517 | 256764 | 67.0 | 54.2 |
| tev1:0.8b-bf16 | s1 | medium | 5154.5 | 2247.6 | 39.73 | 44.20 | 7700 | 1770 | 2730 | 63.7 | 2.4 |
| tev1:0.8b-bf16 | s1 | see_en | 5199.3 | 5179.5 | 39.97 | 36.27 | 8183 | 1679 | 3052 | 65.5 | 2.3 |
| tev1:0.8b-bf16 | s1 | medium | 5159.5 | 2247.6 | 40.11 | 46.17 | 7269 | 1338 | 3466 | 64.2 | 2.5 |
| tev1:0.8b-bf16 | s1 | see_en | 5201.6 | 5179.5 | 40.62 | 40.23 | 8078 | 1574 | 3897 | 64.8 | 2.6 |
| tev1:0.8b-bf16 | s1 | medium | 5157.5 | 2247.6 | 38.65 | 53.08 | 9177 | 3246 | 6164 | 64.6 | 2.8 |
| tev1:0.8b-bf16 | s1 | see_en | 5202.8 | 5179.5 | 40.06 | 44.00 | 8436 | 1932 | 5666 | 65.6 | 2.8 |
| tev1:0.8b-bf16 | s1 | medium | 5158.8 | 2247.6 | 38.20 | 53.84 | 9237 | 3307 | 9829 | 65.1 | 3.2 |
| tev1:0.8b-bf16 | s1 | see_en | 5203.0 | 5179.5 | 39.14 | 54.37 | 9795 | 3291 | 10512 | 66.2 | 3.1 |
| tev1:0.8b-bf16 | s1 | medium | 5156.6 | 2247.6 | 37.51 | 54.73 | 10329 | 4398 | 20497 | 66.0 | 4.8 |
| tev1:0.8b-bf16 | s1 | see_en | 5200.4 | 5179.5 | 38.59 | 55.62 | 11507 | 5003 | 16192 | 66.1 | 3.9 |
| tev1:4b-q4_K_M | s1 | medium | 5725.2 | 3394.4 | 14.71 | 10.15 | 5042 | -1427 | 5060 | 62.8 | 7.9 |
| tev1:4b-q4_K_M | s1 | see_en | 6949.7 | 6905.5 | 38.48 | 54.23 | 9587 | 2655 | 11564 | 70.3 | 3.4 |
| tev1:4b-q4_K_M | s1 | medium | 5726.2 | 3394.4 | 14.82 | 14.75 | 5361 | -1107 | 7051 | 63.0 | 8.1 |
| tev1:4b-q4_K_M | s1 | see_en | 6953.5 | 6905.5 | 39.73 | 60.45 | 10257 | 3325 | 16577 | 70.2 | 3.8 |
| tev1:4b-q4_K_M | s1 | medium | 5725.7 | 3394.4 | 14.47 | 22.05 | 6178 | -290 | 12630 | 63.1 | 9.0 |
| tev1:4b-q4_K_M | s1 | see_en | 6955.4 | 6905.5 | 38.15 | 64.72 | 10282 | 3350 | 25661 | 70.6 | 4.6 |
| tev1:4b-q4_K_M | s1 | medium | 5726.1 | 3394.4 | 14.87 | 36.26 | 7642 | 1173 | 27583 | 63.7 | 10.3 |
| tev1:4b-q4_K_M | s1 | see_en | 6956.2 | 6905.5 | 37.12 | 78.15 | 11966 | 5034 | 52465 | 70.9 | 6.4 |
| tev1:4b-q4_K_M | s1 | medium | 5618.4 | 3394.4 | 15.15 | 37.86 | 8040 | 1571 | 63743 | 63.9 | 16.2 |
| tev1:4b-q4_K_M | s1 | see_en | 6951.2 | 6905.5 | 36.69 | 77.74 | 12665 | 5732 | 75672 | 71.1 | 8.1 |


Energy is `mean VDD_IN power x decision time` (the requests without a decision time have no energy): an estimate for the whole board, not for Ollama alone. With the 1 s sampling, requests shorter than about 2 s are averaged over one or two samples.
