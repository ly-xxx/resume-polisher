from pathlib import Path

from multi_agent_interview_framework.models import SessionConfig


def build_example_config(repo_root: Path) -> SessionConfig:
    prompt_path = repo_root / "prompts" / "roles_v16.md"
    return SessionConfig(
        session_id="demo_v16_opening_round",
        target_role="core_llm_agent",
        framework_version="v16",
        interviewer_prompt_path=prompt_path,
        candidate_prompt_path=prompt_path,
        observer_prompt_path=prompt_path,
        onepage_resume_path=repo_root / "templates" / "onepage_resume_template.md",
        material_bank_paths=[repo_root / "templates" / "full_material_bank_template.md"],
        evidence_card_paths=[repo_root / "templates" / "evidence_card_template.md"],
        run_dir=repo_root / "runs",
    )

