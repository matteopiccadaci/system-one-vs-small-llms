"""deploy/bench_matrix.sh, run with a stand-in for rosbot_start.sh and for rsync (no robot needed)."""

from __future__ import annotations

import json
import os
import shutil
import stat
import subprocess
import sys
import threading
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

import pytest

SCRIPT = Path(__file__).resolve().parents[1] / "deploy" / "bench_matrix.sh"
BASH = shutil.which("bash")
pytestmark = pytest.mark.skipif(BASH is None, reason="bash is not available")

START_STUB = """#!/usr/bin/env bash
echo "$*" >>"$STUB_LOG"
out=""; resume=""; nochat=0; stop=0
while [ $# -gt 0 ]; do
  case "$1" in
    --out) out="$2"; shift ;;
    --resume) resume="$2"; shift ;;
    --no-chat) nochat=1 ;;
    --stop) stop=1 ;;
  esac
  shift
done
[ "$stop" = 1 ] && exit 0
[ "$nochat" = 1 ] && exit 0
if [ -n "$resume" ]; then
  sed -i.bak 's/"completed": false/"completed": true/' "$resume/run.json" && rm -f "$resume/run.json.bak"
  exit 0
fi
folder="$out/20261021-000000_s1_stub"
mkdir -p "$folder"
if [ -n "${STUB_FAIL:-}" ] && printf '%s' "$out" | grep -q "$STUB_FAIL"; then
  echo '{"completed": false}' >"$folder/run.json"
  exit 1
fi
echo '{"completed": true, "determinism": {"identical_choice": true}}' >"$folder/run.json"
"""

RSYNC_STUB = """#!/usr/bin/env bash
printf '%s\\n' "$@" >>"$STUB_RSYNC_LOG"
echo "---" >>"$STUB_RSYNC_LOG"
exit "${STUB_RSYNC_RC:-0}"
"""


SSH_STUB = """#!/usr/bin/env bash
printf '%s\\n' "$@" >>"$STUB_SSH_LOG"
echo "---" >>"$STUB_SSH_LOG"
[ -n "${STUB_SSH_OUT-5 file(s), 248K}" ] && printf '%s\\n' "${STUB_SSH_OUT-5 file(s), 248K}"
exit "${STUB_SSH_RC:-0}"
"""


class Harness:
    def __init__(self, tmp: Path) -> None:
        tmp.mkdir(parents=True, exist_ok=True)
        self.tmp = tmp
        self.out = tmp / "benchmarks"
        self.calls = tmp / "calls.log"
        self.rsync_log = tmp / "rsync.log"
        for name, body in (("rosbot_start.sh", START_STUB), ("rsync", RSYNC_STUB), ("ssh", SSH_STUB)):
            path = tmp / name
            path.write_text(body)
            path.chmod(path.stat().st_mode | stat.S_IEXEC)
        self.env = {
            **{k: v for k, v in os.environ.items() if k not in ("SEND_TO", "SEND_DIR", "BATCH")},
            "PYTHON": sys.executable,
            "BACKEND": "s1",  # the tests say it; the detection has tests of its own, with a fake Ollama
            "OLLAMA_HOST": "127.0.0.1:1",  # nothing listens there: a test that forgets to say it fails
            "START_SCRIPT": str(tmp / "rosbot_start.sh"),
            "RSYNC": str(tmp / "rsync"),
            "SSH": str(tmp / "ssh"),
            "STUB_SSH_LOG": str(tmp / "ssh.log"),
            "OUT_DIR": str(self.out),
            "STUB_LOG": str(self.calls),
            "STUB_RSYNC_LOG": str(self.rsync_log),
            "SEND_DIR": "/Users/me/Mobile Documents/Università/System One ROS2/Benchmark/runs",
        }

    def run(self, *args: str, unset: tuple[str, ...] = (), **env: str) -> subprocess.CompletedProcess:
        merged = {k: v for k, v in {**self.env, **env}.items() if k not in unset}
        return subprocess.run(
            [BASH, str(SCRIPT), *args],
            env=merged,
            capture_output=True,
            text=True,
            stdin=subprocess.DEVNULL,
            timeout=120,
        )

    def launcher_calls(self) -> list[list[str]]:
        return [line.split() for line in self.calls.read_text().splitlines()] if self.calls.exists() else []

    def run_calls(self) -> list[list[str]]:
        """The calls that start a run (not the one that starts the ZED, nor the one that stops it)."""
        return [c for c in self.launcher_calls() if "--out" in c or "--resume" in c]

    def manifest(self, batch: str) -> list[list[str]]:
        lines = (self.out / batch / "manifest.csv").read_text().splitlines()[1:]
        return [line.split(",") for line in lines]


@pytest.fixture
def h(tmp_path):
    return Harness(tmp_path)


def labels(result: subprocess.CompletedProcess) -> list[str]:
    """The labels of the runs listed in the plan."""
    return [line.split()[1] for line in result.stdout.splitlines() if line[:1].isdigit() and "__" in line]


# ---------------------------------------------------------------- one command per type of query


LEVELS = "L1 L2 L3 L4 all"  # a type of query is run with every level of tools, in one run


@pytest.mark.parametrize(
    "kind, options",
    [
        ("simple", f"--queries simple --tool-set {LEVELS}"),
        ("medium", f"--queries medium --tool-set {LEVELS}"),
        ("hard", f"--queries hard --tool-set {LEVELS}"),
        ("legacy", f"--query-tags legacy --tool-set {LEVELS}"),
        ("ext", "--query-tags ext --tool-set L1 L3 L4 all"),  # its tools already include L2's: left out
    ],
)
def test_every_type_of_query_has_its_own_command_that_runs_all_the_levels_together(h, kind, options):
    result = h.run(kind, "--dry-run")
    assert result.returncode == 0, result.stderr
    assert labels(result) == [f"{kind}__sweep"] and options in result.stdout  # one run, not one per level
    assert not h.calls.exists()  # a dry run starts nothing


def test_the_number_of_requests_is_the_queries_times_the_levels_times_the_repetitions(h):
    assert "1 run(s), 50 request(s)" in h.run("simple", "--dry-run").stdout  # 5 levels x 10
    assert "1 run(s), 150 request(s)" in h.run("legacy", "--dry-run").stdout  # 3 queries x 5 x 10
    assert "1 run(s), 20 request(s)" in h.run("simple", "--dry-run", REPS="4").stdout


def test_the_levels_of_a_type_of_query_can_be_chosen(h):
    result = h.run("medium", "--toolsets", "L1 all", "--dry-run")
    assert labels(result) == ["medium__sweep"] and "--queries medium --tool-set L1 all" in result.stdout
    assert "1 run(s), 20 request(s)" in result.stdout
    only_all = h.run("medium", "--toolsets", "all", "--dry-run")
    assert (
        "--queries medium --tool-set all" in only_all.stdout and "1 run(s), 10 request(s)" in only_all.stdout
    )


def test_the_sweep_command_makes_one_run_per_query_set(h):
    result = h.run("sweep", "--queries", "simple medium", "--dry-run")
    assert labels(result) == ["simple__sweep", "medium__sweep"]


def test_there_is_no_command_that_splits_the_levels_into_separate_runs(h):
    result = h.run("matrix", "--queries", "simple", "--dry-run")
    assert result.returncode == 1 and "unknown command 'matrix'" in result.stderr and "sweep" in result.stderr


def test_a_type_of_query_refuses_to_choose_other_queries(h):
    for extra in (("--queries", "ext"), ("--groups",), ("--everything",)):
        result = h.run("simple", *extra, "--dry-run")
        assert result.returncode == 1 and "already chooses the queries" in result.stderr


def test_the_old_custom_command_is_gone_and_unknown_commands_list_the_valid_ones(h):
    result = h.run("current")
    assert result.returncode == 1
    for word in ("simple", "medium", "hard", "legacy", "ext", "sweep", "list", "send", "stop"):
        assert word in result.stderr


def test_list_shows_the_plan_without_running(h):
    result = h.run("list", "--queries", "simple ext", "--toolsets", "L1 L2 L3 all")
    assert labels(result) == ["simple__sweep", "ext__sweep"]  # one run per query set, the levels inside it
    assert "--queries simple --tool-set L1 L2 L3 all" in result.stdout
    assert "--query-tags ext --tool-set L1 L3 all" in result.stdout  # for ext, L2 holds the same tools as L1
    assert "ext / L2: same tools as an earlier set" in result.stdout
    assert not h.calls.exists()


def test_unknown_names_are_reported_and_not_run(h):
    result = h.run("list", "--queries", "simple bogus", "--toolsets", "L1 L9 foo")
    assert labels(result) == ["simple__sweep"] and "--queries simple --tool-set L1" in result.stdout
    assert "unknown query set 'bogus'" in result.stderr and "unknown tool set 'L9'" in result.stderr


# ---------------------------------------------------------------- what a run asks of the launcher


def test_the_configuration_asked_for_reaches_the_runner(h):
    result = h.run("simple", "--yes", "--batch", "b1")
    assert result.returncode == 0, result.stderr
    first, run, last = h.launcher_calls()[0], h.run_calls()[0], h.launcher_calls()[-1]
    assert first == ["--backend", "s1", "--bench", "--no-chat", "--memory-margin-mb", "100"]  # the ZED, once
    assert last == ["--stop"]
    common = (
        "--memory-margin-mb 100 -n 10 --delay 5 --order interleaved --tool-order shuffle --seed 0".split()
    )
    joined = " ".join(run)
    assert " ".join(common) in joined and "--baseline-seconds 30" in joined and "--require-tegrastats" in run
    assert "--queries simple" in joined and "--check-determinism 50" in joined and "--skip-checks" in run
    assert "--max-temp" not in run and "--selection-only" not in run
    assert "--tool-set L1 L2 L3 L4 all" in joined  # every level of tools, together in this one run
    assert len(h.run_calls()) == 1  # a single call for the five levels
    assert h.manifest("b1")[0][:3] == ["simple__sweep", "done", "0"]
    assert (h.out / "b1" / "simple__sweep" / "run.log").exists()


def test_the_values_can_be_overridden(h):
    h.run(
        "simple",
        "--yes",
        "--batch",
        "b2",
        REPS="3",
        DELAY="1",
        MAX_TEMP="65",
        MEMORY_MARGIN_MB="500",
        SELECTION_ONLY="1",
        NO_ZED="1",
        NOTE="scena ferma",
    )
    (call,) = h.run_calls()
    joined = " ".join(call)
    assert "-n 3 --delay 1" in joined and "--max-temp 65" in joined and "--memory-margin-mb 500" in joined
    assert "--selection-only" in call and "--no-zed" in call and "scena ferma" in joined
    assert all("--no-chat" not in c for c in h.launcher_calls())  # no ZED start when there is no ZED


def test_tegrastats_options(h):
    h.run("simple", "--yes", "--batch", "t1", TEGRASTATS_CMD="/opt/tegrastats")
    assert "--tegrastats-cmd /opt/tegrastats" in " ".join(h.run_calls()[0])
    h.calls.unlink()
    h.run("simple", "--yes", "--batch", "t2", NO_TEGRASTATS="1")
    assert "--no-tegrastats" in h.run_calls()[0] and "--require-tegrastats" not in h.run_calls()[0]
    h.calls.unlink()
    h.run("simple", "--yes", "--batch", "t3", REQUIRE_TEGRASTATS="0")
    assert "--require-tegrastats" not in h.run_calls()[0] and "--no-tegrastats" not in h.run_calls()[0]


def test_determinism_is_checked_in_the_first_run_only_unless_asked(h):
    h.run("sweep", "--queries", "simple medium", "--toolsets", "all", "--yes", "--batch", "d1")
    assert ["--check-determinism" in c for c in h.run_calls()] == [True, False]
    h.calls.unlink()
    h.run(
        "sweep",
        "--queries",
        "simple medium",
        "--toolsets",
        "all",
        "--yes",
        "--batch",
        "d2",
        DETERMINISM_SCOPE="all",
    )
    assert ["--check-determinism" in c for c in h.run_calls()] == [True, True]
    h.calls.unlink()
    h.run("sweep", "--queries", "simple", "--toolsets", "all", "--yes", "--batch", "d3", DETERMINISM="0")
    assert ["--check-determinism" in c for c in h.run_calls()] == [False]


def test_a_failed_run_is_marked_the_batch_goes_on_and_a_retry_resumes_it(h):
    queries = ("--queries", "simple medium hard", "--toolsets", "L1 all", "--yes", "--batch", "m1")
    first = h.run("sweep", *queries, STUB_FAIL="medium__sweep")
    assert first.returncode == 1
    assert [(row[0], row[1]) for row in h.manifest("m1")] == [
        ("simple__sweep", "done"),
        ("medium__sweep", "failed"),
        ("hard__sweep", "done"),
    ]
    h.calls.unlink()
    again = h.run("sweep", *queries)
    assert again.returncode == 0
    (call,) = h.run_calls()  # only the interrupted one runs again
    assert "--resume" in call and "--check-determinism" not in call and "medium__sweep" in " ".join(call)
    assert [row[1] for row in h.manifest("m1")][3:] == ["skipped", "resumed", "skipped"]


def test_every_level_of_a_run_is_asked_of_the_runner_once(h):
    h.run("sweep", "--queries", "simple", "--yes", "--batch", "lv")
    (call,) = h.run_calls()
    assert "--tool-set L1 L2 L3 L4 all" in " ".join(call)  # five levels, one call


def test_random_sets_go_in_the_same_run_as_the_levels(h):
    h.run("sweep", "--queries", "simple", "--counts", "--yes", "--batch", "cn", COUNTS="2 4", SEEDS="1 2")
    (call,) = h.run_calls()
    joined = " ".join(call)
    assert "--tool-set L1 L2 L3 L4 all --tool-count 2 4 --distractor-seeds 1 2" in joined


# ---------------------------------------------------------------- sending the results


def test_the_results_are_sent_to_the_computer_when_the_batch_ends(h):
    result = h.run("hard", "--yes", "--batch", "s1", SEND_TO="matteopiccadaci@192.168.1.20")
    assert result.returncode == 0 and "Results sent" in result.stdout
    lines = h.rsync_log.read_text().splitlines()
    dest = "/Users/me/Mobile Documents/Università/System One ROS2/Benchmark/runs/s1"
    assert lines[:2] == ["-av", "-e"]
    assert lines[2].startswith(str(h.tmp / "ssh")) and lines[2].endswith(
        "-o BatchMode=yes -o ConnectTimeout=10"
    )
    # the folder is created on the computer before rsync starts, whatever its name
    assert lines[3] == f"--rsync-path=mkdir -p '{dest}' && rsync"
    assert lines[4] == f"{h.out}/s1/"
    # the remote path has spaces and an accent: in single quotes, so that the computer's shell keeps it whole
    assert lines[5] == f"matteopiccadaci@192.168.1.20:'{dest}/'"


def test_the_default_destination_is_the_runs_folder_of_the_desktop(h):
    h.run("simple", "--yes", "--batch", "s0", SEND_TO="me@mac", unset=("SEND_DIR",))
    lines = h.rsync_log.read_text().splitlines()
    assert lines[3] == "--rsync-path=mkdir -p '/Users/matteopiccadaci/Desktop/runs/s0' && rsync"
    assert lines[5] == "me@mac:'/Users/matteopiccadaci/Desktop/runs/s0/'"


def test_the_script_asks_the_computer_what_arrived(h):
    result = h.run("simple", "--yes", "--batch", "v1", SEND_TO="me@mac")
    ssh_args = (h.tmp / "ssh.log").read_text().splitlines()
    assert ssh_args[:5] == ["-o", "BatchMode=yes", "-o", "ConnectTimeout=10", "me@mac"]
    assert "test -d '/Users/me/Mobile Documents/Università/System One ROS2/Benchmark/runs/v1'" in ssh_args[5]
    assert "5 file(s), 248K there" in result.stdout


def test_a_folder_that_is_not_there_after_a_successful_rsync_is_reported(h):
    result = h.run("simple", "--yes", "--batch", "v2", SEND_TO="me@mac", STUB_SSH_OUT="")
    assert result.returncode == 0  # the runs were fine
    assert "does not show up on the computer" in result.stderr and "mdfind -name v2" in result.stderr
    assert "Results sent" not in result.stdout


def test_the_destination_can_be_given_on_the_command_line(h):
    h.run("simple", "--yes", "--batch", "s2", "--send-to", "me@mac")
    assert h.rsync_log.read_text().splitlines()[5].startswith("me@mac:'")


def test_without_a_destination_the_command_is_printed_and_nothing_is_sent(h):
    result = h.run("simple", "--yes", "--batch", "s3")
    assert not h.rsync_log.exists()
    assert "Not sent (SEND_TO is not set)" in result.stdout and "<user>@<computer>:'" in result.stdout
    assert "bench_matrix.sh send --batch s3" in result.stdout


def test_no_send_skips_it_even_with_a_destination(h):
    result = h.run("simple", "--yes", "--batch", "s4", "--no-send", SEND_TO="me@mac")
    assert not h.rsync_log.exists() and "Sending" not in result.stdout and "Not sent" not in result.stdout


def test_a_failed_send_does_not_fail_the_batch_and_says_how_to_retry(h):
    result = h.run("simple", "--yes", "--batch", "s5", SEND_TO="me@mac", STUB_RSYNC_RC="23")
    assert result.returncode == 0
    assert "could not send the results (rsync exit code 23)" in result.stderr
    assert "Allow full disk access for remote users" in result.stderr
    assert "bench_matrix.sh send --batch s5" in result.stdout


def test_the_send_command_sends_a_batch_that_already_exists(h):
    h.run("simple", "--yes", "--batch", "20260101-000000")
    h.run("simple", "--yes", "--batch", "20260202-000000")
    (h.out / "not-a-batch").mkdir()  # no manifest: not made by the script
    result = h.run("send", SEND_TO="me@mac")
    assert result.returncode == 0 and "20260202-000000" in h.rsync_log.read_text()
    h.rsync_log.unlink()
    assert h.run("send", "--batch", "20260101-000000", SEND_TO="me@mac").returncode == 0
    assert "20260101-000000" in h.rsync_log.read_text()


def test_the_send_command_needs_a_destination_and_an_existing_batch(h):
    h.run("simple", "--yes", "--batch", "s6")
    assert "nowhere to send" in h.run("send", "--batch", "s6").stderr
    missing = h.run("send", "--batch", "nope", SEND_TO="me@mac")
    assert missing.returncode == 1 and "no batch folder" in missing.stderr
    empty = Harness(h.tmp / "other")
    assert "no batch found" in empty.run("send", SEND_TO="me@mac").stderr


def test_the_stop_command_stops_the_zed(h):
    assert h.run("stop").returncode == 0
    assert h.launcher_calls() == [["--stop"]]


# ---------------------------------------------------------------- the LLM backend


def test_the_tests_ask_for_system_one_explicitly(h):
    h.run("simple", "--yes", "--batch", "b1", "--no-send")
    assert h.launcher_calls()[0][:3] == ["--backend", "s1", "--bench"]
    assert all(call[:2] == ["--backend", "s1"] for call in h.run_calls())


@pytest.mark.parametrize("how", ["option", "variable"])
def test_an_llm_is_benchmarked_with_the_same_commands(h, how):
    args = ["simple", "--yes", "--batch", "l1", "--no-send"] + (
        ["--backend", "llm"] if how == "option" else []
    )
    result = h.run(*args, **({"BACKEND": "llm"} if how == "variable" else {}))
    assert result.returncode == 0, result.stderr
    assert h.launcher_calls()[0][:3] == ["--backend", "llm", "--bench"]  # the ZED, once
    (call,) = h.run_calls()
    assert call[:3] == ["--backend", "llm", "--bench"]
    joined = " ".join(call)
    # the same configuration and the same levels as for System One
    assert "-n 10 --delay 5 --order interleaved --tool-order shuffle" in joined
    assert "--queries simple --tool-set L1 L2 L3 L4 all" in joined
    assert "LLM | memory margin" in h.run("simple", "--dry-run", "--backend", "llm").stdout


def test_an_llm_gets_its_own_options_and_a_system_one_model_never_does(h):
    h.run("simple", "--yes", "--batch", "o1", "--backend", "llm", "--no-send")
    assert "--num-ctx 8192" in " ".join(h.run_calls()[0])  # a context that holds the 36 tools
    assert "--temperature" not in h.run_calls()[0] and "--model-seed" not in h.run_calls()[0]
    h.calls.unlink()
    h.run(
        "simple",
        "--yes",
        "--batch",
        "o2",
        "--backend",
        "llm",
        "--no-send",
        NUM_CTX="4096",
        TEMPERATURE="0",
        MODEL_SEED="7",
    )
    assert "--num-ctx 4096 --temperature 0 --model-seed 7" in " ".join(h.run_calls()[0])
    h.calls.unlink()
    h.run("simple", "--yes", "--batch", "o3", "--backend", "llm", "--no-send", NUM_CTX="")
    assert "--num-ctx" not in h.run_calls()[0]  # asked to leave Ollama's own
    h.calls.unlink()
    plain = h.run("simple", "--yes", "--batch", "o4", "--no-send")  # System One
    assert not {"--num-ctx", "--temperature", "--model-seed"} & set(h.run_calls()[0]) and plain.stderr == ""


def test_the_options_for_a_model_that_thinks_too_long_reach_the_runner(h):
    result = h.run(
        "simple",
        "--yes",
        "--batch",
        "t1",
        "--backend",
        "llm",
        "--no-send",
        NUM_PREDICT="1024",
        REQUEST_TIMEOUT="900",
    )
    assert result.returncode == 0, result.stderr
    assert "--num-predict 1024 --request-timeout 900" in " ".join(h.run_calls()[0])
    h.calls.unlink()
    h.run("simple", "--yes", "--batch", "t2", "--backend", "llm", "--no-send")
    assert not {"--num-predict", "--request-timeout"} & set(h.run_calls()[0])  # not asked: the runner's own


def test_the_timeout_options_given_to_system_one_are_ignored_with_a_warning(h):
    result = h.run("simple", "--yes", "--batch", "t3", "--no-send", REQUEST_TIMEOUT="900")
    assert "ignored with a System One model" in result.stderr
    assert not {"--num-predict", "--request-timeout"} & set(h.run_calls()[0])


def test_llm_options_given_to_system_one_are_ignored_with_a_warning(h):
    result = h.run("simple", "--yes", "--batch", "w1", "--no-send", NUM_CTX="4096", TEMPERATURE="0")
    assert "options of an LLM: ignored with a System One model" in result.stderr
    assert not {"--num-ctx", "--temperature"} & set(h.run_calls()[0])


def test_the_determinism_check_is_shorter_for_an_llm(h):
    h.run("simple", "--yes", "--batch", "d1", "--no-send")
    assert "--check-determinism 50" in " ".join(h.run_calls()[0])
    h.calls.unlink()
    h.run("simple", "--yes", "--batch", "d2", "--backend", "llm", "--no-send")
    assert "--check-determinism 10" in " ".join(h.run_calls()[0])
    h.calls.unlink()
    h.run("simple", "--yes", "--batch", "d3", "--backend", "llm", "--no-send", DETERMINISM="20")
    assert "--check-determinism 20" in " ".join(h.run_calls()[0])


def test_an_unknown_backend_is_refused(h):
    result = h.run("simple", "--dry-run", "--backend", "gpt")
    assert result.returncode == 1 and "unknown backend 'gpt'" in result.stderr


# ---------------------------------------------------------------- the kind of model is detected


class FakeOllama:
    """The two things the script asks Ollama: the installed models and, for an LLM, the System One probe."""

    def __init__(self, models: list[dict], systemone_status: int = 200) -> None:
        self.requests: list[str] = []
        outer = self

        class Handler(BaseHTTPRequestHandler):
            def log_message(self, *args):  # silence
                pass

            def _answer(self, status: int, body: dict) -> None:
                outer.requests.append(f"{self.command} {self.path}")
                payload = json.dumps(body).encode()
                self.send_response(status)
                self.send_header("Content-Type", "application/json")
                self.send_header("Content-Length", str(len(payload)))
                self.end_headers()
                self.wfile.write(payload)

            def do_GET(self):
                self._answer(200, {"models": models} if self.path == "/api/tags" else {})

            def do_POST(self):
                self.rfile.read(int(self.headers.get("Content-Length", 0)))
                if self.path == "/v1/systemone":
                    answer = {"answers": {"q": {"choice": "a", "confidence": 1.0}}}
                    self._answer(
                        systemone_status,
                        answer if systemone_status == 200 else {"error": "not a System One model"},
                    )
                else:
                    self._answer(404, {})

        self.server = ThreadingHTTPServer(("127.0.0.1", 0), Handler)
        self.host = f"127.0.0.1:{self.server.server_address[1]}"
        threading.Thread(target=self.server.serve_forever, daemon=True).start()

    def close(self) -> None:
        self.server.shutdown()
        self.server.server_close()


@pytest.fixture
def ollama():
    made: list[FakeOllama] = []

    def make(models, systemone_status=200):
        made.append(FakeOllama(models, systemone_status))
        return made[-1]

    yield make
    for server in made:
        server.close()


S1_MODEL = [{"name": "d1:latest", "capabilities": ["decision"]}]
LLM_MODEL = [{"name": "qwen3:1.7b"}]


def auto(h, *args, host, **env):
    """Runs the script without telling it the backend."""
    return h.run(*args, unset=("BACKEND",), OLLAMA_HOST=host, **env)


def test_a_system_one_model_is_recognized_and_used(h, ollama):
    fake = ollama(S1_MODEL)
    listed = auto(h, "simple", "--dry-run", host=fake.host)
    assert "System One (detected: d1:latest) | memory margin" in listed.stdout
    assert auto(h, "simple", "--yes", "--batch", "a1", "--no-send", host=fake.host).returncode == 0
    assert h.launcher_calls()[0][:3] == ["--backend", "s1", "--bench"]
    assert "--check-determinism 50" in " ".join(h.run_calls()[0]) and "--num-ctx" not in h.run_calls()[0]
    assert "POST /v1/systemone" not in fake.requests  # the capability is enough: the model is not even loaded


def test_an_llm_is_recognized_and_used_without_saying_so(h, ollama):
    fake = ollama(LLM_MODEL, systemone_status=400)
    assert "LLM (detected: qwen3:1.7b)" in auto(h, "simple", "--dry-run", host=fake.host).stdout
    assert auto(h, "simple", "--yes", "--batch", "a2", "--no-send", host=fake.host).returncode == 0
    assert h.launcher_calls()[0][:3] == ["--backend", "llm", "--bench"]
    joined = " ".join(h.run_calls()[0])
    assert "--check-determinism 10" in joined and "--num-ctx 8192" in joined
    assert "--queries simple --tool-set L1 L2 L3 L4 all" in joined  # the same levels as for System One


def test_saying_the_backend_skips_the_detection(h, ollama):
    fake = ollama(S1_MODEL)
    h.run("simple", "--dry-run", "--backend", "llm", unset=("BACKEND",), OLLAMA_HOST=fake.host)
    assert fake.requests == []


def test_send_and_stop_never_ask_ollama(h, ollama):
    fake = ollama(S1_MODEL)
    h.run("simple", "--yes", "--batch", "a3", "--no-send")  # a batch to send
    auto(h, "send", "--batch", "a3", host=fake.host, SEND_TO="me@mac")
    auto(h, "stop", host=fake.host)
    assert fake.requests == []


@pytest.mark.parametrize("problem", ["no ollama", "two models"])
def test_when_the_kind_cannot_be_told_a_run_stops_and_a_listing_assumes_system_one(h, ollama, problem):
    host = "127.0.0.1:1" if problem == "no ollama" else ollama([{"name": "a"}, {"name": "b"}]).host
    stopped = auto(h, "simple", "--yes", "--batch", "a4", host=host)
    assert stopped.returncode == 1 and "could not tell which kind of model" in stopped.stderr
    assert "--backend s1 or --backend llm" in stopped.stderr and not h.calls.exists()
    listed = auto(h, "simple", "--dry-run", host=host)
    assert listed.returncode == 0 and "System One (assumed: could not ask Ollama)" in listed.stdout
    assert "showing the plan for System One" in listed.stderr


def test_an_unknown_backend_name_is_refused_and_auto_is_allowed(h):
    assert "use auto, s1 or llm" in h.run("simple", "--dry-run", "--backend", "gpt").stderr
    assert (
        h.run("simple", "--dry-run", "--backend", "auto", unset=("BACKEND",)).returncode == 0
    )  # falls back to S1


# ---------------------------------------------------------------- a run that was killed before it could save itself


def test_a_folder_with_rows_but_no_run_json_is_reported_and_the_run_starts_again(h):
    orphan = h.out / "o1" / "simple__sweep" / "20260101-000000_s1_old"
    orphan.mkdir(parents=True)
    (orphan / "simple.csv").write_text("index,pass\n1,T\n")
    result = h.run("simple", "--yes", "--batch", "o1", "--no-send")
    assert result.returncode == 0
    assert f"{orphan} has rows but no run.json" in result.stderr and "cannot be resumed" in result.stderr
    assert [row[1] for row in h.manifest("o1")] == ["done"]  # a new run was made next to it
    assert (orphan / "simple.csv").exists()  # nothing is deleted behind your back


def test_a_complete_folder_is_not_called_an_orphan(h):
    h.run("simple", "--yes", "--batch", "o2", "--no-send")
    again = h.run("simple", "--yes", "--batch", "o2", "--no-send")
    assert "no run.json" not in again.stderr and [row[1] for row in h.manifest("o2")] == ["done", "skipped"]


# ---------------------------------------------------------------- the bag/backpack test (SCHEMA_VARIANT)


def test_the_schema_variant_reaches_the_runner_and_names_the_run(h):
    for variant in ("server", "neutral", "enum"):
        result = h.run(
            "hard", "--yes", "--batch", "bag", "--backend", "llm", "--no-send", SCHEMA_VARIANT=variant
        )
        assert result.returncode == 0, result.stderr
        assert f"go_to_detected_object described as: {variant}" in result.stdout
    calls = h.run_calls()
    assert [c[c.index("--schema-variant") + 1] for c in calls] == ["server", "neutral", "enum"]
    # three runs side by side in one batch: none is taken for the other and skipped
    assert [row[0] for row in h.manifest("bag")] == [
        "hard__sweep__server",
        "hard__sweep__neutral",
        "hard__sweep__enum",
    ]
    assert [row[1] for row in h.manifest("bag")] == ["done", "done", "done"]
    assert all("--queries hard --tool-set L1 L2 L3 L4 all" in " ".join(c) for c in calls)


def test_without_a_schema_variant_nothing_changes(h):
    result = h.run("hard", "--yes", "--batch", "plain", "--backend", "llm", "--no-send")
    assert result.returncode == 0, result.stderr
    assert "--schema-variant" not in h.run_calls()[0] and "described as" not in result.stdout
    assert [row[0] for row in h.manifest("plain")] == ["hard__sweep"]


def test_the_schema_variant_is_ignored_with_a_system_one_model(h):
    result = h.run("hard", "--yes", "--batch", "s1v", "--no-send", SCHEMA_VARIANT="enum")
    assert result.returncode == 0
    assert "SCHEMA_VARIANT is for an LLM" in result.stderr
    assert "--schema-variant" not in h.run_calls()[0]
    assert [row[0] for row in h.manifest("s1v")] == ["hard__sweep"]


def test_an_unknown_schema_variant_is_refused(h):
    result = h.run("hard", "--dry-run", "--backend", "llm", SCHEMA_VARIANT="laptop")
    assert result.returncode != 0 and "unknown SCHEMA_VARIANT 'laptop'" in result.stderr
