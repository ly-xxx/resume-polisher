# Architecture

## Overview

`V16` treats interview preparation as a **partially observable multi-agent system** with explicit artifact outputs.

This architecture is not:

- a single prompt
- a static script
- a batch Q&A generator

It is:

- stateful
- turn-based
- layered by visibility
- artifact-producing

## Four Logical Components

### 1. Interviewer

Visible inputs:

- one-page resume
- public transcript so far

Outputs:

- `public_question_or_feedback`
- `private_intent_and_risk_assessment`

Purpose:

- simulate a realistic big-tech interviewer
- decide whether to go deeper or switch topics
- terminate the interview naturally

### 2. Candidate

Visible inputs:

- one-page resume
- internal material bank
- interviewer public question

Outputs:

- `public_answer`
- `private_strategy_reflection`

Purpose:

- answer in spoken first-person style
- keep strongest claims defensible
- expose hidden uncertainty only to the observer layer

### 3. Observer

Visible inputs:

- interviewer public output
- interviewer private output
- candidate public output
- candidate private output

Outputs:

- turn-level global diagnosis
- transcript quality judgment
- question-trigger quality judgment
- revision suggestions

Purpose:

- determine whether the resume is guiding the right questions
- detect overclaim / underclaim / missed signals

### 4. Artifact Store

Persistent state:

- one-page resume
- full material bank
- Q&A cards
- evidence cards
- public transcript
- hidden transcript
- observer summaries
- hiring memos

Purpose:

- make every interview round reusable
- avoid losing useful pressure-tested wording

## Visibility Model

The architecture depends on strict visibility separation.

### Public Layer

Shared between interviewer and candidate:

- one-page resume
- public dialogue only

### Private Role Layer

Only visible to the role itself and the observer:

- interviewer intent
- interviewer hidden concerns
- candidate strategy
- candidate ownership boundaries
- candidate hidden uncertainty

### Observer Layer

Visible only to observer/controller:

- both public streams
- both private streams

This is what allows realistic interviews plus high-quality resume iteration.

## State Model

Every round should maintain these states.

### Session State

- target role
- target company style
- active resume version
- material bank version
- framework version

### Turn State

- current topic
- last public question
- last public answer
- follow-up depth
- whether topic is saturated

### Risk State

- current overclaim risk
- current underclaim risk
- current evidence sufficiency
- whether the candidate is drifting into report-style language

### Artifact State

- updated Q&A cards
- updated evidence cards
- candidate hidden reflection
- interviewer hidden memo
- observer revision notes

## Guardrails

This architecture requires explicit guardrails.

### Conversation Guardrails

- interviewer asks one question at a time
- candidate answers only the current question
- interviewer decides when the interview ends

### Visibility Guardrails

- candidate never sees interviewer private notes
- interviewer never sees candidate private notes
- observer sees both

### Style Guardrails

- candidate public answer must be first-person
- candidate public answer must sound spoken, not written
- interviewer public question must sound natural, not like a checklist dump

### Revision Guardrails

- resume changes must improve trigger quality or first-pass readability
- evidence detail should go to cards/material bank before going to the one-page resume

## Output Artifacts

Each `V16` round should produce at least:

- `public_transcript`
- `hidden_thoughts_log`
- `observer_summary`
- `public_evaluation`
- `private_hiring_memo`
- `candidate_hidden_reflection`
- `qa_cards_update`
- `evidence_cards_update`

## Why This Is Better Than Prompt-Only Simulation

Prompt-only interview simulation usually fails because:

- the interviewer becomes unrealistically omniscient
- the candidate answers like a written summary
- no one tracks which resume line actually triggered which question
- revision is based on vibes rather than pressure-tested evidence

This architecture fixes those problems by combining:

- partial observability
- turn-level state
- role-specific hidden channels
- observer-driven artifact iteration

