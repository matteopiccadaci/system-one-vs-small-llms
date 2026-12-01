"""Benchmark queries: the request text, which tools are right for it and which arguments they need.

A query lists the tools that count as a right answer (`accepted_tools`; the first one is the *primary*, the one
reported as `expected_tool`). An empty list means the model must NOT use any tool. Expected arguments are checked
only when the model chose the primary tool.

The queries live in `bench_data/queries.json`; the three of the first benchmark are also built in, so the runner
works without the file. See Benchmark/PIANO_SWEEP_TOOL.md.
"""

from __future__ import annotations

import json
import re
from collections.abc import Iterable, Mapping
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

from zed_labels import resolve_zed_label

HERE = Path(__file__).resolve().parent
DEFAULT_QUERIES_FILE = HERE / "bench_data" / "queries.json"
LEGACY_TAG = "legacy"
DEFAULT_LANGS = ("en",)  # queries in other languages stay in the file but are hidden unless asked for


def normalize_value(value: Any) -> str:
    """'The bag.' -> 'bag': lower case, no quotes or final punctuation, no leading article."""
    text = str(value if value is not None else "").strip().strip("\"'").strip().lower().rstrip(".!?")
    return re.sub(r"^(the|a|an)\s+", "", text)


# Arguments that name an object of the ZED camera. The `go_to_detected_object` tool resolves words such as `human`
# or `people` to the label `Person`, so a model that writes them has understood: they count unless the run is strict.
LABEL_ARGUMENTS = frozenset({"target_object"})


def argument_matches(
    name: str, value: Any, accepted: Iterable[str], strict: bool = False
) -> tuple[bool, bool]:
    """Is `value` one of the `accepted` values of argument `name`? Returns (right, only_through_an_alias).

    The exact word (case, article and final dot ignored) always counts. For the arguments that name a ZED object,
    any word that the tool resolves to the same label counts too, unless `strict`.
    """
    accepted = set(accepted)
    if normalize_value(value) in accepted:
        return True, False
    if strict or name not in LABEL_ARGUMENTS:
        return False, False
    label = resolve_zed_label(str(value if value is not None else ""))
    if label and label in {resolve_zed_label(a) for a in accepted}:
        return True, True
    return False, False


@dataclass(frozen=True)
class QuerySpec:
    id: str
    text: str
    accepted_tools: tuple[str, ...] = ()  # empty: no tool must be used
    args: Mapping[str, frozenset[str]] = field(
        default_factory=dict
    )  # argument -> accepted values (normalized)
    lang: str = "en"
    tags: tuple[str, ...] = ()
    group: str = ""  # paraphrases of the same request share a group (default: the primary tool)

    @property
    def primary(self) -> str:
        return self.accepted_tools[0] if self.accepted_tools else ""

    @property
    def expects_tool(self) -> bool:
        return bool(self.accepted_tools)

    def as_dict(self) -> dict[str, Any]:
        return {
            "id": self.id,
            "text": self.text,
            "lang": self.lang,
            "accepted_tools": list(self.accepted_tools),
            "args": {k: sorted(v) for k, v in self.args.items()},
            "tags": list(self.tags),
            "group": self.group,
        }


def make_query(
    id: str,
    text: str,
    accepted_tools: Iterable[str] = (),
    args: Mapping[str, Iterable[str]] | None = None,
    lang: str = "en",
    tags: Iterable[str] = (),
    group: str = "",
) -> QuerySpec:
    tools = tuple(accepted_tools)
    expected = {name: frozenset(normalize_value(v) for v in values) for name, values in (args or {}).items()}
    if expected and not tools:
        raise ValueError(f"Query '{id}': arguments are expected but no tool is")
    return QuerySpec(
        id, text, tools, expected, lang, tuple(tags), group or (tools[0] if tools else "no_tool")
    )


# The three queries of the first benchmark, with the same pass rule.
LEGACY_QUERIES: dict[str, QuerySpec] = {
    q.id: q
    for q in (
        make_query("simple", "Which are the available topics?", ["get_topics"], tags=[LEGACY_TAG]),
        make_query("medium", "What do you see?", ["get_zed_object_labels"], tags=[LEGACY_TAG]),
        make_query(
            "hard",
            "Go towards the bag.",
            ["go_to_detected_object"],
            args={"target_object": ["bag", "bags"]},
            tags=[LEGACY_TAG],
        ),
    )
}


def parse_queries(data: Mapping[str, Any]) -> dict[str, QuerySpec]:
    items = data.get("queries")
    if not isinstance(items, list) or not items:
        raise ValueError("The queries file must have a non-empty 'queries' list")
    queries: dict[str, QuerySpec] = {}
    for item in items:
        if not isinstance(item, dict) or not item.get("id") or not str(item.get("text", "")).strip():
            raise ValueError(f"Every query needs an 'id' and a 'text': {item!r}")
        qid = str(item["id"])
        if qid in queries:
            raise ValueError(f"Duplicate query id '{qid}'")
        queries[qid] = make_query(
            qid,
            str(item["text"]),
            item.get("accepted_tools") or [],
            item.get("args"),
            str(item.get("lang") or "en"),
            item.get("tags") or [],
            str(item.get("group") or ""),
        )
    return queries


def load_queries(path: Path | str | None = None) -> dict[str, QuerySpec]:
    """The queries of a JSON file; without a path, the bundled file, or the three built-in ones."""
    if path is None:
        if not DEFAULT_QUERIES_FILE.is_file():
            return dict(LEGACY_QUERIES)
        path = DEFAULT_QUERIES_FILE
    return parse_queries(json.loads(Path(path).read_text(encoding="utf-8")))


def resolve_langs(values: Iterable[str] | None) -> tuple[str, ...] | None:
    """The languages a run may use: none given -> English only; `all` -> every language (None)."""
    if not values:
        return DEFAULT_LANGS
    wanted = tuple(v.lower() for v in values)
    return None if "all" in wanted else wanted


def select_queries(
    queries: Mapping[str, QuerySpec],
    ids: Iterable[str] | None = None,
    tags: Iterable[str] | None = None,
    langs: Iterable[str] | None = DEFAULT_LANGS,
) -> list[QuerySpec]:
    """Queries by id (in the order given) or by tag; by default the ones of the first benchmark.

    Selection by tag only returns queries written in one of `langs` (default: English; None: any language).
    Ids are explicit, so they are honoured whatever the language.
    """
    if ids:
        missing = [i for i in ids if i not in queries]
        if missing:
            raise ValueError(f"Unknown query id(s): {', '.join(missing)}. Known: {', '.join(queries)}")
        return [queries[i] for i in ids]
    wanted = set(tags or [LEGACY_TAG])
    allowed = None if langs is None else set(langs)
    chosen = [q for q in queries.values() if wanted & set(q.tags) and (allowed is None or q.lang in allowed)]
    if not chosen:
        where = "" if allowed is None else f" in {', '.join(sorted(allowed))}"
        raise ValueError(f"No query has the tag(s): {', '.join(sorted(wanted))}{where}")
    return chosen


def required_tools(queries: Iterable[QuerySpec]) -> list[str]:
    """Every tool that is a right answer for some of the queries, once, in order of appearance."""
    seen: dict[str, None] = {}
    for query in queries:
        for tool in query.accepted_tools:
            seen.setdefault(tool)
    return list(seen)
