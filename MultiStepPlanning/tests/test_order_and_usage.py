"""Tool order and token/time accounting (needed by the benchmark)."""

from __future__ import annotations

import json
import random

import httpx
import pytest
from fakes import FakeChooser, FakeLLM, FakeTools, tool_call

from agent import SystemOneAgent
from common import NO_TOOL, Usage
from llm import LLMClient
from llm_agent import LLMAgent
from systemone import SystemOneClient
from tools import order_tools


def names(specs):
    return [s.name for s in specs]


# ---------------------------------------------------------------- order_tools


def test_orders(specs):
    rng = random.Random(0)
    assert names(order_tools(specs, "server", rng)) == names(specs)
    assert names(order_tools(specs, "reverse", rng)) == names(specs)[::-1]
    assert names(order_tools(specs, "alphabetical", rng)) == sorted(names(specs))


def test_shuffle_is_reproducible_with_the_same_seed_and_changes_between_calls(specs):
    first = [names(order_tools(specs, "shuffle", random.Random(7))) for _ in range(2)]
    assert first[0] == first[1] and sorted(first[0]) == sorted(names(specs))
    rng = random.Random(7)
    assert names(order_tools(specs, "shuffle", rng)) != names(order_tools(specs, "shuffle", rng))


def test_unknown_order_is_rejected(specs):
    with pytest.raises(ValueError, match="Unknown tool order"):
        order_tools(specs, "random-ish", random.Random(0))
    with pytest.raises(ValueError):
        SystemOneAgent(FakeChooser((NO_TOOL, 1.0)), FakeTools(), specs, tool_order="nope")
    with pytest.raises(ValueError):
        LLMAgent(FakeLLM(), FakeTools(), specs, tool_order="nope")


async def test_system_one_sees_the_tools_in_the_requested_order(specs):
    chooser = FakeChooser((NO_TOOL, 0.9))
    agent = SystemOneAgent(chooser, FakeTools(), specs, tool_order="reverse")
    reply = await agent.handle("hello")
    options = list(chooser.calls[0]["criteria"])
    assert options == names(specs)[::-1] + [NO_TOOL]  # no_tool always last
    assert reply.first_option == names(specs)[-1]


async def test_llm_sees_the_tools_in_the_requested_order(specs):
    llm = FakeLLM({"content": "hi"})
    reply = await LLMAgent(llm, FakeTools(), specs, tool_order="alphabetical").handle("hello")
    sent = [t["function"]["name"] for t in llm.calls[0]["tools"]]
    assert sent == sorted(names(specs)) and reply.first_option == sorted(names(specs))[0]


async def test_shuffle_changes_the_order_on_every_request_but_is_reproducible(specs):
    def run():
        chooser = FakeChooser((NO_TOOL, 0.9))
        agent = SystemOneAgent(chooser, FakeTools(), specs, tool_order="shuffle", seed=3)
        return agent, chooser

    agent, chooser = run()
    await agent.handle("a")
    await agent.handle("b")
    first, second = (list(c["criteria"]) for c in chooser.calls)
    assert first != second
    agent2, chooser2 = run()
    await agent2.handle("a")
    await agent2.handle("b")
    assert [list(c["criteria"]) for c in chooser2.calls] == [first, second]


# ---------------------------------------------------------------- usage


def s1_client(handler) -> SystemOneClient:
    client = SystemOneClient(host="http://ollama.test")
    client._http = httpx.AsyncClient(base_url=client.host, transport=httpx.MockTransport(handler))
    client.model = "m"
    return client


async def test_system_one_client_counts_tokens_and_resets_on_pop():
    def handler(request):
        return httpx.Response(
            200,
            json={
                "answers": {"q": {"choice": "a", "confidence": 1.0}},
                "usage": {"input_tokens": 100, "output_tokens": 4},
            },
        )

    client = s1_client(handler)
    await client.choose("s", "i", {"a": None, "b": None})
    await client.choose("s", "i", {"a": None, "b": None})
    usage = client.pop_usage()
    assert (usage.input_tokens, usage.output_tokens, usage.calls) == (200, 8, 2)
    assert client.pop_usage() == Usage()


async def test_llm_client_counts_tokens_and_durations():
    def handler(request):
        body = json.loads(request.content)
        assert body["stream"] is False
        return httpx.Response(
            200,
            json={
                "message": {"role": "assistant", "content": "x"},
                "prompt_eval_count": 50,
                "eval_count": 7,
                "total_duration": 2_500_000_000,
                "load_duration": 500_000_000,
            },
        )

    client = LLMClient(host="http://ollama.test")
    client._http = httpx.AsyncClient(base_url=client.host, transport=httpx.MockTransport(handler))
    client.model = "m"
    await client.chat([{"role": "user", "content": "hi"}])
    usage = client.pop_usage()
    assert (usage.input_tokens, usage.output_tokens, usage.model_s, usage.load_s) == (50, 7, 2.5, 0.5)


async def test_model_info_and_version():
    def handler(request):
        if request.url.path == "/api/tags":
            return httpx.Response(200, json={"models": [{"name": "m", "digest": "abc123", "size": 42}]})
        return httpx.Response(200, json={"version": "0.40.4"})

    client = s1_client(handler)
    await client.resolve_model()
    assert client.model_info["digest"] == "abc123" and await client.version() == "0.40.4"


class UsageChooser(FakeChooser):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.pops = 0

    def pop_usage(self):
        self.pops += 1
        return Usage(input_tokens=1000 if self.pops > 1 else 5, output_tokens=2, calls=1)


async def test_agent_reports_the_work_of_its_own_request_only(specs):
    chooser = UsageChooser(("get_topics", 0.9))
    agent = SystemOneAgent(chooser, FakeTools({"get_topics": {"topics": ["/a"]}}), specs)
    reply = await agent.handle("topics")
    # the first pop (start of the request) discards earlier work, the second one is the request's own
    assert chooser.pops == 2 and reply.usage.input_tokens == 1000


async def test_preflight_problem_is_kept_as_the_error(specs):
    tools = FakeTools()
    s1 = SystemOneAgent(FakeChooser(("get_topics", 0.9)), tools, specs, preflight=lambda: "rosbridge down")
    assert (await s1.handle("topics")).error_text == "rosbridge down"
    llm = LLMAgent(
        FakeLLM({"content": "", "tool_calls": [tool_call("get_topics")]}),
        tools,
        specs,
        preflight=lambda: "rosbridge down",
    )
    assert (await llm.handle("topics")).error_text == "rosbridge down"


async def test_a_chat_that_times_out_says_so_and_what_to_do():
    def handler(request):
        raise httpx.ReadTimeout("", request=request)

    client = LLMClient(host="http://ollama.test", timeout=300.0)
    client._http = httpx.AsyncClient(base_url=client.host, transport=httpx.MockTransport(handler))
    client.model = "m"
    from ollama_api import OllamaError

    with pytest.raises(OllamaError) as error:
        await client.chat([{"role": "user", "content": "hi"}])
    message = str(error.value)
    assert "timed out" in message and "300 s" in message and "--request-timeout" in message
    assert "--num-predict" in message
