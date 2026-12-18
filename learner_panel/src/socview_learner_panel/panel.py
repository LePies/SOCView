from mistralai import agents

from .models import SPECIALISTS, PanelReport
from .prompts import MODERATOR_INSTRUCTIONS, SPECIALIST_DESCRIPTIONS, SPECIALIST_INSTRUCTIONS


def create_panel_agent(*, max_iterations: int = 40) -> agents.Agent:
    subagents = [
        agents.Subagent(
            name=specialist,
            description=SPECIALIST_DESCRIPTIONS[specialist],
            instructions=SPECIALIST_INSTRUCTIONS[specialist],
            max_iterations=4,
            tools=[],
            connectors=[],
            mcps={},
            skills=[],
            subagents=[],
            builtins=agents.Builtins(subagents=False),
        )
        for specialist in SPECIALISTS
    ]
    return agents.Agent(
        model="mistral-large-4",
        name="socview-learning-panel",
        instructions=MODERATOR_INSTRUCTIONS,
        max_iterations=max_iterations,
        temperature=0.4,
        output_type=PanelReport,
        tools=[],
        connectors=[],
        mcps={},
        skills=[],
        environment=agents.NoSandbox(),
        subagents=subagents,
        subagent_policy=agents.SubagentPolicy(concurrent_child_turn_limit=4, max_depth=2),
    )


agent = create_panel_agent()
