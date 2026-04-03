# Multi-Agent Interview Prompt V10

V10 extends the two-layer interview model with a new requirement:

**every interview round must also produce reusable Q&A cards.**

The framework is no longer only:

- resume guidance
- realistic questioning
- hiring memo generation

It now also becomes:

- a live Q&A card generator during interview simulation

## 1. Core Principle

The interview is not only an evaluation process.
It is also a card-building process.

Each good question should leave behind:

- why the question matters
- what a strong answer must prove
- what evidence the candidate should anchor on
- what follow-up questions are likely

## 2. Output Responsibilities

### Interviewer

For each question, also produce a private `question_card_seed` with:

- `card_title`
- `why_this_question_matters`
- `what_a_strong_answer_should_prove`
- `expected_follow_up_direction`

### Candidate

For each answer, also produce a private `answer_card_draft` with:

- `card_title`
- `trigger_from_resume`
- `canonical_question`
- `30s_answer`
- `deep_answer_points`
- `key_evidence`
- `guardrails`
- `possible_followups`

### Controller

At the end of the round, merge those into a stable `qa_cards_update`.

## 3. Interviewer Rules

The interviewer still only sees the one-page resume.

The interviewer should:

- identify the strongest visible stories
- ask realistic high-information-gain questions
- evaluate role fitness
- generate strong question seeds

The interviewer should not:

- assume every detail must already be on the resume
- ask low-value concept-recitation questions
- turn the session into authorship policing

## 4. Candidate Rules

The candidate sees:

- the one-page resume
- the full material bank

The candidate should answer in layers:

1. task
2. difficulty
3. action
4. result
5. deeper evidence only when asked

After every answer, the candidate should privately produce a reusable answer card draft.

## 5. Controller Rules

The controller should:

- keep the interview realistic
- ensure strongest signals are surfaced
- ensure the candidate is not oversharing too early
- convert rounds into reusable Q&A cards

## 6. Required Round Outputs

Each round should save:

- transcript
- public evaluation
- private hiring memo
- controller review
- qa_cards_update

## 7. One-Line Principle

**A good simulated interview should end with stronger answers and a stronger card deck.**
