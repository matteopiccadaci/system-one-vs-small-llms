# System One vs small LLMs for MCP tool selection on a robot

Code, raw data and analysis for a benchmark that compares **System One** decision models with **small LLMs** for
choosing MCP tools **on board** a Husarion ROSbot XL (On-CPS setting: everything runs on the robot's Jetson, with the
ZED camera on).

- *System One* models (here `tev1` and `d1`, served by Ollama through `/v1/systemone`) do not generate text: given a
  state and a typed question they pick among fixed options and return probabilities. The client turns the MCP tools
  into the options of a closed question (plus `no_tool`), then fills the arguments with further closed questions.
- *Small LLMs* receive the same tools through standard Ollama tool calling.

> **Work in progress:** the experiments are still running (more models and tests are planned), so the data, the
> analysis and the results in this repository are not final and will be updated.
>
> **Status:** private, paper in preparation. The consolidated analysis report
> ([`analisi_indipendente/REPORT_FINALE.md`](analisi_indipendente/REPORT_FINALE.md)) is in Italian; it cites earlier
> internal working documents that are not part of this repository. Folder names are kept as they were during the
> experiments, so that the analysis scripts reproduce the reported numbers unchanged.

## Clone

The ROS MCP server is a submodule (a fork of [robotmcp/ros-mcp-server](https://github.com/robotmcp/ros-mcp-server)):

```bash
git clone --recurse-submodules <this repository>
# or, after a plain clone:
git submodule update --init
```

## Setup

| | |
| --- | --- |
| Robot | Husarion ROSbot XL, NVIDIA Jetson Orin Nano (8 GB shared CPU/GPU memory), Stereolabs ZED camera, ROS 2 Humble |
| Server | ROS MCP server ([`MCP/ros-mcp-server`](MCP/ros-mcp-server), 36 tools: upstream ones + ROSbot tools) over rosbridge |
| Skill layer | [`MCP/zed_simple_object_action`](MCP/zed_simple_object_action): ROS 2 action that drives the robot towards a ZED-detected object |
| Inference | Ollama 0.40.6 on the robot; `num_ctx` 8192 for the LLMs |
| System One models | `tev1:0.8b-bf16`, `tev1:4b-q4_K_M`, `d1:3b`, `d1-omni:600m-bf16` |
| LLMs | `granite4:350m`, `granite4:3b`, `qwen3.5:0.8b-bf16`, `qwen3.5:2b-q8_0`, `qwen3.5:4b-q4_K_M` (multi-step only), `nemotron-3-nano:4b-q4_K_M`, `lfm2.5-thinking:1.2b-bf16` |

Volume: 139 runs, about 16 900 requests (data up to 27/11/2026).

## Layout

```text
MCP/
  ollama-mcp-client/         terminal clients (System One and LLM) and the single-choice benchmark (bench.py);
                             deploy/ has the robot-side scripts (batch matrix, T1 runs, systemd units)
  ros-mcp-server/            submodule: ROS MCP server with the ROSbot XL tools (branch rosbot-xl)
  zed_simple_object_action/  ROS 2 package: /go_to_detected_object action
Benchmark/                   single-choice benchmark: raw data (runs*), the researcher's analysis (analysis/), its output (results*)
MultiStepPlanning/           planning benchmark (2-3 tools in a row, mock tools): code, raw data (runs*), analysis, results*
analisi_indipendente/        independent statistical analysis of all the data: scripts 01-16, run_all.sh, outputs in out/
  rename_backup_20261111/    tool text before the get_zed_object_labels -> look_around rename (evidence of what changed)
```

`MultiStepPlanning/` started as a copy of the client: 16 of its 18 shared modules are identical to
`MCP/ollama-mcp-client/` (only `bench.py` and `toolsets.py` differ). It is kept as it ran on the robot.

## Experiments and data

Raw data under `runs*` is exactly as copied from the robot and is never modified. Each run folder has a `run.json`
(configuration) and per-request CSV files; `_logs/` folders hold batch logs. Run logs contain local paths of the robot
and of the receiving computer.

Runs discarded during the experiments (incomplete, interrupted or duplicated runs, kept in the `*_scartati/` folders of
the original archive) are not part of this repository; no analysis result depends on them. The analysis scripts
still list those folders and skip them when they are missing, so `out/inventario_*.csv` and `out/integrita.md` cover
only the runs published here. REPORT_FINALE §2.2 describes what was excluded and why.

### Single choice (`Benchmark/`)

One request, one tool. 18 "ext" queries in 11 tool groups (nested sets from 10 to 36 tools), plus the 3 queries of the
earlier NCA 2026 prototype ("Which are the available topics?", "What do you see?", "Go towards the bag."); tool order
shuffled; LLMs in `selection_only` mode.

| folder | content | used |
| --- | --- | --- |
| `runs/` | Oct - 3 Nov, old tool name `get_zed_object_labels`: legacy (simple, medium, hard) and ext queries, 10 models | yes (4 empty runs and one duplicate excluded) |
| `runs_look_around/` | 11-12 Nov, first attempt with the new name | only for the cost of the final answer: LLM prompts were truncated (`num_ctx` unset), fixed order, 36 tools only |
| `runs_look_around2/` | 16-25 Nov, new name `look_around`: medium and see_en | yes (rename) |
| `runs_bag/` | 4 Nov, "bag" test: hard query with `server`, `neutral`, `enum` argument schemas | yes (schema) |
| `runs_t1b/` | 26-27 Nov, **T1-B**: tool name (`look_around` vs `get_zed_object_labels`) and schema (`server` vs `enum`) mixed in the same run, with control phrases | yes; System One arm almost empty (memory with the ZED on), reported as a feasibility finding |

### Multi-step planning (`MultiStepPlanning/`)

Requests that need 2-3 tools in a row ("Go towards the backpack, then go right."). Tools are never executed (specs in
`bench_data/tool_specs.json`). A plan is correct only with exactly the expected steps, in order, with the expected
arguments.

| folder | content | used |
| --- | --- | --- |
| `runs/` | 9 Nov, old name, 2 System One + 5 LLM, ZED off | yes (early multi-step analysis) |
| `runs_look_around/` | 11-16 Nov, new name, 5 queries | yes (rename) |
| `runs_t1a/` | 26 Nov, **T1-A+**: 8 plans, tool sets L1 (7) to all (36), 3 repetitions, 4 System One + 7 LLM, 120 plans per model | yes |

## Reproducing the analysis

```bash
cd analisi_indipendente
python3.10 -m venv .venv && .venv/bin/pip install -r requirements.txt
./run_all.sh        # reads Benchmark/runs* and MultiStepPlanning/runs* (read-only), writes out/
```

`requirements.txt` pins the exact environment (Python 3.10.6, macOS arm64). The Bayesian GLMMs (scripts 15 and 16,
bambi/PyMC with MCMC) take from tens of minutes to more than an hour; they set `PYTENSOR_FLAGS=mode=NUMBA,cxx=`
because recent Xcode linkers reject a PyTensor flag. The `.pkl` files in `out/` are intermediate and not versioned.

| output (`out/`) | script | topic |
| --- | --- | --- |
| `integrita.md` | 03 | data integrity, runs up to 25 Nov |
| `q2.md`, `q2_sensibilita.md` | 05, 10 | single choice: accuracy, latency, number of tools; sensitivity |
| `q2_paper.md` | 16 | single choice: GLMM (MCMC) and NCA SLOs with exact (Clopper-Pearson) intervals |
| `q3.md` | 06 | early multi-step data |
| `q4.md` | 07 | tool rename `get_zed_object_labels` -> `look_around` |
| `q5.md` | 08 | argument schema variants ("bag" test) |
| `q6.md` | 09 | validity checks |
| `rev.md` | 11 | System One confidence as a delegation trigger, simulated cascade, other checks |
| `t1_integrita.md` | 12 | T1 data integrity and conditions (ZED state, crashes) |
| `t1a.md` | 13 | T1-A+ multi-step: permutation tests, SLOs |
| `t1b.md` | 14 | T1-B tool name and schema: McNemar, difference in differences |
| `t1_glmm.md` | 15 | T1 GLMMs |

Methods in short: per-model accuracy as the mean of per-phrase rates with bootstrap CIs over phrases; backend
comparison by exact permutation across models; exact McNemar with Holm on paired phrases and difference in differences
against control phrases; Bayesian logistic GLMMs with phrase and model random effects; SLOs with Clopper-Pearson
intervals.

## Running the benchmarks on the robot

See [`MCP/ollama-mcp-client/README.md`](MCP/ollama-mcp-client/README.md) (clients, single-choice benchmark, batch
scripts in `deploy/`), [`Benchmark/README.md`](Benchmark/README.md) and
[`MultiStepPlanning/README.md`](MultiStepPlanning/README.md). The robot needs ROS 2 Humble with the ZED wrapper and
rosbridge, Ollama with the System One endpoint, and the models above.

Tests (no robot needed):

```bash
pip install "mcp>=1.13.0" "httpx>=0.27" "rich>=13.9.4" "pytest>=8.3.5" "pytest-asyncio>=0.25.3"
(cd MCP/ollama-mcp-client && pytest -q)
(cd MultiStepPlanning && pytest -q)   # 29 tests look for ../ros-mcp-server and are skipped otherwise
```

## License

- Code written for this project: MIT ([`LICENSE`](LICENSE)).
- `MCP/ollama-mcp-client/` and `MultiStepPlanning/` started from
  [mihirrd/ollama-mcp-client](https://github.com/mihirrd/ollama-mcp-client) (MIT, © 2025 Mihir Deshpande) and were
  extensively modified; the original license is kept in each folder.
- `MCP/ros-mcp-server/` (submodule): Apache-2.0, fork of robotmcp/ros-mcp-server; the changes are the commits on
  branch `rosbot-xl`.
- `MCP/zed_simple_object_action/`: Apache-2.0, as declared in its `package.xml`.
- Data (`runs*`, `results*`, `analisi_indipendente/out/`): CC BY 4.0 ([`LICENSE-data.md`](LICENSE-data.md)).

## Citation

See [`CITATION.cff`](CITATION.cff). The paper reference will be added on publication.
