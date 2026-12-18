from socview_learner_panel.models import (
    SPECIALISTS,
    DiscussionTurn,
    PanelReport,
    Recommendation,
)


def make_report() -> PanelReport:
    return PanelReport(
        title="SOCView learner experience panel report",
        audience="University SOC students",
        learning_goals=[
            "Connect microscopic charge transfer to terminal cell behavior.",
            "Explain SOFC and SOEC reaction direction using evidence.",
            "Interpret overpotential changes rather than memorizing values.",
        ],
        discussion=[
            DiscussionTurn(
                specialist=specialist,
                round=round_number,
                position=f"{specialist} presents a specific Round {round_number} design position for SOCView.",
                response_to_others=f"{specialist} responds to the other viewpoints and preserves important trade-offs.",
            )
            for round_number in (1, 2)
            for specialist in SPECIALISTS
        ],
        agreements=["Learners need predictable goals and feedback tied to reasoning."],
        disagreements=["The panel debates how much procedural freedom novices should receive."],
        recommendations=[
            Recommendation(
                priority=priority,
                title=f"Ranked learning mission {priority}",
                learning_objective="Learners can explain the mechanism and predict the effect of an operating change.",
                player_experience="Students undertake a clear mission inside the existing interactive 3D cell.",
                interaction="Students make a prediction, manipulate the cell, and explain the observed result.",
                feedback_and_assessment="Feedback compares the prediction with evidence and asks for a revised explanation.",
                implementation_effort="medium",
                science_risk="medium",
                science_guardrail="Keep the visualization schematic and label all reduced-order assumptions in the interface.",
                supporting_specialists=list(SPECIALISTS),
                dissent="The student advocate warns that optional scaffolding must remain available for novices.",
            )
            for priority in (1, 2, 3, 4)
        ],
        next_experiment="Prototype one mission with five representative students and measure explanation quality.",
        science_limits=[
            "The operating-point solver is reduced-order and not validated for predictive engineering design.",
            "The EIS workspace is an independent normalized teaching model.",
        ],
    )
