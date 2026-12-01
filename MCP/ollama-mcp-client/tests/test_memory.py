"""Memory guard: a model that does not fit must be refused before it is loaded."""

from __future__ import annotations

import httpx
import pytest
from rich.console import Console

import main
from memory import MIB, available_mb, estimate_required_mb, judge
from ollama_api import LLM, SYSTEM_ONE, OllamaClient, OllamaError

SIZE_4B = 4_610_594_686  # tev1:4b Q8_0, as reported by Ollama
SIZE_08B = 850_000_000


# ---------------------------------------------------------------- judge


def test_both_models_fit_right_after_boot_but_only_the_small_one_with_the_zed_running():
    after_boot, with_zed = 6400, 3500  # MiB available: nothing else running / camera and ROS stack running
    assert judge("tev1:0.8b", SIZE_08B, after_boot, loaded=False).ok
    assert judge("tev1:4b", SIZE_4B, after_boot, loaded=False).ok  # 6400 - ~5237 leaves ~1.1 GB
    assert judge("tev1:0.8b", SIZE_08B, with_zed, loaded=False).ok
    assert not judge("tev1:4b", SIZE_4B, with_zed, loaded=False).ok


def test_the_margin_is_adjustable():
    assert not judge("tev1:4b", SIZE_4B, available=6400, loaded=False, margin_mb=1500).ok
    assert judge("tev1:4b", SIZE_4B, available=7500, loaded=False).ok


def test_the_message_says_what_to_do():
    verdict = judge("tev1:4b", SIZE_4B, available=3000, loaded=False)
    assert not verdict.ok
    for text in ("tev1:4b", "3000 MiB", "no swap", "--no-memory-check", "Memory"):
        assert text in verdict.message


def test_a_model_already_loaded_only_needs_the_margin_to_remain():
    assert judge("tev1:4b", SIZE_4B, available=1500, loaded=True).ok
    low = judge("tev1:4b", SIZE_4B, available=600, loaded=True)
    assert not low.ok and "already" not in low.message and "600 MiB" in low.message


def test_unknown_memory_or_size_never_blocks():
    assert judge("m", SIZE_4B, available=None, loaded=False).ok  # not Linux
    assert judge("gpt-oss:120b-cloud", 0, available=100, loaded=False).ok  # cloud model without a size


def test_estimate_grows_with_the_file():
    assert estimate_required_mb(SIZE_4B) > SIZE_4B / MIB
    assert estimate_required_mb(SIZE_4B) > estimate_required_mb(SIZE_08B)


def test_available_memory_is_read_from_meminfo(tmp_path):
    meminfo = tmp_path / "meminfo"
    meminfo.write_text("MemTotal:        7782400 kB\nMemFree:  5000000 kB\nMemAvailable:    6553600 kB\n")
    assert available_mb(meminfo) == 6400
    assert available_mb(tmp_path / "missing") is None
    meminfo.write_text("MemTotal: 1 kB\n")
    assert available_mb(meminfo) is None


# ---------------------------------------------------------------- prepare_model


class FakeClient(OllamaClient):
    def __init__(self, size=SIZE_4B, loaded=False, kind=SYSTEM_ONE):
        self.model = None
        self.model_info = {"size": size}
        self._kind, self._loaded = kind, loaded

    async def resolve_model(self):
        self.model = "tev1:4b"
        return self.model

    async def classify(self):
        return self._kind, ""

    async def capabilities(self):
        return ["completion", "tools"]

    async def is_loaded(self):
        return self._loaded


def console() -> Console:
    return Console(record=True, width=140)


async def test_prepare_model_refuses_a_model_that_does_not_fit(monkeypatch):
    monkeypatch.setattr(main, "available_mb", lambda: 3000.0)
    with pytest.raises(OllamaError, match="could freeze the robot|freeze"):
        await main.prepare_model(FakeClient(), "s1", console(), memory_margin_mb=1024)


async def test_prepare_model_accepts_and_reports_a_model_that_fits(monkeypatch):
    monkeypatch.setattr(main, "available_mb", lambda: 7000.0)
    c = console()
    await main.prepare_model(FakeClient(), "s1", c, memory_margin_mb=1024)
    assert "7000 MiB available" in c.export_text()


async def test_the_check_can_be_switched_off(monkeypatch):
    monkeypatch.setattr(main, "available_mb", lambda: 100.0)
    await main.prepare_model(FakeClient(), "s1", console(), memory_margin_mb=None)


async def test_a_model_already_in_memory_is_judged_on_what_is_left(monkeypatch):
    monkeypatch.setattr(main, "available_mb", lambda: 2000.0)
    await main.prepare_model(FakeClient(loaded=True), "s1", console(), memory_margin_mb=1024)
    monkeypatch.setattr(main, "available_mb", lambda: 500.0)
    with pytest.raises(OllamaError, match="500 MiB"):
        await main.prepare_model(FakeClient(loaded=True), "s1", console(), memory_margin_mb=1024)


async def test_the_llm_backend_is_guarded_too(monkeypatch):
    monkeypatch.setattr(main, "available_mb", lambda: 3000.0)
    with pytest.raises(OllamaError, match="needs about"):
        await main.prepare_model(FakeClient(kind=LLM), "llm", console(), memory_margin_mb=1024)


def test_the_options_exist_on_the_command_line():
    args = main.parse_args("s1", [])
    assert args.no_memory_check is False and args.memory_margin_mb == 1024
    assert main.memory_margin(args) == 1024
    args = main.parse_args("llm", ["--no-memory-check"])
    assert main.memory_margin(args) is None
    assert main.parse_args("s1", ["--memory-margin-mb", "2000"]).memory_margin_mb == 2000


async def test_client_knows_whether_the_model_is_loaded():
    def handler(request):
        if request.url.path == "/api/ps":
            return httpx.Response(200, json={"models": [{"name": "tev1:4b", "model": "tev1:4b", "size": 5}]})
        return httpx.Response(404)

    client = OllamaClient(host="http://ollama.test")
    client._http = httpx.AsyncClient(base_url=client.host, transport=httpx.MockTransport(handler))
    client.model = "tev1:4b"
    assert await client.is_loaded()
    client.model = "other"
    assert not await client.is_loaded()
