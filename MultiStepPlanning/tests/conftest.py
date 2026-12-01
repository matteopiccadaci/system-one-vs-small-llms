"""Shared fixtures."""

from __future__ import annotations

import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
sys.path.insert(0, str(Path(__file__).resolve().parent))

from fakes import make_specs  # noqa: E402

from tools import ToolSpec  # noqa: E402


@pytest.fixture
def specs() -> list[ToolSpec]:
    return make_specs()


@pytest.fixture(scope="session")
def server_tool_names() -> set[str]:
    """Names of the tools defined by the ROS MCP server next to this package (read from its source)."""
    import ast

    folder = Path(__file__).resolve().parents[2] / "ros-mcp-server" / "ros_mcp" / "tools"
    if not folder.is_dir():
        pytest.skip("ros-mcp-server is not next to the client")
    names: set[str] = set()
    for path in folder.glob("*.py"):
        for node in ast.walk(ast.parse(path.read_text(encoding="utf-8"))):
            if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
                for decorator in node.decorator_list:
                    func = getattr(decorator, "func", None)
                    if isinstance(decorator, ast.Call) and getattr(func, "attr", "") == "tool":
                        names.add(node.name)
    return names
