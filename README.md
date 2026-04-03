# Multi-Agent Interview Framework

A practical framework for turning resume polishing into a realistic, stateful, artifact-driven interview simulation workflow.

This project is built for a very specific problem that shows up in `LLM Agent`, `multimodal`, `post-training`, and `evaluation` interview prep:

- a one-page resume must stay concise
- strong evidence often lives outside the resume
- good interview questions depend on what the interviewer can and cannot see
- resume iteration is much stronger when it is driven by realistic interview pressure

Instead of treating interview prep as a pile of prompts, this repository models it as a **multi-agent system with partial observability**.

## Why This Exists

Most interview prep breaks in one of two ways:

1. the resume turns into a compressed technical report
2. the candidate knows much more than the resume can naturally trigger

This framework fixes that by separating three layers:

- `Public layer`
  - what the interviewer sees
  - one-page resume
  - spoken conversation only
- `Private layer`
  - hidden reasoning for each side
  - interviewer intent, doubts, and next-step strategy
  - candidate boundary control, hidden reflection, and answer strategy
- `Observer layer`
  - the only global layer
  - sees both public and private streams
  - decides how to revise resume bullets, Q&A cards, and evidence cards

That separation is the core idea behind `V16`.

## What You Can Do With It

- simulate realistic one-question-at-a-time interviews
- keep interviewer-visible and hidden reasoning strictly separated
- generate public transcripts and hidden review logs at the same time
- pressure-test whether a resume actually triggers the right deep-dive questions
- turn interview rounds into reusable artifacts:
  - one-page resume revisions
  - Q&A cards
  - evidence cards
  - hiring memos
  - observer summaries

## Core Design Principles

- The resume is an index, not the whole story.
- A strong interview simulation needs partial observability.
- Public answers should sound spoken, not written.
- High-risk slices matter more than average scores.
- Strong stories should emerge under pressure, not from isolated self-reporting.
- Resume iteration should be driven by question quality and evidence density.

## Why It Feels Closer To Real Interviews

The framework is designed around behaviors that matter in real interview loops:

- `Interviewer`
  - sees only the one-page resume and public conversation
  - asks one natural follow-up at a time
  - decides when to deepen, switch topics, or end the interview
- `Candidate`
  - answers in first-person spoken style
  - uses deeper internal material only when the conversation earns it
  - keeps a hidden reflection stream for later revision
- `Observer / Controller`
  - sees everything
  - judges whether the resume guided the right question
  - updates artifacts instead of relying on vague post-hoc notes

## Repository Highlights

- `prompts/roles_v16.md`
  - current recommended role prompt set
- `src/multi_agent_interview_framework/`
  - minimal Python runtime scaffold
- `templates/`
  - reusable templates for resumes, evidence cards, transcripts, and round summaries
- `examples/`
  - lightweight examples and session config starter
- `docs/`
  - architecture, workflow, quickstart, scoring, and publishing guidance
- `archive/legacy/`
  - sanitized historical prompt and transcript iterations for comparison

## Quick Start

### 1. Prepare Three Inputs

- a concise one-page resume
- a deeper material bank with hard cases, trade-offs, and ownership boundaries
- one evidence card per strongest project

### 2. Use The Recommended Prompt Set

Start with:

- `prompts/roles_v16.md`

Then follow:

- `docs/quickstart.md`
- `docs/workflow.md`

### 3. Run A Round

Each round should follow this sequence:

1. interviewer asks one public question
2. interviewer writes private intent
3. candidate answers in first-person public speech
4. candidate writes hidden reflection
5. observer writes a round summary and revision advice

### 4. Save Artifacts

Persist at least these outputs:

- public transcript
- hidden transcript
- observer summary
- public evaluation
- private hiring memo
- Q&A card updates
- evidence card updates

## Installation

Docs-only usage does not require installation.

If you want to use the minimal runtime scaffold:

```bash
pip install -e .[openai]
```

or

```bash
uv pip install -e .[openai]
```

## Runtime Scope

The current runtime is intentionally small, but already gives the repository a real execution shape instead of leaving it as prompt-only material.

Current scope includes:

- role-specific context loading
- public/private section parsing
- transcript artifact writing
- minimal opening-round execution

Relevant files:

- `src/multi_agent_interview_framework/models.py`
- `src/multi_agent_interview_framework/parsing.py`
- `src/multi_agent_interview_framework/artifacts.py`
- `src/multi_agent_interview_framework/openai_runtime.py`
- `src/multi_agent_interview_framework/runner.py`
- `examples/v16_session_config_example.py`

## Framework Direction

The repository is prompt-first, but its structure is intentionally aligned with mature agent-system ideas:

- stateful execution
- explicit handoffs
- guardrails
- observability
- artifact-driven iteration

For the reasoning behind the current architecture, see:

- `docs/architecture.md`
- `docs/framework_selection_2026-04-02.md`
- `docs/runtime_blueprint_v16.md`

## Recommended Use Cases

- LLM Agent interview preparation
- multimodal and embodied-flavored LLM role prep
- post-training and evaluation role prep
- research/engineering hybrid interview loops
- resume iteration for first-screen and deep-dive rounds

## Current Recommended Version

Use `prompts/roles_v16.md`.

Compared with older versions, `V16` adds:

- first-person candidate speech as a hard rule
- public/private separation for both sides
- an explicit observer layer
- stronger artifact-driven iteration instead of prompt-only revision

Earlier prompt versions and transcript demos are preserved under `archive/legacy/` as sanitized historical material.

## Publishing Safely

If your working repository has ever contained personal interview material, local paths, or private git history, do **not** publish it directly.

Use the sanitized export workflow instead:

1. clean and archive legacy material locally
2. run `scripts/prepare_sanitized_export.ps1`
3. inspect the generated export
4. initialize a brand-new git repository inside the export directory
5. publish that clean export to GitHub

Full instructions:

- `docs/publish.md`

## License

Released under the MIT License. See `LICENSE`.
