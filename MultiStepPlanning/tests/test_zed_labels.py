"""The copy of the ZED label aliases must stay identical to the one the ROS MCP server uses."""

from __future__ import annotations

import ast
import re
import unicodedata
from pathlib import Path

import pytest

import zed_labels
from zed_labels import ZED_LABEL_ALIASES, resolve_zed_label

SERVER_FILE = Path(__file__).resolve().parents[2] / "ros-mcp-server" / "ros_mcp" / "tools" / "rosbot.py"

PHRASES = [
    "person",
    "Person",
    "people",
    "human",
    "The person.",
    "go to the human",
    "bag",
    "bags",
    "the bag",
    "backpack",
    "go to the person with the backpack",
    "handbag",
    "suitcase",
    "trolley",
    "ball",
    "Fruit/Vegetable",
    "Sportsball",
    "  PERSON  ",
    "pérson",
    "man",
    "dog",
    "something else",
    "",
    None,
]


def server_namespace() -> dict:
    """The table and the functions of the server, executed from its source (importing it needs fastmcp)."""
    if not SERVER_FILE.is_file():
        pytest.skip("ros-mcp-server is not next to the client")
    tree = ast.parse(SERVER_FILE.read_text(encoding="utf-8"))
    wanted = {"ZED_LABEL_ALIASES", "_ALIAS_TO_LABEL", "_normalize_text", "resolve_zed_label"}
    nodes = [
        node
        for node in tree.body
        if (isinstance(node, ast.Assign) and any(getattr(t, "id", "") in wanted for t in node.targets))
        or (isinstance(node, ast.FunctionDef) and node.name in wanted)
    ]
    namespace: dict = {"re": re, "unicodedata": unicodedata}  # one namespace: the functions call each other
    exec(compile(ast.Module(body=nodes, type_ignores=[]), str(SERVER_FILE), "exec"), namespace)  # noqa: S102
    return namespace


def test_the_table_is_the_servers():
    assert ZED_LABEL_ALIASES == server_namespace()["ZED_LABEL_ALIASES"]


@pytest.mark.parametrize("phrase", PHRASES)
def test_the_resolver_answers_like_the_servers(phrase):
    assert resolve_zed_label(phrase) == server_namespace()["resolve_zed_label"](phrase)


def test_the_words_a_model_may_use_for_a_person():
    assert {resolve_zed_label(w) for w in ("person", "people", "human", "The person.")} == {"Person"}
    assert resolve_zed_label("go to the person with the backpack") == "Backpack"  # the last object wins


def test_unknown_or_empty_words_resolve_to_nothing():
    assert resolve_zed_label("man") == "" and resolve_zed_label("") == "" and resolve_zed_label(None) == ""


def test_every_label_resolves_to_itself():
    for label in ZED_LABEL_ALIASES:
        assert resolve_zed_label(label) == label


def test_the_module_is_listed_for_installation():
    pyproject = (Path(__file__).resolve().parents[1] / "pyproject.toml").read_text()
    assert '"zed_labels"' in pyproject and zed_labels.__name__ == "zed_labels"
