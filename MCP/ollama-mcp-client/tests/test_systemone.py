from __future__ import annotations

import json

import httpx
import pytest

from systemone import SystemOneClient, SystemOneError


def client_with(handler) -> SystemOneClient:
    client = SystemOneClient(host="http://ollama.test")
    client._http = httpx.AsyncClient(base_url=client.host, transport=httpx.MockTransport(handler))
    client.model = "tev1:0.8b"
    return client


def answer(choice: str, confidence: float = 0.8, **probabilities: float) -> dict:
    return {"type": "choice", "choice": choice, "confidence": confidence, "probabilities": probabilities}


async def test_ask_requires_resolved_model():
    client = SystemOneClient(host="http://ollama.test")
    with pytest.raises(SystemOneError, match="resolve_model"):
        await client.choose("s", "i", {"a": None, "b": None})


async def test_choose_sends_documented_payload_and_parses_answer():
    seen = {}

    def handler(request: httpx.Request) -> httpx.Response:
        seen["path"] = request.url.path
        seen["body"] = json.loads(request.content)
        return httpx.Response(200, json={"answers": {"q": answer("stop", 0.8, stop=0.9, move=0.1)}})

    client = client_with(handler)
    result = await client.choose("User request: stop", "Pick", {"stop": "stop", "move": None})
    assert seen["path"] == "/v1/systemone"
    assert seen["body"]["model"] == "tev1:0.8b"
    assert seen["body"]["state"] == "User request: stop"
    assert seen["body"]["questions"]["q"] == {
        "type": "choice",
        "instructions": "Pick",
        "criteria": {"stop": "stop", "move": None},
    }
    assert result.choice == "stop" and result.confidence == 0.8
    assert result.probabilities["move"] == 0.1


async def test_choose_many_uses_a_single_request():
    requests = []

    def handler(request: httpx.Request) -> httpx.Response:
        body = json.loads(request.content)
        requests.append(body)
        return httpx.Response(200, json={"answers": {"x": answer("a"), "y": answer("d", 0.6)}})

    client = client_with(handler)
    answers = await client.choose_many(
        "state", {"x": ("pick x", {"a": None, "b": None}), "y": ("pick y", {"c": None, "d": None})}
    )
    assert len(requests) == 1 and set(requests[0]["questions"]) == {"x", "y"}
    assert answers["x"].choice == "a" and answers["y"].choice == "d" and answers["y"].confidence == 0.6


async def test_http_error_raises_with_hint():
    client = client_with(lambda r: httpx.Response(404, json={"error": "model not found"}))
    with pytest.raises(SystemOneError, match="404"):
        await client.choose("s", "i", {"a": None, "b": None})


async def test_choice_outside_criteria_is_rejected():
    client = client_with(lambda r: httpx.Response(200, json={"answers": {"q": answer("zzz")}}))
    with pytest.raises(SystemOneError, match="Invalid"):
        await client.choose("s", "i", {"a": None, "b": None})


async def test_a_choice_question_needs_at_least_two_options():
    client = client_with(lambda r: httpx.Response(200, json={}))
    with pytest.raises(ValueError):
        await client.choose("s", "i", {"only": None})
