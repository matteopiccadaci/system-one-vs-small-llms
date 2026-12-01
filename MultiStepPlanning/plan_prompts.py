"""Prompts of the planning benchmark: the same task, worded the same way, for System One and for the LLMs.

Like the prompts of the single-choice benchmark (`prompts.py`), they are neutral on purpose: no tool is named or
suggested. The only thing they add is the idea of a *sequence*: a request may need several tools one after the other,
the next one is chosen after the earlier ones are done, and the model says it has finished by choosing nothing.
"""

from __future__ import annotations

from prompts import LLM_SYSTEM_PROMPT

# System One: instructions of the choice question that is asked again after every step.
PLAN_S1_INSTRUCTIONS = (
    "Select the next robot tool or action to execute to fulfill the user request, taking into account the "
    "actions already done. Choose 'no_tool' when everything the user asked has been done, or when no robot "
    "action or sensor query is requested."
)

# System One: the description of the `no_tool` option (here it also means "nothing left to do").
PLAN_S1_NO_TOOL_DESCRIPTION = (
    "Nothing more to do: everything the user asked has been done, or no robotic action or tool is required."
)

# LLM: the system prompt of the first benchmark plus the same idea, in a sentence.
PLAN_LLM_SYSTEM_PROMPT = (
    f"{LLM_SYSTEM_PROMPT} A request may need several tool calls, one after the other: call the next tool "
    "needed, and when everything the user asked has been done, answer without calling any tool."
)


def actions_done_state(request: str, done: list[str]) -> str:
    """The `state` of a System One question: the request, and the actions already done (none at the first step)."""
    state = f"User request: {request.strip()}"
    if done:
        state += "\nActions already done:\n" + "\n".join(f"{i}. {call}" for i, call in enumerate(done, 1))
    return state
