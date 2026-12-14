"""Campagna R (03-11/12/2026): dove sono i dati, quale tentativo conta, quali modelli entrano in ogni confronto.

Piano: PIANO_ANALISI_R.md. Solo lettura di Benchmark/runs_campagnaR/.

Regole fissate prima di guardare le accuratezze (§3 del piano):
- per ogni passo (item/blocco) vale l'ultimo tentativo avviato (`start`, "attempt N" in stato.csv);
- un modello entra nei confronti di un blocco se quel blocco, nel tentativo finale, ha `status=ok` in esito.txt (nessun
  interruttore, nessun run incompleto). La regola guarda solo la fattibilità;
- esito primario: fattibilità (quota di richieste con risposta) e accuratezza sulle sole risposte; sensibilità: le fallite
  contano come errori.
"""

from __future__ import annotations

import csv
from dataclasses import dataclass
from pathlib import Path

from ai_lib import BENCH, OUT

CAMP = BENCH / "runs_campagnaR"
DATI = CAMP / "dati"
OUT_R = OUT / "r"

S1 = ["tev1:0.8b-bf16", "d1:3b", "d3:2b-q8_0", "tev1:4b-q4_K_M", "d1-omni:600m-bf16", "kev-b2048-c8k:0.8b-bf16"]
LLM = ["granite4:350m", "lfm2.5-thinking:1.2b-bf16", "qwen3.5:0.8b-bf16", "granite4:3b", "qwen3.5:2b-q8_0",
       "llama3.2:3b-instruct-q4_K_M", "nemotron-3-nano:4b-q4_K_M", "phi4-mini:3.8b-q4_K_M", "qwen3.5:4b-q4_K_M"]
ORDER = S1 + LLM
ANCHOR_ITEMS = ["01", "06", "11", "16", "21"]
# blocchi di dati che non entrano nel paper: la q6_K di llama3.2 (ripiego fatto dalla regola del piano)
SKIP_ITEMS = {"03_llama3.2-3b-instruct-q6_K"}
# righe attese per richiesta nel tentativo completo (PIANO_RIVALUTAZIONE §4)
EXPECTED = {("R2", "s1"): 150, ("R2", "llm"): 150, ("R1", "s1"): 144, ("R1", "llm"): 144, ("R4", "s1"): 168,
            ("R4", "llm"): 280, ("R5", "llm"): 80, ("R3", "s1"): 120, ("R3", "llm"): 120, ("anchor", "s1"): 100}


@dataclass
class Step:
    item: str  # "13_qwen3.5-0.8b-bf16"
    block: str  # "R2", "anchor"
    attempt: int
    path: Path
    start: str  # ora d'inizio del tentativo finale
    boot: str
    clean_boot: bool  # il boot del tentativo finale nasce da un riavvio pulito per questo item
    end_event: str  # ultimo evento end:* del passo in stato.csv
    esito: dict

    @property
    def num(self) -> str:
        return self.item[:2]

    @property
    def key(self) -> str:
        return f"{self.item}/{self.block}"


def read_esito(path: Path) -> dict:
    d = {}
    f = path / "esito.txt"
    if f.exists():
        for line in f.read_text().splitlines():
            if "=" in line:
                k, v = line.split("=", 1)
                d[k.strip()] = v.strip()
    return d


def final_steps(include_skipped: bool = False) -> list[Step]:
    rows = list(csv.DictReader(open(CAMP / "stato.csv")))
    starts: dict[str, dict] = {}
    ends: dict[str, str] = {}
    for r in rows:
        if "/" in r["step"] and r["event"] == "start" and "attempt" in r["detail"]:
            starts[r["step"]] = r
        if "/" in r["step"] and r["event"].startswith("end:"):
            ends[r["step"]] = r["event"][4:]
    steps = []
    for key, r in starts.items():
        item, block = key.split("/")
        if block == "prepare" or (item in SKIP_ITEMS and not include_skipped):
            continue
        att = int(r["detail"].split()[-1])
        # ultimo evento di avvio per l'item prima dell'inizio del passo
        boots = [b for b in rows if b["step"] == item[:2] and b["event"] == "booted-for" and b["time"] <= r["time"]]
        clean = bool(boots) and boots[-1]["detail"] != "no reboot (limit)" and boots[-1]["boot"] == r["boot"]
        p = DATI / item / f"{block}_a{att}"
        steps.append(Step(item, block, att, p, r["time"], r["boot"], clean, ends.get(key, ""), read_esito(p)))
    return sorted(steps, key=lambda s: (s.item, s.block))


def included(step: Step) -> bool:
    """Regola d'inclusione del §3: blocco chiuso con status=ok nel tentativo finale."""
    return step.esito.get("status") == "ok"


def mo(idx) -> list[str]:
    s = set(idx)
    return [m for m in ORDER if m in s] + sorted(s - set(ORDER))
