import pytest
from pydantic import ValidationError

from socview_learner_panel.models import PanelReport
from socview_learner_panel.report import render_markdown

from .helpers import make_report


def test_complete_report_is_valid() -> None:
    report = make_report()
    assert len(report.discussion) == 8
    assert len(report.recommendations) == 4


def test_missing_specialist_round_is_rejected() -> None:
    data = make_report().model_dump()
    data["discussion"][-1] = data["discussion"][0]
    with pytest.raises(ValidationError, match="each specialist"):
        PanelReport.model_validate(data)


def test_duplicate_recommendation_priority_is_rejected() -> None:
    data = make_report().model_dump()
    data["recommendations"][1]["priority"] = 1
    with pytest.raises(ValidationError, match="priorities"):
        PanelReport.model_validate(data)


def test_markdown_rendering_preserves_discussion_and_ranking() -> None:
    markdown = render_markdown(make_report())
    assert "## Discussion digest" in markdown
    assert "### Round 1" in markdown
    assert "### Round 2" in markdown
    assert "## Prioritized recommendations" in markdown
    assert markdown.index("### 1. Ranked learning mission 1") < markdown.index("### 2. Ranked learning mission 2")
    assert "The operating-point solver is reduced-order" in markdown
