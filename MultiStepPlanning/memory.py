"""Memory guard: do not load a model that does not fit. All memory figures are MiB (1024 x 1024 bytes), like
`free -h` (which prints GiB); `ollama list` prints decimal GB.

The ROSbot has no swap and its root filesystem is an SD card. When memory runs out the kernel drops the
pages of programs and libraries and the whole robot becomes unresponsive (not even SSH answers), so a model that
does not fit must be refused *before* it is loaded.

The numbers are estimates (the real size is shown by `ollama ps` once the model is loaded).
"""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

MIB = 1024 * 1024
DEFAULT_MARGIN_MB = 1024.0  # left for the rest of the stack (ROS, MCP server, client, ZED if running)


def available_mb(meminfo: str | Path = "/proc/meminfo") -> float | None:
    """MemAvailable in MiB (free memory plus what the kernel can reclaim), or None if it cannot be read."""
    try:
        for line in Path(meminfo).read_text().splitlines():
            if line.startswith("MemAvailable:"):
                return int(line.split()[1]) / 1024
    except (OSError, ValueError, IndexError):
        pass
    return None


def estimate_required_mb(size_bytes: int) -> float:
    """Weights (the model file) plus a little for the context and the compute buffers."""
    return size_bytes / MIB * 1.1 + 400


@dataclass
class Verdict:
    ok: bool
    info: str = ""
    message: str = ""


def judge(
    model: str, size_bytes: int, available: float | None, loaded: bool, margin_mb: float = DEFAULT_MARGIN_MB
) -> Verdict:
    """Can the model be (or stay) in memory with `margin_mb` left for everything else?"""
    if available is None or size_bytes <= 0:
        return Verdict(True)  # cannot tell (not Linux, or a cloud model without a size): do not block
    file_mb = size_bytes / MIB
    file_gb = size_bytes / 1e9  # as `ollama list` shows it
    if loaded:
        info = (
            f"Memory: {available:.0f} MiB available with '{model}' already loaded "
            f"(file {file_mb:.0f} MiB = {file_gb:.1f} GB)."
        )
        if available >= margin_mb:
            return Verdict(True, info)
        return Verdict(
            False,
            message=(
                f"Only {available:.0f} MiB of memory are left with '{model}' loaded (at least {margin_mb:.0f} MiB "
                "are needed for the rest). The robot has no swap, so it may freeze. Free memory (README, "
                "'Memory') or install a smaller model; to go on anyway use --no-memory-check."
            ),
        )
    required = estimate_required_mb(size_bytes)
    info = (
        f"Memory: {available:.0f} MiB available; '{model}' needs about {required:.0f} MiB "
        f"(file {file_mb:.0f} MiB = {file_gb:.1f} GB) and {margin_mb:.0f} MiB are kept for the rest."
    )
    if available - required >= margin_mb:
        return Verdict(True, info)
    return Verdict(
        False,
        message=(
            f"The model '{model}' needs about {required:.0f} MiB (file {file_mb:.0f} MiB = {file_gb:.1f} GB) "
            f"but only {available:.0f} MiB of memory are available, and {margin_mb:.0f} MiB must stay free "
            "for the rest. "
            "Loading it could freeze the robot: it has no swap. Free memory (README, 'Memory': for example "
            "stop the ZED or the graphical session) or install a smaller model; to try anyway use "
            "--no-memory-check."
        ),
    )
