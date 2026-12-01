"""What the sweep needs from the agents and the clients: planner tools, selection only, per-request order,
dry run and the token / context accounting."""

from __future__ import annotations

import json
import random

import httpx
from fakes import FakeChooser, FakeLLM, FakeTools, tool_call

from agent import SystemOneAgent
from common import NO_TOOL
from llm import LLMClient
from llm_agent import LLMAgent
from systemone import SystemOneClient
from tools import ToolSpec, blocked_in_dry_run, order_tools

EMPTY = {"type": "object", "properties": {}}


def only(specs, *wanted):
    return [s for s in specs if s.name in wanted]


def selecting(name, **arguments):
    return {"content": "", "tool_calls": [tool_call(name, **arguments)]}


# ---------------------------------------------------------------- planner vs exposed tools


async def test_planner_can_use_tools_the_model_does_not_see(specs):
    exposed = only(specs, "get_topic_type", "get_battery_state")  # get_topics is not shown to the model
    tools = FakeTools({"get_topics": {"topics": ["/a", "/b"], "types": ["x/A", "x/B"]}})
    chooser = FakeChooser(("get_topic_type", 0.9), {"topic": ("/b", 0.8)})
    agent = SystemOneAgent(chooser, tools, exposed, dry_run=True, planner_tools={s.name for s in specs})
    reply = await agent.handle("what is the type of /b")
    assert list(chooser.calls[1]["questions"]["topic"][1]) == ["/a", "/b"]
    assert reply.arguments == {"topic": "/b"} and tools.called("get_topics") == [{}]


async def test_without_planner_tools_the_arguments_come_from_the_exposed_tools_only(specs):
    exposed = only(specs, "get_topic_type", "get_battery_state")
    reply = await SystemOneAgent(FakeChooser(("get_topic_type", 0.9)), FakeTools(), exposed).handle("x")
    assert "free text" in reply.text and not reply.executed


async def test_the_model_sees_only_the_exposed_tools(specs):
    exposed = only(specs, "get_topics", "get_nodes")
    chooser = FakeChooser((NO_TOOL, 0.9))
    reply = await SystemOneAgent(chooser, FakeTools(), exposed, planner_tools={s.name for s in specs}).handle(
        "hi"
    )
    assert list(chooser.calls[0]["criteria"]) == ["get_topics", "get_nodes", NO_TOOL]
    assert reply.options == ["get_topics", "get_nodes"] and reply.first_option == "get_topics"


# ---------------------------------------------------------------- selection only


async def test_system_one_selection_only_runs_nothing(specs):
    tools = FakeTools({"get_battery_state": {"percentage": 80}})
    agent = SystemOneAgent(FakeChooser(("get_battery_state", 0.9)), tools, specs, selection_only=True)
    reply = await agent.handle("battery")
    assert tools.calls == [] and not reply.executed and reply.text.startswith("Selection only")
    assert reply.selected == "get_battery_state" and reply.tool == "get_battery_state"


async def test_system_one_selection_only_still_chooses_the_arguments(specs):
    chooser = FakeChooser(("go_to_detected_object", 0.9), {"target_object": ("bag", 0.7)})
    tools = FakeTools()
    reply = await SystemOneAgent(chooser, tools, specs, selection_only=True).handle("go to the bag")
    assert reply.arguments == {"target_object": "bag"} and tools.calls == []


async def test_llm_selection_only_runs_nothing_and_does_not_ask_for_an_answer(specs):
    llm = FakeLLM(selecting("get_battery_state"))
    tools = FakeTools()
    reply = await LLMAgent(llm, tools, specs, selection_only=True).handle("battery")
    assert tools.calls == [] and len(llm.calls) == 1 and reply.text.startswith("Selection only")
    assert reply.selected == "get_battery_state" and not reply.executed


async def test_selection_only_does_not_hide_a_missing_argument(specs):
    llm = FakeLLM(selecting("move_robot"), {"content": "needs a direction"})
    reply = await LLMAgent(llm, FakeTools(), specs, selection_only=True).handle("move")
    assert "Missing required tool arguments" in reply.result["error"]


# ---------------------------------------------------------------- dry run


def test_dry_run_blocks_everything_that_is_not_read_only_except_stop(specs):
    by_name = {s.name: s for s in specs}
    assert blocked_in_dry_run(by_name["move_robot"]) and blocked_in_dry_run(by_name["publish_once"])
    assert not blocked_in_dry_run(by_name["get_topics"]) and not blocked_in_dry_run(by_name["stop_robot"])
    connect = ToolSpec("connect_to_robot", "Connect.", EMPTY, destructive=False, read_only=False)
    assert blocked_in_dry_run(connect)  # not "destructive", but it repoints rosbridge


async def test_dry_run_does_not_run_a_tool_that_is_not_destructive_but_changes_things(specs):
    connect = ToolSpec("connect_to_robot", "Connect.", EMPTY, destructive=False, read_only=False)
    catalogue = [*specs, connect]
    tools = FakeTools()
    s1 = await SystemOneAgent(FakeChooser(("connect_to_robot", 0.9)), tools, catalogue, dry_run=True).handle(
        "x"
    )
    llm = await LLMAgent(FakeLLM(selecting("connect_to_robot")), tools, catalogue, dry_run=True).handle("x")
    assert tools.calls == [] and s1.text.startswith("Dry run") and llm.text.startswith("Dry run")


# ---------------------------------------------------------------- order of the tools of one request


def names(items):
    return [s.name for s in items]


async def test_order_seed_makes_a_request_reproducible_whatever_came_before(specs):
    def agent():
        chooser = FakeChooser((NO_TOOL, 0.9))
        return SystemOneAgent(chooser, FakeTools(), specs, tool_order="shuffle", seed=1), chooser

    a, chooser_a = agent()
    await a.handle("warm-up")  # consumes the agent's own generator
    await a.handle("x", order_seed=42)
    b, chooser_b = agent()
    await b.handle("x", order_seed=42)
    assert list(chooser_a.calls[1]["criteria"]) == list(chooser_b.calls[0]["criteria"])
    await b.handle("x", order_seed=43)
    assert list(chooser_b.calls[1]["criteria"]) != list(chooser_b.calls[0]["criteria"])


async def test_order_seed_for_the_llm_and_the_options_recorded(specs):
    llm = FakeLLM({"content": "a"}, {"content": "b"})
    agent = LLMAgent(llm, FakeTools(), specs, tool_order="shuffle")
    first = await agent.handle("x", order_seed=7)
    second = await agent.handle("x", order_seed=7)
    sent = [[t["function"]["name"] for t in call["tools"]] for call in llm.calls]
    assert sent[0] == sent[1] == first.options == second.options
    assert sent[0] == names(order_tools(specs, "shuffle", random.Random(7)))


async def test_without_a_seed_the_agents_own_generator_is_used(specs):
    chooser = FakeChooser((NO_TOOL, 0.9))
    agent = SystemOneAgent(chooser, FakeTools(), specs, tool_order="shuffle", seed=3)
    await agent.handle("a")
    await agent.handle("b")
    assert list(chooser.calls[0]["criteria"]) != list(chooser.calls[1]["criteria"])


# ---------------------------------------------------------------- clients


def llm_client(handler, **kwargs) -> LLMClient:
    client = LLMClient(host="http://ollama.test", **kwargs)
    client._http = httpx.AsyncClient(base_url=client.host, transport=httpx.MockTransport(handler))
    client.model = "m"
    return client


async def test_llm_client_sends_the_options_only_when_there_are_some():
    sent = []

    def handler(request):
        sent.append(json.loads(request.content))
        return httpx.Response(200, json={"message": {"role": "assistant", "content": "x"}})

    await llm_client(handler, options={"num_ctx": 8192, "temperature": 0}).chat(
        [{"role": "user", "content": "hi"}]
    )
    await llm_client(handler).chat([{"role": "user", "content": "hi"}])
    await llm_client(handler, options={}).chat([{"role": "user", "content": "hi"}])
    assert sent[0]["options"] == {"num_ctx": 8192, "temperature": 0}
    assert "options" not in sent[1] and "options" not in sent[2]


async def test_the_first_call_of_a_request_is_the_selection():
    counts = iter([500, 40])

    def handler(request):
        return httpx.Response(200, json={"message": {"content": "x"}, "prompt_eval_count": next(counts)})

    client = llm_client(handler)
    await client.chat([{"role": "user", "content": "select"}])
    await client.chat([{"role": "user", "content": "answer"}])
    usage = client.pop_usage()
    assert usage.first_input_tokens == 500 and usage.input_tokens == 540 and usage.calls == 2
    assert client.pop_usage().first_input_tokens == 0


async def test_system_one_selection_tokens_are_those_of_the_first_question():
    tokens = iter([900, 30])

    def handler(request):
        usage = {"input_tokens": next(tokens), "output_tokens": 2}
        return httpx.Response(
            200, json={"answers": {"q": {"choice": "a", "confidence": 1.0}}, "usage": usage}
        )

    client = SystemOneClient(host="http://ollama.test")
    client._http = httpx.AsyncClient(base_url=client.host, transport=httpx.MockTransport(handler))
    client.model = "m"
    await client.choose("s", "i", {"a": None, "b": None})
    await client.choose("s", "i", {"a": None, "b": None})
    usage = client.pop_usage()
    assert usage.first_input_tokens == 900 and usage.input_tokens == 930


async def test_runtime_info_reads_the_defaults_and_the_loaded_context():
    def handler(request):
        if request.url.path == "/api/show":
            return httpx.Response(
                200,
                json={
                    "parameters": "temperature 0.7\nnum_ctx 4096",
                    "model_info": {"general.architecture": "llama", "llama.context_length": 131072},
                },
            )
        return httpx.Response(
            200, json={"models": [{"name": "m", "context_length": 4096}, {"name": "other"}]}
        )

    info = await llm_client(handler).runtime_info()
    assert info == {
        "parameters": "temperature 0.7\nnum_ctx 4096",
        "context_length_max": 131072,
        "loaded_context_length": 4096,
    }


async def test_runtime_info_survives_an_ollama_that_does_not_report_it():
    def handler(request):
        if request.url.path == "/api/show":
            return httpx.Response(404, json={"error": "no"})
        return httpx.Response(200, json={"models": [{"name": "m"}]})

    info = await llm_client(handler).runtime_info()
    assert info == {"parameters": "", "context_length_max": None, "loaded_context_length": None}

    def broken(request):
        raise httpx.ConnectError("down")

    assert (await llm_client(broken).runtime_info())["loaded_context_length"] is None
