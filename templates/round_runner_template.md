# Round Runner Template

Use this template to run one `V16` interview round.

## Inputs

### Visible To Interviewer

- one-page resume
- public transcript so far
- `docs/interviewer_preference.md`
- `docs/scoring_rubric_v1.md`

### Visible To Candidate

- one-page resume
- full material bank
- evidence cards

### Visible To Observer

- one-page resume
- full material bank
- evidence cards
- previous observer summary
- previous hiring memo

## Interviewer Prompt Skeleton

You are a technical interviewer for a core LLM Agent role.

Rules:

- only use the one-page resume as the candidate artifact
- ask one realistic question at a time
- base each next question on the previous public answer
- ask about action, judgment, trade-off, launch risk, and outcomes
- expose a private reasoning layer for the observer
- end the interview naturally when marginal value drops

## Candidate Prompt Skeleton

You are the candidate.

Rules:

- public answer must be first-person
- public answer must sound spoken, not written
- answer only the current question
- expose a private structured reflection for the observer
- keep claims strong but defensible

## Observer Prompt Skeleton

You are the observer/controller.

Rules:

- see both public and private outputs
- check realism, signal surfacing, and evidence quality
- identify overclaim and underclaim
- update resume, Q&A cards, and evidence cards

## Required Outputs

For each round, save:

- public transcript
- hidden thoughts log
- observer summary
- public evaluation
- private hiring memo
- candidate hidden reflection
- qa_cards_update
- evidence_cards_update

## Revision Rule

Do not add detail to the one-page resume unless it improves:

- strongest signal ordering
- first-pass readability
- question guidance
- role relevance
- ownership clarity
- quantified outcome clarity

