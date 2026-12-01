"""deploy/bench_matrix.sh with interface variants mixed in a run: NAME_VARIANT and SCHEMA_VARIANTS."""

from __future__ import annotations

import re

from test_bench_matrix_script import BASH, h  # noqa: F401 - h is a fixture

import pytest

pytestmark = pytest.mark.skipif(BASH is None, reason="bash is not available")

NAME = "look_around=get_zed_object_labels"


def requests_of(result, label):
    """The number of requests the plan lists for a run."""
    for line in result.stdout.splitlines():
        parts = line.split()
        if len(parts) >= 3 and parts[1] == label and parts[2].isdigit():
            return int(parts[2])
    raise AssertionError(f"{label} not in the plan:\n{result.stdout}")


def test_the_name_variant_reaches_the_runner_and_names_the_run(h):  # noqa: F811
    result = h.run("medium", "--yes", "--batch", "nv", "--no-send", NAME_VARIANT=NAME)
    assert result.returncode == 0, result.stderr
    (call,) = h.run_calls()
    assert call[call.index("--name-variant") + 1] == NAME
    assert [row[0] for row in h.manifest("nv")] == ["medium__sweep__names"]
    assert "look_around shown as get_zed_object_labels" in result.stdout


def test_the_schema_variants_reach_the_runner_of_an_llm_as_separate_words(h):  # noqa: F811
    result = h.run("hard", "--yes", "--batch", "sv", "--backend", "llm", "--no-send", SCHEMA_VARIANTS="server,enum")
    assert result.returncode == 0, result.stderr
    (call,) = h.run_calls()
    i = call.index("--schema-variants")
    assert call[i + 1 : i + 3] == ["server", "enum"] and "--schema-variant" not in call
    assert [row[0] for row in h.manifest("sv")] == ["hard__sweep__schemas"]


def test_the_schema_variants_are_ignored_with_a_system_one_model(h):  # noqa: F811
    result = h.run("hard", "--yes", "--batch", "s1sv", "--no-send", SCHEMA_VARIANTS="server,enum")
    assert result.returncode == 0
    assert "SCHEMA_VARIANTS is for an LLM" in result.stderr and "--schema-variants" not in h.run_calls()[0]


def test_the_plan_counts_one_request_per_variant(h):  # noqa: F811
    plain = h.run("sweep", "--dry-run", "--queries", "tag:t1b_name", "--toolsets", "L1 all", REPS="5")
    named = h.run("sweep", "--dry-run", "--queries", "tag:t1b_name", "--toolsets", "L1 all", REPS="5", NAME_VARIANT=NAME)
    assert plain.returncode == 0 and named.returncode == 0, plain.stderr + named.stderr
    label = next(line.split()[1] for line in plain.stdout.splitlines() if re.match(r"^\d+\s", line))
    assert requests_of(plain, label) == 5 * 14 * 2  # 14 queries x 2 tool sets
    assert requests_of(named, label + "__names") == 5 * 14 * 2 * 2


@pytest.mark.parametrize(
    "env, message",
    [
        ({"NAME_VARIANT": "look_around"}, "NAME_VARIANT wants SERVER_NAME=SHOWN_NAME"),
        ({"SCHEMA_VARIANTS": "enum"}, "at least two variants"),
        ({"SCHEMA_VARIANTS": "server,laptop"}, "unknown variant 'laptop'"),
        ({"NAME_VARIANT": NAME, "SCHEMA_VARIANTS": "server,enum"}, "separate runs"),
        ({"SCHEMA_VARIANT": "enum", "SCHEMA_VARIANTS": "server,enum"}, "use one of them"),
    ],
)
def test_wrong_variants_are_refused(h, env, message):  # noqa: F811
    result = h.run("hard", "--dry-run", "--backend", "llm", **env)
    assert result.returncode != 0 and message in result.stderr
