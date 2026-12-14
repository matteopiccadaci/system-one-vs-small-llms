#!/usr/bin/env bash
# Read-only diagnosis for the re-evaluation (Benchmark/PIANO_RIVALUTAZIONE.md, section 2): who kills processes when
# memory runs low (earlyoom? systemd-oomd?), what the 02/12 kills were, how Ollama is configured, who uses memory,
# how the ZED processes are grouped, power mode and temperature. It changes nothing.
#
# On the robot (asks the sudo password once, for the system journal and nvpmodel):
#   ~/MCP/ollama-mcp-client/deploy/diag_memoria.sh
# Writes ~/benchmarks/diag_memoria_<date-time>.txt and prints its path. Takes about a minute.
# Variables: KILLS (the instants to look at, robot time), KILL_DAY (2026-12-02), OUT_DIR (~/benchmarks).

[ "$(hostname)" = "${EXPECTED_HOST:-husarion}" ] || { echo "!! va lanciato sul robot (hostname husarion)"; exit 1; }

OUT_DIR="${OUT_DIR:-$HOME/benchmarks}"
KILL_DAY="${KILL_DAY:-2026-12-02}"
# 02/12: granite runner SIGKILL (08:22:41, 08:25:37), ZED SIGTERM (08:58:56), kev runner SIGKILL (09:00:36 ... 09:10:51),
# first d3 load ended by SIGTERM (09:19:52). Robot time (the robot clock is UTC).
KILLS="${KILLS:-08:22:41 08:25:37 08:58:56 09:00:36 09:04:09 09:06:57 09:08:55 09:10:51 09:19:52}"
mkdir -p "$OUT_DIR"
OUT="$OUT_DIR/diag_memoria_$(date +%Y%m%d-%H%M%S).txt"

sudo -v || { echo "!! serve la password di sudo (journal di sistema, nvpmodel)"; exit 1; }

sec() { # title command
  echo
  echo "===== $1"
  bash -c "$2" 2>&1
}

{
  echo "diag_memoria.sh $(date '+%F %T %Z') on $(hostname)"

  sec "boot, uptime, boot id" \
    'who -b; uptime; cat /proc/sys/kernel/random/boot_id; journalctl --list-boots --no-pager 2>/dev/null | tail -5'

  sec "versions" \
    'ollama --version; head -1 /etc/nv_tegra_release 2>/dev/null; uname -r; lsb_release -ds 2>/dev/null'

  sec "memory now" \
    'free -m; echo; swapon --show; echo; grep -E "^(MemTotal|MemFree|MemAvailable|Buffers|Cached|Shmem|SwapTotal|SwapFree|CmaTotal|CmaFree|SReclaimable|SUnreclaim):" /proc/meminfo'

  sec "memory killers: services" \
    'for s in earlyoom systemd-oomd zramswap nvzramconfig; do printf "%-14s enabled=%s active=%s\n" "$s" "$(systemctl is-enabled "$s" 2>&1 | head -1)" "$(systemctl is-active "$s" 2>&1 | head -1)"; done; echo; ps -eo pid,args | grep -i -E "[e]arlyoom|[o]omd|[n]ohang"'

  sec "earlyoom configuration" \
    'cat /etc/default/earlyoom 2>/dev/null || echo "(no /etc/default/earlyoom)"; systemctl cat earlyoom 2>/dev/null | grep -E "^(ExecStart|Environment|EnvironmentFile)"'

  sec "systemd-oomd configuration" \
    'cat /etc/systemd/oomd.conf 2>/dev/null; oomctl 2>/dev/null | head -40'

  sec "killer messages on $KILL_DAY (all units, Ollama lines left out)" \
    "sudo journalctl --since '$KILL_DAY 08:00' --until '$KILL_DAY 10:30' --no-pager | grep -v 'ollama\\[' | grep -i -E 'earlyoom|oomd|nohang|sending sig|low memory|out of memory|oom|killed process|sigterm|sigkill' | head -100"

  sec "around each kill instant (+-15 s, all units, Ollama lines left out)" \
    "for t in $KILLS; do echo \"--- \$t\"; s=\$(date -d \"$KILL_DAY \$t 15 seconds ago\" '+%F %T'); u=\$(date -d \"$KILL_DAY \$t 15 seconds\" '+%F %T'); sudo journalctl --since \"\$s\" --until \"\$u\" --no-pager | grep -v 'ollama\\[' | head -25; done"

  sec "ollama service: unit and environment" \
    'systemctl cat ollama 2>/dev/null | grep -E "^(ExecStart|Environment|EnvironmentFile|User|MemoryMax|OOMScoreAdjust)"; pid=$(pgrep -o -x ollama); echo "server pid: $pid"; [ -n "$pid" ] && sudo tr "\0" "\n" </proc/$pid/environ | grep -E "^(OLLAMA|CUDA|GGML|LD_LIBRARY)" ; [ -n "$pid" ] && echo "oom_score_adj=$(cat /proc/$pid/oom_score_adj)"'

  sec "graphical session and default target" \
    'systemctl get-default; systemctl is-active display-manager gdm3 2>&1 | paste -sd" "'

  sec "who uses memory now (top 25 by RSS, MiB)" \
    'ps -eo pid,rss,comm,args --sort=-rss | head -26 | awk "NR==1 {print; next} {\$2=int(\$2/1024); print}" | cut -c1-200'

  sec "ZED and action server processes, with their groups and sessions" \
    'ps -eo pid,ppid,pgid,sid,etime,rss,args | grep -E "[r]os2 launch|[c]omponent_container|[z]ed_wrapper|[g]o_to_detected" | cut -c1-200; echo; for f in ~/.cache/rosbot/*.pid; do [ -f "$f" ] && echo "$f: $(cat "$f") alive=$(kill -0 "$(cat "$f")" 2>/dev/null && echo yes || echo no)"; done'

  sec "power mode, clocks, temperatures (milli-degrees)" \
    'sudo nvpmodel -q 2>&1 | head -3; for z in /sys/class/thermal/thermal_zone*; do printf "%s %s\n" "$(cat $z/type 2>/dev/null)" "$(cat $z/temp 2>/dev/null)"; done'

  sec "disk" 'df -h / /usr/share/ollama 2>&1'
} >"$OUT" 2>&1

echo "Scritto $OUT"
echo "Sul Mac: rsync -av husarion@192.168.44.237:benchmarks/$(basename "$OUT") Benchmark/runs_fattibilita/"
