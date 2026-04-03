from __future__ import annotations

from pathlib import Path

from .artifacts import ArtifactStore
from .models import SessionConfig, SessionState
from .openai_runtime import OpenAIV16Runtime


def run_opening_round(config: SessionConfig) -> SessionState:
    """Run the minimal V16 opening loop.

    Current scope:

    - interviewer opening question
    - candidate first answer
    - observer first summary
    - write public/hidden/observer artifacts

    This is intentionally a small but working scaffold that can be extended
    into full multi-turn orchestration later.
    """

    state = SessionState(config=config)
    runtime = OpenAIV16Runtime(config)

    interviewer_message = runtime.ask_interviewer(
        state,
        extra_instructions=(
            "Start the interview. Ask only the opening question. "
            "Do not end the interview in this turn."
        ),
    )
    runtime.append_message(state, interviewer_message)

    candidate_message = runtime.ask_candidate(
        state,
        extra_instructions=(
            "Answer only the opening question. "
            "Return both the public first-person spoken answer and the private reflection."
        ),
    )
    runtime.append_message(state, candidate_message)

    observer_message = runtime.ask_observer(
        state,
        extra_instructions=(
            "Summarize this opening exchange. "
            "Use the observer format and focus on strongest signal, weak signal, "
            "and what should be revised next."
        ),
    )
    if observer_message.public_text:
        state.observer_notes.append(observer_message.public_text)
    if observer_message.private_text:
        state.observer_notes.append(observer_message.private_text)

    store = ArtifactStore(config.run_dir / config.session_id)
    store.write_public_transcript(state)
    store.write_hidden_log(state)
    store.write_observer_summary(state.observer_notes)

    return state


def ensure_run_dir(root: Path, session_id: str) -> Path:
    path = root / session_id
    path.mkdir(parents=True, exist_ok=True)
    return path

