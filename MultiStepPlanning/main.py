"""Terminal client for the ROSbot XL: talk to the robot through a System One model or an LLM
(both served by Ollama) and the ROS MCP server.

Entry points (see pyproject.toml):
    rosbot-chat-s1    System One backend
    rosbot-chat-llm   LLM backend (local or `:cloud` models)

The model is always the single one installed in Ollama (no selection). Each backend refuses to
start if that model is of the other kind.

Usage:
    rosbot-chat-s1                         # interactive
    rosbot-chat-llm -c "which topics are there?"   # a single request
"""

from __future__ import annotations

import argparse
import asyncio
import os
import socket
import sys
from pathlib import Path

from mcp import StdioServerParameters
from rich.console import Console
from rich.panel import Panel
from rich.table import Table

from agent import SystemOneAgent
from common import Reply, compact_json
from llm import LLMClient
from llm_agent import LLMAgent
from mcpclient import MCPClient
from memory import DEFAULT_MARGIN_MB, available_mb, judge
from ollama_api import SYSTEM_ONE, UNKNOWN, OllamaClient, OllamaError
from systemone import SystemOneClient
from tools import TOOL_ORDERS, ToolSpec

HERE = Path(__file__).resolve().parent
LABELS = {"s1": "System One", "llm": "LLM"}
EXIT_WORDS = {"q", "quit", "exit", "esci"}  # "esci"/"aiuto": Italian aliases still accepted
HELP_WORDS = {"help", "?", "aiuto"}


def add_connection_arguments(parser: argparse.ArgumentParser) -> None:
    """Options shared by the chat clients and the benchmark runners."""
    env = os.environ.get
    parser.add_argument("--ollama-host", default=env("OLLAMA_HOST", "http://127.0.0.1:11434"))
    parser.add_argument("--rosbridge-ip", default=env("ROSBRIDGE_IP", "127.0.0.1"))
    parser.add_argument("--rosbridge-port", type=int, default=int(env("ROSBRIDGE_PORT", "9090")))
    parser.add_argument(
        "--server-dir",
        default=env("ROS_MCP_SERVER_DIR", str(HERE.parent / "ros-mcp-server")),
        help="ros-mcp-server folder (default: ../ros-mcp-server)",
    )
    parser.add_argument(
        "--tool-order",
        choices=TOOL_ORDERS,
        default="server",
        help="Order in which the model sees the tools (default: as the MCP server lists them)",
    )
    parser.add_argument("--seed", type=int, default=0, help="Seed of the 'shuffle' tool order (default: 0)")
    parser.add_argument(
        "--no-memory-check",
        action="store_true",
        help="Do not refuse a model that, by estimate, does not fit in the memory available (not advised)",
    )
    parser.add_argument(
        "--memory-margin-mb",
        type=float,
        default=DEFAULT_MARGIN_MB,
        help=f"Memory (MiB) that must stay free for the rest of the stack (default: {DEFAULT_MARGIN_MB:.0f})",
    )
    parser.add_argument(
        "--check-model",
        action="store_true",
        help="Only check that Ollama has exactly one model and that it suits this backend, then exit",
    )


def parse_args(backend: str, argv: list[str] | None = None) -> argparse.Namespace:
    env = os.environ.get
    parser = argparse.ArgumentParser(
        prog=f"rosbot-chat-{backend}",
        description=f"ROSbot terminal client ({LABELS[backend]} backend via Ollama + ROS MCP)",
    )
    parser.add_argument("-c", "--command", help="Run a single request and exit")
    add_connection_arguments(parser)
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Record the chosen tool and arguments but do not run tools that may move or change the robot",
    )
    parser.add_argument(
        "--yes",
        action="store_true",
        help="Do not ask for confirmation before running tools that may move or change the robot",
    )
    parser.add_argument(
        "-v", "--verbose", action="store_true", help="Show the chosen tool, arguments, timings and raw result"
    )
    if backend == "s1":
        parser.add_argument(
            "--min-confidence",
            type=float,
            default=float(env("SYSTEM_ONE_MIN_CONFIDENCE", "0.5")),
            help="Below this confidence, tools that may move the robot ask for confirmation (default: 0.5)",
        )
    else:
        parser.add_argument(
            "--history",
            action="store_true",
            help="Keep the previous turns in the conversation (default: every request is independent)",
        )
    return parser.parse_args(argv)


def memory_margin(args: argparse.Namespace) -> float | None:
    return None if args.no_memory_check else args.memory_margin_mb


def create_client(args: argparse.Namespace, backend: str) -> OllamaClient:
    if backend == "s1":
        return SystemOneClient(host=args.ollama_host)
    # `ollama_options` (num_ctx, temperature, seed, num_predict) and `request_timeout` are set only by the benchmark
    timeout = getattr(args, "request_timeout", None)
    extra = {"timeout": timeout} if timeout else {}
    return LLMClient(host=args.ollama_host, options=getattr(args, "ollama_options", None), **extra)


def build_agent(
    args: argparse.Namespace,
    backend: str,
    client: OllamaClient,
    mcp: MCPClient,
    specs: list[ToolSpec],
    *,
    confirm=None,
    preflight=None,
    dry_run: bool = False,
    auto_yes: bool = False,
    planner_tools: set[str] | None = None,
    selection_only: bool = False,
) -> SystemOneAgent | LLMAgent:
    if backend == "s1":
        return SystemOneAgent(
            client,  # type: ignore[arg-type]
            mcp,
            specs,
            min_confidence=getattr(args, "min_confidence", 0.5),
            confirm=confirm,
            preflight=preflight,
            auto_yes=auto_yes,
            dry_run=dry_run,
            tool_order=args.tool_order,
            seed=args.seed,
            planner_tools=planner_tools,
            selection_only=selection_only,
        )
    return LLMAgent(
        client,  # type: ignore[arg-type]
        mcp,
        specs,
        confirm=confirm,
        preflight=preflight,
        auto_yes=auto_yes,
        dry_run=dry_run,
        keep_history=getattr(args, "history", False),
        tool_order=args.tool_order,
        seed=args.seed,
        selection_only=selection_only,
    )


def server_params(args: argparse.Namespace) -> StdioServerParameters:
    env = os.environ.copy()
    server_dir = Path(args.server_dir).expanduser().resolve()
    if server_dir.is_dir():  # run from source even if ros-mcp is not pip-installed
        env["PYTHONPATH"] = os.pathsep.join(filter(None, [str(server_dir), env.get("PYTHONPATH")]))
    env["ROSBRIDGE_IP"] = args.rosbridge_ip
    env["ROSBRIDGE_PORT"] = str(args.rosbridge_port)
    return StdioServerParameters(
        command=sys.executable, args=["-m", "ros_mcp.main", "--transport", "stdio"], env=env
    )


def rosbridge_check(ip: str, port: int):
    def check() -> str | None:
        try:
            with socket.create_connection((ip, port), timeout=1.0):
                return None
        except OSError:
            return (
                f"rosbridge is not reachable at {ip}:{port}. "
                "Start it with: ros2 launch rosbridge_server rosbridge_websocket_launch.xml"
            )

    return check


async def check_memory(client: OllamaClient, margin_mb: float | None, console: Console) -> None:
    """Refuse a model that does not fit in the memory available now (the robot has no swap)."""
    if margin_mb is None:
        return
    size = int((getattr(client, "model_info", None) or {}).get("size") or 0)
    loaded = await client.is_loaded() if hasattr(client, "is_loaded") else False
    verdict = judge(client.model or "", size, available_mb(), loaded, margin_mb)
    if not verdict.ok:
        raise OllamaError(verdict.message)
    if verdict.info:
        console.print(f"[dim]{verdict.info}[/dim]")


async def prepare_model(
    client: OllamaClient, backend: str, console: Console, memory_margin_mb: float | None = None
) -> None:
    """Resolve the single installed model, make sure it suits the backend and fits in memory."""
    console.print(
        "[dim]Checking Ollama and the model (the first time, loading it can take a minute)...[/dim]"
    )
    model = await client.resolve_model()
    kind, detail = await client.classify()
    if backend == "s1" and kind != SYSTEM_ONE:
        if kind == UNKNOWN:
            raise OllamaError(
                f"Could not confirm that the installed model '{model}' is a System One model ({detail})."
            )
        raise OllamaError(
            f"The installed model '{model}' is an LLM, not a System One model ({detail}). "
            "Use rosbot-start-LLM, or replace it with a System One model: "
            f"ollama rm {model}; ollama pull <system-one-model>"
        )
    if backend == "llm":
        if kind == SYSTEM_ONE:
            raise OllamaError(
                f"The installed model '{model}' is a System One model, not an LLM. "
                f"Use rosbot-start-S1, or replace it with an LLM: ollama rm {model}; ollama pull <llm>"
            )
        if kind == UNKNOWN:
            console.print(
                f"[yellow]Could not tell what kind of model '{model}' is ({detail}); assuming an LLM.[/yellow]"
            )
        capabilities = await client.capabilities()
        if capabilities and "tools" not in capabilities:
            raise OllamaError(
                f"The installed model '{model}' does not support tool calling "
                f"(capabilities: {', '.join(capabilities)}). Replace it with a model that does."
            )
    await check_memory(client, memory_margin_mb, console)


def print_tools(console: Console, specs: list[ToolSpec]) -> None:
    table = Table(title="Available tools", show_lines=False)
    table.add_column("tool")
    table.add_column("effect")
    table.add_column("description")
    for spec in specs:
        first_line = (spec.description.splitlines() or [""])[0]
        effect = "may move/change the robot" if spec.destructive else "read-only"
        table.add_row(spec.name, effect, first_line[:80])
    console.print(table)


def print_reply(console: Console, reply: Reply, verbose: bool) -> None:
    if verbose:
        head = f"selected={reply.selected}"
        if reply.confidence is not None:
            top = sorted(reply.probabilities.items(), key=lambda kv: kv[1], reverse=True)[:3]
            head += f" confidence={reply.confidence:.2f} top={', '.join(f'{k}:{v:.2f}' for k, v in top)}"
        if reply.tool_calls_total:
            head += f" tool_calls={reply.tool_calls_total}"
        console.print(f"[dim]{head}[/dim]", highlight=False)
        if reply.tool:
            console.print(
                f"[dim]tool={reply.tool} args={reply.arguments} executed={reply.executed}[/dim]",
                highlight=False,
            )
        if reply.result is not None:
            console.print(f"[dim]result={compact_json(reply.result, 1500)}[/dim]", highlight=False)
        if reply.timings:
            timings = " ".join(f"{k}={v:.2f}" for k, v in reply.timings.items())
            console.print(f"[dim]timings: {timings}[/dim]", highlight=False)
        if reply.note:
            console.print(f"[dim]note: {reply.note}[/dim]", highlight=False)
        if reply.thinking:
            console.print(f"[dim]thinking: {reply.thinking[:300]}[/dim]", highlight=False)
    console.print(Panel.fit(reply.text or "(empty answer)", style="red" if reply.failed else "green"))


async def run(args: argparse.Namespace, backend: str) -> int:
    console = Console()
    client = create_client(args, backend)
    try:
        try:
            await prepare_model(client, backend, console, memory_margin(args))
        except OllamaError as e:
            console.print(f"[bold red]{e}[/bold red]")
            return 1
        if args.check_model:
            console.print(f"OK: {LABELS[backend]} backend, model '{client.model}'")
            return 0
        return await _run_session(args, backend, console, client)
    finally:
        await client.aclose()


async def _run_session(args: argparse.Namespace, backend: str, console: Console, client: OllamaClient) -> int:
    log_path = Path.home() / ".cache" / "ollama-mcp-client" / "ros-mcp-server.log"
    log_path.parent.mkdir(parents=True, exist_ok=True)
    with open(log_path, "a", encoding="utf-8") as errlog:
        async with MCPClient(server_params(args), errlog=errlog) as mcp:
            specs = await mcp.list_tools()
            if not specs:
                console.print("[bold red]The MCP server exposes no tools.[/bold red]")
                return 1

            async def confirm(question: str) -> bool:
                answer = await asyncio.to_thread(input, f"{question} [y/N] ")
                return answer.strip().lower() in {"y", "yes", "s", "si", "sì"}  # Italian yes still accepted

            preflight = rosbridge_check(args.rosbridge_ip, args.rosbridge_port)
            agent = build_agent(
                args,
                backend,
                client,
                mcp,
                specs,
                confirm=confirm,
                preflight=preflight,
                dry_run=args.dry_run,
                auto_yes=args.yes,
            )

            if args.command:
                try:
                    reply = await agent.handle(args.command)
                except OllamaError as e:
                    console.print(f"[bold red]{e}[/bold red]")
                    return 1
                print_reply(console, reply, args.verbose)
                return 1 if reply.failed else 0

            problem = preflight()
            if problem:
                console.print(f"[yellow]{problem}[/yellow]")
            console.print(
                Panel.fit(
                    f"ROSbot · {LABELS[backend]} ([bold]{client.model}[/bold]) · {len(specs)} tools\n"
                    "Type 'help' for the list of tools, 'exit' to quit.",
                    padding=(0, 2),
                )
            )
            while True:
                try:
                    request = (await asyncio.to_thread(input, "\n> ")).strip()
                except (EOFError, KeyboardInterrupt):
                    break
                if not request:
                    continue
                if request.lower() in EXIT_WORDS:
                    break
                if request.lower() in HELP_WORDS:
                    print_tools(console, specs)
                    continue
                try:
                    reply = await agent.handle(request)
                except OllamaError as e:
                    console.print(f"[bold red]{e}[/bold red]")
                    continue
                print_reply(console, reply, args.verbose)
    return 0


def _main(backend: str, argv: list[str] | None = None) -> None:
    try:
        sys.exit(asyncio.run(run(parse_args(backend, argv), backend)))
    except KeyboardInterrupt:
        pass


def main_s1() -> None:
    _main("s1")


def main_llm() -> None:
    _main("llm")


if __name__ == "__main__":
    if len(sys.argv) < 2 or sys.argv[1] not in LABELS:
        sys.exit("usage: python main.py {s1|llm} [options]")
    _main(sys.argv[1], sys.argv[2:])
