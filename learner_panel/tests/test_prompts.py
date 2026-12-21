from pathlib import Path

import pytest

from socview_learner_panel.prompts import DEFAULT_AUDIENCE, MAX_BRIEF_CHARS, build_task_prompt

BRIEF_PATH = Path(__file__).parents[1] / "src" / "socview_learner_panel" / "brief.md"


def test_default_brief_builds_complete_two_round_prompt() -> None:
    brief = BRIEF_PATH.read_text(encoding="utf-8")
    prompt = build_task_prompt(brief)
    assert DEFAULT_AUDIENCE in prompt
    assert "Advanced Lab" in prompt
    assert "does not reverse the Nernst equation or its sign" in prompt
    assert "mode-specific average composition" in prompt
    assert "Utilization is computed from current and fuel flow" in prompt
    assert "Round 1" in prompt
    assert "Round 2" in prompt
    for specialist in ("learning_scientist", "game_designer", "science_reviewer", "student_advocate"):
        assert specialist in prompt


def test_prompt_includes_custom_audience() -> None:
    prompt = build_task_prompt("A sufficiently detailed SOCView brief for testing the panel prompt. " * 3, "Mixed learners")
    assert "Audience: Mixed learners" in prompt


@pytest.mark.parametrize("brief", ["", "short", "x" * (MAX_BRIEF_CHARS + 1)])
def test_invalid_briefs_are_rejected(brief: str) -> None:
    with pytest.raises(ValueError):
        build_task_prompt(brief)


def test_empty_audience_is_rejected() -> None:
    with pytest.raises(ValueError, match="Audience"):
        build_task_prompt("A sufficiently detailed SOCView brief for testing the panel prompt. " * 3, " ")
