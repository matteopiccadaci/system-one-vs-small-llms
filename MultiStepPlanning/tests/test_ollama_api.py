from __future__ import annotations

import httpx
import pytest

from ollama_api import LLM, SYSTEM_ONE, UNKNOWN, OllamaClient, OllamaError


def tags(*names: str) -> httpx.Response:
    return httpx.Response(200, json={"models": [{"name": n} for n in names]})


def client_with(handler) -> OllamaClient:
    client = OllamaClient(host="http://ollama.test")
    client._http = httpx.AsyncClient(base_url=client.host, transport=httpx.MockTransport(handler))
    return client


async def test_resolve_model_uses_the_single_installed_model():
    client = client_with(lambda r: tags("tev1:0.8b"))
    assert await client.resolve_model() == "tev1:0.8b"
    assert client.model == "tev1:0.8b"


async def test_resolve_model_fails_without_models():
    client = client_with(lambda r: tags())
    with pytest.raises(OllamaError, match="No model"):
        await client.resolve_model()
    assert client.model is None


async def test_resolve_model_refuses_more_than_one_model():
    client = client_with(lambda r: tags("tev1:0.8b", "llama3.2:1b"))
    with pytest.raises(OllamaError, match="Only one model") as excinfo:
        await client.resolve_model()
    assert "llama3.2:1b" in str(excinfo.value) and "ollama rm" in str(excinfo.value)


async def test_resolve_model_ollama_unreachable():
    def handler(request):
        raise httpx.ConnectError("refused", request=request)

    with pytest.raises(OllamaError, match="not reachable"):
        await client_with(handler).resolve_model()


async def test_model_is_required_before_classify_and_capabilities():
    client = client_with(lambda r: httpx.Response(500))
    with pytest.raises(OllamaError, match="resolve_model"):
        await client.classify()
    with pytest.raises(OllamaError, match="resolve_model"):
        await client.capabilities()


def classify_client(systemone_status: int, body: dict | None = None) -> OllamaClient:
    def handler(request: httpx.Request) -> httpx.Response:
        if request.url.path == "/api/tags":
            return tags("some-model")
        assert request.url.path == "/v1/systemone"
        return httpx.Response(systemone_status, json=body or {})

    return client_with(handler)


async def test_classify_system_one_model():
    client = classify_client(200, {"answers": {"q": {"choice": "a"}}})
    await client.resolve_model()
    assert await client.classify() == (SYSTEM_ONE, "")


async def test_classify_llm_when_ollama_refuses_the_model_with_400():
    client = classify_client(400, {"error": "model does not support System One"})
    await client.resolve_model()
    kind, detail = await client.classify()
    assert kind == LLM and "does not support" in detail


async def test_classify_llm_when_the_endpoint_is_missing():
    client = classify_client(404)
    await client.resolve_model()
    kind, detail = await client.classify()
    assert kind == LLM and "0.35" in detail


async def test_classify_unknown_on_server_error():
    client = classify_client(500, {"error": "boom"})
    await client.resolve_model()
    kind, detail = await client.classify()
    assert kind == UNKNOWN and "500" in detail


async def test_classify_sends_a_valid_system_one_request():
    seen = {}

    def handler(request: httpx.Request) -> httpx.Response:
        if request.url.path == "/api/tags":
            return tags("m")
        import json

        seen.update(json.loads(request.content))
        return httpx.Response(200, json={})

    client = client_with(handler)
    await client.resolve_model()
    await client.classify()
    assert seen["model"] == "m" and seen["state"]
    assert len(seen["questions"]["q"]["criteria"]) == 2


async def test_capabilities():
    def handler(request: httpx.Request) -> httpx.Response:
        if request.url.path == "/api/tags":
            return tags("m")
        return httpx.Response(200, json={"capabilities": ["completion", "tools"]})

    client = client_with(handler)
    await client.resolve_model()
    assert await client.capabilities() == ["completion", "tools"]


@pytest.mark.parametrize("response", [httpx.Response(404), httpx.Response(200, json={})])
async def test_capabilities_unknown(response):
    def handler(request: httpx.Request) -> httpx.Response:
        return tags("m") if request.url.path == "/api/tags" else response

    client = client_with(handler)
    await client.resolve_model()
    assert await client.capabilities() is None


async def test_a_timeout_is_not_reported_as_unreachable():
    def handler(request):
        if request.url.path == "/api/tags":
            return tags("m")
        raise httpx.ReadTimeout("timed out", request=request)

    client = client_with(handler)
    await client.resolve_model()
    with pytest.raises(OllamaError) as excinfo:
        await client.classify()
    message = str(excinfo.value)
    assert "did not answer" in message and "loading the model" in message and "ollama ps" in message
    assert "not reachable" not in message


async def test_listing_models_times_out_with_its_own_message():
    def handler(request):
        raise httpx.ConnectTimeout("timed out", request=request)

    with pytest.raises(OllamaError, match="did not answer within 15 s"):
        await client_with(handler).resolve_model()


async def test_the_decision_capability_identifies_a_system_one_model_without_loading_it():
    calls = []

    def handler(request):
        calls.append(request.url.path)
        return httpx.Response(200, json={"models": [{"name": "tev1:4b", "capabilities": ["decision"]}]})

    client = client_with(handler)
    await client.resolve_model()
    assert await client.classify() == (SYSTEM_ONE, "")
    assert calls == ["/api/tags"]  # no /v1/systemone request: the model is not loaded just to be classified


async def test_other_capabilities_still_go_through_the_probe():
    def handler(request):
        if request.url.path == "/api/tags":
            return httpx.Response(
                200, json={"models": [{"name": "m", "capabilities": ["completion", "tools"]}]}
            )
        return httpx.Response(400, json={"error": "unsupported model"})

    client = client_with(handler)
    await client.resolve_model()
    assert (await client.classify())[0] == LLM
