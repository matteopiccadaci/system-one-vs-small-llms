#!/usr/bin/env bash
# One-time setup of the robot for campaign R (Benchmark/PIANO_RIVALUTAZIONE.md, section 5): run it once, it asks the
# sudo password. Everything it writes is a file of its own, removed by --undo.
#   1. earlyoom never kills the ZED, Ollama's server, sshd, the python runners or the robot's drivers, and kills the
#      model's runner first; it looks at the RAM only (10%), not at the tiny zram swap:
#      /etc/systemd/system/earlyoom.service.d/campagna.conf
#   2. sudo without password for what the campaign does unattended (reboot and power off, restart Ollama, read the
#      journal): /etc/sudoers.d/campagna, checked with visudo before it is installed
#   3. no graphical session at boot (multi-user.target; on 02/12 it already was)
#   4. only with --watchdog: the board's hardware watchdog reboots a frozen system after 60 s
#      (/etc/systemd/system.conf.d/campagna-watchdog.conf; takes effect at the next boot)
# On the robot:
#   ~/MCP/ollama-mcp-client/deploy/campagna_setup.sh            # do it (add --watchdog for point 4)
#   ~/MCP/ollama-mcp-client/deploy/campagna_setup.sh --check    # what is in place, changes nothing
#   ~/MCP/ollama-mcp-client/deploy/campagna_setup.sh --undo     # back as before

ETC="${ETC:-/etc}"
SUDO="${SUDO:-sudo}"
SUDO_CHECK="${SUDO_CHECK:-sudo -n}" # how the campaign will call sudo: without a password
SYSTEMCTL="${SYSTEMCTL:-systemctl}"
VISUDO="${VISUDO:-visudo}"
USER_NAME="${USER_NAME:-$(id -un)}"
WATCHDOG_DEV="${WATCHDOG_DEV:-/dev/watchdog}"

EARLYOOM_DROPIN="$ETC/systemd/system/earlyoom.service.d/campagna.conf"
SUDOERS="$ETC/sudoers.d/campagna"
WATCHDOG_CONF="$ETC/systemd/system.conf.d/campagna-watchdog.conf"
# -s 100: only the RAM counts (the zram swap is 256 MB: waiting for it to fill let the robot freeze, pilot of 02/12).
# Spared: the ZED, Ollama's server, sshd, every python (the benchmark runners, the MCP server, the ROS nodes) and the
# robot's drivers; the model's runner is chosen first.
EARLYOOM_LINE='ExecStart=/usr/bin/earlyoom -r 60 -m 10 -s 100 --avoid ^(component_conta|ollama|sshd|python|ros2_control_no|micro_ros_agent|rplidar_node) --prefer ^llama-server'

MODE=setup
WATCHDOG=0
for a in "$@"; do
  case "$a" in
    --check) MODE=check ;;
    --undo) MODE=undo ;;
    --watchdog) WATCHDOG=1 ;;
    -h | --help) sed -n '2,16p' "$0"; exit 0 ;;
    *) echo "!! opzione sconosciuta: $a"; exit 2 ;;
  esac
done

say() { echo "[setup] $*"; }

install_file() { # content destination mode
  local tmp
  tmp="$(mktemp)"
  printf '%s' "$1" >"$tmp"
  $SUDO mkdir -p "$(dirname "$2")" && $SUDO install -m "$3" "$tmp" "$2"
  local rc=$?
  rm -f "$tmp"
  return $rc
}

check() {
  local ok=0
  if [ -f "$EARLYOOM_DROPIN" ] && $SYSTEMCTL show earlyoom -p ExecStart 2>/dev/null | grep -q -- "-s 100 .*component_conta.*python"; then
    say "earlyoom: protegge ZED e runner, guarda solo la RAM (attivo)"
  else
    say "earlyoom: NON protegge la ZED"
    ok=1
  fi
  if [ -f "$SUDOERS" ] && $SUDO_CHECK -l /usr/sbin/shutdown >/dev/null 2>&1 &&
    $SUDO_CHECK -l /usr/bin/systemctl restart ollama >/dev/null 2>&1; then
    say "sudo senza password: riavvio, spegnimento, riavvio di Ollama, journal"
  else
    say "sudo senza password: NON configurato"
    ok=1
  fi
  if [ "$($SYSTEMCTL get-default 2>/dev/null)" = multi-user.target ]; then
    say "interfaccia grafica: spenta all'avvio (multi-user.target)"
  else
    say "interfaccia grafica: accesa all'avvio ($($SYSTEMCTL get-default 2>/dev/null))"
    ok=1
  fi
  if [ -f "$WATCHDOG_CONF" ]; then say "watchdog hardware: configurato"; else say "watchdog hardware: no (facoltativo)"; fi
  return $ok
}

case "$MODE" in
  check)
    check
    exit $?
    ;;
  undo)
    $SUDO rm -f "$EARLYOOM_DROPIN" "$SUDOERS" "$WATCHDOG_CONF"
    $SUDO "$SYSTEMCTL" daemon-reload
    $SUDO "$SYSTEMCTL" restart earlyoom
    say "Tolti i file della campagna; earlyoom è tornato come prima. Il watchdog (se c'era) sparisce al prossimo avvio."
    say "L'avvio senza interfaccia grafica resta (era già così il 02/12)."
    exit 0
    ;;
esac

$SUDO -v || { echo "!! serve la password di sudo"; exit 1; }

# 1. earlyoom
install_file "[Service]
ExecStart=
$EARLYOOM_LINE
" "$EARLYOOM_DROPIN" 0644 || { echo "!! non riesco a scrivere $EARLYOOM_DROPIN"; exit 1; }
$SUDO "$SYSTEMCTL" daemon-reload && $SUDO "$SYSTEMCTL" restart earlyoom
say "earlyoom: non uccide ZED, Ollama, sshd, runner python e driver; sceglie per primo il runner del modello; solo RAM"

# 2. sudo without password, for these commands only
rules="$USER_NAME ALL=(root) NOPASSWD: /usr/sbin/shutdown, /usr/bin/systemctl restart ollama, /usr/bin/journalctl
"
tmp="$(mktemp)"
printf '%s' "$rules" >"$tmp"
if ! $VISUDO -cf "$tmp" >/dev/null 2>&1; then
  rm -f "$tmp"
  echo "!! la regola sudo non passa visudo: non installata"
  exit 1
fi
rm -f "$tmp"
install_file "$rules" "$SUDOERS" 0440 || { echo "!! non riesco a scrivere $SUDOERS"; exit 1; }
say "sudo senza password per: shutdown, systemctl restart ollama, journalctl"

# 3. no graphical session at boot
if [ "$($SYSTEMCTL get-default 2>/dev/null)" != multi-user.target ]; then
  $SUDO "$SYSTEMCTL" set-default multi-user.target
  say "interfaccia grafica: spenta dal prossimo avvio"
fi

# 4. hardware watchdog, if asked and if the board has one
if [ "$WATCHDOG" = 1 ]; then
  if [ -e "$WATCHDOG_DEV" ]; then
    install_file "[Manager]
RuntimeWatchdogSec=60s
" "$WATCHDOG_CONF" 0644 && say "watchdog hardware: attivo dal prossimo avvio (riavvia un sistema bloccato dopo 60 s)"
  else
    say "watchdog hardware: $WATCHDOG_DEV non c'è, salto"
  fi
fi

echo
check && say "Pronto: ~/MCP/ollama-mcp-client/deploy/campagna.sh --dry-run"
