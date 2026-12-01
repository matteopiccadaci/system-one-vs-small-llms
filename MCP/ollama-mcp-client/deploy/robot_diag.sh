#!/bin/bash
# Read-only diagnostics of the ROSbot: network, services, logs and disk.
# Writes the result to diag-out.txt next to this script (e.g. on a USB stick).
# Usage (as root):  bash /mnt/d.sh
# It does not modify anything on the system. Wi-Fi passwords in the netplan files are redacted.

OUT="$(cd "$(dirname "$0")" && pwd)/diag-out.txt"
exec >"$OUT" 2>&1

TMO=""
command -v timeout >/dev/null 2>&1 && TMO="timeout 20"

sec() {
  echo
  echo "=== $1"
  $TMO bash -c "$1" 2>&1 || echo "[exit $?]"
}

date
sec 'uptime'
sec 'uname -r'
sec 'ip -br addr'
sec 'ip route'
sec 'ls /sys/class/net'
sec 'nmcli -t device status'
sec 'nmcli connection show'
sec 'iw dev'
sec 'rfkill list'
sec 'systemctl is-active ssh NetworkManager systemd-networkd wpa_supplicant rosbridge ollama'
sec 'systemctl status ssh --no-pager -l | head -30'
sec 'systemctl --failed --no-pager'
sec 'ss -ltnp'
sec 'ufw status'
sec 'findmnt -no TARGET,OPTIONS /'
sec 'df -h / /boot'
sec 'free -h'
sec 'dpkg --audit'
sec 'ls -l /dev/nvgpu/igpu0 /etc/udev/rules.d/99-nvgpu.rules'
sec 'ls /etc/netplan; for f in /etc/netplan/*.yaml; do echo "--- $f"; sed -E "s/((password|psk)[^:]*:).*/\1 REDACTED/I" "$f"; done'
sec 'journalctl --list-boots --no-pager | tail -5'
sec 'journalctl -b -p err --no-pager | tail -80'
sec 'journalctl -b -u NetworkManager -u systemd-networkd -u wpa_supplicant -u ssh --no-pager | tail -120'
sec 'dmesg | grep -i -E "oom|out of memory|undervolt|over-current|thermal|panic|eth[0-9]|wlan|link (is|up|down)" | tail -60'

echo
echo "=== fine"
sync
