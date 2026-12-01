#!/usr/bin/env bash
# Start the whole ROSbot stack with one command: ZED, action server and the chat client.
#
#   rosbot_start.sh --backend s1|llm [options] [client options]
#
# Normally used through the functions of rosbot_env.sh:
#   rosbot-start-S1    System One backend (the model installed in Ollama must be a System One model)
#   rosbot-start-LLM   LLM backend (the model installed in Ollama must be an LLM)
#   rosbot-bench-S1    benchmark of the System One backend
#   rosbot-bench-LLM   benchmark of the LLM backend
#
#   --backend X     s1 or llm (required to start; not needed for --stop / --status)
#   --bench         run the benchmark (rosbot-bench-s1 / -llm) instead of the chat; the action server is not
#                   started because tools that move the robot are never executed in the benchmark
#   --no-zed        do not start the ZED (e.g. to measure the model alone); a ZED already running is left alone
#   (no option)     start the ZED and the action server (if not already running), then open the client.
#                   On exit it stops whatever it started itself.
#   --keep          do not stop the ZED and the action server on exit (faster next start)
#   --no-chat       start only the ZED and the action server and leave them running (implies --keep)
#   --stop          stop the ZED and the action server started with --keep / --no-chat
#   --status        show the state of the components
#   --skip-checks   skip the preflight checks (GPU, services, model)
#   -h, --help      this help
#
# Any other option is passed to the client, e.g.:  rosbot-start-S1 -v     rosbot-start-LLM -c "what do you see?"
#
# Variables: ZED_MODEL (default zed2), ZED_TIMEOUT (default 240 s),
#            ROSBOT_STATE_DIR (default ~/.cache/rosbot: pid files and logs of the ZED and action server).
# The model is the only one installed in Ollama: it is not selectable, and the preflight checks that
# its kind (System One or LLM) matches the chosen backend before anything is started.

HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
export MCP_DIR="${MCP_DIR:-$(cd "$HERE/../.." && pwd)}"
STATE_DIR="${ROSBOT_STATE_DIR:-$HOME/.cache/rosbot}"
ZED_TIMEOUT="${ZED_TIMEOUT:-240}"
ACTION_TIMEOUT="${ACTION_TIMEOUT:-40}"
POSE_TOPIC="/zed/zed_node/pose"
OBJECTS_TOPIC="/zed/zed_node/obj_det/objects"
ACTION_NAME="/go_to_detected_object"

say() { printf '[rosbot] %s\n' "$*"; }
warn() { printf '[rosbot] WARNING: %s\n' "$*" >&2; }
die() { printf '[rosbot] ERROR: %s\n' "$*" >&2; exit 1; }

# Print the leading comment block of this file (without the shebang).
usage() { awk 'NR==1 {next} /^#/ {sub(/^# ?/, ""); print; next} {exit}' "${BASH_SOURCE[0]}"; }

BACKEND=""
BENCH=0
NO_ZED=0
KEEP=0
NO_CHAT=0
SKIP_CHECKS=0
MODE=run
CHAT_ARGS=()
while [ $# -gt 0 ]; do
  case "$1" in
    -h | --help) usage; exit 0 ;;
    --backend) BACKEND="${2:-}"; shift ;;
    --bench) BENCH=1 ;;
    --no-zed) NO_ZED=1 ;;
    --stop) MODE=stop ;;
    --status) MODE=status ;;
    --keep) KEEP=1 ;;
    --no-chat) NO_CHAT=1; KEEP=1 ;;
    --skip-checks) SKIP_CHECKS=1 ;;
    --) shift; CHAT_ARGS+=("$@"); break ;;
    *) CHAT_ARGS+=("$1") ;;
  esac
  shift
done

case "$BACKEND" in
  s1) BACKEND_LABEL="System One" ;;
  llm) BACKEND_LABEL="LLM" ;;
  "") [ "$MODE" = run ] && die "choose a backend: use rosbot-start-S1 or rosbot-start-LLM (or --backend s1|llm)." ;;
  *) die "unknown backend '$BACKEND' (use s1 or llm)." ;;
esac
if [ "$BENCH" = 1 ]; then
  CHAT_BIN="$MCP_DIR/.venv/bin/rosbot-bench-$BACKEND"
else
  CHAT_BIN="$MCP_DIR/.venv/bin/rosbot-chat-$BACKEND"
fi

mkdir -p "$STATE_DIR" || die "cannot create $STATE_DIR"

# ROS 2 environment (ROS, the snap's ros.env, the workspace). Do not use `set -u`: ROS setup.bash
# scripts read unset variables.
# shellcheck disable=SC1091
source "$HERE/rosbot_env.sh"
command -v ros2 >/dev/null 2>&1 || die "'ros2' not found: ROS 2 Humble is not installed or not loaded."

# --------------------------------------------------------------------------------------
# Process handling: every component runs in its own process group (set -m), so it can be
# stopped as a whole with one signal and Ctrl+C in the client does not reach it.
# --------------------------------------------------------------------------------------
pidfile() { echo "$STATE_DIR/$1.pid"; }
logfile() { echo "$STATE_DIR/$1.log"; }
is_alive() { [ -n "${1:-}" ] && kill -0 "$1" 2>/dev/null; }

saved_pid() {
  local f
  f="$(pidfile "$1")"
  [ -f "$f" ] && cat "$f"
}

start_bg() { # name command...
  local name="$1" pid
  shift
  : >"$(logfile "$name")"
  "$@" >"$(logfile "$name")" 2>&1 </dev/null &
  pid=$!
  disown "$pid" 2>/dev/null
  echo "$pid" >"$(pidfile "$name")"
  echo "$pid"
}

stop_group() { # name
  local pid
  pid="$(saved_pid "$1")"
  if is_alive "$pid"; then
    say "Stopping $1..."
    kill -INT -- "-$pid" 2>/dev/null
    for _ in $(seq 1 100); do is_alive "$pid" || break; sleep 0.1; done # up to 10 s
    if is_alive "$pid"; then
      kill -TERM -- "-$pid" 2>/dev/null
      sleep 2
    fi
    is_alive "$pid" && kill -KILL -- "-$pid" 2>/dev/null
  fi
  rm -f "$(pidfile "$1")"
}

# --------------------------------------------------------------------------------------
# State checks
# --------------------------------------------------------------------------------------
zed_running() { ros2 node list 2>/dev/null | grep -qx '/zed/zed_node'; }
action_running() { ros2 action list 2>/dev/null | grep -qx "$ACTION_NAME"; }
topic_ready() { timeout 6 ros2 topic echo --once "$1" >/dev/null 2>&1; }
action_ready() { action_running; }

show_log_tail() {
  warn "last lines of $(logfile "$1"):"
  tail -n 15 "$(logfile "$1")" >&2
  if grep -q "NO GPU DETECTED" "$(logfile "$1")" 2>/dev/null; then
    warn "GPU not available: see the README, 'Troubleshooting > ZED: NO GPU DETECTED' (/dev/nvgpu permissions)."
  elif grep -qi "camera not detected\|no camera" "$(logfile "$1")" 2>/dev/null; then
    warn "camera not detected: check the USB cable and try again."
  fi
}

wait_ready() { # name pid limit probe-command...
  local name="$1" pid="$2" limit="$3" start=$SECONDS
  shift 3
  until "$@"; do
    if ! is_alive "$pid"; then
      echo
      warn "$name stopped during startup."
      show_log_tail "$name"
      return 1
    fi
    if [ $((SECONDS - start)) -ge "$limit" ]; then
      echo
      warn "$name is not ready after ${limit} s."
      show_log_tail "$name"
      return 1
    fi
    printf '.'
    sleep 1
  done
  echo
}

preflight() {
  local ok=1
  if ! python3 -c 'import ctypes,sys; sys.exit(ctypes.CDLL("libcuda.so.1").cuInit(0))' 2>/dev/null; then
    warn "the GPU is not usable by this user (cuInit != 0). See the README, Troubleshooting section."
    ok=0
  fi
  for svc in rosbridge ollama; do
    systemctl is-active --quiet "$svc" || { warn "service '$svc' is not active (sudo systemctl start $svc)."; ok=0; }
  done
  ros2 pkg prefix zed_simple_object_action >/dev/null 2>&1 ||
    { warn "package zed_simple_object_action not found: build the workspace (README 3.3) and open a new terminal."; ok=0; }
  if [ -x "$CHAT_BIN" ]; then
    # Exactly one model in Ollama, of the kind this backend needs (System One vs LLM), and small enough for the
    # memory available. The options given to this script (--memory-margin-mb, --no-memory-check, --host...) count.
    "$CHAT_BIN" --check-model "${CHAT_ARGS[@]}" || ok=0
  else
    warn "client not installed: $CHAT_BIN not found (README, step 2)."
    ok=0
  fi
  [ "$ok" = 1 ]
}

# --------------------------------------------------------------------------------------
# stop / status modes
# --------------------------------------------------------------------------------------
if [ "$MODE" = stop ]; then
  stop_group action
  stop_group zed
  say "Done. (Components not started by this script, or already closed, are left alone.)"
  exit 0
fi

if [ "$MODE" = status ]; then
  zed_running && say "ZED:            running" || say "ZED:            stopped"
  action_running && say "action server:  running" || say "action server:  stopped"
  for svc in rosbridge ollama; do
    systemctl is-active --quiet "$svc" 2>/dev/null && say "$svc:       active" || say "$svc:       NOT active"
  done
  for name in zed action; do
    pid="$(saved_pid "$name")"
    is_alive "$pid" && say "$name was started by this script (pid $pid), log: $(logfile "$name")"
  done
  exit 0
fi

# --------------------------------------------------------------------------------------
# Start
# --------------------------------------------------------------------------------------
if [ "$SKIP_CHECKS" = 0 ]; then
  say "Running preflight checks..."
  preflight || die "preflight failed (fix the problems above, or use --skip-checks)."
fi

set -m # one process group per background component
STARTED_ZED=0
STARTED_ACTION=0
CLEANED=0

cleanup() {
  [ "$CLEANED" = 1 ] && return
  CLEANED=1
  if [ "$KEEP" = 0 ]; then
    [ "$STARTED_ACTION" = 1 ] && stop_group action # action first: it stops the robot
    [ "$STARTED_ZED" = 1 ] && stop_group zed
  fi
}
trap cleanup EXIT
trap 'echo; cleanup; exit 130' INT TERM

if [ "$NO_ZED" = 1 ]; then
  say "ZED not started (--no-zed)."
elif zed_running; then
  say "ZED already running: reusing it."
else
  say "Starting the ZED (camera_model: ${ZED_MODEL:-zed2}); right after power-on this can take 1-2 minutes..."
  zed_pid="$(start_bg zed rosbot-zed)"
  STARTED_ZED=1
  printf '[rosbot] waiting for the pose on %s ' "$POSE_TOPIC"
  wait_ready zed "$zed_pid" "$ZED_TIMEOUT" topic_ready "$POSE_TOPIC" || exit 1
fi
[ "$NO_ZED" = 1 ] ||
  ros2 topic list 2>/dev/null | grep -qx "$OBJECTS_TOPIC" ||
  warn "the topic $OBJECTS_TOPIC does not exist: ZED object detection is disabled (od_enabled)."

if [ "$BENCH" = 1 ]; then
  say "Benchmark: the action server is not needed (tools that move the robot are not executed)."
elif action_running; then
  say "Action server already running: reusing it."
else
  say "Starting the action server ($ACTION_NAME)..."
  action_pid="$(start_bg action rosbot-action)"
  STARTED_ACTION=1
  printf '[rosbot] waiting for the action server '
  wait_ready action "$action_pid" "$ACTION_TIMEOUT" action_ready || exit 1
fi

if [ "$NO_CHAT" = 1 ]; then
  say "All set. To use the client: rosbot-chat-$BACKEND. To stop everything: rosbot_start.sh --stop"
  exit 0
fi

if [ "$BENCH" = 1 ]; then
  say "All set: starting the $BACKEND_LABEL benchmark (Ctrl+C stops it and keeps the rows measured so far)."
else
  say "All set: opening the $BACKEND_LABEL client. Type 'exit' to quit."
fi
"$CHAT_BIN" "${CHAT_ARGS[@]}"
rc=$?
if [ "$KEEP" = 1 ]; then
  say "Client closed; the ZED and the action server are still running (stop them with: rosbot_start.sh --stop)."
elif [ "$BENCH" = 1 ]; then
  say "Benchmark finished."
else
  say "Client closed."
fi
exit "$rc"
