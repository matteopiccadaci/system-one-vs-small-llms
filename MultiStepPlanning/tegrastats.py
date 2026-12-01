"""Records `tegrastats` (Jetson CPU, GPU, RAM, power and temperature) to a log while a benchmark runs.

The log keeps the lines exactly as tegrastats prints them (each starts with its own `MM-DD-YYYY HH:MM:SS`
timestamp, in the robot's local time), so it can be read by any tool that reads tegrastats logs.
"""

from __future__ import annotations

import re
import shutil
import subprocess
import threading
import time
from pathlib import Path

TJ_RE = re.compile(r"\btj@(?P<value>\d+(?:\.\d+)?)C")


class TegrastatsRecorder:
    def __init__(
        self, path: Path, interval_ms: int = 1000, command: str = "tegrastats", append: bool = False
    ) -> None:
        self.path = Path(path)
        self.append = append  # keep the lines already in the log (a resumed run)
        self.interval_ms = interval_ms
        self.command = command
        self.status = "not started"
        self.lines = 0
        self._proc: subprocess.Popen | None = None
        self._thread: threading.Thread | None = None
        self._file = None
        self._last = ""
        self._lock = threading.Lock()

    # ------------------------------------------------------------------ control
    def start(self, first_line_timeout: float = 8.0) -> bool:
        """Start recording. Tries the command as the current user, then with `sudo -n`."""
        if shutil.which(self.command) is None and not Path(self.command).exists():
            self.status = f"unavailable: '{self.command}' not found"
            return False
        problems = []
        for prefix in ([], ["sudo", "-n"]):
            proc = self._spawn(prefix)
            if proc is None:
                continue
            if self._wait_first_line(proc, first_line_timeout):
                self._proc = proc
                self.status = "recording" + (" (with sudo)" if prefix else "")
                return True
            error = self._finish_failed(proc)
            problems.append(f"{' '.join(prefix + [self.command])}: {error}")
        self.status = "unavailable: " + "; ".join(problems)
        return False

    def stop(self) -> None:
        proc, self._proc = self._proc, None
        if proc is not None:
            proc.terminate()
            try:
                proc.wait(timeout=5)
            except subprocess.TimeoutExpired:
                proc.kill()
                proc.wait()
        if self._thread is not None:
            self._thread.join(timeout=5)
            self._thread = None
        if self._file is not None:
            self._file.close()
            self._file = None
        if self.status.startswith("recording"):
            self.status = "stopped"

    # ------------------------------------------------------------------ readings
    @property
    def last_line(self) -> str:
        with self._lock:
            return self._last

    def last_temperature(self) -> float | None:
        """Junction temperature (tj) of the latest sample, in Celsius."""
        match = TJ_RE.search(self.last_line)
        return float(match.group("value")) if match else None

    # ------------------------------------------------------------------ internals
    def _spawn(self, prefix: list[str]) -> subprocess.Popen | None:
        command = [self.command, "--interval", str(self.interval_ms)]
        if shutil.which("stdbuf"):  # without line buffering the samples would arrive in bursts
            command = ["stdbuf", "-oL", *command]
        try:
            proc = subprocess.Popen(
                [*prefix, *command],
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE,
                text=True,
                bufsize=1,
            )
        except OSError:
            return None
        self.path.parent.mkdir(parents=True, exist_ok=True)
        self._file = open(self.path, "a" if self.append else "w", encoding="utf-8")  # noqa: SIM115 - closed in stop()
        self.lines = 0
        self._thread = threading.Thread(target=self._pump, args=(proc,), daemon=True)
        self._thread.start()
        return proc

    def _pump(self, proc: subprocess.Popen) -> None:
        assert proc.stdout is not None
        for line in proc.stdout:
            line = line.rstrip("\n")
            if not line.strip():
                continue
            with self._lock:
                self._last = line
                if self._file is not None and not self._file.closed:
                    self._file.write(line + "\n")
                    self._file.flush()
                    self.lines += 1

    def _wait_first_line(self, proc: subprocess.Popen, timeout: float) -> bool:
        deadline = time.monotonic() + timeout
        while time.monotonic() < deadline:
            if self.lines > 0:
                return True
            if proc.poll() is not None:
                return self.lines > 0
            time.sleep(0.05)
        return self.lines > 0

    def _finish_failed(self, proc: subprocess.Popen) -> str:
        if proc.poll() is None:
            proc.terminate()
        try:
            proc.wait(timeout=3)
        except subprocess.TimeoutExpired:
            proc.kill()
            proc.wait()
        error = ""
        if proc.stderr is not None:
            lines = proc.stderr.read().strip().splitlines()
            error = lines[-1] if lines else ""
        if self._thread is not None:
            self._thread.join(timeout=2)
            self._thread = None
        if self._file is not None:
            self._file.close()
            self._file = None
        return error or f"exited with code {proc.returncode} without output"
