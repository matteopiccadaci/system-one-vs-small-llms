#!/usr/bin/env bash
# T1 of the second paper (On-CPS), unattended, on the robot:
#   phase A (T1-A+): MultiStepPlanning on 11 models (4 System One + 7 LLMs), 8 queries, L1..all, 3 repetitions,
#                    ZED on, tool name look_around, the same timeout for every LLM;
#   phase B (T1-B):  the tool interface mixed in each run (names; go_to schema), with control queries:
#                    bench_models.sh with deploy/t1b_interface.plan, tool sets L1 and all.
#
# On the robot (check the prompt: husarion@husarion):
#   ~/MCP/ollama-mcp-client/deploy/t1_run.sh --dry-run              # what it would do, and the checks
#   ~/MCP/ollama-mcp-client/deploy/t1_run.sh --detach --poweroff    # go: you can close ssh; robot off at the end
# Options: --only A|B (one phase), --detach, --poweroff, --dry-run, --name NAME (default t1).
# Do NOT start rosbot_start.sh yourself and close any chat: the script starts the ZED for every model (phase A:
# rosbot_start.sh --bench --no-chat; phase B: bench_matrix.sh does it) and stops it at the end.
# --dry-run on the robot also checks: the client has the T1-0 patch, bench_plan.py answers, the phase B plan reads,
#   and bench_matrix.sh counts 168 / 280 / 80 requests with the robot's queries.
# Variables: NO_MEMORY_CHECK="d1:3b" (phase A without the memory check for those models: a risk you choose),
#   MEMORY_TRIES (3) and MEMORY_WAIT (120 s): a model refused by the memory check is tried again.
#   A model still refused stays "memory-refused": the same command run again later tries only the missing models.
# Follow:  tail -f ~/benchmarks/t1.log      Status: cat ~/benchmarks/t1.status.csv ~/benchmarks/t1b.models.csv
# Stop:    kill -TERM -- -<pid printed at the start>   (saves what was measured; no power off)
# Resume:  the same command. Phase A skips the models already done and resumes a run left half done;
#          phase B (bench_models.sh --name t1b) does the same for its models.
# Results: ~/MultiStepPlanning/runs_t1a/ (A) and ~/benchmarks/t1b_<model>/ (B).
# Keep the robot on the charger, the ZED connected and the scene still: the whole plan takes about 19 h.
# No `set -u`: the ROS setup scripts that rosbot_start.sh sources read unset variables.

[ "$(hostname)" = husarion ] || { echo "!! questo script va lanciato sul robot (hostname husarion), non su $(hostname)"; exit 1; }

HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
START="${START:-$HERE/rosbot_start.sh}"
MODELS_SCRIPT="${MODELS_SCRIPT:-$HERE/bench_models.sh}"
MATRIX="${MATRIX:-$HERE/bench_matrix.sh}"
BENCH_S1="${BENCH_S1:-$HOME/MCP/.venv/bin/rosbot-bench-s1}"
B_PLAN="${B_PLAN:-$HERE/t1b_interface.plan}"
MSP="${MSP:-$HOME/MultiStepPlanning}"
PY="${PY:-$HOME/MCP/.venv/bin/python}"
OLLAMA="${OLLAMA:-ollama}"
LOGDIR="${LOGDIR:-$HOME/benchmarks}"
POWEROFF_MINUTES="${POWEROFF_MINUTES:-2}"
LLM_TIMEOUT="${LLM_TIMEOUT:-300}"     # seconds for ONE answer, the same for every LLM (declared in the paper)
MEMORY_MARGIN_MB="${MEMORY_MARGIN_MB:-100}"
MEMORY_TRIES="${MEMORY_TRIES:-3}"     # phase A: a model refused by the memory check is tried again (free memory moves)
MEMORY_WAIT="${MEMORY_WAIT:-120}"     # seconds between those tries
NO_MEMORY_CHECK="${NO_MEMORY_CHECK:-}" # phase A: models run with --no-memory-check (e.g. "d1:3b"); a choice with a risk

S1_MODELS=(tev1:0.8b-bf16 tev1:4b-q4_K_M d1:3b d1-omni:600m-bf16)
# qwen3.5:4b last: with the ZED on it may not fit (it is a result too), and it must not hold up the others
LLM_MODELS=(granite4:350m granite4:3b qwen3.5:0.8b-bf16 qwen3.5:2b-q8_0 nemotron-3-nano:4b-q4_K_M
  lfm2.5-thinking:1.2b-bf16 qwen3.5:4b-q4_K_M)

NAME=t1
ONLY=""
DETACH=0
POWEROFF=0
DRY=0
CHILD=0
ARGS=("$@")
while [ $# -gt 0 ]; do
  case "$1" in
    --only) ONLY="${2:-}"; shift ;;
    --detach) DETACH=1 ;;
    --poweroff) POWEROFF=1 ;;
    --dry-run) DRY=1 ;;
    --name) NAME="${2:-}"; shift ;;
    --child) CHILD=1 ;;
    -h | --help) sed -n '2,20p' "$0"; exit 0 ;;
    *) echo "!! opzione sconosciuta: $1 (vedi --help)"; exit 2 ;;
  esac
  shift
done
case "$ONLY" in "" | A | B) ;; *) echo "!! --only vuole A o B"; exit 2 ;; esac
LOG="$LOGDIR/$NAME.log"
STATUS="$LOGDIR/$NAME.status.csv"
A_OUT="$MSP/runs_${NAME}a"
mkdir -p "$LOGDIR"

say() { echo "[$(date '+%F %T')] $*"; }
run_a() { [ "$ONLY" != B ]; }
run_b() { [ "$ONLY" != A ]; }
sanitize() { printf '%s' "$1" | sed -E 's/[^A-Za-z0-9._-]+/-/g; s/^-+//; s/-+$//'; }
kind_of() { local m; for m in "${S1_MODELS[@]}"; do [ "$m" = "$1" ] && { echo s1; return; }; done; echo llm; }
status_of() { [ -f "$STATUS" ] && awk -F, -v m="$1" '$1=="A" && $2==m {s=$3} END {print s}' "$STATUS"; }
mark() { echo "A,$1,$2,$3,$4,$(date '+%F %T')" >>"$STATUS"; } # model status exit folder

poweroff_works() { sudo -k >/dev/null 2>&1; sudo -n -l shutdown >/dev/null 2>&1; }

checks() {
  local ok=0
  [ -x "$PY" ] || { echo "!! manca $PY"; ok=1; }
  run_a && { [ -f "$MSP/bench_plan.py" ] || { echo "!! manca $MSP/bench_plan.py"; ok=1; }; }
  run_b && { [ -f "$MODELS_SCRIPT" ] && [ -f "$B_PLAN" ] || { echo "!! manca $MODELS_SCRIPT o $B_PLAN"; ok=1; }; }
  if run_b && ! "$BENCH_S1" --help 2>/dev/null | grep -q -- "--name-variant"; then
    echo "!! $BENCH_S1 non ha --name-variant: il client sul robot non è aggiornato (rsync dal Mac e pip install -e)"
    ok=1
  fi
  if run_a && ! (cd "$MSP" && "$PY" bench_plan.py --help 2>/dev/null | grep -q -- "--request-timeout"); then
    echo "!! $MSP/bench_plan.py non risponde o non ha --request-timeout"
    ok=1
  fi
  [ -x "$START" ] || [ -f "$START" ] || { echo "!! manca $START"; ok=1; }
  if pgrep -af "[r]osbot_start" | grep -v -- "--no-chat" | grep -v -- "--bench" | grep -q .; then
    echo "!! c'è una chat demo aperta (rosbot_start senza --no-chat): chiudila o riavvia il robot, ruba la memoria ai modelli 4B"
    pgrep -af "[r]osbot_start"
    ok=1
  fi
  if [ "$POWEROFF" = 1 ] && ! poweroff_works; then
    echo "!! --poweroff: 'sudo -n shutdown' chiede la password. Una volta: sudo visudo -f /etc/sudoers.d/shutdown"
    echo "   con la riga: husarion ALL=(ALL) NOPASSWD: /usr/sbin/shutdown   (oppure togli --poweroff)"
    ok=1
  fi
  return $ok
}

plan() {
  say "T1 ($NAME): fasi $(run_a && echo -n 'A ')$(run_b && echo -n 'B')| log $LOG | stato $STATUS"
  if run_a; then
    say "A (T1-A+): MultiStep, 8 query, L1..all, -n 3, ZED accesa, uscita $A_OUT"
    local m s
    for m in "${S1_MODELS[@]}" "${LLM_MODELS[@]}"; do
      s="$(status_of "$m")"
      printf '   %-28s %-4s %s\n' "$m" "$(kind_of "$m")" "${s:-da fare}"
    done
    say "   stima: circa 11 h (misurata sui run di novembre, pause comprese)"
  fi
  if run_b; then
    say "B (T1-B): $(basename "$MODELS_SCRIPT") $(basename "$B_PLAN") --name ${NAME}b -- --toolsets \"L1 all\""
    grep -v '^\s*#' "$B_PLAN" | grep -v '^\s*$' | sed 's/^/   /'
    say "   stima: circa 8 h"
  fi
  say "installati ora in Ollama (verranno tolti quando serve): $("$OLLAMA" list 2>/dev/null | awk 'NR>1{print $1}' | tr '\n' ' ')"
  [ -n "$NO_MEMORY_CHECK" ] && say "senza controllo di memoria (fase A): $NO_MEMORY_CHECK"
  say "alla fine: $([ "$POWEROFF" = 1 ] && echo "il robot si SPEGNE dopo $POWEROFF_MINUTES min (annulla con: sudo shutdown -c)" || echo "il robot resta acceso")"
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
  say "Seguirlo:  tail -f $LOG"
  say "Fermarlo:  kill -TERM -- -$pid   (salva le righe misurate; il robot NON si spegne)"
  exit 0
fi

if [ "$DRY" = 1 ]; then
  checks && say "Controlli superati." || say "Controlli NON superati: un run vero non partirebbe."
  plan
  say "Stato del robot (rosbot_start.sh --status):"
  "$START" --status 2>&1 | sed 's/^/   /'
  if run_b; then
    say "Fase B, piano letto da bench_models.sh (nulla viene tolto, scaricato o eseguito):"
    bash "$MODELS_SCRIPT" "$B_PLAN" --dry-run --name "${NAME}b" -- --toolsets "L1 all" 2>&1 | grep -E "^\[models\] (Plan|ERROR)|^[0-9]+ " | sed 's/^/   /'
    say "Fase B, richieste per run calcolate da bench_matrix.sh con le query del robot (attese: 168, 280, 80):"
    for spec in "s1 3 NAME_VARIANT=look_around=get_zed_object_labels tag:t1b_name" \
      "llm 5 NAME_VARIANT=look_around=get_zed_object_labels tag:t1b_name" "llm 5 SCHEMA_VARIANTS=server,enum tag:t1b_schema"; do
      set -- $spec
      env BACKEND="$1" REPS="$2" "$3" bash "$MATRIX" sweep --queries "$4" --toolsets "L1 all" --dry-run 2>&1 |
        grep -E "^1 |ERROR|unknown" | sed "s/^/   [$1 $4] /"
    done
  fi
  exit 0
fi

# ---------------------------------------------------------------- the run itself
checks || exit 1
STOPPED=0
trap 'STOPPED=1; say "Fermato da un segnale: finisco il passo in corso e non spengo il robot."' TERM INT HUP
plan
# ZED and action server left running by an earlier session (--keep / --no-chat): stopped, so that the memory is
# what the benchmark expects; every phase starts the ZED again itself.
"$START" --stop >/dev/null 2>&1 || true

only_model() { # remove every other model, pull this one (3 tries)
  local m="$1" old i
  for old in $("$OLLAMA" list 2>/dev/null | awk 'NR>1{print $1}'); do
    [ "$old" = "$m" ] || "$OLLAMA" rm "$old" >/dev/null 2>&1 || true
  done
  for i in 1 2 3; do
    "$OLLAMA" pull "$m" && return 0
    [ "$STOPPED" = 1 ] && return 1
    say "!! pull di $m fallito (tentativo $i), riprovo tra 60 s"
    sleep 60
  done
  return 1
}

phase_a() {
  mkdir -p "$A_OUT"
  local m kind san folder rc args
  for m in "${S1_MODELS[@]}" "${LLM_MODELS[@]}"; do
    [ "$STOPPED" = 1 ] && return
    [ "$(status_of "$m")" = done ] && { say "A: $m già fatto"; continue; }
    kind="$(kind_of "$m")"
    san="$(sanitize "$m")"
    folder="$(ls -1d "$A_OUT"/*_"${kind}"_"$san" 2>/dev/null | sort | tail -1)"
    if [ -n "$folder" ] && grep -q '"completed": true' "$folder/run.json" 2>/dev/null; then
      mark "$m" done 0 "$folder"
      say "A: $m già completo in $folder"
      continue
    fi
    say "===== A: $m ($kind) ====="
    only_model "$m" || { mark "$m" pull-failed 1 ""; continue; }
    # inizializzazione del robot: la ZED (con --bench non parte l'action server, che il MultiStep non usa e che
    # toglierebbe memoria ai modelli grandi), come fa bench_matrix.sh
    if ! "$START" --backend "$kind" --bench --no-chat --skip-checks; then
      say "!! init robot fallita per $m: fermo e riprovo tra 30 s"
      "$START" --stop >/dev/null 2>&1 || true
      sleep 30
      "$START" --backend "$kind" --bench --no-chat --skip-checks || { say "!! init robot fallita di nuovo: $m"; mark "$m" init-failed 1 ""; continue; }
    fi
    args=(--out "$A_OUT" --note "T1-A+ paper2 On-CPS $m" --memory-margin-mb "$MEMORY_MARGIN_MB")
    [ "$kind" = llm ] && args+=(--request-timeout "$LLM_TIMEOUT")
    case " $NO_MEMORY_CHECK " in *" $m "*) args+=(--no-memory-check) ;; esac
    if [ -n "$folder" ] && [ -f "$folder/run.json" ]; then
      say "A: riprendo $folder"
      args+=(--resume "$folder")
    fi
    try=1
    while :; do
      (cd "$MSP" && "$PY" bench_plan.py "${args[@]}") 2>&1 | tee "$LOGDIR/$NAME.last_run.txt"
      rc="${PIPESTATUS[0]}"
      # the memory check refused the model (the message suggests --no-memory-check): free memory moves, try again
      if [ "$rc" != 0 ] && grep -q -- "--no-memory-check" "$LOGDIR/$NAME.last_run.txt" && [ "$try" -lt "$MEMORY_TRIES" ] \
        && [ "$STOPPED" = 0 ]; then
        say "A: $m rifiutato dal controllo di memoria (tentativo $try di $MEMORY_TRIES): riprovo tra $MEMORY_WAIT s"
        try=$((try + 1))
        sleep "$MEMORY_WAIT"
        continue
      fi
      break
    done
    folder="$(ls -1d "$A_OUT"/*_"${kind}"_"$san" 2>/dev/null | sort | tail -1)"
    if [ "$rc" = 0 ] && grep -q '"completed": true' "$folder/run.json" 2>/dev/null; then
      mark "$m" done 0 "$folder"
    elif grep -q -- "--no-memory-check" "$LOGDIR/$NAME.last_run.txt"; then
      mark "$m" memory-refused "$rc" ""
      say "!! A: $m rifiutato dal controllo di memoria anche dopo $MEMORY_TRIES tentativi: si va avanti"
    else
      mark "$m" failed "$rc" "$folder"
      say "!! A: $m non completo (codice $rc): si va avanti; rilanciando lo stesso comando riprende"
    fi
  done
}

phase_b() {
  [ "$STOPPED" = 1 ] && return
  say "===== B: bench_models.sh ====="
  "$START" --stop >/dev/null 2>&1 || true # bench_matrix.sh starts the ZED again for every model
  bash "$MODELS_SCRIPT" "$B_PLAN" --name "${NAME}b" --yes -- --toolsets "L1 all"
  say "B: bench_models.sh è uscito con codice $?"
}

run_a && phase_a
run_b && phase_b
"$START" --stop >/dev/null 2>&1 || true
say "Fine. A: $A_OUT   B: $LOGDIR/${NAME}b_*   stato: $STATUS e $LOGDIR/${NAME}b.models.csv"
if [ "$POWEROFF" = 1 ] && [ "$STOPPED" = 0 ]; then
  say "Spengo il robot tra $POWEROFF_MINUTES min (annulla: sudo shutdown -c)."
  sudo -n shutdown -h "+$POWEROFF_MINUTES" "t1_run: finito" || say "!! spegnimento NON riuscito: il robot resta acceso"
fi
