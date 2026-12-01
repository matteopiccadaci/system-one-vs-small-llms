"""The names the ZED object detection uses for the objects, and the words that mean them.

This is a copy of `ZED_LABEL_ALIASES` and `resolve_zed_label` of the ROS MCP server (`ros_mcp/tools/rosbot.py`):
the `go_to_detected_object` tool accepts `human` or `people` for `Person`, so the benchmark must count
them as the right object too. The client cannot import the server (importing its package loads the whole MCP
stack), so the copy is kept identical by `tests/test_zed_labels.py`, which compares it with the server's source.
"""

from __future__ import annotations

import re
import unicodedata

ZED_LABEL_ALIASES = {
    "Person": {"person", "people", "human"},
    "Bag": {"bag", "bags"},
    "Backpack": {"backpack"},
    "Handbag": {"handbag"},
    "Suitcase": {"suitcase", "trolley"},
    "Vehicle": {"vehicle"},
    "Bicycle": {"bicycle", "bike"},
    "Car": {"car", "automobile"},
    "Motorbike": {"motorbike"},
    "Animal": {"animal"},
    "Dog": {"dog"},
    "Cat": {"cat"},
    "Electronics": {"electronics"},
    "Laptop": {"laptop", "computer", "pc"},
    "Cellphone": {"cellphone", "phone", "smartphone"},
    "Fruit/Vegetable": {"fruit", "vegetable"},
    "Apple": {"apple"},
    "Banana": {"banana"},
    "Orange": {"orange"},
    "Carrot": {"carrot"},
    "Sport": {"sport"},
    "Sportsball": {"ball", "sportsball"},
}

_ALIAS_TO_LABEL = {alias: label for label, aliases in ZED_LABEL_ALIASES.items() for alias in aliases}


def _normalize_text(value: str) -> str:
    normalized = unicodedata.normalize("NFKD", value or "")
    without_marks = "".join(ch for ch in normalized if not unicodedata.combining(ch))
    return re.sub(r"[^a-z0-9/]+", " ", without_marks.lower()).strip()


def resolve_zed_label(text: str) -> str:
    """Map a word or a short phrase to a ZED label, e.g. 'go to the backpack' -> 'Backpack'.

    Returns an empty string if no known object is mentioned.
    """
    normalized = _normalize_text(text)
    if not normalized:
        return ""
    for label in ZED_LABEL_ALIASES:
        if normalized == label.lower():
            return label
    # Last mentioned object wins ("go to the person with the backpack" is ambiguous anyway).
    matches = [_ALIAS_TO_LABEL[tok] for tok in normalized.split() if tok in _ALIAS_TO_LABEL]
    return matches[-1] if matches else ""
