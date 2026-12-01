# Benchmark: System One vs LLM on the ROSbot XL

New study, separate from the first benchmark (through S4T, NCA 2026 paper), which is not part of this repository.
The measurements are made on the robot by `rosbot-bench-S1` / `rosbot-bench-LLM` (see the README of
`MCP/ollama-mcp-client`, section *Benchmarks*); the analysis is made here.

```text
Benchmark/
  analysis/bench_analyze.py   the analysis (Python standard library only) and its tests
  analysis/bench_report_simple.py  the short report for readers who do not know the project (report_semplice.md, in Italian)
  analysis/bag_ablation.py    the bag/backpack schema test (runs_bag/ -> results/bag_ablation.md)
  runs/                       October runs, old tool name get_zed_object_labels   -> results/
  runs_look_around/           first try with the new name: NOT valid for LLMs (prompt truncated at 2 050 tokens)
  runs_look_around2/          new name look_around (medium, see_en)                -> results_look_around/
  runs_bag/                   schema variants server / neutral / enum on "Go towards the bag."
  runs_t1b/                   test T1-B (26-27/11): tool name and schema variants mixed in the same run
  results/, results_look_around/   generated: CSV summaries, report.md, report_semplice.md
```

Which folder is used for what, and its state: `../README.md`.

Besides the comparison with all the tools, the runner can show the model **more or fewer tools** and mix many
queries (`--tool-set`, `--tool-count`, `--query-tags`, `--selection-only`, `--resume`...): see the README of
`MCP/ollama-mcp-client` (section *Benchmarks*).

## Workflow

1. **On the robot** (one model installed in Ollama; same scene, power mode and battery state for the runs you
   want to compare):

   ```bash
   rosbot-bench-S1 --note "bag on the floor, 1.5 m, charger connected"     # or rosbot-bench-LLM
   ```

2. **Copy the runs here** (from any folder; the path has spaces, keep the quotes):

   ```bash
   rsync -av husarion@<ROBOT_IP>:~/benchmarks/ "/Users/matteopiccadaci/Library/Mobile Documents/com~apple~CloudDocs/Università/Dottorato/Ricerca/System One ROS2/Benchmark/runs/"
   ```

3. **Analyze:**

   ```bash
   cd "/Users/matteopiccadaci/Library/Mobile Documents/com~apple~CloudDocs/Università/Dottorato/Ricerca/System One ROS2/Benchmark"
   python3 analysis/bench_analyze.py            # reads runs/, writes results/
   python3 analysis/bench_analyze.py --per-run  # one row per run instead of per model
   python3 analysis/bench_report_simple.py      # short report from results/: results/report_semplice.md
   python3 analysis/bench_report_simple.py --runs runs --results results_x --merge d1:latest=d1:3b   # analyse, then shorten
   ```

To change a `pass` by hand, edit the cell in the run's CSV (`T`/`F`) and analyze again.

## What it produces (`results/`)

| file | content |
| --- | --- |
| `pass_summary.csv` | per model, backend, query, tool order and tool set: `n` (the requests that got an answer), `failed` (see *Failed requests* below), pass count and %, **95% Wilson interval**, `pass@1`, **decision time** (`decision_ms_*`: choosing the tool and its arguments, without running the tool, without the failed requests; the time used in the reports) mean / median / p90 / p95 / min / max, latency mean / median / p90 / p95 / min / max / stdev %, mean time per stage (`selection_s`, `arguments_s`, `tool_s`, `answer_s`), mean tokens, mean confidence, errors |
| `sweep_summary.csv` | **the curve over the number of tools**: per model, backend, tool order and tool set (the sets of one size are pooled, whatever the distractor seed), all the queries pooled: requests, `configurations` (distinct query x tool list x order: the real number of independent observations), pass with 95% Wilson interval, `pass_seed_min/max` (lowest and highest pass rate among the distractor seeds), mean `p_accepted`, `margin` and `rank_accepted`, selection time, prompt tokens, size of the tool block, `ctx_fill_max`, energy per request |
| `error_classes.csv` | per tool set, how the wrong requests went wrong: `sibling` (a tool of the same family), `unrelated`, `no_tool`, `unexpected_tool`, `not_in_set`, `unknown_tool` (invented name), `wrong_args`, `request_failed` |
| `position_summary.csv` | per tool set, pass rate by where the right tool was in the list the model saw (first / middle / last third) |
| `tool_selection.csv` | which tool was chosen for each query, how many times (shows *what* the wrong choices are) |
| `resource_summary.csv` | RAM, CPU, GPU and EMC load, power (`VDD_IN`), temperature, **idle baseline** and the difference, energy per request, samples per request |
| `requests.csv` | every request with its own resource columns: the data behind all the others |
| `report.md` | the same, readable, with the list of runs and their conditions |

## How the numbers are obtained

- **Grouping.** Runs are merged only if model, backend, **tool order** and **tool set** (fingerprint of the tool
  list, set name and number of tools) are the same. A run made with `--tool-order shuffle` never mixes with one
  made with the server's order. `pass_summary.csv` and the other per-query tables keep one row per tool list
  (so, per distractor seed); `sweep_summary.csv`, `error_classes.csv` and `position_summary.csv` pool the seeds of
  the same set size. Runs from before the sweep (no `tool_set` / `tools_count` columns) are read as before and
  are told apart by their tool fingerprint.
- **Queries.** Every CSV of a run folder is read (one per query id); `simple`, `medium`, `hard` come first.
- **Failed requests.** A request that got no answer (`error_class` = `request_failed`: Ollama crashed or timed out) is
  not a wrong choice. It is left out of the pass rates, their intervals, the latency, the decision time and the
  tokens (in `pass_summary.csv`, `sweep_summary.csv`, `position_summary.csv`, both reports and `bag_ablation.py`)
  and counted in `failed`; `tool_selection.csv` lists it as `(request failed)`, `error_classes.csv` as
  `request_failed`. The board load (`resource_summary.csv`) still counts every request.
- **Request after a failed one.** After a crash Ollama loads the model again inside the next request, and the runner
  does not record the load time: that request (`after_failure` = T in `requests.csv`, counted in `after_failure` in
  `pass_summary.csv`) stays in the pass rates but is left out of the decision time and the energy.
- **Confidence intervals** (Wilson) treat the requests as independent. With a deterministic System One, repeated
  requests or the same distractor draws they are not: use `configurations` and `pass_seed_min/max`, and do the
  inference (e.g. logistic regression of `pass` on log N and model size, with queries and seeds as clusters) on
  `requests.csv`, outside this script.
- **Resources per request.** `tegrastats` stamps whole seconds, so the samples between the start and the end of a
  request (widened to whole seconds) are averaged; a request shorter than that window uses the nearest sample.
  With 1 sample per second, a request of 1-2 s is described by 1-3 samples: read its resource columns as an
  indication, and trust the averages over many requests.
- **Baseline.** The board load before the first request (ZED running, nothing else). `power_above_baseline_mw`
  and `energy_mj_above_baseline_per_request` subtract it.
- **Energy** = mean `VDD_IN` power x decision time (none for a failed request or the one right after it). It is the
  **whole board**, not Ollama alone.
- **GPU.** `GR3D_FREQ` is read with or without the frequency (`84%` on the Orin, `0%@[305]` on older Jetsons).
- **Clocks.** Request times and `tegrastats` times both come from the robot's clock: always analyze runs
  together with their own `tegrastats.log`.
- `latency_ms` is the time of the request inside the client (no S4T, no network): not comparable with the
  first benchmark.

## Tests

```bash
cd Benchmark/analysis && python3 -m pytest tests
```
