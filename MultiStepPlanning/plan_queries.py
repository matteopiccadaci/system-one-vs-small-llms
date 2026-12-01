"""Planning queries: a request that needs two or three tools one after the other, and how a plan is judged.

A query lists the *steps* the plan must have. A step is the tools that count as right for it (`tools`, the first one is
the *primary*) and the arguments expected when the primary tool is chosen (the same rule as `queries.py`). The steps
are in order unless the query says `"ordered": false` ("check the battery and tell me what you see").

A plan is right (`passed`) when it has exactly the expected steps: the right tool at each step (in order, if the query
is ordered) and, where arguments are expected, the right ones. A step more or less than expected makes it wrong:
the study is about whether the model plans the whole request and then stops.

The queries live in `bench_data/plan_queries.json`.
"""

from __future__ import annotations

import json
from collections.abc import Iterable, Mapping, Sequence
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Protocol

from queries import DEFAULT_LANGS, argument_matches, normalize_value

HERE = Path(__file__).resolve().parent
DEFAULT_PLAN_QUERIES_FILE = HERE / "bench_data" / "plan_queries.json"
PLAN_TAG = "plan"

# How a plan can be wrong (the value of `error_class`; `ok` for a right plan).
ERROR_CLASSES = (
    "ok",
    "no_tool",  # nothing was planned
    "too_short",  # the steps made are right, but the plan stops before the end
    "too_long",  # the whole plan is there, then more steps follow
    "wrong_order",  # the right tools, in another order
    "wrong_args",  # the right tools, with a wrong argument
    "wrong_tool",  # a tool that no step asked for (or the right one in the wrong place, plus other errors)
    "not_in_set",  # a tool the model was not shown
    "unknown_tool",  # a tool that does not exist
    "request_failed",  # the request itself failed (timeout, HTTP error...)
)


class Step(Protocol):
    """What the evaluation needs of a step that a model planned."""

    tool: str
    arguments: Mapping[str, Any]


@dataclass(frozen=True)
class PlanStep:
    tools: tuple[str, ...]  # tools that are right for this step
    args: Mapping[str, frozenset[str]] = field(
        default_factory=dict
    )  # argument -> accepted values (normalized)

    @property
    def primary(self) -> str:
        return self.tools[0]

    def as_dict(self) -> dict[str, Any]:
        data: dict[str, Any] = {"tools": list(self.tools)}
        if self.args:
            data["args"] = {k: sorted(v) for k, v in self.args.items()}
        return data


@dataclass(frozen=True)
class PlanQuery:
    id: str
    text: str
    steps: tuple[PlanStep, ...]
    ordered: bool = True
    lang: str = "en"
    tags: tuple[str, ...] = ()

    @property
    def expected(self) -> str:
        """The plan as a line, e.g. `go_to_detected_object>move_robot` (`+` between tools that are alternatives)."""
        return ">".join("+".join(step.tools) for step in self.steps)

    @property
    def tools(self) -> list[str]:
        """Every tool that is right for some step, once, in order of appearance."""
        seen: dict[str, None] = {}
        for step in self.steps:
            for tool in step.tools:
                seen.setdefault(tool)
        return list(seen)

    def as_dict(self) -> dict[str, Any]:
        return {
            "id": self.id,
            "text": self.text,
            "lang": self.lang,
            "ordered": self.ordered,
            "tags": list(self.tags),
            "steps": [s.as_dict() for s in self.steps],
        }


def make_plan_query(
    id: str,
    text: str,
    steps: Iterable[Mapping[str, Any]],
    ordered: bool = True,
    lang: str = "en",
    tags: Iterable[str] = (),
) -> PlanQuery:
    built: list[PlanStep] = []
    for item in steps:
        tools = tuple(str(t) for t in item.get("tools") or [])
        if not tools:
            raise ValueError(f"Query '{id}': every step needs at least one tool")
        args = {
            str(name): frozenset(normalize_value(v) for v in values)
            for name, values in (item.get("args") or {}).items()
        }
        built.append(PlanStep(tools, args))
    if not built:
        raise ValueError(f"Query '{id}' has no steps")
    return PlanQuery(id, text, tuple(built), bool(ordered), lang, tuple(tags))


def parse_plan_queries(data: Mapping[str, Any]) -> dict[str, PlanQuery]:
    items = data.get("queries")
    if not isinstance(items, list) or not items:
        raise ValueError("The queries file must have a non-empty 'queries' list")
    queries: dict[str, PlanQuery] = {}
    for item in items:
        if not isinstance(item, dict) or not item.get("id") or not str(item.get("text", "")).strip():
            raise ValueError(f"Every query needs an 'id' and a 'text': {item!r}")
        qid = str(item["id"])
        if qid in queries:
            raise ValueError(f"Duplicate query id '{qid}'")
        queries[qid] = make_plan_query(
            qid,
            str(item["text"]),
            item.get("steps") or [],
            item.get("ordered", True),
            str(item.get("lang") or "en"),
            item.get("tags") or [],
        )
    return queries


def load_plan_queries(path: Path | str | None = None) -> dict[str, PlanQuery]:
    path = Path(path) if path else DEFAULT_PLAN_QUERIES_FILE
    if not path.is_file():
        raise ValueError(f"{path} does not exist")
    return parse_plan_queries(json.loads(path.read_text(encoding="utf-8")))


def select_plan_queries(
    queries: Mapping[str, PlanQuery],
    ids: Iterable[str] | None = None,
    tags: Iterable[str] | None = None,
    langs: Iterable[str] | None = DEFAULT_LANGS,
) -> list[PlanQuery]:
    """Queries by id (in the order given, whatever their language) or by tag (default `plan`, English only)."""
    if ids:
        missing = [i for i in ids if i not in queries]
        if missing:
            raise ValueError(f"Unknown query id(s): {', '.join(missing)}. Known: {', '.join(queries)}")
        return [queries[i] for i in ids]
    wanted = set(tags or [PLAN_TAG])
    allowed = None if langs is None else set(langs)
    chosen = [q for q in queries.values() if wanted & set(q.tags) and (allowed is None or q.lang in allowed)]
    if not chosen:
        raise ValueError(f"No query has the tag(s): {', '.join(sorted(wanted))}")
    return chosen


def required_plan_tools(queries: Iterable[PlanQuery]) -> list[str]:
    """Every tool that is right for some step of some query, once, in order of appearance."""
    seen: dict[str, None] = {}
    for query in queries:
        for tool in query.tools:
            seen.setdefault(tool)
    return list(seen)


# --------------------------------------------------------------------------------------
# Judging a plan
# --------------------------------------------------------------------------------------


@dataclass
class PlanEvaluation:
    passed: bool  # exactly the expected steps, tools and arguments right
    tools_ok: bool  # exactly the expected number of steps, with the right tools (arguments aside)
    args_ok: bool | None  # None: no expected argument could be checked
    first_ok: bool  # the first step made is a right one
    matched: int  # expected steps that were met (tool and arguments)
    made: int
    expected: int
    extra: int  # steps made beyond the expected number
    missing: int  # expected steps that the plan did not reach (by number)
    repeated: int  # steps identical (tool and arguments) to an earlier one


def _args_right(step: PlanStep, made: Step, strict: bool) -> bool | None:
    """Are the arguments right? None when there is nothing to check (no expected argument, or not the primary tool)."""
    if not step.args or made.tool != step.primary:
        return None
    return all(
        argument_matches(name, made.arguments.get(name), accepted, strict)[0]
        for name, accepted in step.args.items()
    )


def _match(
    query: PlanQuery, made: Sequence[Step], strict: bool, ordered: bool
) -> list[tuple[int, bool | None] | None]:
    """For each expected step, which step made meets its tool: (index in `made`, arguments right or None), or None."""
    found: list[tuple[int, bool | None] | None] = []
    if ordered:
        for i, step in enumerate(query.steps):
            ok = i < len(made) and made[i].tool in step.tools
            found.append((i, _args_right(step, made[i], strict)) if ok else None)
        return found
    used: set[int] = set()
    for step in query.steps:
        best: tuple[int, bool | None] | None = None
        for j, candidate in enumerate(made):
            if j in used or candidate.tool not in step.tools:
                continue
            args = _args_right(step, candidate, strict)
            if best is None or (args is not False and best[1] is False):
                best = (j, args)  # one with the arguments right is better than one with them wrong
            if args is not False:
                break
        if best is not None:
            used.add(best[0])
        found.append(best)
    return found


def _signature(step: Step) -> str:
    args = {k: normalize_value(v) for k, v in step.arguments.items()}
    return json.dumps([step.tool, args], sort_keys=True, ensure_ascii=False)


def evaluate_plan(query: PlanQuery, made: Sequence[Step], strict_args: bool = False) -> PlanEvaluation:
    """Compare the steps a model planned with the ones the query expects."""
    found = _match(query, made, strict_args, query.ordered)
    expected = len(query.steps)
    right = [m for m in found if m is not None and m[1] is not False]
    tool_matches = [m for m in found if m is not None]
    checked = [m[1] for m in tool_matches if m[1] is not None]
    seen: set[str] = set()
    repeated = 0
    for step in made:
        signature = _signature(step)
        repeated += signature in seen
        seen.add(signature)
    first = _match(query, made[:1], strict_args, False) if made else []
    first_ok = any(m is not None and m[1] is not False for m in first)
    if query.ordered:  # in an ordered plan the first step made must also be the first one expected
        first_ok = first_ok and found[0] is not None and found[0][1] is not False
    return PlanEvaluation(
        passed=len(made) == expected and len(right) == expected,
        tools_ok=len(made) == expected and len(tool_matches) == expected,
        args_ok=all(checked) if checked else None,
        first_ok=first_ok,
        matched=len(right),
        made=len(made),
        expected=expected,
        extra=max(0, len(made) - expected),
        missing=max(0, expected - len(made)),
        repeated=repeated,
    )


def classify_plan(
    query: PlanQuery,
    made: Sequence[Step],
    *,
    exposed: Iterable[str] | None = None,
    known: Iterable[str] | None = None,
    strict_args: bool = False,
) -> str:
    """One of ERROR_CLASSES: how a plan went wrong (or `ok`)."""
    if evaluate_plan(query, made, strict_args).passed:
        return "ok"
    if not made:
        return "no_tool"
    known_set = None if known is None else set(known)
    exposed_set = None if exposed is None else set(exposed)
    if known_set is not None and any(step.tool not in known_set for step in made):
        return "unknown_tool"
    if exposed_set is not None and any(step.tool not in exposed_set for step in made):
        return "not_in_set"
    expected = len(query.steps)
    count = len(made)
    in_order = _match(query, made, strict_args, query.ordered)
    unordered = _match(query, made, strict_args, False)
    complete = all(m is not None for m in in_order)  # every expected step has its tool, where it must be
    anything_goes = all(m is not None for m in unordered)  # ... or somewhere in the plan
    if count == expected:
        if complete:
            return "wrong_args"
        return "wrong_order" if anything_goes else "wrong_tool"
    if count < expected:
        # Every step made is a right one: the plan only stops too early.
        used = sum(m is not None for m in in_order)
        return "too_short" if used == count else "wrong_tool"
    if complete:
        return "too_long"
    return "wrong_order" if anything_goes else "wrong_tool"
