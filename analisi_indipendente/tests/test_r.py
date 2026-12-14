"""Test della campagna R: scelta del tentativo finale, regola d'inclusione, journal di earlyoom, cause delle fallite.

Lancio: .venv/bin/python -m pytest tests/ -q   (dalla cartella analisi_indipendente)
"""

from __future__ import annotations

import importlib.util
import sys
from pathlib import Path

import pandas as pd
import pytest

HERE = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(HERE))

import ai_r  # noqa: E402

STATO = """time,boot,step,event,detail
2026-12-03T10:00:00,b1,05,reboot-for,clean state before granite4:350m
2026-12-03T10:01:00,b1,05,booted-for,granite4:350m
2026-12-03T10:05:00,b1,05_granite4-350m/R2,start,attempt 1
2026-12-03T10:30:00,b1,05_granite4-350m/R2,end:retry:no-run,
2026-12-10T01:00:00,b9,05,booted-for,no reboot (limit)
2026-12-10T01:05:00,b9,05_granite4-350m/R2,start,attempt 2
2026-12-10T01:40:00,b9,05_granite4-350m/R2,end:done,fail_share=0.0
2026-12-03T11:00:00,b1,05_granite4-350m/R1,start,attempt 1
2026-12-03T11:30:00,b1,05_granite4-350m/R1,end:breaker,fail_share=0.5
2026-12-03T09:00:00,b1,03_llama3.2-3b-instruct-q6_K/R2,start,attempt 1
"""


@pytest.fixture
def camp(tmp_path, monkeypatch):
    (tmp_path / "stato.csv").write_text(STATO)
    for p, esito in (("05_granite4-350m/R2_a2", "requests=150\nfailed=0\nstatus=ok\n"),
                     ("05_granite4-350m/R1_a1", "requests=20\nfailed=10\nstatus=breaker\n")):
        (tmp_path / "dati" / p).mkdir(parents=True)
        (tmp_path / "dati" / p / "esito.txt").write_text(esito)
    monkeypatch.setattr(ai_r, "CAMP", tmp_path)
    monkeypatch.setattr(ai_r, "DATI", tmp_path / "dati")
    return tmp_path


def test_final_attempt_and_boot(camp):
    steps = {s.key: s for s in ai_r.final_steps()}
    assert set(steps) == {"05_granite4-350m/R1", "05_granite4-350m/R2"}  # la q6_K di llama è saltata
    r2 = steps["05_granite4-350m/R2"]
    assert r2.attempt == 2 and r2.path.name == "R2_a2"
    assert r2.end_event == "done"
    assert r2.clean_boot is False  # secondo giro senza riavvio
    assert steps["05_granite4-350m/R1"].clean_boot is True


def test_inclusion_rule(camp):
    steps = {s.key: s for s in ai_r.final_steps()}
    assert ai_r.included(steps["05_granite4-350m/R2"])
    assert not ai_r.included(steps["05_granite4-350m/R1"])


def test_skipped_items_can_be_included(camp):
    keys = {s.key for s in ai_r.final_steps(include_skipped=True)}
    assert "03_llama3.2-3b-instruct-q6_K/R2" in keys


def test_model_order_keeps_unknown_models():
    assert ai_r.mo(["zzz", "granite4:350m", "d1:3b"]) == ["d1:3b", "granite4:350m", "zzz"]


def _carica():
    spec = importlib.util.spec_from_file_location("r_carica", HERE / "20_r_carica.py")
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


JOURNAL = """Dec 10 19:13:48 husarion ollama[2088]: [GIN] 2026/12/10 - 19:13:48 | 200 | 1.4ms | 127.0.0.1 | GET "/api/ps"
Dec 10 19:22:07 husarion earlyoom[1523]: sending SIGTERM to process 101912 uid 998 "llama-server": badness 1206, VmRSS 2833 MiB
Dec 10 19:40:00 husarion earlyoom[1523]: sending SIGTERM to process 3 uid 0 "ros2": badness 10, VmRSS 30 MiB
"""


def test_kills_and_causes(tmp_path, monkeypatch):
    rc = _carica()
    item = tmp_path / "13_x"
    item.mkdir()
    (item / "journal_earlyoom_ollama.log").write_text(JOURNAL)
    monkeypatch.setattr(ai_r, "DATI", tmp_path)
    k = rc.kills("13_x")
    assert list(k.proc) == ["llama-server", "ros2"]
    assert k.t.iloc[0] == pd.Timestamp("2026-12-10 19:22:07")
    assert rc.journal_start("13_x") == pd.Timestamp("2026-12-10 19:13:48")
    ts = pd.Timestamp
    df = pd.DataFrame({
        "item": "13_x", "failed": [True, True, True, True, False],
        "started_at": [ts("2026-12-10 19:22:00"), ts("2026-12-10 19:30:00"), ts("2026-12-10 19:39:55"),
                       ts("2026-12-09 10:00:00"), ts("2026-12-10 19:22:00")],
        "ended_at": [ts("2026-12-10 19:22:06"), ts("2026-12-10 19:35:00"), ts("2026-12-10 19:40:05"),
                     ts("2026-12-09 10:00:10"), ts("2026-12-10 19:22:06")],
        "error": ["HTTP 500", "Chat request timed out: no answer after 300 s", "HTTP 500", "HTTP 500", ""],
    })
    c = rc.cause(df)
    # 1: SIGTERM 1 s dopo la fine, dentro la tolleranza di 2 s; 2: timeout; 3: earlyoom ha ucciso ros2, non il
    # modello -> altro; 4: prima dell'inizio del journal; 5: non fallita
    assert list(c) == ["earlyoom", "timeout", "altro", "journal mancante", ""]


def test_v_ollama_compare_pairs_cells():
    spec = importlib.util.spec_from_file_location("v_ollama", HERE / "28_v_ollama.py")
    v = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(v)
    base = {"model": "m", "block": ["R1", "R1", "anchor"], "query": ["q1", "none_geo", "medium"], "tool_set": "L1",
            "index": 1, "passed": [True, False, True], "failed": False, "tokens": [100, 90, 50],
            "decision_s": 1.0, "expected_position": [3, None, 2], "first_option": ["a", "b", "c"], "is_s1": True}
    old = pd.DataFrame({**base, "choice": ["x", "no_tool", "y"], "item": "01_m"})
    new = pd.DataFrame({**base, "choice": ["x", "no_tool", "z"], "item": "04_m",
                        "tokens": [100, 95, 50]})
    j = v.compare(old, new, ["block", "query", "tool_set", "index"])
    assert j.same_stim.all()  # la cella senza tool giusto (expected_position vuoto) conta come stesso stimolo
    assert set(j.block) == {"R1", "anchor 04"}
    t = v.summary(j)
    assert t.loc[("m", "R1"), "stessa_scelta_%"] == 100.0
    assert t.loc[("m", "R1"), "token_uguali_%"] == 50.0
    assert t.loc[("m", "anchor 04"), "stessa_scelta_%"] == 0.0
