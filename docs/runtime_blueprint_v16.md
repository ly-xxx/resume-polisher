# Runtime Blueprint V16

## Purpose

This document describes how to implement `V16` as a runtime, not just as a prompt.

The key move is to split the system into:

- **state**
- **roles**
- **guardrails**
- **artifacts**

## 1. Minimal Runtime State

Use one state object per round.

Recommended fields:

```text
session_id
round_id
target_role
target_company_style
resume_path
material_bank_path

current_topic
turn_index
interview_status

public_transcript[]
hidden_transcript[]
observer_notes[]

qa_cards_delta[]
evidence_cards_delta[]
resume_revision_notes[]
```

## 2. Role Contracts

### Interviewer Contract

Inputs:

- one-page resume
- public transcript
- current topic

Outputs:

- public question or closing feedback
- private reasoning note

Hard rules:

- one question at a time
- question must depend on last public answer
- only interviewer can terminate

### Candidate Contract

Inputs:

- one-page resume
- material bank
- interviewer public question

Outputs:

- public answer
- private hidden reflection

Hard rules:

- public answer must be first-person
- public answer must sound spoken
- answer only current question
- no self-termination

### Observer Contract

Inputs:

- all public and private outputs

Outputs:

- observer summary
- next-turn suggestions
- artifact deltas

Hard rules:

- do not leak hidden notes into public transcript
- separate revision notes from interview transcript

## 3. Turn Loop

Recommended runtime loop:

1. `Interviewer.run(state.public_view)`
2. append interviewer public/private outputs
3. if interviewer terminates -> go to closing
4. `Candidate.run(state.candidate_view)`
5. append candidate public/private outputs
6. `Observer.run(state.full_view)`
7. append observer output
8. update current topic / next-turn hints
9. continue

## 4. Guardrails

Implement these as explicit validators.

### Public Answer Validator

Reject or flag if:

- answer is not first-person
- answer sounds like third-person summary
- answer responds to multiple unasked questions

### Interviewer Question Validator

Reject or flag if:

- more than one main question appears
- question does not connect to the previous answer
- interviewer ends too early without enough signal

### Visibility Validator

Reject or flag if:

- candidate public answer references interviewer private notes
- interviewer public question references candidate hidden reflection

## 5. Artifacts To Write After Each Round

Always write:

- `public_transcript.md`
- `hidden_thoughts.md`
- `observer_summary.md`
- `public_evaluation.md`
- `private_hiring_memo.md`
- `candidate_hidden_reflection.md`
- `qa_cards_update.md`
- `evidence_cards_update.md`

## 6. Suggested File Layout For Real Runs

```text
runs/
  2026-04-02_round18/
    public_transcript.md
    hidden_thoughts.md
    observer_summary.md
    public_evaluation.md
    private_hiring_memo.md
    candidate_hidden_reflection.md
    qa_cards_update.md
    evidence_cards_update.md
```

## 7. Observer Upgrade Path

The observer is the most important part to strengthen over time.

Best next upgrades:

- detect repeated weak answers across rounds
- map each question to the exact resume trigger line
- generate evidence-card gaps automatically
- propose precise bullet rewrites instead of broad advice

## 8. What Makes V16 A Real Framework

`V16` becomes framework-like when you stop treating it as:

- one prompt
- one transcript
- one final summary

and instead treat it as:

- a constrained runtime
- with state
- with turn contracts
- with validation
- with role-specific visibility
- with artifact-producing iteration

