import asyncio

from mistralai import agents

from socview_learner_panel.models import PanelReport
from socview_learner_panel.panel import create_panel_agent

from .helpers import make_report

SPAWN = 'return await tools.agents.spawn({name:"learning_scientist",config_name:"learning_scientist",message:"Round 1: propose a scaffolded SOCView mission using the supplied brief."});'
FOLLOW_UP = 'return await tools.agents.send_message({agent_path:"learning_scientist",message:"Round 2: respond to the other specialist viewpoints and refine your proposal."});'


async def wait_for_turns(session: agents.Session, count: int) -> None:
    seen = 0
    async for event in session.iter_events():
        if isinstance(event, agents.TurnEnded):
            seen += 1
            if seen == count:
                return
    raise AssertionError(f"Specialist ended before {count} turns were observed")


async def test_scripted_specialist_spawn_and_second_round() -> None:
    model = agents.testing.ScriptedModel([
        agents.testing.call("run_typescript", code=SPAWN),
        agents.testing.reply("Round 1: use a prediction mission with targeted hints and explanation-based feedback."),
        agents.testing.call("run_typescript", code=FOLLOW_UP),
        agents.testing.reply("Round 2: retain the mission but make hints optional after the game designer's workload concern."),
        agents.testing.reply(make_report().model_dump_json()),
    ])
    panel = create_panel_agent(max_iterations=1).override(model=model)
    session = await panel.start_session()
    try:
        first = await session.run("Start Round 1")
        assert isinstance(first, agents.Completed), first
        assert first.stop_reason == "iteration_limit"
        assert [call.name for call in first.tool_calls] == ["agents.spawn"]

        [child] = await session.subagents()
        await asyncio.wait_for(wait_for_turns(child, 1), timeout=10)

        second = await session.run("Start Round 2")
        assert isinstance(second, agents.Completed), second
        assert second.stop_reason == "iteration_limit"
        assert [call.name for call in second.tool_calls] == ["agents.send_message"]
        await asyncio.wait_for(wait_for_turns(child, 2), timeout=10)

        final = await session.run("Return the structured report")
        assert isinstance(final, agents.Completed), final
        assert isinstance(final.output, PanelReport)
        assert final.output.title == "SOCView learner experience panel report"
        model.assert_consumed()
    finally:
        await session.cancel()
