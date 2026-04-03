# Quickstart

## What You Need

- a one-page resume
- a full-detail material bank
- at least one evidence card per strongest project
- the role prompt in `prompts/roles_v16.md`
- the runtime scaffold in `src/multi_agent_interview_framework/`
- the supporting docs:
  - `docs/interviewer_preference.md`
  - `docs/scoring_rubric_v1.md`
  - `docs/framework_selection_2026-04-02.md`
  - `docs/runtime_blueprint_v16.md`

## Minimal Setup

1. Put your concise resume in one place
2. Put your deeper project notes in another place
3. Prepare one evidence card for each project you most want the interviewer to deep-dive
4. Give only the resume to the interviewer
5. Give resume + material bank + evidence cards to the candidate
6. Give all visible and hidden outputs to the observer/controller

## Install

Framework-agnostic docs-only usage does not require installation.

If you want to use the minimal OpenAI Agents runtime scaffold:

```bash
pip install -e .[openai]
```

or

```bash
uv pip install -e .[openai]
```

## Minimal Runtime Example

See:

- `examples/v16_session_config_example.py`

The current scaffold supports a minimal opening round:

- interviewer opening question
- candidate first response
- observer first summary
- public/hidden artifact writing

## Minimal Round Flow

Run one `V16` round like this:

1. interviewer asks one opening project question
2. interviewer writes private intent
3. candidate answers in first-person spoken style
4. candidate writes private hidden reflection
5. observer writes a turn-level summary
6. repeat until the interviewer naturally ends the interview
7. interviewer writes public evaluation + private hiring memo
8. observer updates resume strategy, Q&A cards, and evidence cards

## What To Save

For each round, save:

- public transcript
- hidden thoughts log
- observer summary
- public evaluation
- private hiring memo
- candidate hidden reflection
- qa_cards_update
- evidence_cards_update

## What Good Progress Looks Like

You know the framework is working when:

- the resume naturally triggers the right questions
- the candidate sounds like a real person instead of a written summary
- strongest questions land on the strongest stories
- observer notes become more about refinement than structural rescue
- the hiring memo is about trade-offs and evidence, not missing basics
- Q&A cards and evidence cards become stable across rounds
