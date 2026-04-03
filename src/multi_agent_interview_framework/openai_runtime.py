from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
from typing import Iterable

from .models import (
    InterviewMessage,
    InterviewRole,
    ROLE_SECTIONS,
    SessionConfig,
    SessionState,
)
from .parsing import parse_role_output

try:
    from agents import Agent, Runner
except ImportError:  # pragma: no cover - optional dependency
    Agent = None
    Runner = None


@dataclass
class RoleContext:
    prompt_path: Path
    visible_paths: list[Path]
    extra_instructions: str


class OpenAIV16Runtime:
    """Minimal OpenAI Agents SDK runtime scaffold for V16.

    This class does not try to automate the entire interview lifecycle yet.
    It provides a thin, stateful wrapper around:

    - role-specific prompt loading
    - visibility-controlled context building
    - public/private section parsing
    - transcript state updates
    """

    def __init__(self, config: SessionConfig) -> None:
        self.config = config
        self._ensure_runtime_available()

    def ask_interviewer(self, state: SessionState, extra_instructions: str = "") -> InterviewMessage:
        return self._run_role(
            state=state,
            role=InterviewRole.INTERVIEWER,
            context=RoleContext(
                prompt_path=self.config.interviewer_prompt_path,
                visible_paths=[self.config.onepage_resume_path],
                extra_instructions=extra_instructions,
            ),
        )

    def ask_candidate(self, state: SessionState, extra_instructions: str = "") -> InterviewMessage:
        return self._run_role(
            state=state,
            role=InterviewRole.CANDIDATE,
            context=RoleContext(
                prompt_path=self.config.candidate_prompt_path,
                visible_paths=[self.config.onepage_resume_path, *self.config.material_bank_paths, *self.config.evidence_card_paths],
                extra_instructions=extra_instructions,
            ),
        )

    def ask_observer(self, state: SessionState, extra_instructions: str = "") -> InterviewMessage:
        return self._run_role(
            state=state,
            role=InterviewRole.OBSERVER,
            context=RoleContext(
                prompt_path=self.config.observer_prompt_path,
                visible_paths=[
                    self.config.onepage_resume_path,
                    *self.config.material_bank_paths,
                    *self.config.evidence_card_paths,
                ],
                extra_instructions=extra_instructions,
            ),
        )

    def append_message(self, state: SessionState, message: InterviewMessage) -> None:
        state.public_messages.append(
            InterviewMessage(
                turn_index=message.turn_index,
                role=message.role,
                public_text=message.public_text,
                private_text="",
            )
        )
        state.hidden_messages.append(message)

    def _run_role(self, state: SessionState, role: InterviewRole, context: RoleContext) -> InterviewMessage:
        sections = ROLE_SECTIONS[role]
        instructions = self._build_instructions(
            prompt_path=context.prompt_path,
            visible_paths=context.visible_paths,
            public_transcript=state.public_messages,
            extra_instructions=context.extra_instructions,
        )
        agent = Agent(
            name=role.value,
            instructions=instructions,
        )
        result = Runner.run_sync(agent, "")
        parsed = parse_role_output(
            raw_text=result.final_output,
            public_label=sections.public_label,
            private_label=sections.private_label,
        )
        return InterviewMessage(
            turn_index=state.next_turn,
            role=role,
            public_text=parsed.public_text,
            private_text=parsed.private_text,
        )

    def _build_instructions(
        self,
        prompt_path: Path,
        visible_paths: Iterable[Path],
        public_transcript: list[InterviewMessage],
        extra_instructions: str,
    ) -> str:
        blocks = [
            prompt_path.read_text(encoding="utf-8"),
            "",
            "## Visible Context",
            "",
        ]
        for path in visible_paths:
            blocks.extend(
                [
                    f"### {path.name}",
                    path.read_text(encoding="utf-8"),
                    "",
                ]
            )
        if public_transcript:
            blocks.extend(["## Public Transcript So Far", ""])
            for message in public_transcript:
                blocks.extend(
                    [
                        f"### Turn {message.turn_index} | {message.role.value}",
                        message.public_text,
                        "",
                    ]
                )
        if extra_instructions:
            blocks.extend(["## Runtime Instructions", extra_instructions, ""])
        return "\n".join(blocks)

    def _ensure_runtime_available(self) -> None:
        if Agent is None or Runner is None:
            raise RuntimeError(
                "OpenAI Agents SDK is not installed. Install with: "
                "`pip install -e .[openai]` or `uv pip install -e .[openai]`."
            )

