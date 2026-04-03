from __future__ import annotations

from pathlib import Path
from typing import Iterable

from .models import InterviewMessage, SessionState


class ArtifactStore:
    def __init__(self, root: Path) -> None:
        self.root = root
        self.root.mkdir(parents=True, exist_ok=True)

    def write_public_transcript(self, state: SessionState) -> Path:
        path = self.root / "public_transcript.md"
        lines = [
            "# Public Transcript",
            "",
            f"- session_id: `{state.config.session_id}`",
            f"- target_role: `{state.config.target_role}`",
            f"- framework_version: `{state.config.framework_version}`",
            "",
        ]
        lines.extend(self._format_messages(state.public_messages, public_only=True))
        path.write_text("\n".join(lines), encoding="utf-8")
        return path

    def write_hidden_log(self, state: SessionState) -> Path:
        path = self.root / "hidden_thoughts.md"
        lines = [
            "# Hidden Thoughts",
            "",
            f"- session_id: `{state.config.session_id}`",
            "",
        ]
        lines.extend(self._format_messages(state.hidden_messages, public_only=False))
        if state.observer_notes:
            lines.extend(["", "## Observer Notes", ""])
            lines.extend(f"- {note}" for note in state.observer_notes)
        path.write_text("\n".join(lines), encoding="utf-8")
        return path

    def write_observer_summary(self, notes: Iterable[str]) -> Path:
        path = self.root / "observer_summary.md"
        lines = ["# Observer Summary", ""]
        lines.extend(f"- {note}" for note in notes)
        path.write_text("\n".join(lines), encoding="utf-8")
        return path

    def _format_messages(self, messages: Iterable[InterviewMessage], public_only: bool) -> list[str]:
        lines: list[str] = []
        for message in messages:
            lines.extend(
                [
                    f"## Turn {message.turn_index} | {message.role.value}",
                    "",
                    message.public_text if public_only else message.private_text,
                    "",
                ]
            )
        return lines

