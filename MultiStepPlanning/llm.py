"""Client for Ollama chat with tool calling (POST /api/chat): local models and `:cloud` models alike."""

from __future__ import annotations

from typing import Any

import httpx

from ollama_api import OllamaClient, OllamaError, error_detail


class LLMClient(OllamaClient):
    def __init__(
        self,
        host: str = "http://127.0.0.1:11434",
        timeout: float = 300.0,
        keep_alive: str | int | None = "30m",
        options: dict[str, Any] | None = None,
    ) -> None:
        # Local models on the Jetson can take a minute per answer: the default timeout is generous.
        super().__init__(host=host, timeout=timeout, keep_alive=keep_alive)
        # Ollama `options` (num_ctx, temperature, seed...). None: the model's own defaults.
        self.options = dict(options) if options else None

    async def chat(
        self, messages: list[dict[str, Any]], tools: list[dict[str, Any]] | None = None
    ) -> dict[str, Any]:
        """One non-streaming chat turn. Returns the `message` object ({content, tool_calls, thinking, ...})."""
        payload: dict[str, Any] = {"model": self._require_model(), "messages": messages, "stream": False}
        if tools:
            payload["tools"] = tools
        if self.keep_alive is not None:
            payload["keep_alive"] = self.keep_alive
        if self.options:
            payload["options"] = self.options
        try:
            response = await self._http.post("/api/chat", json=payload)
        except httpx.TimeoutException as e:
            raise OllamaError(
                f"Chat request timed out: no answer after {self.timeout:.0f} s ({type(e).__name__}). The model was "
                "still generating (a thinking model can go on for minutes): raise --request-timeout, or limit the "
                "answer with --num-predict."
            ) from e
        except httpx.HTTPError as e:
            raise OllamaError(f"Chat request failed: {type(e).__name__}: {e}") from e
        if response.status_code != 200:
            raise OllamaError(f"Ollama chat HTTP {response.status_code}: {error_detail(response)}")
        data = response.json()
        if self._usage.calls == 0:
            self._usage.first_input_tokens = int(data.get("prompt_eval_count") or 0)
        self._usage.input_tokens += int(data.get("prompt_eval_count") or 0)
        self._usage.output_tokens += int(data.get("eval_count") or 0)
        self._usage.model_s += float(data.get("total_duration") or 0) / 1e9
        self._usage.load_s += float(data.get("load_duration") or 0) / 1e9
        self._usage.calls += 1
        message = data.get("message")
        return message if isinstance(message, dict) else {}
