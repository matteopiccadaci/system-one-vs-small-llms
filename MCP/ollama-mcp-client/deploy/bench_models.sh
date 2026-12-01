#!/usr/bin/env bash
# Benchmark several models one after the other, without you at the robot. For every model of the plan:
#   1. every model installed in Ollama is stopped and removed (the clients accept ONE installed model only);
#   2. the model of the plan is pulled (nothing is removed or downloaded if it is already the only one installed);
#   3. bench_matrix.sh runs the tests of that line on it, in a batch of its own: <name>_<model>;
#   4. the outcome goes in ~/benchmarks/<name>.models.csv, and the next model starts whatever happened.
# bench_matrix.sh does the rest: System One or LLM is detected, the ZED is started once per model, the results
# are sent to the computer at the end of each model when SEND_TO is set (so a model finished on Saturday is already
# on the computer on Sunday).
#
# The plan: one line per model,   MODEL  [TESTS]  [VAR=value ...]
#   MODEL   the tag to pull, exactly as in Benchmark/app.md (tev1:4b-q4_K_M, qwen3.5:2b-q8_0, hf.co/user/repo:Q4_K_M)
#   TESTS   comma separated: simple medium hard ext legacy, tag:<tag>, id:<id> (default: simple,medium,hard,ext)
#   VAR=v   environment of bench_matrix.sh for that model only (REPS=5 DELAY=1 NUM_CTX=4096 NO_ZED=1 ...; no spaces)
#   Empty lines and what follows a # are ignored. A model can have several lines (put them one after the other:
#   it is downloaded once), e.g. to give ext a lower DELAY than simple: the VAR=value of a line apply to its tests.
#
# Plan from a file, from the command line or from the keyboard:
#   bench_models.sh plan.txt
#   bench_models.sh -m "d1:3b simple,medium" -m "tev1:4b-q4_K_M simple,medium,hard,ext DELAY=1"
#   bench_models.sh - <<'EOF'
#   d1:3b             simple,medium,hard,ext
#   tev1:4b-q4_K_M    simple,medium,hard,ext
#   qwen3.5:2b-q8_0   simple,medium       NUM_CTX=8192
#   EOF
#
# Options:
#   -f, --file FILE      a plan file (- = the standard input); a bare argument is taken as a plan file too
#   -m, --model "LINE"   one line of the plan (can be repeated)
#   --name NAME          name of the plan (default: weekend-date-time). Give the same name to continue a plan
#   --detach             go on in the background, immune to the end of the ssh connection (log: ~/benchmarks/<name>.log)
#   --dry-run            show what would be removed, downloaded and run, and change nothing
#   -y, --yes            do not ask for confirmation (it is deleting models: without a terminal this is required)
#   --poweroff           power the robot off when the plan is over (all the models done, or failed: they are in the
#                        status file), POWEROFF_MINUTES (2) after the last line. Not when you stop the plan yourself.
#                        It needs a shutdown that does not ask for a password (sudo -n shutdown): the script checks
#                        it before it starts and refuses if it would not work, so the robot is not left on by surprise.
#                        To change your mind in the 2 minutes: sudo shutdown -c
#   -- ARGS...           the rest goes to bench_matrix.sh sweep (e.g. -- --toolsets "L1 all")
#
# If the plan stops (power cut, ssh lost without --detach, Ctrl-C): run the same command with the same --name.
# The models that are done are skipped (nothing is removed or downloaded for them), a model that was interrupted
# or failed is tried again, and bench_matrix.sh resumes the runs it left half done. At the end the last model of
# the plan stays installed.
#
# Environment: PULL_RETRIES (3) and PULL_WAIT (60 s) for a download that fails, RUN_RETRIES (1) and RETRY_WAIT
# (30 s) for a model that does not complete, POWEROFF_MINUTES, DEFAULT_TESTS, OUT_DIR, OLLAMA, MATRIX; and everything that
# bench_matrix.sh reads (REPS, DELAY, SEND_TO, ...), which applies to every model unless its line says otherwise.

HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
SELF="${BASH_SOURCE[0]}"
MATRIX="${MATRIX:-$HERE/bench_matrix.sh}"
OLLAMA="${OLLAMA:-ollama}"
OUT_DIR="${OUT_DIR:-$HOME/benchmarks}"
PULL_RETRIES="${PULL_RETRIES:-3}"
PULL_WAIT="${PULL_WAIT:-60}"
RUN_RETRIES="${RUN_RETRIES:-1}"
RETRY_WAIT="${RETRY_WAIT:-30}"
DEFAULT_TESTS="${DEFAULT_TESTS:-simple,medium,hard,ext}"
POWEROFF_MINUTES="${POWEROFF_MINUTES:-2}"
POWEROFF_CMD="${POWEROFF_CMD:-sudo -n shutdown -h}" # called as: $POWEROFF_CMD +MINUTES "message"
POWEROFF_CHECK="${POWEROFF_CHECK:-sudo -n -l shutdown}" # succeeds if the command above can run without a password

say() { printf '[models] %s\n' "$*"; }
warn() { printf '[models] WARNING: %s\n' "$*" >&2; }
die() { printf '[models] ERROR: %s\n' "$*" >&2; exit 2; }
usage() { awk 'NR==1 {next} /^#/ {sub(/^# ?/, ""); print; next} {exit}' "$SELF"; }
now() { date +%Y-%m-%dT%H:%M:%S; }
safe_name() { printf '%s' "$1" | tr -c 'A-Za-z0-9._\n-' '-'; }
norm() { # the name Ollama lists: lower case, with a tag
  case "$1" in
    *:*) printf '%s' "$1" | tr '[:upper:]' '[:lower:]' ;;
    *) printf '%s:latest' "$1" | tr '[:upper:]' '[:lower:]' ;;
  esac
}

# --------------------------------------------------------------------------------------
# The plan
# --------------------------------------------------------------------------------------
PLAN_MODEL=()
PLAN_KEY=() # the model, or model#2, model#3 for its later lines: what the status file is keyed by
PLAN_TESTS=()
PLAN_VARS=()
PLAN_ERRORS=0

plan_error() { printf '[models] ERROR: %s\n' "$*" >&2; PLAN_ERRORS=$((PLAN_ERRORS + 1)); }

add_line() { # one line of the plan
  local text="$1" line model tests="" vars="" tok name t i
  line="${text%%#*}"
  set -f
  set -- $line
  set +f
  [ $# -gt 0 ] || return 0
  model="$1"
  shift
  case "$model" in
    *[!A-Za-z0-9._:/@+-]*) plan_error "'$model' is not a model tag (line: $text)"; return 0 ;;
  esac
  for tok in "$@"; do
    case "$tok" in
      *=*)
        name="${tok%%=*}"
        case "$name" in
          "" | [0-9]* | *[!A-Za-z0-9_]*) plan_error "'$tok' is not VAR=value (line: $text)"; return 0 ;;
          BATCH | OUT_DIR) plan_error "$name cannot be set per model: the script chooses it (line: $text)"; return 0 ;;
        esac
        vars="$vars $tok"
        ;;
      *)
        [ -z "$tests" ] || { plan_error "two lists of tests ('$tests' and '$tok'): separate them with commas, no spaces (line: $text)"; return 0; }
        tests="$tok"
        ;;
    esac
  done
  [ -n "$tests" ] || tests="$DEFAULT_TESTS"
  local oldifs="$IFS"
  IFS=,
  set -f
  set -- $tests
  set +f
  IFS="$oldifs"
  for t in "$@"; do
    case "$t" in
      simple | medium | hard | legacy | ext) ;;
      tag:?* | id:?*) ;;
      *) plan_error "unknown test '$t' for $model (use simple, medium, hard, ext, legacy, tag:<tag> or id:<id>)"; return 0 ;;
    esac
  done
  local times=1
  for ((i = 0; i < ${#PLAN_MODEL[@]}; i++)); do
    [ "$(norm "${PLAN_MODEL[$i]}")" = "$(norm "$model")" ] && times=$((times + 1))
  done
  PLAN_KEY+=("$model$([ "$times" -gt 1 ] && echo "#$times")")
  if [ "$times" -gt 1 ]; then
    # the determinism of the model was checked by its first line: do not repeat it unless the line asks for it
    case " $vars " in *" DETERMINISM="*) ;; *) vars="$vars DETERMINISM=0" ;; esac
  fi
  PLAN_MODEL+=("$model")
  PLAN_TESTS+=("$tests")
  PLAN_VARS+=("${vars# }")
}

read_plan() { # the plan on the standard input
  local text
  while IFS= read -r text || [ -n "$text" ]; do add_line "$text"; done
}

# --------------------------------------------------------------------------------------
# Command line
# --------------------------------------------------------------------------------------
NAME=""
FILES=()
INLINE=()
EXTRA=()
ASSUME_YES=0
DRY_RUN=0
DETACH=0
POWEROFF=0
while [ $# -gt 0 ]; do
  case "$1" in
    -f | --file) [ $# -ge 2 ] || die "$1 needs a file"; FILES+=("$2"); shift ;;
    -m | --model) [ $# -ge 2 ] || die "$1 needs a line of the plan"; INLINE+=("$2"); shift ;;
    --name) NAME="${2:-}"; shift ;;
    --detach) DETACH=1 ;;
    --dry-run) DRY_RUN=1 ;;
    -y | --yes) ASSUME_YES=1 ;;
    --poweroff) POWEROFF=1 ;;
    -h | --help) usage; exit 0 ;;
    --) shift; EXTRA=("$@"); break ;;
    -) FILES+=("-") ;;
    -*) die "unknown option '$1' (see --help)" ;;
    *) FILES+=("$1") ;;
  esac
  shift
done

[ "$(( ${#FILES[@]} + ${#INLINE[@]} ))" -gt 0 ] || { usage; exit 2; }

for f in "${FILES[@]}"; do
  if [ "$f" = "-" ]; then
    read_plan
  elif [ -f "$f" ]; then
    read_plan <"$f"
  else
    die "cannot find the plan file '$f'."
  fi
done
for text in "${INLINE[@]}"; do add_line "$text"; done
[ "$PLAN_ERRORS" = 0 ] || die "the plan has $PLAN_ERRORS error(s): nothing was touched."
[ "${#PLAN_MODEL[@]}" -gt 0 ] || die "the plan is empty."
N="${#PLAN_MODEL[@]}"

[ -n "$NAME" ] || NAME="weekend-$(date +%Y%m%d-%H%M%S)"
[ "$(safe_name "$NAME")" = "$NAME" ] || die "the name '$NAME' may only have letters, digits, dots, dashes and underscores."
[ -f "$MATRIX" ] || die "cannot find bench_matrix.sh ($MATRIX)."
PLAN_COPY="$OUT_DIR/$NAME.plan"
STATUS_FILE="$OUT_DIR/$NAME.models.csv"
LOG_FILE="$OUT_DIR/$NAME.log"

batch_of() { printf '%s_%s' "$NAME" "$(safe_name "$1")"; }
tests_of() { printf '%s' "$1" | tr , ' '; }

# --------------------------------------------------------------------------------------
# Ollama
# --------------------------------------------------------------------------------------
INSTALLED=""
INSTALLED_ERR=""
list_installed() { # sets INSTALLED (one name per line); fails if Ollama does not answer
  local out
  if ! out="$("$OLLAMA" list 2>&1)"; then
    INSTALLED_ERR="$out"
    return 1
  fi
  INSTALLED="$(printf '%s\n' "$out" | awk 'NR > 1 && NF > 0 {print $1}')"
}

CHANGE_STATUS=""
CHANGE_ERROR=""
change_model() { # model: afterwards it is the only one installed; on failure sets CHANGE_STATUS and CHANGE_ERROR
  local want name have=0 try=0
  want="$(norm "$1")"
  if ! list_installed; then
    CHANGE_STATUS=ollama-error
    CHANGE_ERROR="ollama list: $(printf '%s' "$INSTALLED_ERR" | head -n 1)"
    return 1
  fi
  for name in $INSTALLED; do
    if [ "$(norm "$name")" = "$want" ]; then
      have=1
      continue
    fi
    say "removing $name from Ollama"
    "$OLLAMA" stop "$name" >/dev/null 2>&1
    if ! "$OLLAMA" rm "$name"; then
      CHANGE_STATUS=rm-failed
      CHANGE_ERROR="could not remove $name"
      return 1
    fi
  done
  if [ "$have" = 1 ]; then
    say "$1 is already installed: nothing to download."
  else
    while :; do
      try=$((try + 1))
      say "downloading $1 (attempt $try of $PULL_RETRIES)"
      "$OLLAMA" pull "$1" && break
      if [ "$try" -ge "$PULL_RETRIES" ]; then
        CHANGE_STATUS=pull-failed
        CHANGE_ERROR="ollama pull $1 failed $try time(s)"
        return 1
      fi
      warn "the download of $1 failed: trying again in ${PULL_WAIT}s (a started download goes on from where it stopped)."
      sleep "$PULL_WAIT"
    done
  fi
  if ! list_installed || [ "$(printf '%s\n' "$INSTALLED" | awk 'NF {print tolower($1)}')" != "$want" ]; then
    CHANGE_STATUS=unexpected
    CHANGE_ERROR="after the change Ollama lists: $(printf '%s' "$INSTALLED" | tr '\n' ' ')(expected only $want)"
    return 1
  fi
}

# --------------------------------------------------------------------------------------
# Status file
# --------------------------------------------------------------------------------------
record() { # model status exit batch started detail
  printf '%s,%s,%s,%s,%s,%s,%s\n' "$1" "$2" "$3" "$4" "$5" "$(now)" "$6" >>"$STATUS_FILE"
}

last_status() { # model -> its latest status in this plan ("" if none)
  [ -f "$STATUS_FILE" ] && awk -F, -v m="$1" '$1 == m {s = $2} END {print s}' "$STATUS_FILE"
}

last_field() { # model column -> that column of its latest line
  [ -f "$STATUS_FILE" ] && awk -F, -v m="$1" -v c="$2" '$1 == m {s = $c} END {print s}' "$STATUS_FILE"
}

# --------------------------------------------------------------------------------------
# Summary, confirmation, background
# --------------------------------------------------------------------------------------
summary() {
  local i
  say "Plan: $NAME   ($N model(s), one at a time)"
  say "status file: $STATUS_FILE   plan copy: $PLAN_COPY"
  printf '\n%-3s %-32s %-28s %s\n' "#" "model" "tests" "batch / environment"
  for i in "${!PLAN_MODEL[@]}"; do
    printf '%-3s %-32s %-28s %s %s\n' "$((i + 1))" "${PLAN_MODEL[$i]}" "${PLAN_TESTS[$i]}" "$(batch_of "${PLAN_MODEL[$i]}")" "${PLAN_VARS[$i]}"
  done
  printf '\n'
  if list_installed; then
    if [ -n "$INSTALLED" ]; then
      say "Installed in Ollama now: $(printf '%s' "$INSTALLED" | tr '\n' ' ')"
      say "Whatever is not the model being tested is REMOVED (ollama rm) before each model: what is not in the plan is not downloaded again."
    else
      say "No model is installed in Ollama now."
    fi
  else
    warn "Ollama does not answer ($(printf '%s' "$INSTALLED_ERR" | head -n 1)): the first model will fail until it does."
  fi
  say "results: $([ -n "$SEND_TO" ] && echo "sent to $SEND_TO after every model" || echo "stay on the robot (SEND_TO is not set)")"
  say "at the end: $([ "$POWEROFF" = 1 ] && echo "the robot POWERS OFF ${POWEROFF_MINUTES} min after the last model" || echo "the robot stays on")"
  [ "${#EXTRA[@]}" -gt 0 ] && say "extra options for bench_matrix.sh sweep: ${EXTRA[*]}"
}

poweroff_works() {
  # a password typed a few minutes ago is still remembered by sudo and would make the check pass for nothing
  [ "${POWEROFF_CMD%% *}" = sudo ] && sudo -k >/dev/null 2>&1
  $POWEROFF_CHECK >/dev/null 2>&1
}
POWEROFF_PROBLEM="--poweroff needs a shutdown that does not ask for a password ('$POWEROFF_CHECK' fails here): the robot would stay on at the end. Allow it with visudo (husarion ALL=(ALL) NOPASSWD: /usr/sbin/shutdown) or drop --poweroff."

if [ "$DRY_RUN" = 1 ]; then
  summary
  if [ "$POWEROFF" = 1 ]; then
    if poweroff_works; then
      say "Power off at the end: the check ('$POWEROFF_CHECK') passes, it would work."
    else
      warn "$POWEROFF_PROBLEM A real run would refuse to start."
    fi
  fi
  say "Dry run: nothing was removed, downloaded or run. For each model the command would be:"
  for i in "${!PLAN_MODEL[@]}"; do
    printf '  %s bash "%s" sweep --queries "%s" --batch %s --yes %s\n' "${PLAN_VARS[$i]}" "$MATRIX" "$(tests_of "${PLAN_TESTS[$i]}")" "$(batch_of "${PLAN_MODEL[$i]}")" "${EXTRA[*]}"
  done
  exit 0
fi

summary
if [ "$POWEROFF" = 1 ] && ! poweroff_works; then
  die "$POWEROFF_PROBLEM"
fi
if [ "$ASSUME_YES" = 0 ]; then
  if (: </dev/tty) 2>/dev/null; then
    printf '[models] Start? [y/N] '
    read -r answer </dev/tty
    case "$answer" in y | Y | yes | s | S | si | sì) ;; *) say "Not started."; exit 0 ;; esac
  else
    die "this deletes models and there is no terminal to ask: add --yes."
  fi
fi

mkdir -p "$OUT_DIR" || die "cannot create $OUT_DIR"
if [ ! -f "$STATUS_FILE" ]; then
  echo "model,status,exit_code,batch,started_at,ended_at,detail" >"$STATUS_FILE"
fi
{
  for i in "${!PLAN_MODEL[@]}"; do echo "${PLAN_MODEL[$i]} ${PLAN_TESTS[$i]} ${PLAN_VARS[$i]}"; done
} >"$PLAN_COPY.new" && mv "$PLAN_COPY.new" "$PLAN_COPY"

if [ "$DETACH" = 1 ]; then
  command -v nohup >/dev/null 2>&1 || die "nohup is not available: use tmux, or run without --detach."
  # In a session of its own (setsid), so that one kill of the group stops the script and everything it started.
  child_args=(-f "$PLAN_COPY" --name "$NAME" --yes)
  [ "$POWEROFF" = 1 ] && child_args+=(--poweroff)
  if command -v setsid >/dev/null 2>&1; then
    nohup setsid "$BASH" "$SELF" "${child_args[@]}" -- "${EXTRA[@]}" >"$LOG_FILE" 2>&1 </dev/null &
    stop_cmd="kill -TERM -- -$!"
  else
    nohup "$BASH" "$SELF" "${child_args[@]}" -- "${EXTRA[@]}" >"$LOG_FILE" 2>&1 </dev/null &
    stop_cmd="kill $!"
  fi
  child_pid=$!
  # The first instants are the delicate ones: until nohup has taken effect a hangup kills the process, and then the
  # plan would be dead while you walk away. Wait a moment and say so if it is not alive.
  sleep 1
  if ! kill -0 "$child_pid" 2>/dev/null && ! grep -q "Finished plan" "$LOG_FILE" 2>/dev/null; then
    die "the background process ended at once without running the plan. Its log ($LOG_FILE): $(tail -n 3 "$LOG_FILE" 2>/dev/null | tr '\n' ' ')"
  fi
  say "Going on in the background (pid $child_pid), the end of the ssh connection does not stop it."
  say "  watch:     tail -f $LOG_FILE"
  say "  progress:  cat $STATUS_FILE"
  say "  stop:      $stop_cmd      (it stops the benchmark and the ZED; the same command with --name $NAME continues)"
  [ "$POWEROFF" = 1 ] && say "  at the end the robot powers off ${POWEROFF_MINUTES} min after the last model (not if you stop it with the command above)."
  exit 0
fi

# --------------------------------------------------------------------------------------
# Running
# --------------------------------------------------------------------------------------
CURRENT=""
CURRENT_BATCH=""
CURRENT_STARTED=""
FAILED=0

# Ctrl-C (or the kill of the whole group) reaches bench_matrix.sh too, which stops and saves the run; this runs when
# it is over.
on_signal() {
  echo
  warn "interrupted: stopping."
  [ -n "$CURRENT" ] && record "$CURRENT" interrupted 130 "$CURRENT_BATCH" "$CURRENT_STARTED" "stopped by a signal"
  say "Run the same command with --name $NAME to continue."
  exit 130
}
trap on_signal INT TERM HUP

run_matrix() { # batch tests vars -> the exit code of bench_matrix.sh
  local pairs=() v rc
  set -f
  for v in $3; do pairs+=("$v"); done
  set +f
  env "${pairs[@]}" "$BASH" "$MATRIX" sweep --queries "$(tests_of "$2")" --batch "$1" --yes "${EXTRA[@]}"
  rc=$?
  return "$rc"
}

process() { # index
  local i="$1" model="${PLAN_MODEL[$1]}" key="${PLAN_KEY[$1]}" tests="${PLAN_TESTS[$1]}" vars="${PLAN_VARS[$1]}" batch started rc attempt=0
  batch="$(batch_of "$model")"
  started="$(now)"
  if [ "$(last_status "$key")" = done ]; then
    say "[$((i + 1))/$N] $key: already done in this plan: skipped (nothing removed or downloaded)."
    return 0
  fi
  CURRENT="$key"
  CURRENT_BATCH="$batch"
  CURRENT_STARTED="$started"
  say "[$((i + 1))/$N] $model: $tests"
  if ! change_model "$model"; then
    warn "$model: $CHANGE_ERROR. The next model goes on."
    record "$key" "$CHANGE_STATUS" 1 "$batch" "$started" "$CHANGE_ERROR"
    FAILED=$((FAILED + 1))
    CURRENT=""
    return 1
  fi
  while :; do
    attempt=$((attempt + 1))
    run_matrix "$batch" "$tests" "$vars"
    rc=$?
    [ "$rc" = 0 ] && break
    [ "$attempt" -gt "$RUN_RETRIES" ] && break
    warn "$model did not complete (exit code $rc): trying again in ${RETRY_WAIT}s ($attempt of $RUN_RETRIES). The runs that are complete are skipped, the interrupted one resumes."
    sleep "$RETRY_WAIT"
  done
  if [ "$rc" = 0 ]; then
    record "$key" done 0 "$batch" "$started" "$attempt attempt(s)"
  else
    record "$key" failed "$rc" "$batch" "$started" "$attempt attempt(s); the rows measured are kept"
    FAILED=$((FAILED + 1))
    warn "$key did not complete. The next model goes on."
  fi
  CURRENT=""
}

for i in "${!PLAN_MODEL[@]}"; do
  process "$i"
done

printf '\n'
say "Finished plan $NAME."
printf '%-32s %-14s %-6s %s\n' "model" "status" "exit" "batch (in $OUT_DIR)"
for i in "${!PLAN_MODEL[@]}"; do
  m="${PLAN_KEY[$i]}"
  printf '%-32s %-14s %-6s %s\n' "$m" "$(last_status "$m")" "$(last_field "$m" 3)" "$(batch_of "${PLAN_MODEL[$i]}")"
done
if [ "$FAILED" = 0 ]; then
  say "Every model is done. The last one ($(printf '%s' "${PLAN_MODEL[$((N - 1))]}")) is still installed."
else
  say "$FAILED model(s) did not complete. Run the same command with --name $NAME to try them again (the ones done are skipped)."
fi
if [ "$POWEROFF" = 1 ]; then
  say "Powering the robot off in ${POWEROFF_MINUTES} min (to cancel: sudo shutdown -c). The results stay in $OUT_DIR."
  if ! $POWEROFF_CMD "+$POWEROFF_MINUTES" "bench_models: plan $NAME finished"; then
    warn "the robot could NOT be powered off (the command '$POWEROFF_CMD' failed): it stays on."
  fi
fi
[ "$FAILED" = 0 ]
