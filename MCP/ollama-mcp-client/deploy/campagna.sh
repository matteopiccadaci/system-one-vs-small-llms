#!/usr/bin/env bash
# Campaign R: every evaluation on the 16 models, unattended and hard to stop by accident
# (Benchmark/PIANO_RIVALUTAZIONE.md, sections 4-6; the order and the models are in campagna.plan).
#
# For every item of the plan: reboot (clean state) -> model ready (download, or a variant made from a base) -> blocks
#   R2 (the three NCA intents; + 10 identical requests for System One), R1 (ext), R4 (tool name), R5 (go_to schema, LLM
#   only), R3 (multi-step) -> journals of earlyoom, Ollama and the kernel, and the ZED logs, saved with the data.
# After a reboot the campaign goes on by itself (an @reboot line in the user's crontab, removed at the end or by --stop);
# a second line, every 10 minutes, starts the campaign process again if it died (--keepalive).
# Every attempt of a block writes a folder of its own: nothing is ever resumed halfway, nothing is mixed.
#
# Fallbacks (section 6.3 of the plan): downloads retried (1, 2, 5, 10, 15 min) and then left for the final round;
# Ollama restarted, then the robot rebooted; a ZED that dies during a block -> the block once more; 10 failed requests
# in a row -> the block stops early (that is a result: the model does not fit); a block with no progress for 45 min is
# killed and done once more; an interrupted block is redone from the start (at most 3 times). Nothing that can come
# back by itself stops the campaign (09/12): a stack (ZED) that does not start for 6 blocks in a row -> it waits, tries
# again every 20 min and reboots every hour, and when the stack is back the blocks lost in the outage are done again;
# Ollama down with no reboot left for the day -> it waits and tries again; the reboot limit of the day -> the model
# goes on without a clean boot. Only a low battery (not charging), errors in the plan, or --stop stop it. At the end,
# one more round for the steps skipped for external reasons (download, disk, stack not starting, hung, interrupted),
# never for those stopped by the breaker.
#
# On the robot, once: campagna_setup.sh (earlyoom protects the ZED; sudo without password for reboot, power off, Ollama
# restart, journal). Then:
#   ~/MCP/ollama-mcp-client/deploy/campagna.sh --dry-run              # checks and the steps: changes nothing
#   ~/MCP/ollama-mcp-client/deploy/campagna.sh --detach --poweroff    # go (you can close ssh); power off at the end
#   ~/MCP/ollama-mcp-client/deploy/campagna.sh --status               # where it is, block by block
#   ~/MCP/ollama-mcp-client/deploy/campagna.sh --stop                 # stop now (the block in progress is redone later)
#   ~/MCP/ollama-mcp-client/deploy/campagna.sh --resume               # go on after a --stop
# Follow: tail -f ~/benchmarks/campagnaR/campagna.log    Data: ~/benchmarks/campagnaR/dati/<NN>_<model>/<block>_a<n>/
# Options: --no-reboot (no reboot before each model: only for a test), --name NAME (default campagnaR).

EXPECTED_HOST="${EXPECTED_HOST:-husarion}"
HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
SELF="$HERE/$(basename "${BASH_SOURCE[0]}")"
export PATH="/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/sbin:/bin:$PATH" # cron gives a short PATH

PLAN_GIVEN="${PLAN:+yes}"
PLAN="${PLAN:-$HERE/campagna.plan}"
MATRIX="${MATRIX:-$HERE/bench_matrix.sh}"
START="${START:-$HERE/rosbot_start.sh}"
ROS_ENV="${ROS_ENV:-$HERE/rosbot_env.sh}"
ESITO="${ESITO:-$HERE/campagna_esito.py}"
PY="${PY:-$HOME/MCP/.venv/bin/python}"
MSP="${MSP:-$HOME/MultiStepPlanning}"
OLLAMA="${OLLAMA:-ollama}"
BASE_DIR="${BASE_DIR:-$HOME/benchmarks}"
MIN_OLLAMA="${MIN_OLLAMA:-0.40.9}"

MAX_CONSEC_FAIL="${MAX_CONSEC_FAIL:-10}"   # breaker: failed requests in a row that stop a block
MAX_ATTEMPTS="${MAX_ATTEMPTS:-3}"          # attempts of a block in the first round (interruptions included)
WATCHDOG_SECONDS="${WATCHDOG_SECONDS:-2700}" # a block with no new row for this long is killed (45 min)
WATCH_SECONDS="${WATCH_SECONDS:-10}"       # how often the ZED, the memory and the watchdog are checked
PULL_WAITS="${PULL_WAITS:-60 120 300 600 900}" # seconds before each new download attempt
FALLBACK_SHARE="${FALLBACK_SHARE:-0.10}"   # precision rule: failed share of R2 above which the fallback tag is used
MIN_FREE_GB="${MIN_FREE_GB:-8}"            # free disk needed before a download
BATTERY_MIN_V="${BATTERY_MIN_V:-11.5}"     # on battery (not charging) below this: stop and power off
REBOOT_EACH_MODEL="${REBOOT_EACH_MODEL:-1}"
FRESH_BOOT_SECONDS="${FRESH_BOOT_SECONDS:-900}" # a boot younger than this with nothing run yet counts as clean
MAX_REBOOTS_PER_ITEM="${MAX_REBOOTS_PER_ITEM:-3}"
MAX_FREEZES="${MAX_FREEZES:-3}"            # reboots nobody asked for (the robot froze) during one model: its other blocks stop
REBOOT_WAIT="${REBOOT_WAIT:-180}"          # after a reboot command that returns an error: how long to wait to be stopped
MAX_REBOOTS_DAY="${MAX_REBOOTS_DAY:-30}"
BOOT_SETTLE="${BOOT_SETTLE:-60}"           # seconds after boot before anything starts (snaps, ROS, Ollama)
BOOT_WAIT_SECONDS="${BOOT_WAIT_SECONDS:-600}"
NTP_WAIT_SECONDS="${NTP_WAIT_SECONDS:-300}"
OLLAMA_RESTART_WAIT="${OLLAMA_RESTART_WAIT:-30}"
STACK_RESET_WAIT="${STACK_RESET_WAIT:-30}"
STACK_PROBE_WAIT="${STACK_PROBE_WAIT:-1200}" # stack (ZED) down: seconds between two tries to start it (20 min)
STACK_PROBES_PER_REBOOT="${STACK_PROBES_PER_REBOOT:-3}" # stack down: failed tries between two reboots (about 1 h)
OLLAMA_WAIT="${OLLAMA_WAIT:-1800}"         # Ollama down and no reboot left for the day: seconds between two tries
KEEPALIVE_MIN_UPTIME="${KEEPALIVE_MIN_UPTIME:-300}" # --keepalive leaves a younger boot to the @reboot line
KILL_GRACE="${KILL_GRACE:-10}"             # seconds between SIGTERM and SIGKILL of a hung block
SUDO="${SUDO:-sudo -n}"
REBOOT_CMD="${REBOOT_CMD:-sudo -n shutdown -r now}"
POWEROFF_CMD="${POWEROFF_CMD:-sudo -n shutdown -h +2}"
CRONTAB="${CRONTAB:-crontab}"
BOOT_ID_FILE="${BOOT_ID_FILE:-/proc/sys/kernel/random/boot_id}"
UPTIME_FILE="${UPTIME_FILE:-/proc/uptime}"
ZED_TOPIC="${ZED_TOPIC:-/zed/zed_node/obj_det/objects}"
CHECK_EARLYOOM="${CHECK_EARLYOOM:-1}"

NAME=campagnaR
MODE=start
DETACH=0
POWEROFF=""
DRY=0
ARGS=("$@")
while [ $# -gt 0 ]; do
  case "$1" in
    --detach) DETACH=1 ;;
    --poweroff) POWEROFF=1 ;;
    --no-reboot) REBOOT_EACH_MODEL=0 ;;
    --dry-run) DRY=1 ;;
    --name) NAME="${2:-}"; shift ;;
    --status) MODE=status ;;
    --stop) MODE=stop ;;
    --resume) MODE=resume ;;
    --after-boot) MODE=after-boot ;;
    --keepalive) MODE=keepalive ;;
    --child) MODE=child ;;
    -h | --help) sed -n '2,31p' "$0"; exit 0 ;;
    *) echo "!! opzione sconosciuta: $1 (vedi --help)"; exit 2 ;;
  esac
  shift
done
case "$NAME" in "" | *[!A-Za-z0-9._-]*) echo "!! --name: solo lettere, cifre, punti, trattini"; exit 2 ;; esac

CAMP_DIR="$BASE_DIR/$NAME"
DATA="$CAMP_DIR/dati"
STATE="$CAMP_DIR/stato.csv"
LOG="$CAMP_DIR/campagna.log"
PIDFILE="$CAMP_DIR/campagna.pid"
STOPFLAG="$CAMP_DIR/STOP"
OPTIONS="$CAMP_DIR/opzioni"
CRON_TAG="# $NAME (campagna.sh)"
mkdir -p "$DATA"

say() { echo "[$(date '+%F %T')] $*"; }
now_iso() { date '+%Y-%m-%dT%H:%M:%S'; }
safe() { printf '%s' "$1" | sed -E 's/[^A-Za-z0-9._-]+/-/g; s/^-+//; s/-+$//'; }
boot_id() { tr -d '-' <"$BOOT_ID_FILE" 2>/dev/null | head -c 32; }
uptime_s() { awk '{print int($1)}' "$UPTIME_FILE" 2>/dev/null || echo 0; }

# ---------------------------------------------------------------- options that survive the reboots
save_options() {
  {
    echo "POWEROFF=${POWEROFF:-0}"
    echo "REBOOT_EACH_MODEL=$REBOOT_EACH_MODEL"
    echo "PLAN=$PLAN"
  } >"$OPTIONS"
}
load_options() {
  [ -f "$OPTIONS" ] || return 0
  local p r f
  p="$(sed -n 's/^POWEROFF=//p' "$OPTIONS")"
  r="$(sed -n 's/^REBOOT_EACH_MODEL=//p' "$OPTIONS")"
  f="$(sed -n 's/^PLAN=//p' "$OPTIONS")"
  [ -n "$POWEROFF" ] || POWEROFF="${p:-0}"
  [ -n "$r" ] && REBOOT_EACH_MODEL="$r"
  # the plan the campaign was started with (after a reboot, cron does not know it)
  [ "$PLAN_GIVEN" != yes ] && [ -n "$f" ] && PLAN="$f"
}

# ---------------------------------------------------------------- the state: one line per event, never rewritten
# time,boot,step,event,detail     event: start | end:<status> | reboot-for | booted-for | fallback | note | pass2 | ...
[ -f "$STATE" ] || echo "time,boot,step,event,detail" >"$STATE"
record() { printf '%s,%s,%s,%s,%s\n' "$(now_iso)" "$(boot_id)" "$1" "$2" "$(printf '%s' "${3:-}" | tr ',\n' ';  ')" >>"$STATE"; }
last_status() { # step -> done | breaker | zed | retry:* | deferred:* | failed:* | running | "" (never started, re-armed)
  awk -F, -v s="$1" 'NR > 1 && $3 == s {
      if ($4 == "start") st = "running"; else if ($4 ~ /^end:/) st = substr($4, 5); else if ($4 == "rearm") st = ""
    } END { print st }' "$STATE"
}
attempts_of() { awk -F, -v s="$1" 'NR > 1 && $3 == s && $4 == "start" {n++} END {print n + 0}' "$STATE"; } # folder number
tries_of() { # attempts since the step was last re-armed (they decide retry / deferred / failed)
  awk -F, -v s="$1" 'NR > 1 && $3 == s { if ($4 == "rearm") n = 0; else if ($4 == "start") n++ } END {print n + 0}' "$STATE"
}
has_event() { # step event [boot]
  awk -F, -v s="$1" -v e="$2" -v b="${3:-}" 'NR > 1 && $3 == s && $4 == e && (b == "" || $2 == b) {f = 1} END {exit !f}' "$STATE"
}
count_event() { awk -F, -v s="$1" -v e="$2" 'NR > 1 && $3 == s && $4 == e {n++} END {print n + 0}' "$STATE"; }
norun_scan() { # count | steps: the blocks in a row that did not start (no-run), read from the state, so that it holds
  # across reboots (03/12 a counter kept in the process started from 0 at every boot: the stop after 6 came 8 hours
  # late). Only blocks that were started count; a block ending any other way, a start by hand (manual-start) or a
  # stack that starts again (stack-ok) begin a new count. "steps" prints the steps of the current run of no-run blocks.
  awk -F, -v mode="$1" 'NR > 1 {
      if ($3 == "campaign" && ($4 == "manual-start" || $4 == "stack-ok")) { n = 0; split("", open); split("", steps); next }
      if ($3 !~ /\// || $3 ~ /\/prepare$/) next
      if ($4 == "start") open[$3] = 1
      else if ($4 ~ /^end:/ && ($3 in open)) {
        delete open[$3]
        if ($4 ~ /:no-run$/) { n++; steps[$3] = 1 } else { n = 0; split("", steps) }
      }
    } END { if (mode == "steps") { for (s in steps) print s } else print n + 0 }' "$STATE"
}
norun_streak() { norun_scan count; }
stack_waiting() { # 0 while the campaign waits for the stack: a stack-wait after the last stack-ok or manual-start
  awk -F, 'NR > 1 && $3 == "campaign" {
      if ($4 == "stack-wait") w = 1; else if ($4 == "stack-ok" || $4 == "manual-start") w = 0
    } END { exit !w }' "$STATE"
}
probes_failed() { # failed tries to start the stack since the last stack-wait
  awk -F, 'NR > 1 && $3 == "campaign" { if ($4 == "stack-wait") n = 0; else if ($4 == "stack-probe") n++ }
    END { print n + 0 }' "$STATE"
}
stopped_for_good() { # 0 if the last word is a stop of the campaign (battery, plan) and nobody started it again
  awk -F, 'NR > 1 && $3 == "campaign" { if ($4 == "stopped") s = 1; else if ($4 == "manual-start") s = 0 }
    END { exit !s }' "$STATE"
}
rearmed_pending() { # 0 if a step given back after an outage (rearm) is still to be done
  awk -F, 'NR > 1 && $3 ~ /\// {
      if ($4 == "rearm") { r[$3] = 1; st[$3] = "" }
      else if ($4 == "start") st[$3] = "running"
      else if ($4 ~ /^end:/) st[$3] = substr($4, 5)
    } END { for (s in r) if (st[s] !~ /^(done|breaker|zed|freeze|failed:.*|superseded)$/) f = 1; exit !f }' "$STATE"
}
starts_count() { awk -F, 'NR > 1 && $4 == "start" {n++} END {print n + 0}' "$STATE"; }
reboot_requested_recently() { # 0 if this boot asked for a reboot in the last 15 minutes: it is on its way
  local since
  since="$(date -d '15 minutes ago' '+%Y-%m-%dT%H:%M:%S' 2>/dev/null || date -v-15M '+%Y-%m-%dT%H:%M:%S')"
  awk -F, -v b="$(boot_id)" -v t="$since" 'NR > 1 && $2 == b && $4 == "reboot-for" && $1 >= t {f = 1} END {exit !f}' "$STATE"
}
event_detail() { awk -F, -v s="$1" -v e="$2" 'NR > 1 && $3 == s && $4 == e {d = $5} END {print d}' "$STATE"; }
ran_in_boot() { awk -F, -v b="$1" 'NR > 1 && $2 == b && $4 == "start" {f = 1} END {exit !f}' "$STATE"; }
reboots_last_day() {
  local since
  since="$(date -d '24 hours ago' '+%Y-%m-%dT%H:%M:%S' 2>/dev/null || date -v-24H '+%Y-%m-%dT%H:%M:%S')"
  awk -F, -v t="$since" 'NR > 1 && $4 == "reboot-for" && $1 >= t {n++} END {print n + 0}' "$STATE"
}
terminal() { case "$1" in done | breaker | zed | freeze | failed:* | superseded) return 0 ;; esac; return 1; }
external() { case "$1" in deferred:*) return 0 ;; esac; return 1; }

# ---------------------------------------------------------------- the plan
ITEM_MODEL=() ITEM_KIND=() ITEM_BASE=() ITEM_BATCH=() ITEM_CTX=() ITEM_FALLBACK=()
PLAN_ERRORS=0
read_plan() {
  local line model kind tok n=0
  while IFS= read -r line || [ -n "$line" ]; do
    line="${line%%#*}"
    set -f
    # shellcheck disable=SC2086
    set -- $line
    set +f
    [ $# -gt 0 ] || continue
    model="$1" kind="${2:-}"
    n=$((n + 1))
    case "$kind" in s1 | llm | anchor) ;; *) echo "!! piano, riga $n: tipo '$kind' (s1, llm o anchor)"; PLAN_ERRORS=$((PLAN_ERRORS + 1)) ;; esac
    ITEM_MODEL+=("$model") ITEM_KIND+=("$kind") ITEM_BASE+=("") ITEM_BATCH+=("") ITEM_CTX+=("") ITEM_FALLBACK+=("")
    shift 2 2>/dev/null || shift $#
    for tok in "$@"; do
      case "$tok" in
        base=?*) ITEM_BASE[$((n - 1))]="${tok#base=}" ;;
        num_batch=[0-9]*) ITEM_BATCH[$((n - 1))]="${tok#num_batch=}" ;;
        num_ctx=[0-9]*) ITEM_CTX[$((n - 1))]="${tok#num_ctx=}" ;;
        fallback=?*) ITEM_FALLBACK[$((n - 1))]="${tok#fallback=}" ;;
        *) echo "!! piano, riga $n: opzione '$tok' sconosciuta"; PLAN_ERRORS=$((PLAN_ERRORS + 1)) ;;
      esac
    done
  done <"$PLAN"
  [ "${#ITEM_MODEL[@]}" -gt 0 ] || { echo "!! piano vuoto: $PLAN"; PLAN_ERRORS=$((PLAN_ERRORS + 1)); }
}

item_key() { printf '%02d' "$(($1 + 1))"; }
item_model() { # i -> the tag in use (the fallback once the precision rule switched to it)
  if [ -n "${ITEM_FALLBACK[$1]}" ] && has_event "$(item_key "$1")" fallback; then
    echo "${ITEM_FALLBACK[$1]}"
  else
    echo "${ITEM_MODEL[$1]}"
  fi
}
item_dir() { echo "$(item_key "$1")_$(safe "$(item_model "$1")")"; }
blocks_of() {
  case "${ITEM_KIND[$1]}" in
    anchor) echo "anchor" ;;
    s1) echo "R2 R1 R4 R3" ;;
    llm) echo "R2 R1 R4 R5 R3" ;;
  esac
}
backend_of() { [ "${ITEM_KIND[$1]}" = llm ] && echo llm || echo s1; }

# ---------------------------------------------------------------- checks
version_ge() {
  local IFS=. i x y
  local -a a b
  a=($1)
  b=($2)
  for ((i = 0; i < ${#a[@]} || i < ${#b[@]}; i++)); do
    x="${a[i]:-0}" y="${b[i]:-0}"
    [ "$((10#$x))" -gt "$((10#$y))" ] && return 0
    [ "$((10#$x))" -lt "$((10#$y))" ] && return 1
  done
  return 0
}
ollama_version() {
  local out
  out="$("$OLLAMA" --version 2>&1)" || return 1
  printf '%s' "$out" | grep -qi "could not connect" && return 1
  printf '%s\n' "$out" | grep -oE '[0-9]+(\.[0-9]+)+' | head -n 1 | grep .
}
ollama_ok() { ollama_version >/dev/null; }
free_gb() { df -Pk "$HOME" 2>/dev/null | awk 'NR == 2 {print int($4 / 1048576)}'; }

checks() {
  local ok=0 v
  [ "$(hostname)" = "$EXPECTED_HOST" ] || { echo "!! va lanciato sul robot (hostname $EXPECTED_HOST)"; return 1; }
  [ -f "$PLAN" ] || { echo "!! manca il piano $PLAN"; return 1; }
  read_plan
  [ "$PLAN_ERRORS" = 0 ] || ok=1
  for f in "$MATRIX" "$START" "$ESITO" "$MSP/bench_plan.py"; do [ -f "$f" ] || { echo "!! manca $f"; ok=1; }; done
  [ -x "$PY" ] || { echo "!! manca $PY"; ok=1; }
  if ! v="$(ollama_version)"; then
    echo "!! Ollama non risponde"
    ok=1
  elif ! version_ge "$v" "$MIN_OLLAMA"; then
    echo "!! Ollama $v: serve almeno $MIN_OLLAMA"
    ok=1
  fi
  if [ "$CHECK_EARLYOOM" = 1 ] && ! systemctl show earlyoom -p ExecStart 2>/dev/null | grep -q -- "-s 100 .*component_conta.*python"; then
    echo "!! earlyoom non ha la configurazione della campagna (ZED e runner protetti, solo RAM): lancia campagna_setup.sh"
    ok=1
  fi
  if ! $SUDO -l /usr/sbin/shutdown >/dev/null 2>&1; then
    echo "!! 'sudo -n shutdown' chiede la password: lancia prima campagna_setup.sh"
    ok=1
  fi
  if ! $SUDO -l /usr/bin/systemctl restart ollama >/dev/null 2>&1; then
    echo "!! 'sudo -n systemctl restart ollama' chiede la password: lancia prima campagna_setup.sh"
    ok=1
  fi
  command -v "$CRONTAB" >/dev/null 2>&1 || { echo "!! manca crontab: senza, dopo un riavvio la campagna non riparte"; ok=1; }
  if pgrep -af "[r]osbot_start" 2>/dev/null | grep -v -- "--no-chat" | grep -v -- "--bench" | grep -q .; then
    echo "!! c'è una chat demo aperta (rosbot_start senza --no-chat): chiudila"
    ok=1
  fi
  local gb
  gb="$(free_gb)"
  [ -n "$gb" ] && [ "$gb" -lt "$MIN_FREE_GB" ] && { echo "!! solo $gb GB liberi su disco (ne servono $MIN_FREE_GB)"; ok=1; }
  return $ok
}

# ---------------------------------------------------------------- cron: going on after a reboot
cron_install() {
  { "$CRONTAB" -l 2>/dev/null | grep -vF "$CRON_TAG"
    echo "@reboot sleep 30 && $SELF --after-boot --name $NAME >>$LOG 2>&1 $CRON_TAG"
    echo "*/10 * * * * $SELF --keepalive --name $NAME >>$LOG 2>&1 $CRON_TAG"; } | "$CRONTAB" -
}
cron_remove() { "$CRONTAB" -l 2>/dev/null | grep -vF "$CRON_TAG" | "$CRONTAB" -; }
cron_present() { "$CRONTAB" -l 2>/dev/null | grep -qF "$CRON_TAG"; }

# ---------------------------------------------------------------- the robot
ros_run() { (source "$ROS_ENV" >/dev/null 2>&1; "$@"); }
zed_publishing() { ros_run timeout 8 ros2 topic echo --once "$ZED_TOPIC" >/dev/null 2>&1; }

battery_check() { # 0: fine or unknown; 1: on battery and low
  local out v s
  out="$(ros_run timeout 10 ros2 topic echo --once /battery_state 2>/dev/null)" || return 0
  v="$(printf '%s\n' "$out" | awk '/^voltage:/ {print $2; exit}')"
  s="$(printf '%s\n' "$out" | awk '/^power_supply_status:/ {print $2; exit}')"
  [ -n "$v" ] && [ "$s" = 2 ] && awk -v v="$v" -v m="$BATTERY_MIN_V" 'BEGIN {exit !(v < m)}' && return 1
  return 0
}

snapshot() { # file: memory, biggest processes, temperatures, models in Ollama
  {
    echo "== $(date '+%F %T') boot $(boot_id) uptime $(uptime_s) s"
    free -m 2>/dev/null
    ps -eo pid,rss,comm --sort=-rss 2>/dev/null | head -12
    for z in /sys/class/thermal/thermal_zone*; do [ -f "$z/temp" ] && echo "$(cat "$z/type") $(cat "$z/temp")"; done
    "$OLLAMA" ps 2>&1
  } >>"$1" 2>&1
}

save_journals() { # since dir
  local since="$1" dir="$2"
  $SUDO journalctl -u earlyoom -u ollama --since "$since" --no-pager >"$dir/journal_earlyoom_ollama.log" 2>&1 ||
    journalctl -u earlyoom -u ollama --since "$since" --no-pager >"$dir/journal_earlyoom_ollama.log" 2>&1
  $SUDO journalctl -k --since "$since" --no-pager >"$dir/journal_kernel.log" 2>&1 ||
    journalctl -k --since "$since" --no-pager >"$dir/journal_kernel.log" 2>&1
  local state_dir="${ROSBOT_STATE_DIR:-$HOME/.cache/rosbot}" f
  mkdir -p "$dir/zed_logs"
  for f in "$state_dir"/zed*.log; do
    [ -f "$f" ] && [ "$f" -nt "$dir/.since" ] && cp -p "$f" "$dir/zed_logs/" 2>/dev/null
  done
  return 0
}

do_reboot() { # why -> exits the process if the reboot starts
  say "Riavvio del robot ($1). La campagna riparte da sola dopo l'avvio."
  sync
  if $REBOOT_CMD; then
    exit 0
  fi
  sleep "$REBOOT_WAIT" # shutdown may return an error while the system is already going down (03/12): wait for it
  say "!! riavvio NON riuscito: si va avanti senza"
  record campaign note "reboot failed: $1"
  REBOOT_EACH_MODEL=0
  return 1
}

stop_campaign() { # why: stops for good (cron removed), powers off if asked
  say "STOP della campagna: $1"
  record campaign stopped "$1"
  cron_remove
  "$START" --stop >/dev/null 2>&1
  if [ "$POWEROFF" = 1 ]; then
    say "Spengo il robot."
    $POWEROFF_CMD "campagna: $1" || say "!! spegnimento non riuscito"
  fi
  exit 0
}

reboot_allowed() {
  [ "$(reboots_last_day)" -lt "$MAX_REBOOTS_DAY" ]
}

ensure_ollama() { # returns when Ollama answers: restarts it, reboots, or waits; it never stops the campaign (09/12)
  ollama_ok && return 0
  say "Ollama non risponde: riavvio il servizio."
  record campaign note "ollama down: restart"
  $SUDO systemctl restart ollama >/dev/null 2>&1
  sleep "$OLLAMA_RESTART_WAIT"
  ollama_ok && return 0
  if reboot_allowed; then
    record "$CURRENT_ITEM_KEY" reboot-for "ollama down"
    do_reboot "Ollama non risponde"
  fi
  say "!! Ollama non risponde e i riavvii di oggi sono finiti: riprovo ogni $((OLLAMA_WAIT / 60)) min (--stop per fermare)"
  record campaign ollama-wait "no reboot left for the day"
  until ollama_ok; do
    { [ -f "$STOPFLAG" ] || [ "$STOPPED" = 1 ]; } && { say "Fermata."; exit 0; }
    battery_check || stop_campaign "batteria bassa e non in carica"
    sleep "$OLLAMA_WAIT"
    $SUDO systemctl restart ollama >/dev/null 2>&1
    sleep "$OLLAMA_RESTART_WAIT"
    ollama_ok && break
    if reboot_allowed; then
      record "$CURRENT_ITEM_KEY" reboot-for "ollama down"
      do_reboot "Ollama non risponde"
    fi
  done
  record campaign note "ollama back"
  say "   Ollama risponde di nuovo: si va avanti"
}

wait_for_stack() { # kind -> 0 when the stack (ZED) starts again, 1 if stopped by hand; reboots now and then, never
  # gives up by itself (09/12: before, 6 blocks in a row that did not start stopped the campaign and powered it off).
  # The blocks lost in the outage get their attempts back (rearm, each in a new folder), but only if a try failed
  # here: a stack that starts at once means the blocks did not start for a reason of their own.
  local kind="${1:-llm}" n
  if ! stack_waiting; then
    record campaign stack-wait "kind=$kind"
    say "!! lo stack (ZED) non parte da 6 blocchi di fila: aspetto che torni, riprovo ogni $((STACK_PROBE_WAIT / 60)) min (--stop per fermare)"
  fi
  while :; do
    { [ -f "$STOPFLAG" ] || [ "$STOPPED" = 1 ]; } && return 1
    battery_check || stop_campaign "batteria bassa e non in carica"
    if "$START" --backend "$kind" --bench --no-chat --skip-checks >>"$CAMP_DIR/prove_stack.log" 2>&1; then
      "$START" --stop >/dev/null 2>&1
      if [ "$(probes_failed)" -gt 0 ]; then
        for n in $(norun_scan steps); do
          record "$n" rearm "the stack came back after an outage"
          record "$n" retried-in-pass2 no
        done
        say "   lo stack è tornato: i blocchi non partiti durante il guasto si rifanno"
      else
        say "   lo stack parte: i blocchi non partiti restano come sono (non era un guasto dello stack)"
      fi
      record campaign stack-ok
      return 0
    fi
    "$START" --stop >/dev/null 2>&1
    record campaign stack-probe failed
    n="$(probes_failed)"
    say "   lo stack non parte ancora (prova $n): riprovo tra $((STACK_PROBE_WAIT / 60)) min"
    if [ $((n % STACK_PROBES_PER_REBOOT)) = 0 ] && reboot_allowed; then
      record campaign reboot-for "stack not starting (waiting)"
      do_reboot "lo stack non parte: provo con un riavvio"
    fi
    sleep "$STACK_PROBE_WAIT"
  done
}

wait_after_boot() { # once per process: the robot must be ready before anything runs
  local up waited=0
  up="$(uptime_s)"
  [ "$up" -lt "$BOOT_SETTLE" ] && sleep $((BOOT_SETTLE - up))
  until ollama_ok; do
    [ "$waited" -ge "$BOOT_WAIT_SECONDS" ] && break
    sleep 10
    waited=$((waited + 10))
  done
  ensure_ollama
  waited=0
  while command -v timedatectl >/dev/null 2>&1 &&
    [ "$(timedatectl show -p NTPSynchronized --value 2>/dev/null)" != yes ]; do
    if [ "$waited" -ge "$NTP_WAIT_SECONDS" ]; then
      record campaign note "clock not synchronized after ${NTP_WAIT_SECONDS}s"
      break
    fi
    sleep 10
    waited=$((waited + 10))
  done
  "$START" --stop >/dev/null 2>&1 # a ZED or action server left over: not ours
  snapshot "$CAMP_DIR/avvii.txt"
}

# ---------------------------------------------------------------- one item: clean boot, model, blocks
ensure_fresh_boot() { # i -> 0 go on; does not return when it reboots
  local key b
  [ "$REBOOT_EACH_MODEL" = 1 ] || return 0
  key="$(item_key "$1")"
  b="$(boot_id)"
  has_event "$key" booted-for "$b" && return 0
  if ! ran_in_boot "$b" && [ "$(uptime_s)" -lt "$FRESH_BOOT_SECONDS" ]; then
    record "$key" booted-for "$(item_model "$1")"
    return 0
  fi
  if [ "$(count_event "$key" reboot-for)" -ge "$MAX_REBOOTS_PER_ITEM" ]; then
    record "$key" note "too many reboots for this item: it goes on without a clean boot"
    record "$key" booted-for "no reboot (limit)"
    return 0
  fi
  if ! reboot_allowed; then # 09/12: no longer a stop
    record "$key" note "$MAX_REBOOTS_DAY reboots in 24 hours: it goes on without a clean boot"
    record "$key" booted-for "no reboot (day limit)"
    return 0
  fi
  record "$key" reboot-for "clean state before $(item_model "$1")"
  do_reboot "stato pulito prima di $(item_model "$1")" || { record "$key" booted-for "reboot failed"; return 0; }
}

PREP_LOG=/dev/null
pull_with_retries() { # tag -> 0 if pulled (its output in PREP_LOG; messages on stderr, i.e. in the campaign log)
  local w try=1
  "$OLLAMA" pull "$1" >>"$PREP_LOG" 2>&1 && return 0
  for w in $PULL_WAITS; do
    say "!! download di $1 fallito (tentativo $try): riprovo tra $w s" >&2
    sleep "$w"
    try=$((try + 1))
    "$OLLAMA" pull "$1" >>"$PREP_LOG" 2>&1 && return 0
  done
  say "!! download di $1 fallito $try volte: il modello resta per il giro finale" >&2
  return 1
}

PREP_STATUS=""
prepare_model() { # i -> PREP_STATUS: done | deferred:<why> | failed:<why>
  PREP_STATUS="$(prepare_model_steps "$1" | tail -n 1)"
}
variant_ok() { # file batch ctx: `ollama show` has the parameters of the variant
  { [ -z "$2" ] || grep -qE "num_batch[[:space:]]+$2([[:space:]]|$)" "$1"; } &&
    { [ -z "$3" ] || grep -qE "num_ctx[[:space:]]+$3([[:space:]]|$)" "$1"; }
}
prepare_model_steps() { # i -> the status, on the last line of the output
  local i="$1" model base batch ctx kind want dir file m
  model="$(item_model "$i")"
  base="${ITEM_BASE[$i]}"
  batch="${ITEM_BATCH[$i]}"
  ctx="${ITEM_CTX[$i]}"
  [ "$model" = "${ITEM_FALLBACK[$i]}" ] && base="" batch="" ctx="" # a fallback tag is pulled as it is
  dir="$DATA/$(item_dir "$i")"
  mkdir -p "$dir"
  PREP_LOG="$dir/prepare.log"
  for m in $("$OLLAMA" list 2>/dev/null | awk 'NR > 1 {print $1}'); do # one model installed: the clients want it
    [ "$m" = "$model" ] || "$OLLAMA" rm "$m" >/dev/null 2>&1
  done
  if [ -n "$base" ] && "$OLLAMA" list 2>/dev/null | awk 'NR > 1 {print $1}' | grep -qxF "$model"; then
    "$OLLAMA" show "$model" >"$dir/ollama_show.txt" 2>&1
    variant_ok "$dir/ollama_show.txt" "$batch" "$ctx" || "$OLLAMA" rm "$model" >/dev/null 2>&1 # made with other parameters
  fi
  if ! "$OLLAMA" list 2>/dev/null | awk 'NR > 1 {print $1}' | grep -qxF "$model"; then
    local gb
    gb="$(free_gb)"
    if [ -n "$gb" ] && [ "$gb" -lt "$MIN_FREE_GB" ]; then echo "deferred:disk"; return; fi
    if [ -n "$base" ]; then
      pull_with_retries "$base" || { echo "deferred:download"; return; }
      file="$dir/Modelfile"
      { printf 'FROM %s\n' "$base"
        [ -n "$batch" ] && printf 'PARAMETER num_batch %s\n' "$batch"
        [ -n "$ctx" ] && printf 'PARAMETER num_ctx %s\n' "$ctx"; } >"$file"
      "$OLLAMA" create "$model" -f "$file" >>"$dir/prepare.log" 2>&1 || { echo "deferred:variant"; return; }
      "$OLLAMA" rm "$base" >/dev/null 2>&1
    else
      pull_with_retries "$model" || { echo "deferred:download"; return; }
    fi
  fi
  "$OLLAMA" show "$model" >"$dir/ollama_show.txt" 2>&1
  [ "${ITEM_KIND[$i]}" = llm ] && want=tools || want=decision
  grep -qiw "$want" "$dir/ollama_show.txt" || { echo "failed:capability"; return; }
  if [ -n "$base" ] && ! variant_ok "$dir/ollama_show.txt" "$batch" "$ctx"; then
    echo "failed:variant"
    return
  fi
  echo done
}

block_env() { # i block attempt -> the environment of bench_matrix.sh, one VAR=value per line
  local i="$1" block="$2" kind
  kind="$(backend_of "$i")"
  echo "OUT_DIR=$DATA/$(item_dir "$i")"
  echo "BATCH=${block}_a$3"
  echo "BACKEND=$kind"
  echo "MAX_CONSEC_FAIL=$MAX_CONSEC_FAIL"
  echo "SEND_TO="
  echo "NO_ZED=0"
  if [ "$kind" = llm ]; then
    echo "SELECTION_ONLY=1"
    echo "REQUEST_TIMEOUT=300"
    echo "NUM_CTX=8192"
  else
    echo "SELECTION_ONLY=0"
  fi
  case "$block" in
    R2) echo "REPS=10"; [ "$kind" = s1 ] && echo "DETERMINISM=10" || echo "DETERMINISM=0" ;;
    R1) echo "REPS=2"; echo "DETERMINISM=0" ;;
    R4) [ "$kind" = s1 ] && echo "REPS=3" || echo "REPS=5"; echo "DETERMINISM=0"
      echo "NAME_VARIANT=look_around=get_zed_object_labels" ;;
    R5) echo "REPS=5"; echo "DETERMINISM=0"; echo "SCHEMA_VARIANTS=server,enum" ;;
    anchor) echo "REPS=10"; echo "DETERMINISM=0" ;;
  esac
}
block_args() { # block -> arguments of bench_matrix.sh sweep, one per line
  case "$1" in
    R2) printf '%s\n' --queries "simple medium hard" ;;
    R1) printf '%s\n' --queries "ext" ;;
    R4) printf '%s\n' --queries "tag:t1b_name" --toolsets "L1 all" ;;
    R5) printf '%s\n' --queries "tag:t1b_schema" --toolsets "L1 all" ;;
    anchor) printf '%s\n' --queries "medium id:see_en" ;;
  esac
}

BLOCK_PID=""
run_watched() { # dir progress-glob command... -> exit code of the command; HUNG=1 if the watchdog killed it
  # ZED_WATCH=1: the ZED is sampled every third tick into dir/zed.csv (a ros2 call costs memory: not more often)
  local dir="$1" glob="$2" last now rc tick=0
  shift 2
  HUNG=0
  mkdir -p "$dir"
  touch "$dir/.since"
  set -m
  "$@" &
  BLOCK_PID=$!
  set +m
  last="$(date +%s)"
  : >"$dir/.progress"
  while kill -0 "$BLOCK_PID" 2>/dev/null; do
    sleep "$WATCH_SECONDS"
    if [ -n "$(find "$dir" -type f -name "$glob" -newer "$dir/.progress" 2>/dev/null | head -n 1)" ]; then
      touch "$dir/.progress"
      last="$(date +%s)"
    fi
    tick=$((tick + 1))
    if [ "${ZED_WATCH:-0}" = 1 ] && [ $((tick % 3)) = 1 ]; then
      if zed_publishing; then echo "$(now_iso),publishing" >>"$dir/zed.csv"; else echo "$(now_iso),silent" >>"$dir/zed.csv"; fi
    fi
    now="$(date +%s)"
    if [ $((now - last)) -ge "$WATCHDOG_SECONDS" ]; then
      say "!! nessun progresso da $((now - last)) s: fermo il blocco"
      HUNG=1
      kill -TERM -- "-$BLOCK_PID" 2>/dev/null
      sleep "$KILL_GRACE"
      kill -KILL -- "-$BLOCK_PID" 2>/dev/null
    fi
    [ "$STOPPED" = 1 ] && kill -TERM -- "-$BLOCK_PID" 2>/dev/null
  done
  wait "$BLOCK_PID"
  rc=$?
  BLOCK_PID=""
  return $rc
}

zed_lost_in() { # dir: the ZED published and then stopped, while the block was running (watcher samples)
  [ -f "$1/zed.csv" ] && awk -F, '$2 == "publishing" {p = 1} p && $2 == "silent" {lost = 1} END {exit !lost}' "$1/zed.csv"
}

OUTCOME="" FAIL_SHARE=""
run_block() { # i block attempt -> OUTCOME: ok | breaker | zed | hung | incomplete | no-run ; FAIL_SHARE
  local i="$1" block="$2" attempt="$3" dir rc esito status kind
  kind="$(backend_of "$i")"
  OUTCOME="" FAIL_SHARE=""
  if [ "$block" = R3 ]; then
    dir="$DATA/$(item_dir "$i")/R3_a$attempt"
    mkdir -p "$dir"
    if ! "$START" --backend "$kind" --bench --no-chat --skip-checks >>"$dir/stack.log" 2>&1; then
      "$START" --stop >/dev/null 2>&1
      OUTCOME=no-run
      return
    fi
    local extra=()
    [ "$kind" = llm ] && extra+=(--request-timeout 300)
    ZED_WATCH=1 run_watched "$dir" "*.csv" bash -c 'cd "$1" && shift && exec "$@"' _ "$MSP" "$PY" bench_plan.py \
      --out "$dir" --note "$NAME $(item_dir "$i") R3 a$attempt" --memory-margin-mb 100 \
      --max-consecutive-failures "$MAX_CONSEC_FAIL" "${extra[@]}" >>"$LOG" 2>&1
    rc=$?
    "$START" --stop >/dev/null 2>&1
  else
    local env_args=() bench_args=() line
    while IFS= read -r line; do env_args+=("$line"); done < <(block_env "$i" "$block" "$attempt")
    while IFS= read -r line; do bench_args+=("$line"); done < <(block_args "$block")
    dir="$DATA/$(item_dir "$i")/${block}_a$attempt"
    ZED_WATCH=0 run_watched "$dir" "*.csv" env "${env_args[@]}" bash "$MATRIX" sweep "${bench_args[@]}" \
      --batch "${block}_a$attempt" --yes --no-send >>"$LOG" 2>&1
    rc=$?
  fi
  esito="$("$PY" "$ESITO" "$dir" 2>/dev/null)"
  status="$(printf '%s\n' "$esito" | sed -n 's/^status=//p')"
  FAIL_SHARE="$(printf '%s\n' "$esito" | sed -n 's/^fail_share=//p')"
  printf '%s\n' "$esito" >"$dir/esito.txt"
  [ "$block" = R3 ] && [ "$status" != empty ] && zed_lost_in "$dir" && status=zed
  if [ "$HUNG" = 1 ]; then OUTCOME=hung; return; fi
  case "$status" in
    ok) [ "$rc" = 0 ] && OUTCOME=ok || OUTCOME=incomplete ;;
    breaker | zed | incomplete) OUTCOME="$status" ;;
    *) OUTCOME=no-run ;;
  esac
}

CURRENT_ITEM_KEY=campaign
run_item() { # i pass -> 0 when done with it for this pass
  local i="$1" pass="$2" key block step st attempts tries outcome pstep since streak
  key="$(item_key "$i")"
  CURRENT_ITEM_KEY="$key"
  # anything left to do in this pass?
  local todo=0
  for block in prepare $(blocks_of "$i"); do
    st="$(last_status "$(item_dir "$i")/$block")"
    terminal "$st" && continue
    external "$st" && [ "$pass" = 1 ] && continue
    todo=1
  done
  [ "$todo" = 1 ] || return 0
  ensure_fresh_boot "$i"
  since="$(date '+%Y-%m-%d %H:%M:%S')"
  mkdir -p "$DATA/$(item_dir "$i")"
  touch "$DATA/$(item_dir "$i")/.since"
  snapshot "$DATA/$(item_dir "$i")/stato_robot.txt"

  pstep="$(item_dir "$i")/prepare"
  st="$(last_status "$pstep")"
  if ! terminal "$st"; then
    if external "$st" && [ "$pass" = 1 ]; then return 0; fi
    say "== $(item_model "$i") (${ITEM_KIND[$i]}): preparo il modello"
    record "$pstep" start
    prepare_model "$i"
    st="$PREP_STATUS"
    if external "$st" && [ "$pass" = 2 ]; then st="failed:${st#deferred:}"; fi
    record "$pstep" "end:$st"
    say "   modello: $st"
  fi
  [ "$st" = done ] || return 0
  if [ "$(count_event "$key" unplanned-reboot)" -ge "$MAX_FREEZES" ]; then
    say "   $(item_model "$i") ha bloccato il robot $MAX_FREEZES volte: i suoi blocchi rimasti non si fanno (risultato: freeze)"
    for block in $(blocks_of "$i"); do
      st="$(last_status "$(item_dir "$i")/$block")"
      terminal "$st" || record "$(item_dir "$i")/$block" end:freeze "the robot froze $MAX_FREEZES times with this model"
    done
    save_journals "$since" "$DATA/$(item_dir "$i")"
    return 0
  fi
  # prepared earlier (another session, the first round) but another model came since: the blocks must not run on it
  if ! "$OLLAMA" list 2>/dev/null | awk 'NR > 1 {print $1}' | grep -qxF "$(item_model "$i")"; then
    say "   $(item_model "$i") non è installato (è passato un altro modello): lo preparo di nuovo"
    prepare_model "$i"
    record "$pstep" note "prepared again: $PREP_STATUS"
    [ "$PREP_STATUS" = done ] || return 0
  fi

  for block in $(blocks_of "$i"); do
    step="$(item_dir "$i")/$block"
    while :; do
      [ -f "$STOPFLAG" ] || [ "$STOPPED" = 1 ] && return 1
      st="$(last_status "$step")"
      terminal "$st" && break
      if external "$st"; then
        [ "$pass" = 1 ] && break
        [ "$(event_detail "$step" retried-in-pass2)" = yes ] && { record "$step" "end:failed:${st#deferred:}"; break; }
        record "$step" retried-in-pass2 yes
      else
        if [ "$(tries_of "$step")" -ge "$MAX_ATTEMPTS" ]; then
          record "$step" "end:$([ "$pass" = 1 ] && echo deferred || echo failed):attempts"
          continue
        fi
      fi
      battery_check || stop_campaign "batteria bassa e non in carica"
      ensure_ollama
      attempts="$(($(attempts_of "$step") + 1))"
      say "-- $(item_model "$i") $block (tentativo $attempts)"
      record "$step" start "attempt $attempts"
      run_block "$i" "$block" "$attempts"
      outcome="$OUTCOME"
      tries="$(tries_of "$step")" # this attempt included
      [ "$STOPPED" = 1 ] && return 1
      say "   esito: $outcome (richieste fallite: ${FAIL_SHARE:-?})"
      case "$outcome" in
        ok) record "$step" end:done "fail_share=$FAIL_SHARE" ;;
        breaker) record "$step" end:breaker "fail_share=$FAIL_SHARE" ;;
        zed)
          if [ "$tries" -lt 2 ]; then record "$step" end:retry:zed; else record "$step" end:zed "zed lost twice"; fi
          ;;
        hung | incomplete)
          if [ "$tries" -lt 2 ]; then
            record "$step" "end:retry:$outcome"
          elif [ "$pass" = 1 ]; then
            record "$step" "end:deferred:$outcome"
          else
            record "$step" "end:failed:$outcome"
          fi
          "$START" --stop >/dev/null 2>&1
          ;;
        *)
          if [ "$tries" -lt 2 ]; then
            record "$step" end:retry:no-run
          elif [ "$pass" = 1 ]; then
            record "$step" end:deferred:no-run
          else
            record "$step" end:failed:no-run
          fi
          say "!! il blocco non è partito (ZED o stack): stop di tutto, riavvio di Ollama, $STACK_RESET_WAIT s"
          "$START" --stop >/dev/null 2>&1
          $SUDO systemctl restart ollama >/dev/null 2>&1
          sleep "$STACK_RESET_WAIT"
          streak="$(norun_streak)" # this block included
          say "   blocchi di fila non partiti: $streak (riavvio al 3°, attesa dello stack al 6°)"
          if [ "$streak" -ge 6 ]; then
            wait_for_stack "$(backend_of "$i")" || return 1
          elif [ "$streak" -eq 3 ] && reboot_allowed && [ "$(count_event "$key" reboot-for)" -lt "$MAX_REBOOTS_PER_ITEM" ]; then
            record "$key" reboot-for "stack not starting"
            do_reboot "lo stack non parte da 3 blocchi"
          fi
          ;;
      esac
    done
    # precision rule, right after R2 of a model that has a fallback tag
    if [ "$block" = R2 ] && [ -n "${ITEM_FALLBACK[$i]}" ] && [ "$(item_model "$i")" = "${ITEM_MODEL[$i]}" ]; then
      local share
      st="$(last_status "$step")"
      share="$(sed -n 's/^fail_share=//p' "$DATA/$(item_dir "$i")/R2_a$(attempts_of "$step")/esito.txt" 2>/dev/null)"
      if [ "$st" = breaker ] || { [ "$st" = done ] && awk -v f="${share:-0}" -v m="$FALLBACK_SHARE" 'BEGIN {exit !(f > m)}'; }; then
        say "   regola della precisione: ${ITEM_MODEL[$i]} non regge ($st, fallite ${share:-?}): passo a ${ITEM_FALLBACK[$i]}"
        record "$key" fallback "${ITEM_FALLBACK[$i]}"
        run_item "$i" "$pass"
        return $?
      fi
    fi
  done
  save_journals "$since" "$DATA/$(item_dir "$i")"
  return 0
}

# ---------------------------------------------------------------- the campaign process
STOPPED=0
note_unplanned_reboot() { # the last event before this boot was a block starting: the robot rebooted by itself
  local last t b step event
  last="$(tail -n 1 "$STATE")"
  IFS=, read -r t b step event _ <<<"$last"
  [ "$event" = start ] && [ -n "$b" ] && [ "$b" != "$(boot_id)" ] || return 0
  case "$step" in [0-9][0-9]_*/*) ;; *) return 0 ;; esac
  say "!! il robot si è riavviato da solo durante $step (bloccato, poi il watchdog?)"
  record "${step%%_*}" unplanned-reboot "$step"
}

child() {
  local other
  other="$(running_pid)" && [ "$other" != "$$" ] && exit 0 # one campaign process per boot
  echo "$$ $(boot_id)" >"$PIDFILE"
  trap 'STOPPED=1; [ -n "$BLOCK_PID" ] && kill -TERM -- "-$BLOCK_PID" 2>/dev/null' TERM INT HUP
  load_options
  read_plan
  [ "$PLAN_ERRORS" = 0 ] || stop_campaign "il piano ha errori"
  say "Campagna $NAME: processo $$, boot $(boot_id), $([ "$REBOOT_EACH_MODEL" = 1 ] && echo "riavvio prima di ogni modello" || echo "senza riavvii")"
  note_unplanned_reboot
  record campaign process "pid $$"
  wait_after_boot
  if stack_waiting; then # the wait for the stack goes on after a reboot
    wait_for_stack "$(event_detail campaign stack-wait | sed -n 's/^kind=//p')" || { say "Fermata."; exit 0; }
  fi
  local pass=1 i before
  has_event campaign pass2 && pass=2
  while :; do
    before="$(starts_count)"
    for ((i = 0; i < ${#ITEM_MODEL[@]}; i++)); do
      [ -f "$STOPFLAG" ] && { say "Fermata (file STOP)."; exit 0; }
      run_item "$i" "$pass" || { say "Fermata."; exit 0; }
    done
    if [ "$pass" = 1 ]; then
      record campaign pass2 "final round: steps skipped for external reasons"
      say "== Giro finale: i passi saltati per cause esterne"
      pass=2
      continue
    fi
    # blocks given back after an outage, of models already passed in this round: once more, while something runs
    rearmed_pending && [ "$(starts_count)" -gt "$before" ] || break
    record campaign note "one more final round: blocks given back after the stack came back"
    say "== Ancora un giro finale: i blocchi rifatti dopo il ritorno dello stack"
  done
  record campaign finished
  cron_remove
  "$START" --stop >/dev/null 2>&1
  say "Campagna finita. Stato: $STATE"
  if [ "$POWEROFF" = 1 ]; then
    $POWEROFF_CMD "campagna finita" || say "!! spegnimento non riuscito"
  fi
  rm -f "$PIDFILE"
}

spawn() { # the campaign process, in its own session, immune to the end of ssh
  if command -v setsid >/dev/null 2>&1; then
    setsid nohup bash "$SELF" --child --name "$NAME" >>"$LOG" 2>&1 </dev/null &
  else
    nohup bash "$SELF" --child --name "$NAME" >>"$LOG" 2>&1 </dev/null &
  fi
  echo $!
}

running_pid() { # the campaign process of THIS boot, if alive (a pid of an earlier boot may now be another process)
  local p b
  [ -f "$PIDFILE" ] || return 1
  read -r p b <"$PIDFILE" || return 1
  [ -n "$p" ] && [ "$b" = "$(boot_id)" ] && kill -0 "$p" 2>/dev/null || return 1
  # a pid of this boot reused by another program: not the campaign (where /proc tells; --keepalive relies on it)
  if [ -r "/proc/$p/cmdline" ] && ! tr '\0' ' ' <"/proc/$p/cmdline" | grep -q "campagna"; then return 1; fi
  echo "$p"
}

status() {
  read_plan >/dev/null
  local i block st line pid
  pid="$(running_pid)"
  echo "Campagna $NAME: $([ -n "$pid" ] && echo "in corso (pid $pid)" || echo "ferma")$([ -f "$STOPFLAG" ] && echo ", fermata con --stop")$(cron_present && echo ", riparte dopo un riavvio")"
  stack_waiting && echo "In attesa dello stack (ZED): $(probes_failed) prove fallite finora, una ogni $((STACK_PROBE_WAIT / 60)) min"
  for ((i = 0; i < ${#ITEM_MODEL[@]}; i++)); do
    line="$(printf '%-4s %-30s %-6s' "$(item_key "$i")" "$(item_model "$i")" "${ITEM_KIND[$i]}")"
    for block in prepare $(blocks_of "$i"); do
      st="$(last_status "$(item_dir "$i")/$block")"
      line="$line $block=${st:--}"
    done
    echo "$line"
  done
  echo "Ultime righe di $LOG:"
  tail -n 5 "$LOG" 2>/dev/null | sed 's/^/   /'
}

case "$MODE" in
  status)
    status
    exit 0
    ;;
  stop)
    touch "$STOPFLAG"
    cron_remove
    if pid="$(running_pid)"; then
      kill -TERM -- "-$pid" 2>/dev/null || kill -TERM "$pid" 2>/dev/null
      say "Campagna fermata (pid $pid). Il blocco in corso sarà rifatto da capo. Per ripartire: $SELF --resume"
    else
      say "La campagna non era in corso. Per ripartire: $SELF --resume"
    fi
    "$START" --stop >/dev/null 2>&1
    exit 0
    ;;
  after-boot | keepalive)
    load_options
    if [ -f "$STOPFLAG" ] || has_event campaign finished || stopped_for_good; then
      cron_remove
      exit 0
    fi
    [ -n "$(running_pid)" ] && exit 0
    if [ "$MODE" = keepalive ]; then # every 10 min: the process died (not a reboot on its way, not a young boot)
      [ "$(uptime_s)" -lt "$KEEPALIVE_MIN_UPTIME" ] && exit 0
      reboot_requested_recently && exit 0
      say "!! il processo della campagna non c'era più: lo faccio ripartire (--keepalive)"
      record campaign note "keepalive: the campaign process was not running: started again"
    fi
    pid="$(spawn)"
    exit 0
    ;;
  child)
    child
    exit 0
    ;;
esac

# start or resume
if [ -n "$(running_pid)" ]; then
  echo "!! la campagna è già in corso (pid $(running_pid)): $SELF --status"
  exit 1
fi
if ! checks; then
  echo "Controlli NON superati: la campagna non parte."
  [ "$DRY" = 1 ] && exit 0
  exit 1
fi
if [ "$DRY" = 1 ]; then
  echo "Controlli superati. Piano ($PLAN):"
  for ((i = 0; i < ${#ITEM_MODEL[@]}; i++)); do
    extra=""
    [ -n "${ITEM_BASE[$i]}" ] && extra="$extra variante di ${ITEM_BASE[$i]} (num_batch ${ITEM_BATCH[$i]:--}, num_ctx ${ITEM_CTX[$i]:--})"
    [ -n "${ITEM_FALLBACK[$i]}" ] && extra="$extra ripiego ${ITEM_FALLBACK[$i]}"
    printf '  %s %-28s %-6s blocchi: %s%s\n' "$(item_key "$i")" "${ITEM_MODEL[$i]}" "${ITEM_KIND[$i]}" "$(blocks_of "$i")" "$extra"
  done
  echo "Dati in $DATA; stato in $STATE. Riavvio prima di ogni modello: $([ "$REBOOT_EACH_MODEL" = 1 ] && echo sì || echo no)."
  exit 0
fi
[ "$MODE" = resume ] && rm -f "$STOPFLAG"
[ -f "$STOPFLAG" ] && { echo "!! la campagna era stata fermata: usa --resume"; exit 1; }
save_options
if stack_waiting; then # started by hand during a wait for the stack: the blocks lost in the outage are done again
  for s in $(norun_scan steps); do
    record "$s" rearm "started by hand during a wait for the stack"
    record "$s" retried-in-pass2 no
  done
fi
record campaign manual-start "$MODE" # the count of blocks that did not start begins again (norun_streak)
cron_install
pid="$(spawn)"
sleep 2
if ! kill -0 "$pid" 2>/dev/null && ! has_event campaign finished; then
  echo "!! il processo della campagna è morto subito: guarda $LOG"
  tail -20 "$LOG"
  cron_remove
  exit 1
fi
say "Campagna partita (pid e gruppo $pid). Puoi chiudere ssh: dopo ogni riavvio riparte da sola."
say "Seguirla: tail -f $LOG     Stato: $SELF --status"
say "Fermarla: $SELF --stop     Ripartire: $SELF --resume"
