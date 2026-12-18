# SOCView Learner Panel

A local Mistral Agents SDK project that moderates a two-round discussion about making SOCView more learner-friendly and game-like for university SOC students.

## Panel

The root `socview-learning-panel` agent starts four no-tool, no-sandbox subagents:

- `learning_scientist`
- `game_designer`
- `science_reviewer`
- `student_advocate`

Round 1 collects independent proposals in parallel. The moderator relays neutral digests of the other viewpoints for Round 2, waits for every rebuttal or refinement, and returns a structured `PanelReport`. Python validates that every specialist appears exactly once per round and that four recommendations have unique priorities. The CLI also verifies that four specialist sessions exist and that the root recorded at least four spawns and four Round 2 follow-up messages.

The agents cannot read files, use connectors, edit the repository, or push changes. The supplied brief is packaged at `src/socview_learner_panel/brief.md`. The local session ends when the process exits; nothing is deployed or scheduled.

## Run

Python 3.12–3.14, `uv`, and a local `MISTRAL_API_KEY` are required. Do not commit the key or paste it into chat.

```bash
cd learner_panel
uv sync --frozen
uv run agents info
uv run socview-learner-panel --output ../docs/learner-experience-panel.md
```

Use another brief or audience when needed:

```bash
uv run socview-learner-panel \
  --brief /path/to/brief.md \
  --audience "University SOC students" \
  --timeout 600 \
  --output ../docs/learner-experience-panel.md
```

The rendered Markdown is printed to stdout and optionally written to `--output`. A run fails if the model returns an invalid report, the turn does not complete, the timeout expires, or fewer than four specialist sessions are created.

## Verify

```bash
uv run pytest
uv run python -m compileall -q main.py src tests
uv run agents info
```

The tests use scripted model replies and do not need an API key. They cover prompt validation, report invariants, Markdown rendering, agent capabilities, and a scripted specialist spawn/follow-up cycle. A live run is separate from these offline checks.
