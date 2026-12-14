#!/usr/bin/env bash
# Feasibility of the candidate models for the extension (Benchmark/MODELLI_ESTENSIONE.md, section 5), unattended:
#   1. checks: on the robot, Ollama answers and is at least MIN_OLLAMA (0.40.9: d3 needs it), no chat demo is open,
#      the plan reads, and (with --poweroff) the robot can power itself off;
#   2. bench_models.sh deploy/fattibilita.plan --name NAME --yes: two anchors (the runs of 16-17/11 repeated on the
#      new Ollama), the candidates and d1:3b as the memory control; ZED on (bench_matrix.sh starts it for each model);
#   3. alongside, every WATCH_SECONDS (30): `ollama ps` (memory, CPU/GPU split, loaded context) and `free -m`, and
#      once per model `ollama show` (capabilities, quantization, num_ctx), in ~/benchmarks/NAME.ollama.log;
#      and whether the ZED really publishes its detections (one message on ZED_TOPIC, not only the node in the
#      graph). When it stops, its log is copied to ~/benchmarks/NAME.zed_<time>.log before a restart empties it
#      (rosbot_start.sh truncates it at every start), with the last kernel lines (OOM, USB, GPU) in NAME.ollama.log.
#      The planned stop at the end of each model makes a copy too: compare the time with NAME.models.csv.
# Before the plan, a ZED or action server left running by an earlier session is stopped (as t1_run.sh does).
#
# On the robot (check the prompt: husarion@husarion). Update Ollama BEFORE (MODELLI_ESTENSIONE.md, 5.2):
#   ~/MCP/ollama-mcp-client/deploy/fattibilita_run.sh --dry-run              # checks and plan: changes nothing
#   ~/MCP/ollama-mcp-client/deploy/fattibilita_run.sh --detach --poweroff    # go: you can close ssh
# Options: --detach, --poweroff, --dry-run, --name NAME (default fattib).
# Follow:  tail -f ~/benchmarks/NAME.log      Status: cat ~/benchmarks/NAME.models.csv
# Ollama:  less ~/benchmarks/NAME.ollama.log
# Stop:    kill -TERM -- -<pid printed at the start>   (the model in progress is marked "interrupted"; no power off)
# Resume:  the same command: the models done are skipped, an interrupted run resumes.
# Results: ~/benchmarks/NAME_<model>/ (one batch per model, as bench_models.sh makes them).
# About 4-5 h with the downloads (about 24 GB). Robot on the charger, ZED connected, scene still.
# Variables: MIN_OLLAMA (0.40.9), WATCH_SECONDS (30), PLAN, MODELS_SCRIPT, OUT_DIR (~/benchmarks), OLLAMA,
#   POWEROFF_CHECK (as bench_models.sh), EXPECTED_HOST (husarion), START (rosbot_start.sh), ROS_ENV (rosbot_env.sh),
#   ZED_TOPIC (/zed/zed_node/obj_det/objects), ZED_LOG (~/.cache/rosbot/zed.log).

EXPECTED_HOST="${EXPECTED_HOST:-husarion}"
[ "$(hostname)" = "$EXPECTED_HOST" ] || {
  echo "!! questo script va lanciato sul robot (hostname $EXPECTED_HOST), non su $(hostname)"
  exit 1
}

HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
MODELS_SCRIPT="${MODELS_SCRIPT:-$HERE/bench_models.sh}"
PLAN="${PLAN:-$HERE/fattibilita.plan}"
OLLAMA="${OLLAMA:-ollama}"
export OUT_DIR="${OUT_DIR:-$HOME/benchmarks}" # bench_models.sh reads it too: logs and batches in the same place
MIN_OLLAMA="${MIN_OLLAMA:-0.40.9}"
WATCH_SECONDS="${WATCH_SECONDS:-30}"
POWEROFF_CHECK="${POWEROFF_CHECK:-sudo -n -l shutdown}"
START="${START:-$HERE/rosbot_start.sh}"
ROS_ENV="${ROS_ENV:-$HERE/rosbot_env.sh}"
ZED_TOPIC="${ZED_TOPIC:-/zed/zed_node/obj_det/objects}"
ZED_LOG="${ZED_LOG:-${ROSBOT_STATE_DIR:-$HOME/.cache/rosbot}/zed.log}"

NAME=fattib
DETACH=0
POWEROFF=0
DRY=0
CHILD=0
ARGS=("$@")
while [ $# -gt 0 ]; do
  case "$1" in
    --detach) DETACH=1 ;;
    --poweroff) POWEROFF=1 ;;
    --dry-run) DRY=1 ;;
    --name) NAME="${2:-}"; shift ;;
    --child) CHILD=1 ;;
    -h | --help) sed -n '2,27p' "$0"; exit 0 ;;
    *) echo "!! opzione sconosciuta: $1 (vedi --help)"; exit 2 ;;
  esac
  shift
done
case "$NAME" in "" | *[!A-Za-z0-9._-]*) echo "!! --name: solo lettere, cifre, punti, trattini e trattini bassi"; exit 2 ;; esac
LOG="$OUT_DIR/$NAME.log"
STATUS="$OUT_DIR/$NAME.models.csv"
WATCH_LOG="$OUT_DIR/$NAME.ollama.log"
mkdir -p "$OUT_DIR"

say() { echo "[$(date '+%F %T')] $*"; }

server_version() { # the version of the Ollama server (not of the client); fails if the server does not answer
  local out
  out="$("$OLLAMA" --version 2>&1)" || return 1
  printf '%s' "$out" | grep -qi "could not connect" && return 1
  printf '%s\n' "$out" | grep -oE '[0-9]+(\.[0-9]+)+' | head -n 1 | grep .
}

version_ge() { # A >= B, both dotted numbers
  local IFS=. i x y
  local -a a b
  a=($1)
  b=($2)
  for ((i = 0; i < ${#a[@]} || i < ${#b[@]}; i++)); do
    x="${a[i]:-0}"
    y="${b[i]:-0}"
    [ "$((10#$x))" -gt "$((10#$y))" ] && return 0
    [ "$((10#$x))" -lt "$((10#$y))" ] && return 1
  done
  return 0
}

poweroff_works() {
  # a password typed a few minutes ago is still remembered by sudo and would make the check pass for nothing
  [ "${POWEROFF_CHECK%% *}" = sudo ] && sudo -k >/dev/null 2>&1
  $POWEROFF_CHECK >/dev/null 2>&1
}

checks() {
  local ok=0 v out
  [ -f "$MODELS_SCRIPT" ] || { echo "!! manca $MODELS_SCRIPT"; ok=1; }
  [ -f "$PLAN" ] || { echo "!! manca il piano $PLAN"; ok=1; }
  if ! v="$(server_version)"; then
    echo "!! Ollama non risponde ($OLLAMA --version): sudo systemctl status ollama"
    ok=1
  elif ! version_ge "$v" "$MIN_OLLAMA"; then
    echo "!! Ollama $v: serve almeno $MIN_OLLAMA (d3 lo richiede). Aggiornalo prima, a mano:"
    echo "   curl -fsSL https://ollama.com/install.sh | OLLAMA_VERSION=$MIN_OLLAMA sh"
    echo "   (procedura, controlli e ritorno alla versione di prima: Benchmark/MODELLI_ESTENSIONE.md, 5.2)"
    ok=1
  fi
  if pgrep -af "[r]osbot_start" 2>/dev/null | grep -v -- "--no-chat" | grep -v -- "--bench" | grep -q .; then
    echo "!! c'è una chat demo aperta (rosbot_start senza --no-chat): chiudila o riavvia il robot, ruba la memoria ai modelli"
    pgrep -af "[r]osbot_start"
    ok=1
  fi
  if [ -f "$MODELS_SCRIPT" ] && [ -f "$PLAN" ] &&
    ! out="$(bash "$MODELS_SCRIPT" "$PLAN" --dry-run --name "$NAME" 2>&1)"; then
    echo "!! il piano non si legge:"
    printf '%s\n' "$out" | grep -E "ERROR" | sed 's/^/   /'
    ok=1
  fi
  if [ "$POWEROFF" = 1 ] && ! poweroff_works; then
    echo "!! --poweroff: '$POWEROFF_CHECK' non passa (chiederebbe la password). Una volta: sudo visudo -f /etc/sudoers.d/shutdown"
    echo "   con la riga: husarion ALL=(ALL) NOPASSWD: /usr/sbin/shutdown   (oppure togli --poweroff)"
    ok=1
  fi
  return $ok
}

plan() {
  say "Fattibilità ($NAME): Ollama $(server_version 2>/dev/null || echo '?') | piano $PLAN"
  grep -v '^\s*#' "$PLAN" | grep -v '^\s*$' | sed 's/^/   /'
  say "log $LOG | stato $STATUS | ollama ps/show e ZED $WATCH_LOG (ogni $WATCH_SECONDS s)"
  say "se la ZED smette di pubblicare, il suo log va in $OUT_DIR/$NAME.zed_<ora>.log"
  say "stima: 4-5 h, download compresi (circa 24 GB, un modello alla volta)"
  say "alla fine: $([ "$POWEROFF" = 1 ] && echo "il robot si SPEGNE (2 min dopo l'ultimo modello; annulla con: sudo shutdown -c)" || echo "il robot resta acceso")"
}

zed_publishing() { # one detection message within 8 s: the ZED is alive, not only listed in the ROS graph
  timeout 8 ros2 topic echo --once "$ZED_TOPIC" >/dev/null 2>&1
}

watch_ollama() { # what Ollama holds in memory, while the plan runs; `ollama show` once per model; the ZED
  local last="" model zed="" now copy
  # the ROS 2 environment for `ros2` (as rosbot_start.sh does); without it the ZED reads as silent, nothing else changes
  # shellcheck disable=SC1090
  [ -f "$ROS_ENV" ] && source "$ROS_ENV" >/dev/null 2>&1
  while :; do
    echo "=== $(date '+%F %T')"
    model="$("$OLLAMA" list 2>/dev/null | awk 'NR == 2 {print $1}')"
    if [ -n "$model" ] && [ "$model" != "$last" ]; then
      echo "--- ollama show $model"
      "$OLLAMA" show "$model" 2>&1
      last="$model"
    fi
    "$OLLAMA" ps 2>&1
    if command -v free >/dev/null 2>&1; then
      free -m | awk 'NR == 2 {print "free -m: used " $3 " MB, available " $7 " MB"}'
    fi
    if zed_publishing; then now=publishing; else now=silent; fi
    echo "zed: $now"
    if [ "$zed" = publishing ] && [ "$now" = silent ]; then
      copy="$OUT_DIR/$NAME.zed_$(date +%Y%m%d-%H%M%S).log"
      if cp "$ZED_LOG" "$copy" 2>/dev/null; then
        echo "--- la ZED non pubblica più: il suo log è copiato in $copy"
      else
        echo "--- la ZED non pubblica più; il suo log ($ZED_LOG) non si copia"
      fi
      echo "--- ultime righe del kernel (journalctl -k)"
      journalctl -k -n 40 --no-pager 2>&1 | tail -n 40
    fi
    zed="$now"
    sleep "$WATCH_SECONDS"
  done
}

# ---------------------------------------------------------------- detach: the same command, in the background
if [ "$DETACH" = 1 ] && [ "$CHILD" = 0 ] && [ "$DRY" = 0 ]; then
  checks || exit 1
  plan
  child=()
  for a in "${ARGS[@]}"; do [ "$a" = --detach ] || child+=("$a"); done
  if command -v setsid >/dev/null 2>&1; then # its own process group: one kill stops the script and the benchmark
    setsid nohup bash "$0" "${child[@]}" --child >>"$LOG" 2>&1 </dev/null &
  else
    nohup bash "$0" "${child[@]}" --child >>"$LOG" 2>&1 </dev/null &
  fi
  pid=$!
  sleep 2
  if ! kill -0 "$pid" 2>/dev/null; then
    if tail -3 "$LOG" | grep -q "Fine\."; then # nothing left to do (everything already done): not an error
      say "Il processo in background ha già finito (niente da fare?). Ultime righe di $LOG:"
      tail -5 "$LOG"
      exit 0
    fi
    echo "!! il processo in background è morto subito: guarda $LOG"
    tail -20 "$LOG"
    exit 1
  fi
  say "Partito in background (pid e gruppo $pid). Puoi chiudere ssh."
  say "Seguirlo:  tail -f $LOG      Stato: cat $STATUS"
  say "Fermarlo:  kill -TERM -- -$pid   (salva le righe misurate; il robot NON si spegne)"
  say "Riprenderlo: lo stesso comando"
  exit 0
fi

if [ "$DRY" = 1 ]; then
  checks && say "Controlli superati." || say "Controlli NON superati: un run vero non partirebbe."
  plan
  say "Piano letto da bench_models.sh (nulla viene tolto, scaricato o eseguito):"
  bash "$MODELS_SCRIPT" "$PLAN" --dry-run --name "$NAME" 2>&1 | sed 's/^/   /'
  exit 0
fi

# ---------------------------------------------------------------- the run itself
checks || exit 1
STOPPED=0
trap 'STOPPED=1; say "Fermato da un segnale: bench_models.sh chiude il modello in corso; il robot non si spegne."' TERM INT HUP
plan
# ZED and action server left running by an earlier session (--keep / --no-chat): stopped, so that every model starts
# with a ZED that bench_matrix.sh started itself (as t1_run.sh does)
"$START" --stop >/dev/null 2>&1 || true
watch_ollama >>"$WATCH_LOG" 2>&1 &
WATCH_PID=$!
models_args=("$PLAN" --name "$NAME" --yes)
[ "$POWEROFF" = 1 ] && models_args+=(--poweroff)
bash "$MODELS_SCRIPT" "${models_args[@]}"
rc=$?
kill "$WATCH_PID" 2>/dev/null
wait "$WATCH_PID" 2>/dev/null
say "Fine. bench_models.sh: codice $rc$([ "$STOPPED" = 1 ] && echo ' (fermato)'). Stato: $STATUS   Ollama: $WATCH_LOG"
exit "$rc"
