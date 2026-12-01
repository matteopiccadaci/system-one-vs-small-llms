"""Minimal async client for the Ollama HTTP API, shared by the System One and LLM backends.

The robot keeps exactly one model installed in Ollama and that is the one used: the model name
is never configured, it is discovered with `resolve_model()`. `classify()` tells whether that
model is a System One model or an LLM, so the wrong client cannot be started by mistake.
"""

from __future__ import annotations

import httpx

from common import Usage

SYSTEM_ONE = "systemone"
LLM = "llm"
UNKNOWN = "unknown"


class OllamaError(RuntimeError):
    pass


def error_detail(response: httpx.Response) -> str:
    detail = response.text.strip()
    try:
        detail = response.json().get("error", detail)
    except (ValueError, AttributeError):
        pass
    return str(detail)


class OllamaClient:
    def __init__(
        self,
        host: str = "http://127.0.0.1:11434",
        timeout: float = 120.0,
        keep_alive: str | int | None = "30m",
    ) -> None:
        if not host.startswith("http"):
            host = f"http://{host}"
        self.model: str | None = None
        self.model_info: dict = {}  # entry of /api/tags for the model (digest, size, ...)
        self._usage = Usage()
        self.host = host.rstrip("/")
        self.keep_alive = keep_alive
        self.timeout = timeout
        self._http = httpx.AsyncClient(base_url=self.host, timeout=timeout)

    async def aclose(self) -> None:
        await self._http.aclose()

    def _unreachable(self, error: Exception, doing: str, timeout: float | None = None) -> OllamaError:
        """A timeout is not the same as an unreachable server: Ollama may just be loading the model."""
        if isinstance(error, httpx.TimeoutException):
            seconds = self.timeout if timeout is None else timeout
            return OllamaError(
                f"Ollama at {self.host} did not answer within {seconds:.0f} s while {doing} "
                f"({type(error).__name__}). It may still be loading the model: check `ollama ps` and "
                "`sudo journalctl -u ollama -n 30 --no-pager`."
            )
        return OllamaError(f"Ollama is not reachable at {self.host} ({error}). Is `ollama serve` running?")

    async def is_loaded(self) -> bool:
        """Is the model already in memory (listed by /api/ps)?"""
        try:
            response = await self._http.get("/api/ps", timeout=15.0)
            running = response.json().get("models", [])
        except (httpx.HTTPError, ValueError):
            return False
        return any(self.model in (m.get("name"), m.get("model")) for m in running)

    def pop_usage(self) -> Usage:
        """Work done since the last call (tokens, model time); resets the counters."""
        usage, self._usage = self._usage, Usage()
        return usage

    async def version(self) -> str:
        try:
            response = await self._http.get("/api/version")
            return str(response.json().get("version", ""))
        except (httpx.HTTPError, ValueError):
            return ""

    def _require_model(self) -> str:
        if self.model is None:
            raise OllamaError("Model not resolved yet: call resolve_model() first.")
        return self.model

    async def resolve_model(self) -> str:
        """Use the single model installed in Ollama.

        Raises OllamaError if Ollama is unreachable, no model is installed, or more than one is.
        """
        try:
            response = await self._http.get("/api/tags", timeout=15.0)
            response.raise_for_status()
        except httpx.HTTPError as e:
            raise self._unreachable(e, "listing the installed models", timeout=15.0) from e
        models = {m.get("name") or m.get("model") or "": m for m in response.json().get("models", [])}
        names = sorted(n for n in models if n)
        if not names:
            raise OllamaError("No model is installed in Ollama. Install one with: ollama pull <name>")
        if len(names) > 1:
            raise OllamaError(
                "Only one model must be installed on this robot, but there are "
                f"{len(names)}: {', '.join(names)}. Remove the unneeded ones with: ollama rm <name>"
            )
        self.model = names[0]
        self.model_info = models[self.model]
        return self.model

    async def runtime_info(self) -> dict:
        """What Ollama reports about the model, for the benchmark metadata (empty values if unknown).

        `parameters`: the defaults of the model (/api/show); `context_length_max`: what the model supports;
        `loaded_context_length`: the context of the loaded instance (/api/ps), if this Ollama reports it.
        """
        model = self._require_model()
        info: dict = {"parameters": "", "context_length_max": None, "loaded_context_length": None}
        try:
            response = await self._http.post("/api/show", json={"model": model}, timeout=15.0)
            if response.status_code == 200:
                data = response.json()
                info["parameters"] = str(data.get("parameters") or "")
                for key, value in (data.get("model_info") or {}).items():
                    if str(key).endswith(".context_length") and isinstance(value, int):
                        info["context_length_max"] = value
        except (httpx.HTTPError, ValueError):
            pass
        try:
            response = await self._http.get("/api/ps", timeout=15.0)
            for entry in response.json().get("models", []):
                if model in (entry.get("name"), entry.get("model")):
                    value = entry.get("context_length")
                    info["loaded_context_length"] = value if isinstance(value, int) else None
        except (httpx.HTTPError, ValueError):
            pass
        return info

    async def capabilities(self) -> list[str] | None:
        """Capabilities advertised by the model (e.g. ['completion', 'tools']), or None if unknown."""
        model = self._require_model()
        try:
            response = await self._http.post("/api/show", json={"model": model})
        except httpx.HTTPError:
            return None
        if response.status_code != 200:
            return None
        caps = response.json().get("capabilities")
        return [str(c) for c in caps] if isinstance(caps, list) and caps else None

    async def classify(self) -> tuple[str, str]:
        """Tell whether the installed model is a System One model or an LLM.

        If Ollama lists the capability "decision" for the model (System One models do), that is enough and
        nothing is loaded. Otherwise a tiny System One request is sent: a System One model answers 200,
        anything else that Ollama refuses with 400 (unsupported model or runner, cloud model) is an LLM.
        Returns (kind, detail) with kind in {SYSTEM_ONE, LLM, UNKNOWN}.
        """
        model = self._require_model()
        capabilities = self.model_info.get("capabilities")
        if isinstance(capabilities, list) and "decision" in capabilities:
            return SYSTEM_ONE, ""
        payload: dict = {
            "model": model,
            "state": "ping",
            "questions": {
                "q": {
                    "type": "choice",
                    "instructions": "Pick the first option.",
                    "criteria": {"a": "first option", "b": "second option"},
                }
            },
        }
        if self.keep_alive is not None:
            payload["keep_alive"] = self.keep_alive
        try:
            response = await self._http.post("/v1/systemone", json=payload)
        except httpx.HTTPError as e:
            raise self._unreachable(e, "loading the model to check its kind") from e
        if response.status_code == 200:
            return SYSTEM_ONE, ""
        detail = error_detail(response)
        if response.status_code == 400:
            return LLM, detail
        if response.status_code == 404:
            # The model exists (it was just listed), so the endpoint itself is missing.
            return LLM, "the System One endpoint is not available (Ollama >= 0.35 is required)"
        return UNKNOWN, f"HTTP {response.status_code}: {detail}"
