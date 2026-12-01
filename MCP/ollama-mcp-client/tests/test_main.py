"""Entry point: backend/model guard and command line."""

from __future__ import annotations

import pytest
from rich.console import Console

import main
from ollama_api import LLM, SYSTEM_ONE, UNKNOWN, OllamaError


class FakeClient:
    def __init__(self, model="m:1b", kind=SYSTEM_ONE, detail="", capabilities=None):
        self.model = None
        self._model = model
        self._kind = kind
        self._detail = detail
        self._capabilities = capabilities

    async def resolve_model(self):
        self.model = self._model
        return self.model

    async def classify(self):
        return self._kind, self._detail

    async def capabilities(self):
        return self._capabilities


def console() -> Console:
    return Console(record=True, width=120)


async def test_s1_backend_accepts_a_system_one_model():
    await main.prepare_model(FakeClient(kind=SYSTEM_ONE), "s1", console())


async def test_s1_backend_refuses_an_llm_and_points_to_the_other_launcher():
    with pytest.raises(OllamaError) as excinfo:
        await main.prepare_model(
            FakeClient(model="gpt-oss:120b-cloud", kind=LLM, detail="cloud model"), "s1", console()
        )
    message = str(excinfo.value)
    assert "gpt-oss:120b-cloud" in message and "LLM" in message and "rosbot-start-LLM" in message
    assert "ollama rm gpt-oss:120b-cloud" in message


async def test_s1_backend_refuses_a_model_it_cannot_classify():
    with pytest.raises(OllamaError, match="Could not confirm"):
        await main.prepare_model(FakeClient(kind=UNKNOWN, detail="HTTP 500"), "s1", console())


async def test_llm_backend_accepts_an_llm_with_tools():
    await main.prepare_model(FakeClient(kind=LLM, capabilities=["completion", "tools"]), "llm", console())


async def test_llm_backend_accepts_an_llm_whose_capabilities_are_unknown():
    await main.prepare_model(FakeClient(kind=LLM, capabilities=None), "llm", console())


async def test_llm_backend_refuses_a_system_one_model_and_points_to_the_other_launcher():
    with pytest.raises(OllamaError) as excinfo:
        await main.prepare_model(FakeClient(model="tev1:0.8b", kind=SYSTEM_ONE), "llm", console())
    assert "System One" in str(excinfo.value) and "rosbot-start-S1" in str(excinfo.value)


async def test_llm_backend_refuses_a_model_without_tool_calling():
    with pytest.raises(OllamaError, match="does not support tool calling"):
        await main.prepare_model(FakeClient(kind=LLM, capabilities=["completion"]), "llm", console())


async def test_llm_backend_warns_but_goes_on_when_the_kind_is_unknown():
    c = console()
    await main.prepare_model(FakeClient(kind=UNKNOWN, detail="HTTP 500", capabilities=["tools"]), "llm", c)
    assert "assuming an LLM" in c.export_text()


def test_there_is_no_way_to_choose_the_model():
    for backend in ("s1", "llm"):
        with pytest.raises(SystemExit):
            main.parse_args(backend, ["--model", "x"])


def test_backend_specific_options():
    assert main.parse_args("s1", ["--min-confidence", "0.7"]).min_confidence == 0.7
    assert main.parse_args("llm", ["--history"]).history is True
    with pytest.raises(SystemExit):
        main.parse_args("llm", ["--min-confidence", "0.7"])
    with pytest.raises(SystemExit):
        main.parse_args("s1", ["--history"])


def test_common_options():
    args = main.parse_args("llm", ["-c", "hello", "--dry-run", "--yes", "--check-model", "-v"])
    assert (args.command, args.dry_run, args.yes, args.check_model, args.verbose) == (
        "hello",
        True,
        True,
        True,
        True,
    )


def test_print_tools_lists_every_tool(specs):
    c = console()
    main.print_tools(c, specs)
    text = c.export_text()
    assert all(s.name in text for s in specs) and "read-only" in text and "may move/change the robot" in text


def test_print_reply_verbose_shows_selection_and_timings():
    from common import Reply

    c = console()
    reply = Reply(
        text="done",
        selected="get_topics",
        confidence=0.9,
        probabilities={"get_topics": 0.9},
        tool="get_topics",
        result={"topics": []},
        executed=True,
        timings={"total_s": 1.5},
    )
    main.print_reply(c, reply, verbose=True)
    text = c.export_text()
    assert (
        "selected=get_topics" in text
        and "confidence=0.90" in text
        and "total_s=1.50" in text
        and "done" in text
    )
