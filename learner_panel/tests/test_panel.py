from mistralai import agents

from socview_learner_panel.models import SPECIALISTS, PanelReport
from socview_learner_panel.panel import create_panel_agent


def test_panel_has_four_isolated_specialists() -> None:
    panel = create_panel_agent()
    assert panel.name == "socview-learning-panel"
    assert panel.output_type is PanelReport
    harness = panel._bundle.harness
    assert isinstance(harness.sandbox, agents.NoSandbox)
    assert not list(harness.tools or [])
    assert not list(harness.connectors or [])
    assert tuple(child.name for child in panel.subagents) == SPECIALISTS
    for child in panel.subagents:
        assert not list(child.tools or [])
        assert not list(child.connectors or [])
        assert child.builtins is not None
        assert child.builtins.subagents is False
