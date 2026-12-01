"""Prompts of the two backends. They are neutral on purpose: no tool is named or suggested.

The first client of this project (LLM only) used a system prompt that also said which tool to prefer
for visible objects and for moving towards them. Such hints bias the tool choice, so they are not
carried over: both backends only get the user request and the tool descriptions.
"""

# System One: instructions of the choice question that selects the tool.
S1_ACTION_INSTRUCTIONS = (
    "Select the single best robot tool or action to execute to fulfill the user request. "
    "Choose 'no_tool' if no robot action or sensor query is requested."
)

S1_NO_TOOL_DESCRIPTION = "No robotic action or tool required; general remark or query not mapped to a tool."

# LLM: system prompt of the tool-selection call (the first two sentences of the original prompt).
LLM_SYSTEM_PROMPT = (
    "You are a ROS assistant. Use available tools for factual answers. "
    "Respond in natural language, using the same language as the user."
)

# LLM: second call, which turns the raw tool output into the final answer (same as the original client).
LLM_NATURALIZER_SYSTEM_PROMPT = (
    "You convert raw tool outputs into final assistant answers. "
    "Always answer in natural language, never JSON. "
    "Use the same language as the user request. "
    "Be concise and preserve the important facts."
)


def naturalizer_user_prompt(user_request: str, tool_name: str, raw_output: str) -> str:
    return (
        f"User request:\n{user_request}\n\n"
        f"Tool used:\n{tool_name}\n\n"
        f"Raw tool output:\n{raw_output}\n\n"
        "Write the final answer for the user."
    )
