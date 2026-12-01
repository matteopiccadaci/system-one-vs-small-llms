"""The tools of the ROS MCP server, saved in a file so that the planning benchmark needs neither the server nor the robot.

The benchmark never runs a tool: it only needs to show the models the same names, descriptions and schemas the real
server gives them. `bench_data/tool_specs.json` holds them, in the order of the server.

Make (or refresh) the file with the ros-mcp-server folder at hand; the server is started like the clients do, and
needs no robot (rosbridge is only contacted when a tool is called):

    python tool_snapshot.py --server-dir /path/to/ros-mcp-server
"""

from __future__ import annotations

import argparse
import asyncio
import json
import os
import sys
from datetime import datetime
from pathlib import Path
from typing import Any

from tools import ToolSpec

HERE = Path(__file__).resolve().parent
DEFAULT_SNAPSHOT = HERE / "bench_data" / "tool_specs.json"


def spec_to_dict(spec: ToolSpec) -> dict[str, Any]:
    return {
        "name": spec.name,
        "description": spec.description,
        "input_schema": spec.input_schema,
        "destructive": spec.destructive,
        "read_only": spec.read_only,
    }


def spec_from_dict(item: dict[str, Any]) -> ToolSpec:
    return ToolSpec(
        name=str(item["name"]),
        description=str(item.get("description") or ""),
        input_schema=item.get("input_schema") or {},
        destructive=bool(item.get("destructive", False)),
        read_only=bool(item.get("read_only", False)),
    )


def load_tool_specs(path: Path | str | None = None) -> list[ToolSpec]:
    """The tools of a snapshot file, in the order of the server that made it."""
    path = Path(path) if path else DEFAULT_SNAPSHOT
    if not path.is_file():
        raise ValueError(f"{path} does not exist: make it with `python tool_snapshot.py --server-dir ...`")
    data = json.loads(path.read_text(encoding="utf-8"))
    items = data.get("tools")
    if not isinstance(items, list) or not items:
        raise ValueError(f"{path} has no 'tools' list")
    specs = [spec_from_dict(item) for item in items]
    names = [s.name for s in specs]
    if len(set(names)) != len(names):
        raise ValueError(f"{path} lists a tool twice")
    return specs


async def fetch_specs(server_dir: Path) -> list[ToolSpec]:
    from mcp import StdioServerParameters

    from mcpclient import MCPClient

    env = os.environ.copy()
    env["PYTHONPATH"] = os.pathsep.join(filter(None, [str(server_dir), env.get("PYTHONPATH")]))
    params = StdioServerParameters(
        command=sys.executable, args=["-m", "ros_mcp.main", "--transport", "stdio"], env=env
    )
    with open(os.devnull, "w", encoding="utf-8") as errlog:
        async with MCPClient(params, errlog=errlog) as mcp:
            return await mcp.list_tools()


def write_snapshot(specs: list[ToolSpec], path: Path, source: str) -> None:
    data = {
        "_comment": "Tools of the ROS MCP server, in its order. Made by tool_snapshot.py; do not edit by hand.",
        "source": source,
        "made_at": datetime.now().isoformat(timespec="seconds"),
        "tools": [spec_to_dict(s) for s in specs],
    }
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Save the tools of the ROS MCP server in a file")
    parser.add_argument("--server-dir", required=True, help="the ros-mcp-server folder")
    parser.add_argument("--out", default=str(DEFAULT_SNAPSHOT))
    args = parser.parse_args(argv)
    server_dir = Path(args.server_dir).expanduser().resolve()
    if not server_dir.is_dir():
        print(f"{server_dir} is not a folder", file=sys.stderr)
        return 1
    specs = asyncio.run(fetch_specs(server_dir))
    write_snapshot(specs, Path(args.out), source=f"ros-mcp-server at {server_dir.name}")
    print(f"{len(specs)} tools saved in {args.out}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
