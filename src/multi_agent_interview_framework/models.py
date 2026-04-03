from __future__ import annotations

from dataclasses import dataclass, field
from enum import Enum
from pathlib import Path
from typing import Dict, List


class InterviewRole(str, Enum):
    INTERVIEWER = "interviewer"
    CANDIDATE = "candidate"
    OBSERVER = "observer"


@dataclass
class RoleSections:
    public_label: str
    private_label: str


ROLE_SECTIONS: Dict[InterviewRole, RoleSections] = {
    InterviewRole.INTERVIEWER: RoleSections(
        public_label="对候选人说",
        private_label="面试官内心",
    ),
    InterviewRole.CANDIDATE: RoleSections(
        public_label="对面试官说",
        private_label="候选人内心",
    ),
    InterviewRole.OBSERVER: RoleSections(
        public_label="Observer 总结",
        private_label="Observer 备注",
    ),
}


@dataclass
class SessionConfig:
    session_id: str
    target_role: str
    framework_version: str
    interviewer_prompt_path: Path
    candidate_prompt_path: Path
    observer_prompt_path: Path
    onepage_resume_path: Path
    material_bank_paths: List[Path] = field(default_factory=list)
    evidence_card_paths: List[Path] = field(default_factory=list)
    run_dir: Path = Path("runs")


@dataclass
class InterviewMessage:
    turn_index: int
    role: InterviewRole
    public_text: str
    private_text: str = ""


@dataclass
class SessionState:
    config: SessionConfig
    current_topic: str = ""
    interview_finished: bool = False
    public_messages: List[InterviewMessage] = field(default_factory=list)
    hidden_messages: List[InterviewMessage] = field(default_factory=list)
    observer_notes: List[str] = field(default_factory=list)

    @property
    def next_turn(self) -> int:
        return len(self.public_messages) + 1

