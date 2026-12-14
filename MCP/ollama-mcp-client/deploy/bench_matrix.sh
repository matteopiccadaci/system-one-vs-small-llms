#!/usr/bin/env bash
# Run the benchmark of the model installed in Ollama (System One or LLM) in batches, and send the results to the
# computer at the end. The kind of model installed in Ollama (System One or LLM) is detected by the script itself;
# --backend s1|llm (or BACKEND=...) overrides it. The queries, the tool levels, the CSV and the analysis are the
# same for both.
#
# One command per type of query. Each is ONE run in which every level of tools (L1 L2 L3 L4 all: from few
# tools to all of them) is tested together, mixed, so that the board is in the same state for all of them:
#   bench_matrix.sh simple     the query "Which are the available topics?"
#   bench_matrix.sh medium     the query "What do you see?"
#   bench_matrix.sh hard       the query "Go towards the bag."
#   bench_matrix.sh legacy     the three above together
#   bench_matrix.sh ext        the extended set (the English queries tagged "ext")
# (--toolsets chooses the levels, e.g. --toolsets all for the full set only.)
#
# Many query sets at once:
#   bench_matrix.sh sweep  [filters]   one run per query set, each with all the tool levels together (as above)
#   bench_matrix.sh list   [filters]   print every run (options, requests, time) and run nothing
#
# Other commands:
#   bench_matrix.sh send [--batch NAME]   send the results of a batch (default: the latest) to the computer
#   bench_matrix.sh stop                  stop the ZED that this script started (if it is still running)
#
# Filters (they only narrow or widen what is run; the commands for one type of query accept --toolsets,
# --counts, --batch, --dry-run, --yes, --send-to and --no-send):
#   --toolsets "L1 L3 all"   which tool levels (default: L1 L2 L3 L4 all; L5 is the same as all; a level that
#                            holds the same tools as an earlier one is left out)
#   --queries "simple ext"   which query sets (sweep, list; default: simple medium hard ext, without
#                            legacy: it is those three together)
#   --groups                 add the query sets by theme: topics nodes services actions battery perception
#                            go_to stop move version no_tool (subsets of simple, medium, hard and ext: together
#                            with them the same queries are measured twice)
#   --counts                 add the tool sets of a fixed size with random distractors (COUNTS x SEEDS)
#   --everything             --groups --counts
#   --batch NAME             name of the batch (default: date and time). Use the same name to continue it
#   --dry-run                print what would be run and run nothing (same as the list command)
#   --yes                    do not ask for confirmation
#   --backend s1|llm|auto    the kind of model installed in Ollama (default: auto = ask Ollama; it must match)
#   --send-to USER@HOST      send the results there at the end (default: SEND_TO)
#   --no-send                do not send the results
#
# Names that can be given to --toolsets:   all, L1..L5 (the tiers of bench_data/toolsets.json)
# Names that can be given to --queries:    simple, medium, hard (the query ids), legacy, ext (tags),
#                                          tag:<tag> (any tag), id:<id> (any query id of bench_data/queries.json)
# The queries chosen by tag are the English ones (the default of the runner); the Italian ones stay hidden.
#
# The values below are the ones asked for; each can be overridden with an environment variable, e.g.
#   REPS=20 DELAY=2 bench_matrix.sh sweep --queries ext
# With an LLM (BACKEND=llm bench_matrix.sh ext): NUM_CTX (default 8192: the 36 tools need about 3.7k tokens and a
# smaller context cuts the prompt without telling; set NUM_CTX= to leave Ollama's own), TEMPERATURE and MODEL_SEED
# (default: the model's own) go to the runner, and the determinism check is 10 requests instead of 50. A thinking
# model can take minutes per answer: REQUEST_TIMEOUT (seconds to wait for one answer, default 300) and NUM_PREDICT
# (most tokens per answer, default: no limit) are there for it; an answer cut by NUM_PREDICT has no tool call.
# SCHEMA_VARIANT (LLM only; server, neutral or enum) changes how go_to_detected_object is described, for the
# bag/backpack test (Benchmark/NOTA_BAG_BACKPACK.md): the runs get the label <query set>__sweep__<variant>, so the
# three variants of a model live side by side in one batch, and bench_analyze.py leaves them out.
#
# Where things go (on the robot):
#   ~/benchmarks/<batch>/<label>/<date>_<s1|llm>_<model>/   the run (CSV per query, tegrastats.log, run.json)
#   ~/benchmarks/<batch>/<label>/run.log              what the run printed
#   ~/benchmarks/<batch>/manifest.csv                 one line per run: status, exit code, times, folder
# A run that is already complete in the batch is skipped; one that was interrupted is resumed (same arguments).
#
# Sending the results (rsync over ssh, from the robot to the computer, when the batch ends):
#   set SEND_TO once, e.g. in ~/.bashrc:   export SEND_TO=matteopiccadaci@<IP of the computer>
#   the computer must accept ssh (macOS: System Settings > General > Sharing > Remote Login) and the robot
#   needs a key to log in without a password (ssh-keygen, then ssh-copy-id $SEND_TO; the first connection also asks
#   to accept the computer's host key, which a script cannot answer: "Host key verification failed"). Without
#   SEND_TO the script only prints the command. The batch goes to SEND_DIR/<batch>/ on the computer (default:
#   ~/Desktop/runs, created if it does not exist); the script then asks the computer how many files it has there.
#   If the Desktop is synced with iCloud on your Mac, use a folder outside Desktop and Documents (SEND_DIR=...).

HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
export MCP_DIR="${MCP_DIR:-$(cd "$HERE/../.." && pwd)}"
CLIENT_DIR="$MCP_DIR/ollama-mcp-client"
START="${START_SCRIPT:-$HERE/rosbot_start.sh}"
PY="${PYTHON:-$MCP_DIR/.venv/bin/python}"
[ -x "$PY" ] || PY="$(command -v python3)"
RSYNC="${RSYNC:-rsync}"
SSH="${SSH:-ssh}"

# --------------------------------------------------------------------------------------
# What to run (edit here, or override with environment variables)
# --------------------------------------------------------------------------------------
MEMORY_MARGIN_MB="${MEMORY_MARGIN_MB:-100}" # memory that must stay free (--memory-margin-mb)
DETERMINISM="${DETERMINISM:-}"              # --check-determinism K: same request K times, first (0: never). Default: 50 System One, 10 LLM
DETERMINISM_SCOPE="${DETERMINISM_SCOPE:-first}" # first: only in the first run of the batch; all: in every run
REPS="${REPS:-10}"                          # -n: repetitions per query (and tool set)
DELAY="${DELAY:-5}"                         # --delay: seconds between requests
MAX_CONSEC_FAIL="${MAX_CONSEC_FAIL:-}"      # --max-consecutive-failures: stop a run early after N failed requests in a row (empty: never)
MAX_TEMP="${MAX_TEMP:-}"                    # --max-temp: empty = no control. The ROSbot idles at ~67 C and works at 73-75 C: a limit below that waits 10 minutes before every request
ORDER="${ORDER:-interleaved}"               # --order: requests mixed (blocks: one tool set after the other)
TOOL_ORDER="${TOOL_ORDER:-shuffle}"         # --tool-order: the tools shown in a different order every time
SEED="${SEED:-0}"                           # --seed
BASELINE_SECONDS="${BASELINE_SECONDS:-30}"  # --baseline-seconds: idle time recorded before each run
SELECTION_ONLY="${SELECTION_ONLY:-0}"       # 1: run no tool (measures the choice alone)
NO_ZED="${NO_ZED:-0}"                       # 1: do not start the ZED (the camera is not needed to choose)
REQUIRE_TEGRASTATS="${REQUIRE_TEGRASTATS:-1}" # 1: a run stops at once if tegrastats cannot record (no board data)
NO_TEGRASTATS="${NO_TEGRASTATS:-0}"         # 1: do not record tegrastats at all (then REQUIRE_TEGRASTATS is ignored)
TEGRASTATS_CMD="${TEGRASTATS_CMD:-}"        # full path of tegrastats if it is not in the PATH (/usr/bin/tegrastats)
BACKEND="${BACKEND:-auto}"                  # auto: look at the model installed in Ollama; s1: System One; llm: an LLM
NUM_CTX_GIVEN="${NUM_CTX+yes}"              # was NUM_CTX set in the environment (even to nothing)?
NUM_CTX="${NUM_CTX-8192}"                   # LLM only: context size in tokens (empty: Ollama's own)
TEMPERATURE="${TEMPERATURE:-}"              # LLM only: empty = the model's own
MODEL_SEED="${MODEL_SEED:-}"                # LLM only: empty = the model's own
NUM_PREDICT="${NUM_PREDICT:-}"              # LLM only: most tokens per answer, thinking included (empty: no limit)
REQUEST_TIMEOUT="${REQUEST_TIMEOUT:-}"      # LLM only: seconds to wait for one answer (empty: 300)
SCHEMA_VARIANT="${SCHEMA_VARIANT:-}"        # LLM only: server, neutral or enum (empty: not given, the ordinary runs)
SCHEMA_VARIANTS="${SCHEMA_VARIANTS:-}"      # LLM only: two or more of server,neutral,enum (comma or space), MIXED in one run
NAME_VARIANT="${NAME_VARIANT:-}"            # SERVER_NAME=SHOWN_NAME: every tool set twice in one run, with either name
NOTE="${NOTE:-}"                            # free text added to the note of every run
OUT_DIR="${OUT_DIR:-$HOME/benchmarks}"
EXTRA_ARGS=()                               # any other option of the runner, e.g. (--no-warmup)

# Sending the results to the computer
SEND_TO="${SEND_TO:-}"                      # user@computer; empty: do not send, only print the command
SEND_DIR="${SEND_DIR:-/Users/matteopiccadaci/Desktop/runs}" # folder of the computer that receives the batches

# What the commands combine: tool levels x query sets
TOOLSETS_DEFAULT="L1 L2 L3 L4 all"
QUERY_TYPES="simple medium hard legacy ext" # the types of query that have a command of their own
# legacy is simple + medium + hard together: left out of the default of sweep, or those three queries
# would be measured twice (and counted twice by the analysis). Ask for it with its own command, or --queries.
QUERYSETS_DEFAULT="simple medium hard ext"
QUERY_GROUPS="topics nodes services actions battery perception go_to stop move version no_tool"
COUNTS="${COUNTS:-10 14 18 22 26 30 34}"    # sizes of the sets with random distractors (--counts)
SEEDS="${SEEDS:-1 2 3}"                     # seeds of the distractor draw
MAX_TOOLS="${MAX_TOOLS:-36}"                # tools of the MCP server (a set cannot be bigger)

say() { printf '[bench] %s\n' "$*"; }
warn() { printf '[bench] WARNING: %s\n' "$*" >&2; }
die() { printf '[bench] ERROR: %s\n' "$*" >&2; exit 1; }
usage() { awk 'NR==1 {next} /^#/ {sub(/^# ?/, ""); print; next} {exit}' "${BASH_SOURCE[0]}"; }

fmt_duration() { # seconds
  local s="${1:-0}"
  printf '%dh%02dm' $((s / 3600)) $((s % 3600 / 60))
}

# --------------------------------------------------------------------------------------
# Command line
# --------------------------------------------------------------------------------------
CMD="${1:-}"
[ $# -gt 0 ] && shift
TOOLSETS=""
QUERYSETS="$QUERYSETS_DEFAULT"
QUERIES_GIVEN=0
WITH_GROUPS=0
WITH_COUNTS=0
ASSUME_YES=0
DRY_RUN=0
NO_SEND=0
BATCH="${BATCH:-}"
while [ $# -gt 0 ]; do
  case "$1" in
    --toolsets) TOOLSETS="${2:-}"; shift ;;
    --queries) QUERYSETS="${2:-}"; QUERIES_GIVEN=1; shift ;;
    --groups) WITH_GROUPS=1 ;;
    --counts) WITH_COUNTS=1 ;;
    --everything) WITH_GROUPS=1; WITH_COUNTS=1 ;;
    --batch) BATCH="${2:-}"; shift ;;
    --dry-run) DRY_RUN=1 ;;
    --yes | -y) ASSUME_YES=1 ;;
    --backend) BACKEND="${2:-}"; shift ;;
    --send-to) SEND_TO="${2:-}"; shift ;;
    --no-send) NO_SEND=1 ;;
    -h | --help) usage; exit 0 ;;
    *) die "unknown option '$1' (see --help)" ;;
  esac
  shift
done

case "$CMD" in
  list) DRY_RUN=1 ;;
  sweep | send | stop) ;;
  -h | --help | "") usage; exit 0 ;;
  *)
    case " $QUERY_TYPES " in
      *" $CMD "*)
        # One type of query: that query set alone, in one run with all the tool levels together.
        if [ "$QUERIES_GIVEN" = 1 ] || [ "$WITH_GROUPS" = 1 ]; then
          die "'$CMD' already chooses the queries: do not use --queries, --groups or --everything with it."
        fi
        QUERYSETS="$CMD"
        ;;
      *) die "unknown command '$CMD' ($QUERY_TYPES, sweep, list, send or stop)" ;;
    esac
    ;;
esac
[ -n "$TOOLSETS" ] || TOOLSETS="$TOOLSETS_DEFAULT"

case "$BACKEND" in
  auto | s1 | llm) ;;
  *) die "unknown backend '$BACKEND' (use auto, s1 or llm)." ;;
esac

case "$SCHEMA_VARIANT" in
  "" | server | neutral | enum) ;;
  *) die "unknown SCHEMA_VARIANT '$SCHEMA_VARIANT' (use server, neutral or enum)." ;;
esac
SCHEMA_VARIANTS="${SCHEMA_VARIANTS//,/ }"   # a plan line of bench_models.sh cannot hold spaces: server,enum
nwords() { echo "$#"; } # a b c -> 3 (count_words is defined further down)
for v in $SCHEMA_VARIANTS; do
  case "$v" in
    server | neutral | enum) ;;
    *) die "unknown variant '$v' in SCHEMA_VARIANTS (use server, neutral or enum)." ;;
  esac
done
if [ -n "$SCHEMA_VARIANTS" ] && [ "$(nwords $SCHEMA_VARIANTS)" -lt 2 ]; then
  die "SCHEMA_VARIANTS wants at least two variants to compare (e.g. server,enum)."
fi
case "$NAME_VARIANT" in
  "" | ?*=?*) ;;
  *) die "NAME_VARIANT wants SERVER_NAME=SHOWN_NAME (e.g. look_around=get_zed_object_labels)." ;;
esac
if [ -n "$NAME_VARIANT" ] && { [ -n "$SCHEMA_VARIANTS" ] || [ -n "$SCHEMA_VARIANT" ]; }; then
  die "NAME_VARIANT and SCHEMA_VARIANT(S) go in separate runs (one interface change at a time)."
fi
if [ -n "$SCHEMA_VARIANT" ] && [ -n "$SCHEMA_VARIANTS" ]; then
  die "SCHEMA_VARIANT and SCHEMA_VARIANTS: use one of them."
fi

[ "$NO_SEND" = 1 ] && SEND_TO=""

if [ "$CMD" = stop ]; then
  "$START" --stop
  exit $?
fi

# --------------------------------------------------------------------------------------
# Sending the results to the computer
# --------------------------------------------------------------------------------------
send_results() { # sends $BATCH_DIR to $SEND_TO:$SEND_DIR/$BATCH/
  local dest="$SEND_DIR/$BATCH" rc seen
  local ssh_opts="-o BatchMode=yes -o ConnectTimeout=10"
  # The remote path goes in single quotes: the computer's shell must not split it at a space or an accent.
  local manual="$RSYNC -av -e ssh --rsync-path=\"mkdir -p '$dest' && rsync\" \"$BATCH_DIR/\" \"<user>@<computer>:'$dest/'\""
  if [ -z "$SEND_TO" ]; then
    [ "$NO_SEND" = 1 ] || {
      say "Not sent (SEND_TO is not set). To send this batch to the computer, run on the robot:"
      say "  $manual"
      say "or set SEND_TO=<user>@<computer> once and run: bench_matrix.sh send --batch $BATCH"
    }
    return 0
  fi
  say "Sending $BATCH_DIR to $SEND_TO:$dest ..."
  # --rsync-path creates the destination folder (and the ones above it) on the computer before rsync starts.
  "$RSYNC" -av -e "$SSH $ssh_opts" --rsync-path="mkdir -p '$dest' && rsync" "$BATCH_DIR/" "$SEND_TO:'$dest/'"
  rc=$?
  if [ "$rc" != 0 ]; then
    warn "could not send the results (rsync exit code $rc). Needed once, on the robot: 'ssh $SEND_TO' by hand (answer yes to the host key; it fails with 'Host key verification failed' otherwise) and 'ssh-copy-id $SEND_TO' (no password afterwards). On a Mac, writing in Desktop or Documents over ssh may also need 'Allow full disk access for remote users' (System Settings > General > Sharing > Remote Login)."
    say "Try again with: bench_matrix.sh send --batch $BATCH"
    return "$rc"
  fi
  # rsync exiting with 0 is not proof that the folder is where you look: ask the computer what is there.
  # shellcheck disable=SC2086
  seen="$($SSH $ssh_opts "$SEND_TO" "test -d '$dest' && echo \"\$(find '$dest' -type f | wc -l | tr -d ' ') file(s), \$(du -sh '$dest' | cut -f1)\"" 2>/dev/null)"
  if [ -n "$seen" ]; then
    say "Results sent: $SEND_TO:$dest/ ($seen there)"
  else
    warn "rsync reported success but $dest does not show up on the computer (or ssh could not check it): look for it with  mdfind -name $BATCH  on the computer."
    return 1
  fi
}

latest_batch() { # the newest folder of OUT_DIR that this script made (it has a manifest)
  local name
  for name in $(ls -1 "$OUT_DIR" 2>/dev/null | sort -r); do
    [ -f "$OUT_DIR/$name/manifest.csv" ] && { echo "$name"; return 0; }
  done
  return 1
}

if [ "$CMD" = send ]; then
  [ -n "$BATCH" ] || BATCH="$(latest_batch)" || die "no batch found in $OUT_DIR (use --batch NAME)."
  BATCH_DIR="$OUT_DIR/$BATCH"
  [ -d "$BATCH_DIR" ] || die "no batch folder $BATCH_DIR"
  [ -n "$SEND_TO" ] || die "nowhere to send: set SEND_TO=<user>@<computer> (or --send-to)."
  send_results
  exit $?
fi

[ -f "$CLIENT_DIR/queries.py" ] || die "cannot find $CLIENT_DIR/queries.py (set MCP_DIR)."
[ -x "$PY" ] || die "no Python found (set PYTHON)."
[ -n "$BATCH" ] || BATCH="$(date +%Y%m%d-%H%M%S)"
BATCH_DIR="$OUT_DIR/$BATCH"

# --------------------------------------------------------------------------------------
# Which kind of model is installed: System One or LLM (the options and the defaults depend on it)
# --------------------------------------------------------------------------------------
read -r -d '' PY_DETECT <<'PYEOF'
import asyncio, os, sys
sys.path.insert(0, sys.argv[1])
from ollama_api import LLM, SYSTEM_ONE, OllamaClient, OllamaError


async def main():
    client = OllamaClient(host=os.environ.get("OLLAMA_HOST", "http://127.0.0.1:11434"))
    try:
        model = await client.resolve_model()
        kind, _ = await client.classify()
    finally:
        await client.aclose()
    print({SYSTEM_ONE: "s1", LLM: "llm"}.get(kind, "unknown"), model)


try:
    asyncio.run(main())
except OllamaError as error:
    print(str(error).splitlines()[0], file=sys.stderr)
    sys.exit(1)
PYEOF

BACKEND_NOTE=""
if [ "$BACKEND" = auto ]; then
  if detected="$("$PY" -c "$PY_DETECT" "$CLIENT_DIR" 2>&1)" && [ "${detected%% *}" != unknown ]; then
    BACKEND="${detected%% *}"
    BACKEND_NOTE=" (detected: ${detected#* })"
  elif [ "$DRY_RUN" = 1 ]; then
    BACKEND=s1
    BACKEND_NOTE=" (assumed: could not ask Ollama)"
    warn "could not tell which kind of model is installed (${detected:-unknown answer}): showing the plan for System One. Use --backend llm to see the LLM options."
  else
    die "could not tell which kind of model is installed in Ollama (${detected:-unknown answer}). Is Ollama running? Or say it: --backend s1 or --backend llm."
  fi
fi
case "$BACKEND" in
  s1) BACKEND_LABEL="System One" ;;
  llm) BACKEND_LABEL="LLM" ;;
esac
if [ -z "$DETERMINISM" ]; then
  if [ "$BACKEND" = llm ]; then DETERMINISM=10; else DETERMINISM=50; fi
fi
if [ "$BACKEND" = s1 ] && { [ -n "$NUM_CTX_GIVEN" ] && [ -n "$NUM_CTX" ] || [ -n "$TEMPERATURE" ] || [ -n "$MODEL_SEED" ] || [ -n "$NUM_PREDICT" ] || [ -n "$REQUEST_TIMEOUT" ]; }; then
  warn "NUM_CTX, TEMPERATURE, MODEL_SEED, NUM_PREDICT and REQUEST_TIMEOUT are options of an LLM: ignored with a System One model."
fi
if [ "$BACKEND" = s1 ] && [ -n "$SCHEMA_VARIANT" ]; then
  warn "SCHEMA_VARIANT is for an LLM (System One chooses target_object from its own list): ignored with a System One model."
  SCHEMA_VARIANT=""
fi
if [ "$BACKEND" = s1 ] && [ -n "$SCHEMA_VARIANTS" ]; then
  warn "SCHEMA_VARIANTS is for an LLM (System One chooses target_object from its own list): ignored with a System One model."
  SCHEMA_VARIANTS=""
fi
VARIANT_SUFFIX="${SCHEMA_VARIANT:+__$SCHEMA_VARIANT}" # in the label of the runs: the variants of a model side by side
[ -n "$SCHEMA_VARIANTS" ] && VARIANT_SUFFIX="__schemas"
[ -n "$NAME_VARIANT" ] && VARIANT_SUFFIX="__names"
VARIANT_FACTOR=1 # interface variants mixed in a run: every tool set runs once per variant
[ -n "$SCHEMA_VARIANTS" ] && VARIANT_FACTOR="$(nwords $SCHEMA_VARIANTS)"
[ -n "$NAME_VARIANT" ] && VARIANT_FACTOR=2

# --------------------------------------------------------------------------------------
# What a query set needs: how many queries, how many tools are required, what each tool level holds.
# --------------------------------------------------------------------------------------
read -r -d '' PY_INFO <<'PYEOF'
import hashlib, sys
sys.path.insert(0, sys.argv[1])
from queries import load_queries, required_tools, select_queries
from toolsets import load_toolset_config

kind, values = sys.argv[2], sys.argv[3:]
chosen = select_queries(  # the default language of the runner (English), like the run itself
    load_queries(),
    ids=values if kind == "ids" else None,
    tags=values if kind == "tags" else None,
)
required = required_tools(chosen)
print("queries=%d" % len(chosen))
print("required=%d" % len(required))
accumulated = set(required)
for label, add in load_toolset_config().tiers:
    accumulated |= set(add) - {"*"}
    if "*" in add:
        print("level=%s all ALL" % label)
    else:
        digest = hashlib.md5(",".join(sorted(accumulated)).encode()).hexdigest()[:10]
        print("level=%s %d %s" % (label, len(accumulated), digest))
PYEOF

qset_spec() { # name -> "ids <id>" or "tags <tag>"
  case "$1" in
    simple | medium | hard) echo "ids $1" ;;
    legacy | ext) echo "tags $1" ;;
    id:*) echo "ids ${1#id:}" ;;
    tag:*) echo "tags ${1#tag:}" ;;
    *) return 1 ;;
  esac
}

qset_args() { # name -> the runner options that select the queries
  local spec
  spec="$(qset_spec "$1")" || return 1
  case "${spec%% *}" in
    ids) echo "--queries ${spec#* }" ;;
    tags) echo "--query-tags ${spec#* }" ;;
  esac
}

load_info() { # name: sets INFO_QUERIES, INFO_REQUIRED and INFO_LEVELS (one "label size signature" per line)
  local spec out
  spec="$(qset_spec "$1")" || { warn "unknown query set '$1'"; return 1; }
  # shellcheck disable=SC2086
  out="$("$PY" -c "$PY_INFO" "$CLIENT_DIR" ${spec%% *} ${spec#* } 2>&1)" || { warn "query set '$1': $out"; return 1; }
  INFO_QUERIES="$(printf '%s\n' "$out" | sed -n 's/^queries=//p')"
  INFO_REQUIRED="$(printf '%s\n' "$out" | sed -n 's/^required=//p')"
  INFO_LEVELS="$(printf '%s\n' "$out" | sed -n 's/^level=//p')"
}

level_info() { # label -> "size signature" of that tier for the loaded query set
  printf '%s\n' "$INFO_LEVELS" | awk -v l="$1" '$1 == l {print $2, $3}'
}

# --------------------------------------------------------------------------------------
# The plan: one entry per run
# --------------------------------------------------------------------------------------
PLAN_LABEL=()
PLAN_QARGS=()
PLAN_TARGS=()
PLAN_REQUESTS=()
PLAN_NOTES=()

add_run() { # label qargs targs requests
  PLAN_LABEL+=("$1")
  PLAN_QARGS+=("$2")
  PLAN_TARGS+=("$3")
  PLAN_REQUESTS+=("$4")
}

safe_name() { printf '%s' "$1" | tr -c 'A-Za-z0-9._\n-' '-'; }

count_words() { # a b c -> 3
  set -- $1
  echo $#
}

build_plan() {
  local q qlabel t seen sig info n nseeds levels counts_ok targs sets
  local qsets="$QUERYSETS"
  if [ "$WITH_GROUPS" = 1 ]; then
    for g in $QUERY_GROUPS; do qsets="$qsets tag:$g"; done
  fi
  nseeds="$(count_words "$SEEDS")"
  for q in $qsets; do
    load_info "$q" || continue
    qlabel="$(safe_name "$q")"
    seen=" "
    levels=""
    for t in $TOOLSETS; do
      case "$t" in
        all) sig="ALL" ;;
        L[0-9]*)
          info="$(level_info "$t")"
          [ -n "$info" ] || { warn "unknown tool set '$t' (see bench_data/toolsets.json)"; continue; }
          sig="${info#* }"
          ;;
        *) warn "unknown tool set '$t' (use all or L1..L5)"; continue ;;
      esac
      case "$seen" in
        *" $sig "*) PLAN_NOTES+=("$qlabel / $t: same tools as an earlier set of this query set: skipped"); continue ;;
      esac
      seen="$seen$sig "
      levels="$levels $t"
    done
    counts_ok=""
    if [ "$WITH_COUNTS" = 1 ]; then
      for n in $COUNTS; do
        if [ "$n" -lt "$INFO_REQUIRED" ] || [ "$n" -gt "$MAX_TOOLS" ]; then
          PLAN_NOTES+=("$qlabel / n$n: a set of $n tools cannot hold the $INFO_REQUIRED required (or is bigger than the server): skipped")
          continue
        fi
        if [ "$n" -eq "$INFO_REQUIRED" ]; then
          PLAN_NOTES+=("$qlabel / n$n: the $n required tools leave no distractor to draw (every seed gives the same set): skipped")
          continue
        fi
        counts_ok="$counts_ok $n"
      done
    fi
    # One run per query set, with every level (and every random set) inside it, mixed.
    targs=""
    sets=0
    [ -n "$levels" ] && { targs="--tool-set$levels"; sets="$(count_words "$levels")"; }
    if [ -n "$counts_ok" ]; then
      targs="$targs --tool-count$counts_ok --distractor-seeds $SEEDS"
      sets=$((sets + $(count_words "$counts_ok") * nseeds))
    fi
    [ -n "$targs" ] && add_run "${qlabel}__sweep$VARIANT_SUFFIX" "$(qset_args "$q")" "$targs" "$((REPS * INFO_QUERIES * sets * VARIANT_FACTOR))"
  done
}

build_plan
[ "${#PLAN_LABEL[@]}" -gt 0 ] || die "nothing to run (check --toolsets / --queries)."

# --------------------------------------------------------------------------------------
# Options common to all the runs, and the summary
# --------------------------------------------------------------------------------------
common_args() { # prints one option per line
  printf '%s\n' --memory-margin-mb "$MEMORY_MARGIN_MB" -n "$REPS" --delay "$DELAY" \
    --order "$ORDER" --tool-order "$TOOL_ORDER" --seed "$SEED" --baseline-seconds "$BASELINE_SECONDS"
  [ -n "$MAX_TEMP" ] && printf '%s\n' --max-temp "$MAX_TEMP"
  [ -n "$MAX_CONSEC_FAIL" ] && printf '%s\n' --max-consecutive-failures "$MAX_CONSEC_FAIL"
  if [ "$BACKEND" = llm ]; then # options of the LLM requests; a System One model has none
    [ -n "$NUM_CTX" ] && printf '%s\n' --num-ctx "$NUM_CTX"
    [ -n "$TEMPERATURE" ] && printf '%s\n' --temperature "$TEMPERATURE"
    [ -n "$MODEL_SEED" ] && printf '%s\n' --model-seed "$MODEL_SEED"
    [ -n "$NUM_PREDICT" ] && printf '%s\n' --num-predict "$NUM_PREDICT"
    [ -n "$REQUEST_TIMEOUT" ] && printf '%s\n' --request-timeout "$REQUEST_TIMEOUT"
    [ -n "$SCHEMA_VARIANT" ] && printf '%s\n' --schema-variant "$SCHEMA_VARIANT"
    # shellcheck disable=SC2086 # one word per variant
    [ -n "$SCHEMA_VARIANTS" ] && printf '%s\n' --schema-variants $SCHEMA_VARIANTS
  fi
  [ -n "$NAME_VARIANT" ] && printf '%s\n' --name-variant "$NAME_VARIANT"
  [ "$SELECTION_ONLY" = 1 ] && printf '%s\n' --selection-only
  if [ "$NO_TEGRASTATS" = 1 ]; then
    printf '%s\n' --no-tegrastats
  elif [ "$REQUIRE_TEGRASTATS" = 1 ]; then
    printf '%s\n' --require-tegrastats
  fi
  [ -n "$TEGRASTATS_CMD" ] && printf '%s\n' --tegrastats-cmd "$TEGRASTATS_CMD"
  [ "${#EXTRA_ARGS[@]}" -gt 0 ] && printf '%s\n' "${EXTRA_ARGS[@]}"
}

summary() {
  local i total=0 runs="${#PLAN_LABEL[@]}"
  say "Batch: $BATCH   ($BATCH_DIR)"
  say "$BACKEND_LABEL$BACKEND_NOTE | memory margin ${MEMORY_MARGIN_MB} MB | -n $REPS | delay ${DELAY}s | order $ORDER | tool order $TOOL_ORDER | seed $SEED"
  say "temperature control: $([ -n "$MAX_TEMP" ] && echo "waits above $MAX_TEMP C" || echo none) | selection only: $SELECTION_ONLY | ZED: $([ "$NO_ZED" = 1 ] && echo off || echo on)"
  say "tegrastats: $([ "$NO_TEGRASTATS" = 1 ] && echo "not recorded" || { [ "$REQUIRE_TEGRASTATS" = 1 ] && echo "required (a run stops if it cannot record)" || echo "optional"; })${TEGRASTATS_CMD:+ ($TEGRASTATS_CMD)}"
  say "determinism check: ${DETERMINISM} identical requests ($([ "$DETERMINISM" -gt 0 ] && echo "$DETERMINISM_SCOPE" || echo never))"
  [ -n "$SCHEMA_VARIANT" ] && say "go_to_detected_object described as: $SCHEMA_VARIANT (bag/backpack test; left out of bench_analyze.py)"
  [ -n "$SCHEMA_VARIANTS" ] && say "interface variants mixed in each run: go_to_detected_object described as $SCHEMA_VARIANTS"
  [ -n "$NAME_VARIANT" ] && say "interface variants mixed in each run: tool names as on the server, and ${NAME_VARIANT%%=*} shown as ${NAME_VARIANT#*=}"
  say "results: $([ -n "$SEND_TO" ] && echo "sent to $SEND_TO:$SEND_DIR/$BATCH/ at the end" || echo "not sent (SEND_TO is not set)")"
  printf '\n%-4s %-28s %9s  %s\n' "#" "run" "requests" "runner options (besides the common ones)"
  for i in "${!PLAN_LABEL[@]}"; do
    printf '%-4s %-28s %9s  %s %s\n' "$((i + 1))" "${PLAN_LABEL[$i]}" "${PLAN_REQUESTS[$i]}" "${PLAN_QARGS[$i]}" "${PLAN_TARGS[$i]}"
    total=$((total + PLAN_REQUESTS[i]))
  done
  if [ "${#PLAN_NOTES[@]}" -gt 0 ]; then
    printf '\n'
    for note in "${PLAN_NOTES[@]}"; do say "note: $note"; done
  fi
  # Pauses between requests plus about a minute of setup per run (checks, baseline, warm-up); the time of the
  # model itself is not counted.
  local floor=$((DELAY * total + runs * (BASELINE_SECONDS + 60)))
  printf '\n'
  say "$runs run(s), $total request(s), at least $(fmt_duration "$floor") (pauses and setup only: add the latency of the model)."
  say "Common options: $(common_args | tr '\n' ' ')"
}

summary
if [ "$DRY_RUN" = 1 ]; then
  exit 0
fi

if [ "$ASSUME_YES" = 0 ] && [ -t 0 ]; then
  printf '[bench] Start? [y/N] '
  read -r answer
  case "$answer" in y | Y | yes | s | S | si | sì) ;; *) say "Not started."; exit 0 ;; esac
fi

# --------------------------------------------------------------------------------------
# Running
# --------------------------------------------------------------------------------------
mkdir -p "$BATCH_DIR" || die "cannot create $BATCH_DIR"
MANIFEST="$BATCH_DIR/manifest.csv"
[ -f "$MANIFEST" ] || echo "label,status,exit_code,started_at,ended_at,run_folder" >"$MANIFEST"

now() { date +%Y-%m-%dT%H:%M:%S; }
ZED_STARTED=0
FIRST_CALL=1
DET_DONE=0
DONE=0
FAILED=0

finish() {
  if [ "$ZED_STARTED" = 1 ]; then
    "$START" --stop >/dev/null 2>&1
    ZED_STARTED=0
  fi
}
trap finish EXIT
trap 'echo; warn "interrupted. Run again with --batch $BATCH to continue, or send what is done with: bench_matrix.sh send --batch $BATCH"; exit 130' INT TERM HUP

if [ "$NO_ZED" = 0 ]; then
  say "Starting the ZED once for the whole batch (the runs reuse it; it is stopped at the end)..."
  "$START" --backend "$BACKEND" --bench --no-chat --memory-margin-mb "$MEMORY_MARGIN_MB" || die "could not start the stack."
  ZED_STARTED=1
  FIRST_CALL=0 # the preflight checks were done by that call
fi

run_folder_of() { # dir -> the run folder inside, if any
  local f
  f="$(ls -d "$1"/*/run.json 2>/dev/null | head -n 1)"
  [ -n "$f" ] && dirname "$f"
}

is_complete() { grep -q '"completed": true' "$1/run.json" 2>/dev/null; }

orphans_of() { # dir -> the run folders that have rows but no run.json (the process was killed before it was saved)
  local d
  for d in "$1"/*/; do
    [ -d "$d" ] && [ ! -f "${d}run.json" ] && ls "$d"*.csv >/dev/null 2>&1 && echo "${d%/}"
  done
}

run_one() { # index
  local i="$1" label="${PLAN_LABEL[$1]}" dir folder started rc status
  dir="$BATCH_DIR/$label"
  mkdir -p "$dir"
  folder="$(run_folder_of "$dir")"
  for orphan in $(orphans_of "$dir"); do
    warn "$orphan has rows but no run.json (the process was killed before it could save it): it cannot be resumed. The run starts again in a new folder; delete or move $orphan, or the analysis counts its rows too."
  done
  if [ -n "$folder" ] && is_complete "$folder"; then
    say "[$((i + 1))/${#PLAN_LABEL[@]}] $label: already complete, skipped."
    grep -q '"determinism"' "$folder/run.json" 2>/dev/null && DET_DONE=1
    echo "$label,skipped,0,$(now),$(now),$folder" >>"$MANIFEST"
    return 0
  fi

  local args=() start_args=(--backend "$BACKEND" --bench)
  [ "$FIRST_CALL" = 0 ] && start_args+=(--skip-checks)
  [ "$NO_ZED" = 1 ] && start_args+=(--no-zed)
  while IFS= read -r line; do args+=("$line"); done < <(common_args)
  args+=(--out "$dir" --note "batch=$BATCH run=$label${NOTE:+ $NOTE}")
  # shellcheck disable=SC2206
  args+=(${PLAN_QARGS[$i]} ${PLAN_TARGS[$i]})
  if [ -n "$folder" ]; then
    say "[$((i + 1))/${#PLAN_LABEL[@]}] $label: resuming the interrupted run in $folder"
    args+=(--resume "$folder")
    status=resumed
  else
    if [ "$DETERMINISM" -gt 0 ] && { [ "$DETERMINISM_SCOPE" = all ] || [ "$DET_DONE" = 0 ]; }; then
      args+=(--check-determinism "$DETERMINISM")
    fi
    say "[$((i + 1))/${#PLAN_LABEL[@]}] $label"
    status=done
  fi

  started="$(now)"
  {
    echo "# $(now) $START ${start_args[*]} ${args[*]}"
  } >>"$dir/run.log"
  "$START" "${start_args[@]}" "${args[@]}" 2>&1 | tee -a "$dir/run.log"
  rc="${PIPESTATUS[0]}"
  FIRST_CALL=0
  folder="$(run_folder_of "$dir")"
  if [ "$rc" = 0 ] && [ -n "$folder" ] && is_complete "$folder"; then
    DET_DONE=1
    DONE=$((DONE + 1))
  else
    status=failed
    FAILED=$((FAILED + 1))
    warn "$label did not complete (exit code $rc). The next ones go on; the rows measured are kept."
  fi
  echo "$label,$status,$rc,$started,$(now),$folder" >>"$MANIFEST"
}

for i in "${!PLAN_LABEL[@]}"; do
  run_one "$i"
done

say "Finished: $DONE complete, $FAILED failed, of ${#PLAN_LABEL[@]}. Manifest: $MANIFEST"
[ "$FAILED" = 0 ] || say "To retry the failed ones: bench_matrix.sh $CMD --batch $BATCH ... (complete runs are skipped, interrupted ones resumed)."
send_results
say "On the computer, to analyze: python3 Benchmark/analysis/bench_analyze.py --runs \"$SEND_DIR\""
[ "$FAILED" = 0 ]
