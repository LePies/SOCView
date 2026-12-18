import argparse
import asyncio
from pathlib import Path
import sys

from mistralai import agents

from .models import SPECIALISTS, PanelReport
from .panel import agent
from .prompts import DEFAULT_AUDIENCE, build_task_prompt
from .report import render_markdown

DEFAULT_BRIEF = Path(__file__).with_name("brief.md")


async def run_panel(brief: str, audience: str = DEFAULT_AUDIENCE, timeout: float = 600) -> PanelReport:
    if timeout <= 0:
        raise ValueError("Timeout must be positive")
    session = await agent.start_session()
    try:
        state = await asyncio.wait_for(
            session.run(build_task_prompt(brief, audience)),
            timeout=timeout,
        )
        if not isinstance(state, agents.Completed):
            error = getattr(state, "error", None)
            detail = getattr(error, "message", None) or state.text or type(state).__name__
            raise RuntimeError(f"Panel did not complete: {detail}")
        if isinstance(state.output, agents.InvalidOutput):
            raise RuntimeError(f"Panel returned an invalid report: {state.output.error}")
        if not isinstance(state.output, PanelReport):
            raise RuntimeError("Panel returned no structured report")
        children = await session.subagents()
        if len(children) != len(SPECIALISTS):
            raise RuntimeError(f"Panel started {len(children)} specialists; expected {len(SPECIALISTS)}")
        tool_names = [call.name for call in state.tool_calls]
        spawn_count = tool_names.count("agents.spawn")
        follow_up_count = tool_names.count("agents.send_message")
        if spawn_count < len(SPECIALISTS) or follow_up_count < len(SPECIALISTS):
            raise RuntimeError(
                "Panel did not verify both rounds: "
                f"found {spawn_count} spawns and {follow_up_count} specialist follow-ups"
            )
        return state.output
    finally:
        await session.cancel()


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Run the two-round SOCView learner-experience panel")
    parser.add_argument("--brief", type=Path, default=DEFAULT_BRIEF, help="Markdown project brief")
    parser.add_argument("--audience", default=DEFAULT_AUDIENCE, help="Primary learner audience")
    parser.add_argument("--output", type=Path, help="Write the rendered Markdown report to this path")
    parser.add_argument("--timeout", type=float, default=600, help="Live run timeout in seconds")
    return parser


async def async_main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    try:
        brief = args.brief.read_text(encoding="utf-8")
        report = await run_panel(brief, args.audience, args.timeout)
        markdown = render_markdown(report)
        if args.output:
            args.output.parent.mkdir(parents=True, exist_ok=True)
            args.output.write_text(markdown, encoding="utf-8")
    except (OSError, ValueError, RuntimeError, asyncio.TimeoutError) as error:
        print(f"Panel failed: {error}", file=sys.stderr)
        return 1
    print(markdown)
    print(f"Panel completed with {len(SPECIALISTS)} specialist subagents.", file=sys.stderr)
    return 0


def main() -> None:
    raise SystemExit(asyncio.run(async_main()))
