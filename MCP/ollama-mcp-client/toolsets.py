"""Tool sets for the benchmark: which tools the model is shown, from few to many.

Two ways to make them (see Benchmark/PIANO_SWEEP_TOOL.md):

* **tiers** (`--tool-set L1 L2 ...`): the file `bench_data/toolsets.json` lists ordered groups of tools; level k is
  the required tools plus the groups 1..k, so the levels are nested;
* **random distractors** (`--tool-count 10 20 30 --distractor-seeds 1 2 3`): for each seed the tools that are not
  required are shuffled once and the set of size N takes the first N - |required| of them, so for one seed the
  sets are nested, and different seeds say how much *which* distractors are added matters.

The *required* tools (the right answers of the queries being run) are in every set: only the distractors change.
"""

from __future__ import annotations

import json
import random
from collections.abc import Iterable, Sequence
from dataclasses import dataclass, field
from pathlib import Path

from tools import ToolSpec

HERE = Path(__file__).resolve().parent
DEFAULT_TOOLSETS_FILE = HERE / "bench_data" / "toolsets.json"

# A System One choice question takes 2 to 255 options and `no_tool` is one of them.
S1_MAX_OPTIONS = 255
S1_MAX_TOOLS = S1_MAX_OPTIONS - 1

ALL_LABEL = "all"
VARIANT_SEPARATOR = "~"  # `L1~enum`: the tool set L1 shown with an interface variant (see bench.InterfaceVariant)


@dataclass(frozen=True)
class ToolSet:
    label: str
    specs: tuple[ToolSpec, ...]  # in the order of the MCP server
    seed: int | None = None  # seed of the distractor permutation (random sets only)
    # An interface variant shows the same tools in another way (a tool renamed, a schema with an enum). `specs` stay
    # the server's (they are what the answers are judged on); `shown` is what the model reads.
    shown: tuple[ToolSpec, ...] | None = None
    variant: str = ""

    @property
    def names(self) -> tuple[str, ...]:
        return tuple(s.name for s in self.specs)

    @property
    def seen(self) -> tuple[ToolSpec, ...]:
        """The tools as the model reads them (the server's, unless an interface variant changes them)."""
        return self.shown if self.shown is not None else self.specs

    @property
    def base_label(self) -> str:
        """The label without the interface variant: the variants of one set share it, and so the tool order."""
        suffix = VARIANT_SEPARATOR + self.variant
        return self.label[: -len(suffix)] if self.variant and self.label.endswith(suffix) else self.label

    @property
    def count(self) -> int:
        return len(self.specs)

    @property
    def chars(self) -> int:
        """Size of what the model reads about the tools (descriptions and schemas), a proxy for the prompt."""
        return sum(
            len(s.description) + len(json.dumps(s.input_schema, ensure_ascii=False)) for s in self.seen
        )


@dataclass
class ToolSetConfig:
    families: dict[str, list[str]] = field(default_factory=dict)  # tools that are easily confused
    tiers: list[tuple[str, list[str]]] = field(default_factory=list)  # (label, tools added by this tier)

    def families_of(self, tool: str) -> set[str]:
        return {name for name, tools in self.families.items() if tool in tools}

    def related(self, a: str, b: str) -> bool:
        """Do the two tools share a family?"""
        return bool(self.families_of(a) & self.families_of(b))


def load_toolset_config(path: Path | str | None = None) -> ToolSetConfig:
    if path is None:
        if not DEFAULT_TOOLSETS_FILE.is_file():
            return ToolSetConfig()
        path = DEFAULT_TOOLSETS_FILE
    data = json.loads(Path(path).read_text(encoding="utf-8"))
    families = {str(k): [str(t) for t in v] for k, v in (data.get("families") or {}).items()}
    tiers: list[tuple[str, list[str]]] = []
    for tier in data.get("tiers") or []:
        if not isinstance(tier, dict) or not tier.get("name"):
            raise ValueError(f"Every tier needs a 'name': {tier!r}")
        tiers.append((str(tier["name"]), [str(t) for t in tier.get("add") or []]))
    labels = [label for label, _ in tiers]
    if len(set(labels)) != len(labels):
        raise ValueError("Tier names must be unique")
    return ToolSetConfig(families, tiers)


def _by_name(specs: Sequence[ToolSpec]) -> dict[str, ToolSpec]:
    return {s.name: s for s in specs}


def check_required(specs: Sequence[ToolSpec], required: Iterable[str]) -> None:
    missing = [t for t in required if t not in _by_name(specs)]
    if missing:
        raise ValueError(f"The queries need tools that the MCP server does not have: {', '.join(missing)}")


def _make(label: str, specs: Sequence[ToolSpec], keep: set[str], seed: int | None = None) -> ToolSet:
    return ToolSet(label, tuple(s for s in specs if s.name in keep), seed)


def full_set(specs: Sequence[ToolSpec]) -> ToolSet:
    return ToolSet(ALL_LABEL, tuple(specs))


def tier_sets(
    specs: Sequence[ToolSpec], config: ToolSetConfig, required: Iterable[str], labels: Sequence[str]
) -> tuple[list[ToolSet], list[str]]:
    """The nested sets for the tier `labels`, and notes about the ones that were skipped.

    The sets are cumulative: asking for `L3` alone still means required + L1 + L2 + L3.
    """
    known = _by_name(specs)
    required = list(required)
    check_required(specs, required)
    tier_names = [label for label, _ in config.tiers]
    unknown = [label for label in labels if label not in tier_names]
    if unknown:
        raise ValueError(
            f"Unknown tool set(s): {', '.join(unknown)}. Known: {', '.join(tier_names) or '(none)'}"
        )
    for label, add in config.tiers:
        bad = [t for t in add if t != "*" and t not in known]
        if bad:
            raise ValueError(f"Tier {label} names tools that the MCP server does not have: {', '.join(bad)}")

    sets: list[ToolSet] = []
    notes: list[str] = []
    accumulated = set(required)
    last: tuple[str, frozenset[str]] | None = None  # the last level that was kept
    for label, add in config.tiers:
        accumulated |= set(known) if "*" in add else set(add)
        if label not in labels:
            continue
        current = frozenset(accumulated)
        if last is not None and current == last[1]:
            notes.append(
                f"{label} has the same tools as {last[0]} (the required ones already include what it adds): skipped"
            )
            continue
        last = (label, current)
        sets.append(_make(label, specs, set(current)))
    return sets, notes


def random_sets(
    specs: Sequence[ToolSpec], required: Iterable[str], counts: Sequence[int], seeds: Sequence[int]
) -> list[ToolSet]:
    """Sets of N tools: the required ones plus N - |required| distractors drawn with each seed."""
    required = list(required)
    check_required(specs, required)
    others = sorted(s.name for s in specs if s.name not in set(required))
    sets = []
    for seed in seeds:
        shuffled = list(others)
        random.Random(seed).shuffle(shuffled)
        for n in sorted(set(counts)):
            if n < len(required):
                raise ValueError(
                    f"A set of {n} tools is too small: {len(required)} are required by the queries "
                    f"({', '.join(required)})"
                )
            if n > len(specs):
                raise ValueError(f"A set of {n} tools is too big: the MCP server has {len(specs)}")
            keep = set(required) | set(shuffled[: n - len(required)])
            sets.append(_make(f"n{n}-s{seed}", specs, keep, seed))
    return sets


def check_backend_limits(sets: Iterable[ToolSet], backend: str) -> None:
    """System One cannot take more than 254 tools (255 options with `no_tool`)."""
    if backend != "s1":
        return
    too_big = [s for s in sets if s.count > S1_MAX_TOOLS]
    if too_big:
        raise ValueError(
            f"System One takes at most {S1_MAX_TOOLS} tools ({S1_MAX_OPTIONS} options with no_tool); "
            f"too big: {', '.join(f'{s.label} ({s.count})' for s in too_big)}"
        )
