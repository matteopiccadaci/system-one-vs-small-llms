"""deploy/bench_models.sh, run with stand-ins for ollama and for bench_matrix.sh (no robot, no model needed)."""

from __future__ import annotations

import os
import shutil
import signal
import stat
import subprocess
import time
from pathlib import Path

import pytest

SCRIPT = Path(__file__).resolve().parents[1] / "deploy" / "bench_models.sh"
BASH = shutil.which("bash")
pytestmark = pytest.mark.skipif(BASH is None, reason="bash is not available")

OLLAMA_STUB = """#!/usr/bin/env bash
echo "ollama $*" >>"$STUB_LOG"
state="$STUB_STATE"; touch "$state"
case "$1" in
  list)
    [ -n "${STUB_LIST_FAIL:-}" ] && { echo "could not connect to ollama" >&2; exit 1; }
    echo "NAME ID SIZE MODIFIED"
    while IFS= read -r m; do [ -n "$m" ] && echo "$m abc123 1.0 GB 2 days ago"; done <"$state" ;;
  stop) exit 0 ;;
  rm)
    [ "$2" = "${STUB_RM_FAIL:-}" ] && exit 1
    grep -vxF -- "$2" "$state" >"$state.tmp"; mv "$state.tmp" "$state" ;;
  pull)
    [ "$2" = "${STUB_PULL_FAIL:-}" ] && exit 1
    if [ "$2" = "${STUB_PULL_FLAKY:-}" ] && [ ! -f "$state.flaky" ]; then touch "$state.flaky"; exit 1; fi
    n="$2"; case "$n" in *:*) ;; *) n="$n:latest" ;; esac
    echo "$n" >>"$state" ;;
esac
exit 0
"""

MATRIX_STUB = """#!/usr/bin/env bash
echo "matrix $* | installed=$(tr '\\n' ' ' <"$STUB_STATE")| REPS=${REPS-unset} DELAY=${DELAY-unset}" >>"$STUB_LOG"
batch="$*"  # what the failures are matched against: the whole command line
if [ -n "${STUB_MATRIX_SLEEP:-}" ]; then echo $$ >"$STUB_MATRIX_PID"; sleep "$STUB_MATRIX_SLEEP"; fi
if [ -n "${STUB_MATRIX_FAIL:-}" ] && printf '%s' "$batch" | grep -q "$STUB_MATRIX_FAIL"; then exit 1; fi
if [ -n "${STUB_MATRIX_FLAKY:-}" ] && printf '%s' "$batch" | grep -q "$STUB_MATRIX_FLAKY" \\
  && [ ! -f "$STUB_STATE.mflaky" ]; then touch "$STUB_STATE.mflaky"; exit 1; fi
exit 0
"""


POWEROFF_STUB = """#!/usr/bin/env bash
echo "poweroff $*" >>"$STUB_LOG"
exit "${STUB_POWEROFF_RC:-0}"
"""

CHECK_STUB = """#!/usr/bin/env bash
exit "${STUB_SUDO_RC:-0}"
"""


class Harness:
    def __init__(self, tmp: Path) -> None:
        tmp.mkdir(parents=True, exist_ok=True)
        self.tmp = tmp
        self.out = tmp / "benchmarks"
        self.log = tmp / "calls.log"
        self.state = tmp / "installed.txt"
        for name, body in (
            ("ollama", OLLAMA_STUB),
            ("bench_matrix.sh", MATRIX_STUB),
            ("poweroff", POWEROFF_STUB),
            ("sudo_check", CHECK_STUB),
        ):
            path = tmp / name
            path.write_text(body)
            path.chmod(path.stat().st_mode | stat.S_IEXEC)
        dropped = (
            "SEND_TO",
            "SEND_DIR",
            "BATCH",
            "REPS",
            "DELAY",
            "NAME",
            "OLLAMA",
            "MATRIX",
            "POWEROFF_CMD",
            "POWEROFF_CHECK",
        )
        self.env = {
            **{k: v for k, v in os.environ.items() if k not in dropped},
            "OUT_DIR": str(self.out),
            "OLLAMA": str(tmp / "ollama"),
            "MATRIX": str(tmp / "bench_matrix.sh"),
            "POWEROFF_CMD": str(tmp / "poweroff"),
            "POWEROFF_CHECK": str(tmp / "sudo_check"),
            "PULL_WAIT": "0",
            "RETRY_WAIT": "0",
            "STUB_LOG": str(self.log),
            "STUB_STATE": str(self.state),
            "STUB_MATRIX_PID": str(tmp / "matrix.pid"),
        }

    def install(self, *models: str) -> None:
        self.state.write_text("".join(f"{m}\n" for m in models))

    def run(self, *args: str, input: str | None = None, **env: str) -> subprocess.CompletedProcess:
        # A session of its own: without a terminal the script cannot ask anything (the tests say --yes).
        return subprocess.run(
            [BASH, str(SCRIPT), *args],
            env={**self.env, **env},
            capture_output=True,
            text=True,
            input=input,
            stdin=None if input is not None else subprocess.DEVNULL,
            timeout=60,
            start_new_session=True,
        )

    def calls(self, *kinds: str) -> list[str]:
        lines = self.log.read_text().splitlines() if self.log.exists() else []
        return [line for line in lines if line.split(" ")[0:2] and any(line.startswith(k) for k in kinds)]

    def mutations(self) -> list[str]:
        """What changed the robot: removals, downloads and runs, in order (listing is not a change)."""
        return self.calls("ollama stop", "ollama rm", "ollama pull", "matrix")

    def status(self, name: str) -> list[list[str]]:
        lines = (self.out / f"{name}.models.csv").read_text().splitlines()[1:]
        return [line.split(",") for line in lines]


@pytest.fixture
def h(tmp_path: Path) -> Harness:
    return Harness(tmp_path)


def matrix_line(
    model_batch: str, tests: str, installed: str, reps: str = "unset", delay: str = "unset"
) -> str:
    return (
        f"matrix sweep --queries {tests} --batch {model_batch} --yes | installed={installed} "
        f"| REPS={reps} DELAY={delay}"
    )


def test_each_model_replaces_the_previous_one_and_is_benchmarked_alone(h):
    h.install("old:1b")
    result = h.run("--name", "w", "--yes", "-m", "a:1b simple,medium", "-m", "b:2b hard")
    assert result.returncode == 0, result.stderr
    assert h.mutations() == [
        "ollama stop old:1b",
        "ollama rm old:1b",
        "ollama pull a:1b",
        matrix_line("w_a-1b", "simple medium", "a:1b"),
        "ollama stop a:1b",
        "ollama rm a:1b",
        "ollama pull b:2b",
        matrix_line("w_b-2b", "hard", "b:2b"),
    ]
    assert [row[:3] for row in h.status("w")] == [["a:1b", "done", "0"], ["b:2b", "done", "0"]]
    assert h.state.read_text().split() == ["b:2b"]  # the last one stays
    assert "a:1b simple,medium" in (h.out / "w.plan").read_text()
    assert "Every model is done" in result.stdout


def test_a_model_that_is_already_installed_is_not_downloaded_and_the_others_are_removed(h):
    h.install("a:latest", "extra:7b")
    result = h.run("--name", "w", "--yes", "-m", "a simple")  # "a" is "a:latest" for Ollama
    assert result.returncode == 0, result.stderr
    assert h.mutations() == [
        "ollama stop extra:7b",
        "ollama rm extra:7b",
        matrix_line("w_a", "simple", "a:latest"),
    ]
    assert "already installed" in result.stdout


def test_names_are_compared_without_regard_to_case(h):
    h.install("hf.co/user/repo:q4_k_m")
    result = h.run("--name", "w", "--yes", "-m", "hf.co/User/Repo:Q4_K_M simple")
    assert result.returncode == 0, result.stderr
    assert [c for c in h.mutations() if c.startswith("ollama")] == []
    assert h.status("w")[0][3] == "w_hf.co-User-Repo-Q4_K_M"  # a folder name without slashes or colons


def test_without_tests_the_default_ones_are_run(h):
    result = h.run("--name", "w", "--yes", "-m", "a:1b")
    assert result.returncode == 0, result.stderr
    assert h.calls("matrix")[0].startswith("matrix sweep --queries simple medium hard ext --batch w_a-1b")


def test_the_variables_of_a_line_reach_that_model_only(h):
    result = h.run("--name", "w", "--yes", "-m", "a:1b simple REPS=3 DELAY=1", "-m", "b:2b simple")
    assert result.returncode == 0, result.stderr
    first, second = h.calls("matrix")
    assert first.endswith("| REPS=3 DELAY=1") and second.endswith("| REPS=unset DELAY=unset")


def test_the_environment_of_the_caller_applies_to_every_model_unless_the_line_says_otherwise(h):
    result = h.run(
        "--name", "w", "--yes", "-m", "a:1b simple", "-m", "b:2b simple REPS=2", REPS="7", DELAY="4"
    )
    assert result.returncode == 0, result.stderr
    first, second = h.calls("matrix")
    assert first.endswith("| REPS=7 DELAY=4") and second.endswith("| REPS=2 DELAY=4")


def test_the_arguments_after_two_dashes_go_to_the_matrix_script(h):
    result = h.run("--name", "w", "--yes", "-m", "a:1b simple", "--", "--toolsets", "L1 all")
    assert result.returncode == 0, result.stderr
    assert h.calls("matrix")[0].startswith(
        "matrix sweep --queries simple --batch w_a-1b --yes --toolsets L1 all |"
    )


def test_the_plan_can_come_from_the_standard_input_with_comments_and_empty_lines(h):
    plan = "# the weekend\n\na:1b  simple,medium   # first\n  b:2b   ext  DELAY=1\n"
    result = h.run("--name", "w", "--yes", "-", input=plan)
    assert result.returncode == 0, result.stderr
    assert [row[0] for row in h.status("w")] == ["a:1b", "b:2b"]


def test_the_plan_can_come_from_a_file(h):
    plan = h.tmp / "plan.txt"
    plan.write_text("a:1b simple\n")
    result = h.run("--name", "w", "--yes", str(plan))
    assert result.returncode == 0, result.stderr
    assert [row[0] for row in h.status("w")] == ["a:1b"]


# ---------------------------------------------------------------- when something goes wrong


def test_a_download_that_fails_is_retried_and_then_the_next_model_goes_on(h):
    result = h.run(
        "--name",
        "w",
        "--yes",
        "-m",
        "a:1b simple",
        "-m",
        "b:2b simple",
        STUB_PULL_FAIL="a:1b",
        PULL_RETRIES="2",
    )
    assert result.returncode == 1
    assert h.calls("ollama pull") == ["ollama pull a:1b", "ollama pull a:1b", "ollama pull b:2b"]
    assert [row[:3] for row in h.status("w")] == [["a:1b", "pull-failed", "1"], ["b:2b", "done", "0"]]
    assert all(
        "a:1b" not in c for c in h.calls("matrix")
    )  # nothing was measured on a model that is not there
    assert "1 model(s) did not complete" in result.stdout


def test_a_download_that_works_the_second_time_is_not_a_failure(h):
    result = h.run("--name", "w", "--yes", "-m", "a:1b simple", STUB_PULL_FLAKY="a:1b")
    assert result.returncode == 0, result.stderr
    assert h.calls("ollama pull") == ["ollama pull a:1b", "ollama pull a:1b"]
    assert h.status("w")[0][1] == "done"


def test_a_model_that_cannot_be_removed_stops_that_model_before_downloading(h):
    h.install("old:1b")
    result = h.run("--name", "w", "--yes", "-m", "a:1b simple", STUB_RM_FAIL="old:1b")
    assert result.returncode == 1
    assert h.calls("ollama pull", "matrix") == []  # two models would be installed: the client would refuse
    assert h.status("w")[0][1] == "rm-failed"


def test_a_run_that_does_not_complete_is_tried_again_once(h):
    result = h.run("--name", "w", "--yes", "-m", "a:1b simple", STUB_MATRIX_FLAKY="w_a")
    assert result.returncode == 0, result.stderr
    assert len(h.calls("matrix")) == 2
    row = h.status("w")[0]
    assert row[1] == "done" and "2 attempt" in row[6]
    assert [c for c in h.calls("ollama pull")] == ["ollama pull a:1b"]  # the retry does not download again


def test_a_model_that_never_completes_is_marked_and_the_plan_goes_on(h):
    result = h.run("--name", "w", "--yes", "-m", "a:1b simple", "-m", "b:2b simple", STUB_MATRIX_FAIL="w_a")
    assert result.returncode == 1
    assert len([c for c in h.calls("matrix") if "w_a-1b" in c]) == 2  # RUN_RETRIES=1: two attempts
    assert [row[:3] for row in h.status("w")] == [["a:1b", "failed", "1"], ["b:2b", "done", "0"]]


def test_no_retry_when_run_retries_is_zero(h):
    result = h.run("--name", "w", "--yes", "-m", "a:1b simple", STUB_MATRIX_FAIL="w_a", RUN_RETRIES="0")
    assert result.returncode == 1 and len(h.calls("matrix")) == 1


def test_an_ollama_that_does_not_answer_fails_every_model_without_touching_anything(h):
    result = h.run("--name", "w", "--yes", "-m", "a:1b simple", "-m", "b:2b simple", STUB_LIST_FAIL="1")
    assert result.returncode == 1
    assert [row[1] for row in h.status("w")] == ["ollama-error", "ollama-error"]
    assert h.mutations() == []


def test_the_same_name_continues_a_plan_without_repeating_what_is_done(h):
    first = h.run("--name", "w", "--yes", "-m", "a:1b simple", "-m", "b:2b simple", STUB_MATRIX_FAIL="w_b")
    assert first.returncode == 1
    h.log.unlink()
    second = h.run("--name", "w", "--yes", "-m", "a:1b simple", "-m", "b:2b simple")
    assert second.returncode == 0, second.stderr
    assert "a:1b: already done" in second.stdout
    # a is not touched at all: nothing removed, downloaded or run for it; b was installed already
    assert h.mutations() == [matrix_line("w_b-2b", "simple", "b:2b")]
    assert [row[:2] for row in h.status("w")] == [["a:1b", "done"], ["b:2b", "failed"], ["b:2b", "done"]]


# ---------------------------------------------------------------- the plan is checked before anything is touched


@pytest.mark.parametrize(
    ("args", "message"),
    [
        (["-m", "a:1b simplex"], "unknown test 'simplex'"),
        (["-m", "a:1b simple,,ext"], "unknown test ''"),
        (["-m", "a:1b simple REPS"], "two lists of tests"),
        (["-m", "a:1b simple 1X=3"], "is not VAR=value"),
        (["-m", "a:1b simple BATCH=x"], "cannot be set per model"),
        (["-m", "a:1b simple OUT_DIR=/x"], "cannot be set per model"),
        (["-m", "a;b simple"], "is not a model tag"),
        (["-m", "a:1b simple ext"], "two lists of tests"),
        (["-m", "   # nothing"], "the plan is empty"),
    ],
)
def test_a_wrong_plan_is_refused_before_anything_is_removed_or_downloaded(h, args, message):
    h.install("keep:1b")
    result = h.run("--name", "w", "--yes", *args)
    assert result.returncode == 2
    assert message in result.stderr
    assert h.calls("ollama", "matrix") == [] and h.state.read_text().split() == ["keep:1b"]
    assert not (h.out / "w.models.csv").exists()


def test_a_missing_plan_file_is_reported(h):
    result = h.run("--yes", str(h.tmp / "nope.txt"))
    assert result.returncode == 2 and "cannot find the plan file" in result.stderr


def test_without_a_plan_the_help_is_printed(h):
    result = h.run()
    assert result.returncode == 2 and "The plan: one line per model" in result.stdout


def test_a_name_with_odd_characters_is_refused(h):
    result = h.run("--yes", "--name", "my weekend", "-m", "a:1b simple")
    assert result.returncode == 2 and "may only have letters" in result.stderr


def test_it_does_not_delete_models_without_a_confirmation_when_nobody_can_answer(h):
    h.install("old:1b")
    result = h.run("--name", "w", "-m", "a:1b simple")  # no --yes, no terminal
    assert result.returncode == 2 and "add --yes" in result.stderr
    assert h.mutations() == [] and h.state.read_text().split() == ["old:1b"]


def test_a_dry_run_changes_nothing_and_shows_the_commands(h):
    h.install("old:1b")
    result = h.run("--name", "w", "--dry-run", "-m", "a:1b simple,medium REPS=2")
    assert result.returncode == 0, result.stderr
    assert h.mutations() == [] and h.state.read_text().split() == ["old:1b"]
    assert not h.out.exists()
    assert "Installed in Ollama now: old:1b" in result.stdout
    assert "REPS=2 bash" in result.stdout and '--queries "simple medium" --batch w_a-1b' in result.stdout


def test_the_summary_says_what_will_be_removed(h):
    h.install("old:1b")
    result = h.run("--name", "w", "--yes", "-m", "a:1b simple")
    assert "Installed in Ollama now: old:1b" in result.stdout and "REMOVED" in result.stdout


# ---------------------------------------------------------------- the weekend: background and interruptions


def wait_for(predicate, seconds: float = 30.0):
    end = time.monotonic() + seconds
    while time.monotonic() < end:
        value = predicate()
        if value:
            return value
        time.sleep(0.05)
    raise AssertionError("it did not happen in time")


def test_detach_goes_on_in_the_background_and_leaves_a_log(h):
    result = h.run("--name", "w", "--yes", "--detach", "-m", "a:1b simple", "-m", "b:2b simple")
    assert result.returncode == 0, result.stderr
    assert "background" in result.stdout and "tail -f" in result.stdout and "kill" in result.stdout
    status = h.out / "w.models.csv"
    wait_for(lambda: status.exists() and len(status.read_text().splitlines()) >= 3)
    assert [row[:2] for row in h.status("w")] == [["a:1b", "done"], ["b:2b", "done"]]
    assert "Finished plan w" in wait_for(
        lambda: (h.out / "w.log").read_text() if "Finished plan w" in (h.out / "w.log").read_text() else ""
    )


def test_a_signal_to_the_group_stops_the_run_and_marks_the_model_to_be_continued(h):
    process = subprocess.Popen(
        [BASH, str(SCRIPT), "--name", "w", "--yes", "-m", "a:1b simple", "-m", "b:2b simple"],
        env={**h.env, "STUB_MATRIX_SLEEP": "60"},
        stdin=subprocess.DEVNULL,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True,
        start_new_session=True,  # its own group, like the detached one: one kill reaches everything
    )
    try:
        pid_file = h.tmp / "matrix.pid"
        matrix_pid = int(wait_for(lambda: pid_file.read_text().strip() if pid_file.exists() else ""))
        os.killpg(process.pid, signal.SIGTERM)
        out, err = process.communicate(timeout=30)
    finally:
        if process.poll() is None:
            os.killpg(process.pid, signal.SIGKILL)
    assert process.returncode == 130
    assert [row[:3] for row in h.status("w")] == [["a:1b", "interrupted", "130"]]
    assert "--name w to continue" in out
    with pytest.raises(ProcessLookupError):  # the stand-in matrix script is gone too
        os.kill(matrix_pid, 0)
    assert all("b:2b" not in c for c in h.calls("ollama pull"))  # the plan did not go on to the next model


def test_after_an_interruption_the_same_name_continues_with_that_model(h):
    process = subprocess.Popen(
        [BASH, str(SCRIPT), "--name", "w", "--yes", "-m", "a:1b simple", "-m", "b:2b simple"],
        env={**h.env, "STUB_MATRIX_SLEEP": "60"},
        stdin=subprocess.DEVNULL,
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
        start_new_session=True,
    )
    try:
        pid_file = h.tmp / "matrix.pid"
        wait_for(lambda: pid_file.exists())
        os.killpg(process.pid, signal.SIGTERM)
        process.wait(timeout=30)
    finally:
        if process.poll() is None:
            os.killpg(process.pid, signal.SIGKILL)
    h.log.unlink()
    result = h.run("--name", "w", "--yes", "-m", "a:1b simple", "-m", "b:2b simple")
    assert result.returncode == 0, result.stderr
    assert [row[:2] for row in h.status("w")] == [["a:1b", "interrupted"], ["a:1b", "done"], ["b:2b", "done"]]
    assert h.calls("ollama pull") == ["ollama pull b:2b"]  # a was installed already


def test_a_model_can_have_several_lines_with_their_own_variables_and_is_downloaded_once(h):
    plan = ["-m", "a:1b simple,medium REPS=10", "-m", "A:1b ext REPS=5 DELAY=1", "-m", "b:2b simple"]
    result = h.run("--name", "w", "--yes", *plan)
    assert result.returncode == 0, result.stderr
    assert h.calls("ollama pull") == ["ollama pull a:1b", "ollama pull b:2b"]
    first, second, third = h.calls("matrix")
    assert "--queries simple medium --batch w_a-1b" in first and first.endswith("| REPS=10 DELAY=unset")
    assert "--queries ext --batch w_A-1b" in second and second.endswith("| REPS=5 DELAY=1")
    assert [row[0] for row in h.status("w")] == ["a:1b", "A:1b#2", "b:2b"]


def test_the_later_lines_of_a_model_do_not_repeat_its_determinism_check(h):
    plan = ["-m", "a:1b simple", "-m", "a:1b ext", "-m", "a:1b hard DETERMINISM=20"]
    assert h.run("--name", "w", "--yes", "--dry-run", *plan).returncode == 0
    out = h.run("--name", "w", "--dry-run", *plan).stdout
    lines = [line for line in out.splitlines() if line.startswith(("1 ", "2 ", "3 ")) or "  " in line[:3]]
    assert (
        "DETERMINISM=0" in out and out.count("DETERMINISM=0") == 2
    )  # the plan table and the command of line 2
    assert "DETERMINISM=20" in out and lines


def test_a_plan_with_a_model_twice_continues_where_it_stopped(h):
    plan = ["-m", "a:1b simple", "-m", "a:1b ext"]
    first = h.run("--name", "w", "--yes", *plan, STUB_MATRIX_FAIL="ext", RUN_RETRIES="0")
    assert first.returncode == 1
    h.log.unlink()
    second = h.run("--name", "w", "--yes", *plan)
    assert second.returncode == 0, second.stderr
    assert "a:1b: already done" in second.stdout
    assert [c.split(" | ")[0] for c in h.mutations()] == ["matrix sweep --queries ext --batch w_a-1b --yes"]
    assert [row[:2] for row in h.status("w")] == [["a:1b", "done"], ["a:1b#2", "failed"], ["a:1b#2", "done"]]


# ---------------------------------------------------------------- powering the robot off at the end


def test_without_the_option_the_robot_is_not_powered_off(h):
    result = h.run("--name", "w", "--yes", "-m", "a:1b simple")
    assert result.returncode == 0 and h.calls("poweroff") == [] and "the robot stays on" in result.stdout


def test_poweroff_is_the_last_thing_the_plan_does(h):
    result = h.run("--name", "w", "--yes", "--poweroff", "-m", "a:1b simple", "-m", "b:2b simple")
    assert result.returncode == 0, result.stderr
    assert h.calls("poweroff") == ["poweroff +2 bench_models: plan w finished"]
    log = h.log.read_text().splitlines()
    assert log[-1].startswith("poweroff") and sum(1 for line in log if line.startswith("matrix")) == 2
    assert "POWERS OFF" in result.stdout and "Powering the robot off in 2 min" in result.stdout


def test_the_minutes_can_be_chosen(h):
    h.run("--name", "w", "--yes", "--poweroff", "-m", "a:1b simple", POWEROFF_MINUTES="10")
    assert h.calls("poweroff") == ["poweroff +10 bench_models: plan w finished"]


def test_poweroff_happens_also_when_a_model_failed_and_the_exit_code_still_says_so(h):
    result = h.run(
        "--name", "w", "--yes", "--poweroff", "-m", "a:1b simple", STUB_MATRIX_FAIL="w_a", RUN_RETRIES="0"
    )
    assert result.returncode == 1 and len(h.calls("poweroff")) == 1
    assert h.status("w")[0][1] == "failed"


def test_poweroff_happens_also_when_everything_was_already_done(h):
    h.run("--name", "w", "--yes", "-m", "a:1b simple")
    h.log.unlink()
    result = h.run("--name", "w", "--yes", "--poweroff", "-m", "a:1b simple")
    assert result.returncode == 0 and h.calls("poweroff") == ["poweroff +2 bench_models: plan w finished"]
    assert h.mutations() == []


def test_a_shutdown_that_fails_is_reported_and_does_not_change_the_result(h):
    result = h.run("--name", "w", "--yes", "--poweroff", "-m", "a:1b simple", STUB_POWEROFF_RC="1")
    assert result.returncode == 0 and "could NOT be powered off" in result.stderr


def test_it_refuses_to_start_if_the_robot_could_not_be_powered_off(h):
    h.install("keep:1b")
    result = h.run("--name", "w", "--yes", "--poweroff", "-m", "a:1b simple", STUB_SUDO_RC="1")
    assert result.returncode == 2 and "does not ask for a password" in result.stderr
    assert h.mutations() == [] and h.state.read_text().split() == ["keep:1b"]  # nothing removed, nothing run
    assert not (h.out / "w.models.csv").exists()


def test_a_dry_run_only_tells_whether_the_shutdown_would_work(h):
    good = h.run("--name", "w", "--dry-run", "--poweroff", "-m", "a:1b simple")
    assert good.returncode == 0 and "it would work" in good.stdout and "POWERS OFF" in good.stdout
    bad = h.run("--name", "w", "--dry-run", "--poweroff", "-m", "a:1b simple", STUB_SUDO_RC="1")
    assert bad.returncode == 0 and "would refuse to start" in bad.stderr
    assert h.calls("poweroff") == []


def test_a_detached_plan_powers_off_too(h):
    result = h.run("--name", "w", "--yes", "--detach", "--poweroff", "-m", "a:1b simple")
    assert result.returncode == 0, result.stderr
    assert "powers off 2 min after the last model" in result.stdout
    wait_for(lambda: h.calls("poweroff"))
    assert h.calls("poweroff") == ["poweroff +2 bench_models: plan w finished"]


def test_a_plan_that_is_stopped_does_not_power_the_robot_off(h):
    process = subprocess.Popen(
        [BASH, str(SCRIPT), "--name", "w", "--yes", "--poweroff", "-m", "a:1b simple"],
        env={**h.env, "STUB_MATRIX_SLEEP": "60"},
        stdin=subprocess.DEVNULL,
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
        start_new_session=True,
    )
    try:
        wait_for(lambda: (h.tmp / "matrix.pid").exists())
        os.killpg(process.pid, signal.SIGTERM)
        process.wait(timeout=30)
    finally:
        if process.poll() is None:
            os.killpg(process.pid, signal.SIGKILL)
    assert process.returncode == 130 and h.calls("poweroff") == []


# ---------------------------------------------------------------- the real use: the plan on the standard input, the answer on the terminal


def run_on_a_terminal(h, args, plan, answer):
    """Like the person at the robot: the plan comes down the pipe (a heredoc), the terminal is a real one and `answer`
    is typed on it. Returns (exit code, what the script printed)."""
    import fcntl
    import pty
    import termios
    import threading

    def drain(fd):  # like ssh: a process that ends with a terminal waits until what it printed there is read
        try:
            while os.read(fd, 1024):
                pass
        except OSError:
            pass

    master, slave = pty.openpty()
    threading.Thread(target=drain, args=(master,), daemon=True).start()
    try:
        # The person's shell is the session leader and runs the script as a command; when it ends (the ssh connection
        # closes) the kernel sends SIGHUP to the processes of the terminal.
        leader = 'cd /; "$BASH" "$1" "${@:2}"; sleep 2'
        process = subprocess.Popen(
            [BASH, "-c", leader, "shell", str(SCRIPT), *args],
            env=h.env,
            stdin=subprocess.PIPE,
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,
            text=True,
            start_new_session=True,  # a session of its own, whose controlling terminal is the pty: what /dev/tty is
            preexec_fn=lambda: fcntl.ioctl(slave, termios.TIOCSCTTY, 0),
        )
        os.write(master, answer.encode())
        out, _ = process.communicate(input=plan, timeout=60)
        return process.returncode, out
    finally:
        os.close(master)
        os.close(slave)


PLAN = "a:1b simple\nb:2b simple\n"


def test_answering_y_on_the_terminal_starts_the_detached_plan_and_the_command_returns(h):
    pytest.importorskip("termios")
    h.install("old:1b")
    code, out = run_on_a_terminal(h, ["--detach", "--poweroff", "--name", "w", "-"], PLAN, "y\n")
    assert code == 0, out
    assert "Start? [y/N]" in out and "Going on in the background" in out
    status = h.out / "w.models.csv"
    wait_for(lambda: status.exists() and len(status.read_text().splitlines()) >= 3)
    assert [row[:2] for row in h.status("w")] == [["a:1b", "done"], ["b:2b", "done"]]
    wait_for(lambda: h.calls("poweroff"))  # the detached copy also knows it has to power off
    assert h.state.read_text().split() == ["b:2b"]  # and it went on after the shell that started it was gone


def test_answering_n_on_the_terminal_changes_nothing(h):
    pytest.importorskip("termios")
    h.install("old:1b")
    code, out = run_on_a_terminal(h, ["--detach", "--name", "w", "-"], PLAN, "n\n")
    assert code == 0 and "Not started" in out
    assert (
        h.mutations() == []
        and h.state.read_text().split() == ["old:1b"]
        and not (h.out / "w.models.csv").exists()
    )


def test_the_detached_plan_survives_the_hangup_of_its_terminal(h):
    """The ssh connection closes: the kernel sends SIGHUP to the processes of the session of the terminal."""
    result = h.run("--name", "w", "--yes", "--detach", "-m", "a:1b simple", STUB_MATRIX_SLEEP="1")
    assert result.returncode == 0, result.stderr
    pid_file = h.tmp / "matrix.pid"
    wait_for(pid_file.exists)
    pid = int(pid_file.read_text())
    for target in (pid, os.getpgid(pid)):  # to the stand-in matrix script, and to the whole group of the plan
        try:
            os.kill(target if target == pid else -target, signal.SIGHUP)
        except ProcessLookupError:
            pass
    status = h.out / "w.models.csv"
    wait_for(lambda: status.exists() and len(status.read_text().splitlines()) >= 2)
    assert h.status("w")[0][1] == "done"


def test_it_says_so_if_the_background_process_dies_at_once(h, tmp_path):
    """Better a failure now than a dead plan on Monday: here the copy that goes on in the background fails its check."""
    flaky = tmp_path / "flaky_check"
    flaky.write_text(
        f'#!/usr/bin/env bash\n[ -f "{tmp_path}/seen" ] && exit 1\ntouch "{tmp_path}/seen"\nexit 0\n'
    )
    flaky.chmod(flaky.stat().st_mode | stat.S_IEXEC)
    result = h.run(
        "--name", "w", "--yes", "--detach", "--poweroff", "-m", "a:1b simple", POWEROFF_CHECK=str(flaky)
    )
    assert result.returncode == 2
    assert "ended at once" in result.stderr and "does not ask for a password" in result.stderr
    assert h.mutations() == []


# ---------------------------------------------------------------- the plan of the bag/backpack test


def test_the_bag_ablation_plan_runs_three_variants_per_model_and_downloads_each_once(h):
    plan = SCRIPT.parent / "bag_ablation.plan"
    dry = h.run("--name", "bag", "--dry-run", str(plan))
    assert dry.returncode == 0, dry.stderr
    commands = [line for line in dry.stdout.splitlines() if "bench_matrix.sh" in line and "sweep" in line]
    assert len(commands) == 6
    for command, (batch, variant) in zip(
        commands,
        [(m, v) for m in ("granite4-3b", "qwen3.5-2b-q8_0") for v in ("server", "neutral", "enum")],
    ):
        assert f"SCHEMA_VARIANT={variant}" in command and "SELECTION_ONLY=1" in command
        assert "DETERMINISM=0" in command and f'--queries "hard" --batch bag_{batch}' in command
    assert all(("REQUEST_TIMEOUT=120" in c) == ("qwen" in c) for c in commands)
    result = h.run("--name", "bag", "--yes", str(plan))
    assert result.returncode == 0, result.stderr
    assert h.calls("ollama pull") == ["ollama pull granite4:3b", "ollama pull qwen3.5:2b-q8_0"]
    assert len(h.calls("matrix")) == 6
