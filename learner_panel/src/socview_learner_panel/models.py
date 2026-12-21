from typing import Literal

from pydantic import BaseModel, ConfigDict, Field, model_validator

Specialist = Literal[
    "learning_scientist",
    "game_designer",
    "science_reviewer",
    "student_advocate",
]

SPECIALISTS: tuple[Specialist, ...] = (
    "learning_scientist",
    "game_designer",
    "science_reviewer",
    "student_advocate",
)


class ReportModel(BaseModel):
    model_config = ConfigDict(extra="forbid")


class DiscussionTurn(ReportModel):
    specialist: Specialist
    round: Literal[1, 2]
    position: str = Field(min_length=20)
    response_to_others: str = Field(min_length=20)


class Recommendation(ReportModel):
    priority: Literal[1, 2, 3, 4]
    title: str = Field(min_length=10)
    learning_objective: str = Field(min_length=20)
    player_experience: str = Field(min_length=20)
    interaction: str = Field(min_length=20)
    feedback_and_assessment: str = Field(min_length=20)
    implementation_effort: Literal["low", "medium", "high"]
    science_risk: Literal["low", "medium", "high"]
    science_guardrail: str = Field(min_length=20)
    supporting_specialists: list[Specialist] = Field(min_length=1)
    dissent: str = Field(min_length=10)


class PanelReport(ReportModel):
    title: str = Field(min_length=10)
    audience: str = Field(min_length=5)
    learning_goals: list[str] = Field(min_length=3, max_length=5)
    discussion: list[DiscussionTurn] = Field(min_length=8, max_length=8)
    agreements: list[str] = Field(min_length=1)
    disagreements: list[str] = Field(min_length=1)
    recommendations: list[Recommendation] = Field(min_length=4, max_length=4)
    next_experiment: str = Field(min_length=20)
    science_limits: list[str] = Field(min_length=1)

    @model_validator(mode="after")
    def validate_complete_panel(self) -> "PanelReport":
        expected = {(specialist, round_number) for specialist in SPECIALISTS for round_number in (1, 2)}
        actual = {(turn.specialist, turn.round) for turn in self.discussion}
        if actual != expected or len(self.discussion) != len(expected):
            raise ValueError("Discussion must contain each specialist exactly once in each round")
        priorities = sorted(recommendation.priority for recommendation in self.recommendations)
        if priorities != [1, 2, 3, 4]:
            raise ValueError("Recommendations must have unique priorities 1 through 4")
        return self
