"""Client for the Ollama System One endpoint (POST /v1/systemone).

System One models do not generate text: they answer typed questions (choice / noul / score)
about a `state` string and return a probability distribution.
See https://docs.ollama.com/api/systemone
"""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any

import httpx

from ollama_api import OllamaClient, OllamaError, error_detail

SystemOneError = OllamaError  # name used by the System One code and tests


@dataclass
class ChoiceAnswer:
    choice: str
    confidence: float
    probabilities: dict[str, float] = field(default_factory=dict)


def choice_question(instructions: str, criteria: dict[str, str | None]) -> dict[str, Any]:
    if not 2 <= len(criteria) <= 255:
        raise ValueError("A choice question needs between 2 and 255 options")
    return {"type": "choice", "instructions": instructions, "criteria": criteria}


class SystemOneClient(OllamaClient):
    async def ask(self, state: str, questions: dict[str, dict[str, Any]]) -> dict[str, Any]:
        model = self._require_model()
        payload: dict[str, Any] = {"model": model, "state": state, "questions": questions}
        if self.keep_alive is not None:
            payload["keep_alive"] = self.keep_alive
        try:
            response = await self._http.post("/v1/systemone", json=payload)
        except httpx.HTTPError as e:
            raise SystemOneError(f"System One request failed: {e}") from e
        if response.status_code != 200:
            hint = ""
            if response.status_code == 404:
                hint = " (not a System One model, or no longer installed? Ollama >= 0.35 is required)"
            raise SystemOneError(f"System One HTTP {response.status_code}: {error_detail(response)}{hint}")
        data = response.json()
        usage = data.get("usage") or {}
        if self._usage.calls == 0:
            self._usage.first_input_tokens = int(usage.get("input_tokens") or 0)
        self._usage.input_tokens += int(usage.get("input_tokens") or 0)
        self._usage.output_tokens += int(usage.get("output_tokens") or 0)
        self._usage.calls += 1
        return data

    async def choose_many(
        self, state: str, questions: dict[str, tuple[str, dict[str, str | None]]]
    ) -> dict[str, ChoiceAnswer]:
        """Ask several choice questions about the same state in a single request.

        `questions` maps a name to (instructions, criteria). Answers are independent of each other.
        """
        data = await self.ask(state, {name: choice_question(i, c) for name, (i, c) in questions.items()})
        answers = data.get("answers") or {}
        result: dict[str, ChoiceAnswer] = {}
        for name, (_, criteria) in questions.items():
            answer = answers.get(name) or {}
            choice = str(answer.get("choice") or "")
            if choice not in criteria:
                raise SystemOneError(f"Invalid System One answer for '{name}': {answer!r}")
            result[name] = ChoiceAnswer(
                choice=choice,
                confidence=float(answer.get("confidence") or 0.0),
                probabilities={k: float(v) for k, v in (answer.get("probabilities") or {}).items()},
            )
        return result

    async def choose(self, state: str, instructions: str, criteria: dict[str, str | None]) -> ChoiceAnswer:
        return (await self.choose_many(state, {"q": (instructions, criteria)}))["q"]
