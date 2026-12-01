# ollama-mcp-client (System One and LLM)

Terminal clients that drive the ROSbot XL with natural language, in two flavours that share the same
robot tools, the same MCP server and the same launcher:

| client | launcher | model installed in Ollama | what it does |
| --- | --- | --- | --- |
| `rosbot-chat-s1` | `rosbot-start-S1` | a **System One** model | chooses the tool among options, fills the arguments with more choice questions, formats the answer locally |
| `rosbot-chat-llm` | `rosbot-start-LLM` | an **LLM** (local or `:cloud`) | tool calling with Ollama chat, then the model writes the answer |

```text
user request ──► Ollama (System One /v1/systemone  |  LLM /api/chat) ──► tool + arguments
                                                                          │
                          ROS MCP server (stdio) ◄────────────────────────┘
                                 │ websocket
                            rosbridge ──► ROS 2 (ZED, /cmd_vel, action /go_to_detected_object)
```

Both backends see **all the 36 tools of the MCP server** (the upstream ones and the ROSbot ones), with the same descriptions:
the LLM receives them as function schemas, System One as the options of a choice question. Nothing is
hidden or suggested: the prompts name no tool (see `prompts.py`).

The robot has a **single model** installed in Ollama and the client uses that one: there is no option to
choose it. Each client checks that the model is of the right kind and refuses to start otherwise, so the
wrong client cannot be launched by mistake.

### System One backend

**System One** models do not generate text. They answer multiple-choice questions with a probability
distribution ([documentation](https://docs.ollama.com/api/systemone)):

1. first `choice` question: which tool to run (one option per tool, plus `no_tool`);
2. if the tool needs arguments, a second request with one `choice` question per argument:
   - closed sets known to the client (`helpers.py`: the object to reach, a direction);
   - values from the schema (`enum`, booleans);
   - names that exist on the robot right now (topics, nodes, services, actions, message types), read with
     the MCP tools;
3. if an argument is **free text** (a message body, a parameter value, a goal id…), System One cannot produce
   it: the tool is reported as selected but **not executed**;
4. the tool is called and the result is formatted locally (`helpers.py`; tools without a formatter print
   compact JSON).

Tools that may move or change the robot (MCP annotation `destructiveHint`) ask for confirmation (`[y/N]`)
when the confidence is below `--min-confidence` (default 0.5).

### LLM backend

The same pipeline as the first client of this project, so results stay comparable:

1. **selection:** the request and all the tools go to the model (`/api/chat`);
2. the **first** tool call is executed (further calls are ignored; a call written as JSON text is accepted);
3. **answer:** a second call turns the raw tool output into the reply, and the model's words are shown
   unchanged. If that call fails or returns JSON, a local fallback is used. With `-v` you also see the tool,
   its arguments, the raw result and the time of each stage.

Each request is independent (like System One, which has no memory); `--history` keeps previous turns.
Tools that may move or change the robot ask for confirmation unless `--yes` is given.

### Both backends

- `--dry-run` records the chosen tool and arguments but does not run tools that may move or change the robot.
- `--check-model` only verifies Ollama and the model, then exits.
- Requests are written in English.

## Installation on the ROSbot XL (after a factory reset)

Copy the whole `MCP` folder to the robot, from the directory that **contains** `MCP/` on your computer
(the trailing slash after `MCP/` copies its contents into `~/MCP/`):

```bash
rsync -av --exclude __pycache__ --exclude .venv --exclude .DS_Store MCP/ husarion@<ROBOT_IP>:~/MCP/
```

If the folder lives in iCloud Drive, make sure the files are actually downloaded (no cloud icon), otherwise
empty placeholders get copied.

### 1. Ollama + model

Ollama **>= 0.35** is required (System One endpoint).

On a Jetson the installer picks the GPU build by looking at `/etc/nv_tegra_release` (JetPack 6 = `R36`).
Install Ollama **after** the L4T/JetPack components are in place (`cat /etc/nv_tegra_release` must work), and
check that `ollama ps` shows `100% GPU` once a model is loaded; otherwise see *Troubleshooting > Ollama runs on
the CPU*.

```bash
curl -fsSL https://ollama.com/install.sh | sh
ollama --version
ollama pull <model>                     # a System One model (e.g. tev1:0.8b) or an LLM
ollama list                             # must list exactly ONE model
```

**Rule: this robot has a single model installed in Ollama, and the clients use that one.** There is no
option to choose it. If there is none, or more than one, the clients and the launchers refuse to start and
tell you what to do. The model also has to match the client:

| installed model | `rosbot-start-S1` | `rosbot-start-LLM` |
| --- | --- | --- |
| System One model | works | refuses (it is not an LLM) |
| LLM with tool calling | refuses (it is not System One) | works |
| LLM without tool calling | refuses | refuses |

Kind detection: Ollama lists the capability `decision` for System One models, and that is enough (the model is not
even loaded). If it is not listed, a tiny request is sent to `/v1/systemone`; a System One model answers, any other
model is refused by Ollama. For LLMs, `/api/show` must also list the `tools` capability (when Ollama reports it).
`rosbot-chat-s1 --check-model` and `rosbot-chat-llm --check-model` run only this check. To change model:

```bash
ollama rm <old-model>
ollama pull <new-model>
```

Cloud models (`gpt-oss:120b-cloud`, …) are served through the same Ollama and need `ollama signin`; they
work with the LLM client only.

### 2. Python: client and MCP server in the same venv

```bash
sudo apt install -y python3-venv
python3 -m venv ~/MCP/.venv
~/MCP/.venv/bin/pip install -U pip
~/MCP/.venv/bin/pip install -e ~/MCP/ros-mcp-server -e ~/MCP/ollama-mcp-client
```

### 3. ROS 2 workspace: ZED + action

You need ROS 2 Humble in `/opt/ros/humble`, the ZED SDK matching the robot's JetPack version, and the
`zed-ros2-wrapper` in `~/ros2_ws/src`, with positional tracking and object detection enabled.

#### 3.1 System ROS 2 Humble

The `rosbot` snap ships its own ROS, but building the workspace needs the system one.

```bash
ls /opt/ros/humble 2>/dev/null || {
  sudo apt install -y software-properties-common curl
  sudo add-apt-repository -y universe
  sudo curl -sSL https://raw.githubusercontent.com/ros/rosdistro/master/ros.key \
    -o /usr/share/keyrings/ros-archive-keyring.gpg
  echo "deb [arch=$(dpkg --print-architecture) signed-by=/usr/share/keyrings/ros-archive-keyring.gpg] \
http://packages.ros.org/ros2/ubuntu $(. /etc/os-release && echo $UBUNTU_CODENAME) main" \
    | sudo tee /etc/apt/sources.list.d/ros2.list
  sudo apt update && sudo apt install -y ros-humble-ros-base ros-dev-tools
}
sudo apt install -y python3-rosdep python3-vcstool python3-colcon-common-extensions build-essential
sudo rosdep init 2>/dev/null; rosdep update
```

#### 3.2 ZED SDK

1. Check the robot's L4T/JetPack version:

   ```bash
   cat /etc/nv_tegra_release      # e.g. "R36 (release), REVISION: 4.0" -> L4T 36.4 = JetPack 6.1
   ```

2. Download from <https://www.stereolabs.com/developers/release> the **Tegra** installer with the same
   L4T version (`ZED_SDK_Tegra_L4T<version>_v<sdk>.zstd.run`). If L4T does not match, the camera is not
   detected.
3. Install without the `skip_od_module` option: that module is needed for object detection.

   ```bash
   sudo apt install -y zstd
   chmod +x ZED_SDK_Tegra_L4T*.zstd.run
   ./ZED_SDK_Tegra_L4T*.zstd.run -- silent skip_python
   ```

4. Plug in the camera and check: `/usr/local/zed/tools/ZED_Explorer` (needs a display) or
   `ls /dev/video*`.

The first time object detection starts, the SDK downloads the AI model and optimizes it for the GPU.
On the Jetson this takes **several minutes**: do not interrupt the node.

#### 3.3 zed-ros2-wrapper and action

```bash
mkdir -p ~/ros2_ws/src && cd ~/ros2_ws/src
git clone https://github.com/stereolabs/zed-ros2-wrapper.git
ln -s ~/MCP/zed_simple_object_action zed_simple_object_action
cd ~/ros2_ws
source /opt/ros/humble/setup.bash
# ZED wrapper dependencies that rosdep may not resolve
sudo apt install -y ros-humble-point-cloud-transport ros-humble-point-cloud-transport-plugins
rosdep install --from-paths src --ignore-src -r -y     # also installs ros-humble-zed-msgs
colcon build --symlink-install --cmake-args=-DCMAKE_BUILD_TYPE=Release --packages-skip zed_debug
source install/setup.bash
```

The wrapper's master branch follows the latest ZED SDK. If the installed SDK is older, check out the
matching wrapper tag (`git -C src/zed-ros2-wrapper tag`).

#### 3.4 ZED configuration

Edit `~/ros2_ws/src/zed-ros2-wrapper/zed_wrapper/config/common_stereo.yaml`. With `--symlink-install`
no rebuild is needed.

```yaml
        pos_tracking:
            pos_tracking_enabled: true
            pos_tracking_mode: 'GEN_2'   # with GEN_3 no objects are detected
        object_detection:
            od_enabled: true
            enable_tracking: true        # required: the action only uses objects with tracking OK
            detection_model: 'MULTI_CLASS_BOX_MEDIUM'
```

Recent wrapper versions may no longer list `GEN_2` in the comment of `pos_tracking_mode`. In that case try
`GEN_1` or `AUTO` and check detection as in 3.5. `MULTI_CLASS_BOX_FAST` is lighter, `MULTI_CLASS_BOX_ACCURATE`
is more precise but heavy for the Jetson.

The per-class settings (which classes are detected and their minimum confidence) are in
`object_detection.yaml` in the same folder; see *Troubleshooting > ZED: person detected but not the backpack*.

#### 3.5 Starting and checking the ZED

The robot's odometry and TF are already published by the `rosbot` snap, so the ZED's TF must be disabled
(`publish_tf:=false publish_map_tf:=false`) to avoid conflicts on `odom`. The action only needs the
`/zed/zed_node/pose` topic, which is published anyway. Also source the snap's `ros.env`, so the ZED uses
the same DDS domain as the robot.

```bash
source /opt/ros/humble/setup.bash
source /var/snap/rosbot/common/ros.env
source ~/ros2_ws/install/setup.bash
ros2 launch zed_wrapper zed_camera.launch.py camera_model:=zed2i \
  publish_tf:=false publish_map_tf:=false        # camera_model: zed2, zed2i, zedx, ...
```

In another terminal (with the same `source`s):

```bash
ros2 topic hz /zed/zed_node/pose                              # pose: must be published
ros2 topic echo --once /zed/zed_node/obj_det/objects          # stand in front: label "PERSON"
ros2 topic echo --once /zed/zed_node/obj_det/objects | grep -E "label|tracking_state"
```

Check that objects have `tracking_available: true` and `tracking_state: 1`. Note the `label`/`sublabel`
values (e.g. `PERSON`/`Person`, `BAG`/`Backpack`): these are what the action matches.

### 4. rosbridge (at boot, as a service)

`deploy/systemd/start_rosbridge.sh` loads `/opt/ros/humble`, the `rosbot` snap environment and
`~/ros2_ws/install`. The latter is needed because rosbridge must be able to import `zed_msgs` and
`zed_simple_object_action`.

```bash
sudo apt install -y ros-humble-rosbridge-server
sudo cp ~/MCP/ollama-mcp-client/deploy/systemd/rosbridge.service /etc/systemd/system/
sudo systemctl daemon-reload && sudo systemctl enable --now rosbridge.service
```

### 5. Environment and quick commands in `.bashrc`

Every terminal needs the three `source`s (ROS 2, the snap's `ros.env`, `~/ros2_ws`) and long commands.
The file `deploy/rosbot_env.sh` collects them and defines the commands: `rosbot-start-S1` and
`rosbot-start-LLM` (everything in one command, see *Usage*), `rosbot-zed`, `rosbot-action`,
`rosbot-chat-s1` and `rosbot-chat-llm`, plus `rosbot-bench-S1` and `rosbot-bench-LLM` for the benchmarks.

**First** copy the updated files to the robot (`rsync -a` keeps the scripts' execute permission), as shown
above. Then load the file from `.bashrc` (the command does not create duplicates):

```bash
grep -q rosbot_env.sh ~/.bashrc || cat >> ~/.bashrc <<'EOF'

# ROSbot XL: ROS 2 environment and quick commands
[ -f "$HOME/MCP/ollama-mcp-client/deploy/rosbot_env.sh" ] && source "$HOME/MCP/ollama-mcp-client/deploy/rosbot_env.sh"
EOF
source ~/.bashrc
type rosbot-start-S1 rosbot-start-LLM rosbot-zed rosbot-action rosbot-chat-s1 rosbot-chat-llm    # all functions
```

If `type` answers `not found`, the file is almost certainly not on the robot: `.bashrc` skips it silently
when it does not exist. Check with `ls -l ~/MCP/ollama-mcp-client/deploy/rosbot_env.sh` and run `rsync` again.

What it does and does not do:

- It only applies to **interactive** shells: systemd services (`rosbridge`) already have their own
  environment in `start_rosbridge.sh`.
- If `~/ros2_ws/install` does not exist yet it is skipped without errors. After a new build, open a new
  terminal or run `source ~/.bashrc`.
- It deliberately does **not** add the `~/MCP/.venv` venv to `PATH`: ROS scripts look for `python3` and, with
  the venv first, would find a Python without `rclpy`. That is why `rosbot-chat-s1` and `rosbot-chat-llm` are
  functions that call the full path.
- Optional variables to define **before** the `source`: `ZED_MODEL` (default `zed2`), `ROS2_WS`, `MCP_DIR`.

## Usage

`rosbridge` and `ollama` start by themselves at boot. **One command** starts the rest; pick the one that
matches the model installed in Ollama:

```bash
rosbot-start-S1                  # System One model installed
rosbot-start-LLM                 # LLM installed
rosbot-start-S1 -v               # options are those of the client (show the chosen tool, arguments, timings)
rosbot-start-LLM -c "what do you see?"   # a single request
```

What it does, in order:

1. **Checks:** usable GPU, `rosbridge` and `ollama` services active, action built, client installed, and
   **exactly one model in Ollama, of the kind the chosen backend needs**. If something is wrong it says so
   and stops *before* starting the camera.
2. **ZED:** starts it (if not already running) and waits for it to publish the pose. After power-on this
   takes about a minute. If the ZED stops, it shows the last log lines and a hint (GPU, camera).
3. **Action server:** starts it and waits until it is available.
4. **Client:** opens `rosbot-chat-s1` or `rosbot-chat-llm`. When you quit (`exit` or `Ctrl+C`) it stops the
   action server first (which stops the robot) and then the ZED, but only what it started itself:
   components that were already running are reused and left running.

Script options (`rosbot_start.sh --help`):

| option | effect |
| --- | --- |
| `--keep` | do not stop the ZED and the action server on exit: the next start is immediate |
| `--no-chat` | start only the ZED and the action server and leave everything running (implies `--keep`) |
| `--stop` | stop the ZED and the action server started with `--keep` or `--no-chat` |
| `--status` | show the state of the ZED, the action server, `rosbridge` and `ollama` |
| `--skip-checks` | skip the preflight checks |

ZED and action server logs: `~/.cache/rosbot/zed.log` and `~/.cache/rosbot/action.log`. Useful variables:
`ZED_MODEL` (default `zed2`) and `ZED_TIMEOUT` (default 240 s).

**Manual start**, in three terminals (handy to watch the logs live):

```bash
rosbot-zed                  # terminal 1: ZED (default camera_model: zed2)
rosbot-action               # terminal 2: action server
rosbot-chat-s1 -v           # terminal 3: interactive client ('help' lists the tools, 'exit' quits)
rosbot-chat-llm -v          #   ... or the LLM one
```

Without the `.bashrc`, the equivalent commands (after the three `source`s of step 3.5) are
`ros2 launch zed_wrapper zed_camera.launch.py camera_model:=zed2 publish_tf:=false publish_map_tf:=false`,
`ros2 run zed_simple_object_action go_to_detected_object_server.py` and
`~/MCP/.venv/bin/rosbot-chat-s1` (or `-llm`).

Examples: `Which are the available topics?`, `What do you see?`, `Go towards the bag.`, `Stop.`,
`Turn right.`, `How much battery is left?`.

Client options (also as environment variables):

| option | env | default | backend |
| --- | --- | --- | --- |
| `-c`, `--command` | | one request, then exit | both |
| `--ollama-host` | `OLLAMA_HOST` | `http://127.0.0.1:11434` | both |
| `--rosbridge-ip` / `--rosbridge-port` | `ROSBRIDGE_IP` / `ROSBRIDGE_PORT` | `127.0.0.1` / `9090` | both |
| `--server-dir` | `ROS_MCP_SERVER_DIR` | `../ros-mcp-server` | both |
| `--no-memory-check` | | do not refuse a model that, by estimate, does not fit in the available memory | both |
| `--memory-margin-mb` | 1024 | memory (MiB) that must stay free for the rest of the stack | both |
| `--tool-order` | | order of the tools the model sees: `server` (default), `reverse`, `alphabetical`, `shuffle` | both |
| `--seed` | | seed of the `shuffle` order (default 0) | both |
| `--dry-run` | | do not run tools that may move or change the robot | both |
| `--yes` | | never ask for confirmation | both |
| `--check-model` | | only check Ollama and the model, then exit | both |
| `-v`, `--verbose` | | show tool, arguments, raw result and timings | both |
| `--min-confidence` | `SYSTEM_ONE_MIN_CONFIDENCE` | `0.5` | System One |
| `--history` | | keep previous turns in the conversation | LLM |

The MCP server log goes to `~/.cache/ollama-mcp-client/ros-mcp-server.log`.

## Benchmarks

`rosbot-bench-S1` and `rosbot-bench-LLM` measure, for the model installed in Ollama, how often it chooses the
right tool, how long it takes, and what it costs the board. They use the same checks and the same stack as
`rosbot-start-*` (ZED running, as in normal use; the action server is not needed) and then run the benchmark
instead of the chat:

```bash
rosbot-bench-S1                                         # 3 queries x 50 requests, 5 s apart
rosbot-bench-LLM -n 20 --note "bag on the floor, 1.5 m"  # options go to the runner
rosbot-bench-S1 --no-zed                                # model alone, without the camera

# sweep over the number of tools the model is shown (see "Sweep over the number of tools" below)
rosbot-bench-S1 --query-tags ext --tool-set L2 L3 L4 L5 --selection-only --order interleaved -n 10 --delay 1
```

**What it does, in order:** checks (also that the model matches the backend) → stack → waits for the **system
clock** to synchronize (the robot starts at 1970 until NTP answers, and the CSV and `tegrastats` times are joined;
up to 3 min, then it goes on with a warning saved in `run.json`) → starts `tegrastats` →
30 s of idle **baseline** → one **warm-up** request (not measured) → for each query `N` requests, `--delay`
seconds apart → stops `tegrastats` and the stack. `Ctrl+C` stops it keeping the rows already measured.

| query | text | tool the model must choose | extra condition |
| --- | --- | --- | --- |
| `simple` | `Which are the available topics?` | `get_topics` | |
| `medium` | `What do you see?` | `look_around` | |
| `hard` | `Go towards the bag.` | `go_to_detected_object` | `target_object` is `bag` (case, article and final dot ignored) |

These three are the default. The queries live in `bench_data/queries.json` (`--queries-file` to use another
file): every query has an `id`, a `text`, a `lang`, the `accepted_tools` (the first is the primary one; empty
means that the model must **not** use a tool), the expected `args` (checked only for the primary tool), `tags`
and a `group` that links paraphrases. `--queries ID...` runs some of them, `--query-tags TAG...` the ones with a
tag (`legacy`: the three above; `ext`: a starting set of 18 English queries, three of them with no tool). The
Italian queries of the file are hidden: `--query-lang it|all` shows them; `--queries ID` always runs the ids it names.

**`pass` rule:** `T` when a right tool was chosen and, when arguments are expected, the right ones; for a
no-tool query, when the model chose no tool. For the argument that names a ZED object (`target_object`) the words
that the tool itself understands count as right too (`human` or `people` for `person`, since `go_to_detected_object`
resolves them to the same label); another object (`backpack` for `bag`) or an unknown word does not. The column
`args_via_alias` says when a pass depended on such a word, and `--strict-args` asks for the exact word instead. Whether the tool then ran well, or the goal was reached, does not
matter: the study is about the choice. A **dry run** never executes what is not marked read-only (the robot
stays still, and `connect_to_robot` cannot repoint rosbridge), with one exception: `stop_robot`. Read-only tools
run for real unless `--selection-only` is given. Consequences: `hard` does not include the tool time, and for
the LLM it does not include the second call that writes the answer (for System One it does include the question
that chooses the argument). `pass` is the last column and can be corrected by hand: the analysis reads the
file as it is.

### Sweep over the number of tools

To study the choice as the number of tools grows, the model can be shown only some of the MCP tools. The tools
that are a right answer for the queries being run (*required*) are always shown; only the distractors change.
Several sets turn the run into a sweep over all of them.

| option | meaning |
| --- | --- |
| `--tool-set L1 L3 ...` | nested levels from `bench_data/toolsets.json` (`--toolsets-file`): level k = required tools + tiers 1..k; `all` is every tool (it is left out if a level already holds them all). The bundled tiers are robot (5), ROS discovery (5), ROS inspection (8), ROS publish/call (7), the rest. Levels that add nothing are skipped with a note |
| `--tool-count N ...` | sets of N tools: the required ones plus randomly drawn distractors |
| `--distractor-seeds S ...` | seeds of that draw (default `0`). For one seed the sets are nested; different seeds show how much *which* distractors matter |
| `--selection-only` | run no tool and, for the LLM, do not ask for the final answer: time and energy are those of the choice |
| `--order interleaved` | mix all requests (seeded), so that temperature and battery do not line up with the number of tools. `blocks` goes set by set and, at each change of set, sends one unmeasured request |
| `--resume RUN_FOLDER` | continue an interrupted run with the **same** arguments (a fingerprint of the schedule is checked); the CSV files and `tegrastats.log` are continued |
| `--check-determinism K` | send the same request K times (on the set with the fewest tools, showing every request and a time estimate) and record in `run.json` whether the answer is always the same. A slow model can take minutes: `DETERMINISM=0` skips it |
| `--num-ctx`, `--temperature`, `--model-seed`, `--num-predict` | Ollama options of the LLM backend (System One has none); they are recorded. `--num-predict` is the most tokens per answer, thinking included: a thinking model that goes on and on is cut there and its answer has no tool call |
| `--request-timeout` | LLM backend: seconds to wait for one answer (default 300). A request that does not answer in time is a failed request (`request_failed`) and the run goes on; in the determinism check it ends the check, not the run |

With `--tool-order shuffle` each request gets its own seed (from the run seed, the tool set, the query and the
repetition), so the order of a request does not depend on how many came before and a resumed run reproduces
it. The size of a set cannot be smaller than the number of required tools, and System One takes at most 254
tools (a choice question has at most 255 options, `no_tool` being one).

**Read before trusting a sweep with the LLM backend.** Ollama truncates a prompt that does not fit in the
context. The 36 tools are about 3.7k tokens (estimate); if the context of your Ollama is 4096, a larger set is
cut and the model would "get worse" for a reason that has nothing to do with the number of tools. Set
`--num-ctx` and look at `ctx_fill` (first prompt tokens / context) and at the warning printed at the end. The
Ollama log tells for sure (`journalctl -u ollama | grep -i trunc`). Also: if System One is deterministic,
repeating the same request adds nothing (use `--check-determinism`); and the tools are the start of the prompt,
so inside a block Ollama probably reuses its cache while with `--order interleaved` or `--tool-order shuffle`
it does not: latencies of the two policies are not comparable (`run.json` records which one was used).

After updating the package on the robot, run `~/MCP/.venv/bin/pip install -e ~/MCP/ollama-mcp-client` again: the
sweep added the modules `queries` and `toolsets`, and `bench_data/` must stay next to them (with a non-editable
install pass `--queries-file` and `--toolsets-file`).

**Batches.** `deploy/bench_matrix.sh` runs many combinations of tool set and query set with one command (plus the
ZED started once, a manifest of the runs, skipping of the complete ones and `--resume` of the interrupted ones):
`bench_matrix.sh simple` (or `medium`, `hard`, `legacy`, `ext`: one command per type of query) makes **one run
in which every level of tools is tested together** (`L1 L2 L3 L4 all`, from few tools to all of them, mixed),
`sweep` does the same for several query sets, `list` (or `--dry-run`)
shows what would run, and at the end the
results are sent to the computer with `rsync` if `SEND_TO=<user>@<computer>` is set (`bench_matrix.sh send`
sends a batch again). The script asks Ollama which kind of model is installed (System One or LLM) and uses the right backend by itself
(`--backend s1|llm` forces it); for an LLM the context of the requests is set by `NUM_CTX` (default 8192), plus
`TEMPERATURE` and `MODEL_SEED`. Its header and
`Benchmark/PIANO_SWEEP_TOOL.md` (section 15) explain the options and where the results go.

**Several models, unattended.** `deploy/bench_models.sh` changes the model in Ollama by itself (stops and removes the
installed one, pulls the next, checks that only that one is left) and runs `bench_matrix.sh sweep` on it, for every line of a
plan `MODEL  [TESTS]  [VAR=value ...]` (one batch per model, the results are sent after each one, a model that fails does not stop
the plan, `--detach` survives the end of the ssh connection, the same `--name` continues a plan). `--dry-run` shows it all and
changes nothing; it asks before deleting models. Section 16 of `Benchmark/PIANO_SWEEP_TOOL.md` and the header of the script.

**If the ssh connection drops** during a run: `run.json` is saved at every step and SIGHUP/SIGTERM end the run like Ctrl-C, so the
same command with the same `--batch` (or `--resume RUN_FOLDER`) continues it. A run folder with rows but no `run.json` (killed by
an older version) cannot be resumed; `bench_matrix.sh` warns about it. After an abrupt stop of the robot (power cut, crash) the files can end with NUL bytes: `--resume` cuts the damaged
end of the CSV files and of `tegrastats.log` by itself (and says so in `run.json`).

Details and reasons: `Benchmark/PIANO_SWEEP_TOOL.md`.

**Options** (besides `--tool-order`, `--seed`, `--ollama-host`, `--rosbridge-*`, `--server-dir`, `--check-model`):

| option | default | meaning |
| --- | --- | --- |
| `-n`, `--n` | 50 | requests per query and tool set |
| `--delay` | 5 | seconds between requests (for long runs, use a low delay with `--max-temp`) |
| `--queries`, `--query-tags`, `--queries-file` | the 3 queries of the first benchmark | which queries (see above) |
| `--strict-args` | off | an object argument is right only if it is the exact word (`human` is wrong for `person`); by default the tool's aliases count |
| `--order` | `blocks` | `blocks`: all the requests of a query (and tool set), then the next (as in the first benchmark); `interleaved`: mixed, with `--seed`, to spread thermal drift |
| `--note` | | free text saved in `run.json` (scene, distance, battery...) |
| `--out` | `~/benchmarks` | where the run folders go |
| `--baseline-seconds` | 30 | idle time recorded first |
| `--no-warmup` | | skip the unmeasured request |
| `--tegrastats-interval` | 1000 | milliseconds between samples |
| `--no-tegrastats`, `--require-tegrastats` | | do not record / abort if it cannot be recorded |
| `--max-temp` | off | wait before a request while `tj` is above this temperature (C, max 10 min). Choose it above what the board does: on the ROSbot `tj` is ~67 C idle and 73-75 C under load, so 65 would wait before almost every request |

**Output** in `~/benchmarks/<date>_<backend>_<model>/`:

- one CSV per query (`simple.csv`, `medium.csv`, `hard.csv`, or the ids of the queries you ran): one row per
  request. First the columns of the first benchmark (`index, started_at, ended_at, latency_ms, error,
  response_preview`; `http_status` is gone because there is no HTTP path), then `backend, model, query,
  query_group, query_lang, expected_tool, accepted_tools, selected_tool, tool_ok, tool_calls, arguments, args_ok,
  args_via_alias, error_class, executed, objects_seen, confidence, first_option`, the tool set (`tool_set, tools_count,
  distractor_seed, tools_chars, tools_fingerprint`), the position of the right tool in the list
  (`expected_position, order_hash`), the System One choice (`p_accepted, p_top_other, margin, rank_accepted,
  entropy_bits`: the probability of the right tool(s), of the best wrong option and their gap), `selection_s,
  arguments_s, tool_s, answer_s, input_tokens, output_tokens, selection_input_tokens, ctx_fill, model_s, note` and,
  last, `pass`. `first_option` is the first tool of the list the model saw; tokens and `model_s` are what Ollama
  reports (for the LLM `input_tokens` adds the selection call and the answer call: `selection_input_tokens` is the
  prompt of the choice alone). `error_class` is one of `ok`, `wrong_args`, `sibling` (a tool of the same family as
  a right one), `unrelated`, `no_tool`, `unexpected_tool`, `not_in_set` (it exists on the server but was not
  shown), `unknown_tool` (invented name), `request_failed`.
- `tegrastats.log`: the raw lines (one per second by default), each with its own timestamp.
- `run.json`: model and digest, Ollama version, options and runtime information (default parameters, context),
  the queries and their fingerprint, the tool sets (names, size, fingerprint), the schedule fingerprint, cache
  policy, `--selection-only`, determinism check, prompts fingerprint, tool order and seed, `nvpmodel`, battery at
  start, baseline window, tegrastats status, note. Keep it with the CSV: it says in which conditions the numbers
  were obtained.

**tegrastats permissions.** The runner starts `tegrastats` as the current user and, if that fails, with
`sudo -n` (no password prompt). If neither works the run goes on without board data (`tegrastats: unavailable…`
is printed and saved, with a warning: no RAM, CPU, GPU, power, temperature or energy, and the idle baseline is
skipped), unless `--require-tegrastats` is given. If the message is `'tegrastats' not found`, the program is not in
the `PATH`: look for it (`which tegrastats`, `ls -l /usr/bin/tegrastats`, `find / -name tegrastats 2>/dev/null`)
and pass its path with `--tegrastats-cmd /full/path/tegrastats`. To allow the `sudo` fallback:

```bash
which tegrastats                                        # e.g. /usr/bin/tegrastats
echo "$USER ALL=(root) NOPASSWD: $(which tegrastats)" | sudo tee /etc/sudoers.d/tegrastats
sudo chmod 440 /etc/sudoers.d/tegrastats
```

**For comparable runs:** one model installed; same scene for `medium` and `hard` (a bag visible, noted with
`--note`); the same power mode (`sudo nvpmodel -q`) and charger connected or not, always the same; nothing else
heavy running on the robot; one run per model and per backend, repeated if you want to see the spread.

**Analysis.** The runs are copied to the computer and analyzed there, in the `Benchmark/` folder (see its
README): pass rate with a 95% interval, latency, tool chosen, how the wrong requests went wrong, the effect of
the position of the right tool, the whole sweep in one table (per number of tools), and RAM, CPU, GPU, power,
temperature and an energy estimate for every request, joined from `tegrastats` by time.

**Not comparable with the first benchmark** (May-June): requests do not go through S4T/WebUI/WAMP, the tool set
and the prompts are different, and Ollama now runs on the GPU.

### Interface variants mixed in one run (since 25/11/2026)

To compare two ways of showing the same tools without the effect of the day, a run can hold both, mixed:

- `--name-variant look_around=get_zed_object_labels` (both backends; `NAME_VARIANT=...` for `bench_matrix.sh`):
  every tool set twice, with the server's names and with `look_around` shown as `get_zed_object_labels` (name and
  the mention in its own description);
- `--schema-variants server enum` (LLM only; `SCHEMA_VARIANTS=server,enum`): every tool set once per description of
  `go_to_detected_object` (see `--schema-variant`).

The copies are labelled `L1~look_around`, `L1~get_zed_object_labels`, `L1~enum`... in `tool_set`.
- **Pairs:** they see the tools in the same order (the order seed ignores the variant), so the same query, base set
  and index make a pair.
- **Judging:** the answers are judged with the server's names. A server name the model used although that variant
  did not show it counts as invented (`unknown_tool`).

Also since 25/11:
- `load_s` (seconds spent loading the model inside a request; LLM only, 0 without a reload);
- `zed_at_start` and `zed_at_end` in `run.json`;
- the error class `model_format_error` (Ollama could not read the tool call the model wrote: a wrong answer, not a
  failed request).

The T1 runs of the second paper: `deploy/t1_run.sh` (MultiStepPlanning on 11 models, then `deploy/t1b_interface.plan`
through `bench_models.sh`), with `--detach --poweroff` for an unattended run.

## Troubleshooting

### ZED: `NO GPU DETECTED` / `CUDA_ERROR_NO_DEVICE` (cuInit = 100)

Symptom: `ros2 launch zed_wrapper …` ends with `No NVIDIA graphics card detected`, and
`ZED_Diagnostic -c` fails with a segfault in `libcuda.so.1`, although CUDA is installed.

Cause found on the ROSbot XL with the Husarion image (L4T 36.4.7): the GPU nodes in
`/dev/nvgpu/igpu0/` are `root:root` with mode `0600`, so a normal user cannot use the GPU.
The following test confirms it: as root `cuInit` returns 0, as a user it returns 100.

```bash
python3 -c 'import ctypes; print(ctypes.CDLL("libcuda.so.1").cuInit(0))'        # user: 100 = problem
sudo python3 -c 'import ctypes; print(ctypes.CDLL("libcuda.so.1").cuInit(0))'   # root: 0
ls -l /dev/nvgpu/igpu0/
```

Immediate workaround, which does not survive a reboot: `sudo chmod 666 /dev/nvgpu/igpu0/*`.

Permanent fix with a udev rule that gives the nodes to the `video` group
(the user must be a member: check with `groups`):

```bash
echo 'SUBSYSTEM=="nvidia-gpu-v2|nvidia-gpu-v2-power", GROUP="video", MODE="0660"' \
  | sudo tee /etc/udev/rules.d/99-nvgpu.rules
sudo udevadm control --reload-rules
sudo udevadm trigger --action=change --settle
ls -l /dev/nvgpu/igpu0/        # group video, crw-rw----
```

After a reboot check that the permission is still correct, without `sudo`. If it is not, look at the
real values with `udevadm info -q property -n /dev/nvgpu/igpu0/ctrl`.

On this image the system boots from grub with the Canonical `nvidia-tegra-igx` kernel and the `nvgpu`
modules come from the `linux-modules-tegra-igpu-jetson-*` packages.
**Do not install the `nvidia-l4t-kernel*`, `nvidia-l4t-init` or `nvidia-l4t-tools` packages**:
they conflict with `nvidia-tegra-defaults` and leave `dpkg` in an inconsistent state.
If that already happened: `sudo dpkg --audit`, then `sudo dpkg --remove` the half-installed packages
(state `iU`) and `sudo dpkg --configure -a`.

### ZED: very slow first start

With `od_enabled: true`, the first start downloads the AI model and optimizes it (TensorRT).
On the Jetson this takes several minutes and must not be interrupted or overlapped with other heavy
processes (Ollama, builds): RAM is shared with the GPU. The result is saved in
`/usr/local/zed/resources`, so later starts are fast.

### ZED: harmless messages over SSH

`nvbufsurftransform: Could not get EGL display connection` and `unable to open display`
appear when running `ZED_Diagnostic` or `ZED_Explorer` without a screen and do not indicate an error.

### ZED: person detected but not the backpack

The ZED reports bags under the class `BAG` (sublabels such as `Backpack`, `Handbag`, `Suitcase`). Things to check:

1. **Is it a detection problem or a sampling problem?** The ZED sometimes publishes empty object lists between
   detections. `look_around` waits up to 2 s for a message with objects before answering "nothing",
   but you can see the raw stream while holding the backpack in front of the camera for ~10 s:

   ```bash
   ros2 topic echo /zed/zed_node/obj_det/objects | grep -E "^- label|sublabel|confidence:|tracking_state"
   ```

   If nothing but `PERSON` ever appears, the model does not detect the bag: go on with 2-4.
2. **Per-class settings.** Which classes are detected, and their minimum confidence, are wrapper parameters whose
   **names depend on the wrapper version**. Recent versions (`master`) have `object_detection.class.bag.enabled`
   and `object_detection.class.bag.confidence_threshold` (default 40, the person's is 65) in
   `config/object_detection.yaml`; older ones use other names. Find yours instead of guessing:

   ```bash
   git -C ~/ros2_ws/src/zed-ros2-wrapper describe --tags          # wrapper version
   ros2 param list /zed/zed_node | grep -i -E "bag|confidence|object_detection"
   grep -rn -i bag ~/ros2_ws/src/zed-ros2-wrapper/zed_wrapper/config/
   ```

   `ros2 param set` only accepts declared parameters: `... because it was not declared` means that name does
   not exist in your version. Dynamic parameters can be changed at run time to test; to make a change permanent
   edit the yaml in `config/` and restart the ZED.
3. **Detection model.** `MULTI_CLASS_BOX_FAST` (the usual default) is the least accurate: set the model to
   `MULTI_CLASS_BOX_MEDIUM` (or `ACCURATE`, heavier) in `common_stereo.yaml` (the key is `detection_model` in
   recent versions, `model` in older ones; see the `grep` above).
4. **The scene.** Bags are detected less reliably than people: use a good light, keep the whole backpack
   visible, upright, at 1-3 m, ideally not hidden by other objects.

Once the backpack shows up in the raw stream, the robot sees it: `what do you see?` lists it and
`go to the backpack` drives towards it (the action needs `tracking_state: 1`, see below).

### ZED: no object detected or the action does not start

- With `pos_tracking_mode: 'GEN_3'` no objects are detected. Use `GEN_2` (see 3.4).
- Check that `ros2 topic echo --once /zed/zed_node/obj_det/objects` shows
  `tracking_available: true` and `tracking_state: 1`.
- Check `ros2 topic hz /zed/zed_node/pose`: the action needs it to convert object positions.
- The `label`/`sublabel` names must match the client's (`Person`, `Backpack`, …):
  if the ZED uses different names, update `ZED_LABEL_ALIASES` in `ros-mcp-server/ros_mcp/tools/rosbot.py`.

### Ollama runs on the CPU: answers take tens of seconds

Symptom: `ollama ps` shows `100% CPU` in the `PROCESSOR` column and `selection_s` is 20-30 s even for a
short request (more with System One, whose request lists all the tools: about 2,000 tokens).

Check what Ollama found at start-up:

```bash
ollama --version
ls /usr/local/lib/ollama                   # a Jetson install has a cuda_jetpack6 folder (JetPack 6 = L4T R36)
sudo journalctl -u ollama -b --no-pager | grep -i -E "gpu|cuda|compute|discover" | tail -20
grep Groups /proc/$(pgrep -of "ollama serve")/status    # the service must have the video (44) and render groups
```

Found on this robot (Ollama 0.40.4, L4T R36.4.7): the log says
`skipping CUDA device — compute capability not in compiled architectures ... device=Orin cc=870`
and `/usr/local/lib/ollama` only has the generic `cuda_v12` and `cuda_v13` folders. The Orin GPU is found but
the generic arm64 CUDA libraries are not built for compute capability 8.7, so Ollama falls back to the CPU.
The Jetson build (`ollama-linux-arm64-jetpack6`) is what the official installer adds when
`/etc/nv_tegra_release` contains `R36`; it was missing here. This is not a permission problem (the service
already has the `video` and `render` groups) and it is not caused by the ZED.

Fix: run the official installer again and look at its output for a download error, then check the result:

```bash
curl -fsSL https://ollama.com/install.sh | sh
ls /usr/local/lib/ollama | grep -i jetpack            # cuda_jetpack6 must appear
sudo systemctl restart ollama
# load the model (any request), then:
ollama ps                                              # PROCESSOR should now say GPU
```

Result on this robot: after re-running the installer `ollama ps` showed `100% GPU` and the answers became
fast. Probable cause (not proven): Ollama had been installed before `/etc/nv_tegra_release` existed, so the
installer skipped its Jetson branch.

The installer replaces the Ollama binary and restarts the service; the downloaded models are kept. If it
prints `Unsupported JetPack version detected`, or the Jetson download fails, Ollama has no GPU build for this
JetPack: see the log line again after the restart before trying anything else (building Ollama from source
with sm_87 enabled is the only other route reported for Orin).

### Memory: the model and the ZED may not fit together

The Jetson has 7.4 GiB shared by CPU and GPU, and the model weights live in it: `tev1:0.8b` is about 0.8 GB,
`tev1:4b` (Q8_0) is 4.6 GB on disk, so about 5 GB once loaded with its context. On top of that come the system,
the ROS stack, the ZED with object detection and the MCP server/client. The sums below are estimates: measure.

```bash
free -h                                  # total / used / available
ollama ps                                # SIZE = memory taken by the loaded model
sudo dmesg | grep -i -E "oom|killed process"     # was something killed for lack of memory?
swapon --show                            # swap / zram: a safety net, not a way to make a big model fast
```

How to measure the budget: right after boot `free -h`; load the model (any request, e.g. `rosbot-chat-s1 -c "hi"`)
and `ollama ps` + `free -h`; start the ZED and look again while a request runs. Ollama itself refuses a model
that needs more memory than is available (`model requires more system memory ...`); the dangerous case is the one
where it loads and the system then runs out during use (the board freezes or the ZED is killed).

Ways to free memory on a robot without a monitor, most effective first:

1. **No graphical session.** The image has `ubuntu-desktop-minimal`: the desktop and its helpers run even with no
   screen. `sudo systemctl set-default multi-user.target && sudo systemctl isolate multi-user.target`
   (undo with `set-default graphical.target`). Compare `free -h` before and after.
2. **See who uses memory** before disabling anything: `ps -eo rss,comm --sort=-rss | head -15` and
   `systemctl list-units --type=service --state=running`. Only disable what you recognize as unnecessary
   (not `rosbot` snap, `rosbridge`, `ollama`, networking).
3. **A lighter ZED:** in `common_stereo.yaml` the depth mode (`depth_mode`), the camera resolution and the
   detection model (`MULTI_CLASS_BOX_FAST`) change the memory it needs; the key names depend on the wrapper
   version (`grep -n -i -E "depth_mode|resolution|detection_model" common_stereo.yaml`).
4. **A smaller quantization of the model**, if the library has one (the tag of this model comes from
   `tev1:4b-q8_0`): less memory, but it is a different model for the study.
5. Measure the model **without the camera**: `rosbot-bench-S1 --no-zed`.

**Built-in protection.** Before it loads a model, every client and benchmark compares the estimated memory the
model needs (file size x 1.1 + 400 MiB) with the memory available at that moment (`MemAvailable`), keeping
`--memory-margin-mb` (default 1024 MiB) free for the rest of the stack. If it does not fit, it stops with a message
instead of loading it; if the model is already in memory it checks that at least the margin is left. It prints the
numbers it used. `--no-memory-check` switches it off (not advised: this robot has no swap, so a full memory
freezes it). The check also runs before the ZED starts, but the one that matters is the one made right after the
ZED is up, when less memory is available: that is why a model that fits right after boot may be refused with the
camera running.

**Tuning the margin.** The default 1024 MiB is a conservative guess, not a measured value: it covers the MCP
server and the client (Python processes) and whatever grows after the model is loaded. The estimate itself
(x 1.1 + 400 MiB) is also a rough one. To calibrate both on your robot, load the model once with a smaller
margin (for example `rosbot-start-S1 --no-zed --memory-margin-mb 300`; the launcher hands the option to its
preflight check too) and compare the estimate with the truth: `ollama ps` (size of the loaded model) and
`free -m` (memory still available). A model that is refused by a few hundred MiB is a borderline case; free
memory first (see the list above) rather than lowering the margin to nothing. Note that the option is spelled
`--no-zed` (two dashes): a single dash is passed on to the client, which rejects it.

**Why a full memory freezes the robot:** there is no swap or zram (`Swap: 0B`) and the root filesystem is an SD
card, so when memory runs out the kernel drops the pages of programs and libraries and re-reads them from the card:
the robot looks dead, not even SSH answers. Optional safety net (not tested on this image, install only if you
need it): compressed swap and an early killer of the biggest process, so that a runaway process is stopped instead
of freezing the board.

```bash
sudo apt install -y zram-tools earlyoom           # zram swap (service zramswap) and earlyoom
swapon --show                                     # a zram device should now be listed
```

(Swap does not make a model that does not fit usable: GPU memory cannot be swapped.)

**Dates in the logs are wrong after boot.** The robot's clock restarts from an old date (June 4, or 1970) until NTP
answers, so the first lines of every boot carry a wrong date and `journalctl -e` looks out of order. `journald` also
writes to disk only every few minutes, so after a forced power-off the last minutes of the previous boot may be
missing: no `oom` line in `journalctl -b -1` does not prove that memory was not the problem.

Loading is also slow: `tev1:4b` took about 95 s to load on this robot (the storage reads about 50 MB/s). The model
stays in memory for 30 min after the last request; the benchmark's warm-up request absorbs the first load.

### rosbridge

```bash
systemctl status rosbridge.service --no-pager
journalctl -u rosbridge.service -n 50 --no-pager
ss -ltnp | grep 9090
```

- **Few topics** (only `/rosout` and `/parameter_events`): rosbridge is on a different ROS domain from the
  robot. Check that `/var/snap/rosbot/common/ros.env` exists and is the one the ZED uses.
- **Action import error** (`GoToDetectedObject`, `No module named …`): rosbridge started before the
  workspace was built. After every `colcon build` run `sudo systemctl restart rosbridge.service`.
- Port 9090 has no authentication and listens on all interfaces: restrict it to the lab network
  or block it with the firewall, since the client uses `127.0.0.1`.

### Clients `rosbot-chat-s1` / `rosbot-chat-llm`

| Message | Cause and fix |
| --- | --- |
| `Ollama is not reachable` | `ollama serve` is not running: `systemctl status ollama` |
| `No model is installed in Ollama` | `ollama pull <model>`; Ollama >= 0.35 required |
| `Only one model must be installed on this robot` | remove the others with `ollama rm <name>` (see `ollama list`) |
| `The installed model '…' is an LLM, not a System One model` | you started the S1 client with an LLM installed: use `rosbot-start-LLM`, or replace the model |
| `The installed model '…' is a System One model, not an LLM` | you started the LLM client with a System One model installed: use `rosbot-start-S1`, or replace the model |
| `… does not support tool calling` | the LLM has no `tools` capability: install one that has it |
| `Could not confirm that the installed model … is a System One model` | Ollama answered with an unexpected error to the probe: see the detail in the message and `journalctl -u ollama` |
| `System One HTTP 400/404` | not a System One model, Ollama too old, or a cloud model (not supported) |
| `Ollama chat HTTP …` | the LLM call failed; for `:cloud` models check `ollama signin` and the network |
| `rosbridge is not reachable` | service stopped, see the rosbridge section |
| `rosbot-start-…`: `the GPU is not usable…` | `/dev/nvgpu` permissions: see the GPU section above |
| `rosbot-start-…`: `zed stopped during startup` | read the lines shown or `~/.cache/rosbot/zed.log` |
| `The MCP server exposes no tools` | MCP server not installed or out of date: `pip install -e ~/MCP/ros-mcp-server`; see `~/.cache/ollama-mcp-client/ros-mcp-server.log` |
| `I selected '…', but it needs … as free text` | System One chose a tool whose arguments are free text; it cannot be run by System One (expected, see *System One backend*) |
| `No message received on /battery_state` | the topic name is different: `ros2 topic list \| grep -i batt`, then `ROSBOT_BATTERY_TOPIC=… rosbot-start-S1` |
| The robot does not move with `move_robot` | check the type of `/cmd_vel` with `ros2 topic info /cmd_vel`: if it is `TwistStamped` use `ROSBOT_CMD_VEL_TYPE=geometry_msgs/msg/TwistStamped` |
| `go_to_detected_object` accepted but the robot turns the wrong way | start the action server with `-p angular_sign:=-1.0` |
| Wrong tool chosen | look at the probabilities (System One) or the raw tool call (LLM) with `-v`; both see the descriptions of the MCP tools, which come from `ros-mcp-server/ros_mcp/tools/` |

The MCP server logs are in `~/.cache/ollama-mcp-client/ros-mcp-server.log`.

## Adding a tool

1. Add the tool in `ros-mcp-server/ros_mcp/tools/` (the ROSbot ones are in `rosbot.py`) with annotations
   (`readOnlyHint` / `destructiveHint`): both backends pick it up automatically, with its description.
2. Optional, System One only: in `helpers.py` add a `ToolHelper` for it (a formatter for the answer, fixed
   arguments, or a `Param` with a closed set of options). Without it the tool still works: its arguments are
   planned generically (`planner.py`) and the result is printed as JSON.
3. Add tests in `tests/`.

## Tests

```bash
~/MCP/.venv/bin/pip install -e "$HOME/MCP/ollama-mcp-client[dev]"
cd ~/MCP/ollama-mcp-client && ~/MCP/.venv/bin/pytest
```
