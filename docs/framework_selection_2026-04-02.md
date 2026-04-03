# Framework Selection

## Goal

This document maps the interview framework to mature multi-agent orchestration patterns.

The purpose is not to force one external library into the repo.
The purpose is to organize this framework in a way that matches how current mature agent systems are usually built:

- explicit state
- explicit handoffs
- explicit guardrails
- explicit tracing / observability

## Recommended Default Choice

If you want the most natural implementation path for this repository, the best default is:

- **OpenAI Agents SDK** when your runtime is already OpenAI-centric and you want:
  - agents
  - handoffs
  - guardrails
  - built-in tracing

Why it fits this repo well:

- this framework is strongly role-based
- each turn already looks like an `agent handoff`
- public/private separation maps naturally to explicit role instructions + observer processing
- transcript and hidden logs map well to tracing

## When To Choose LangGraph

Choose **LangGraph** if you want:

- deterministic turn orchestration
- explicit graph state
- resumable workflows
- easier branching between `continue / switch topic / terminate`

Why it fits:

- this repository has a strong state machine shape
- interviewer / candidate / observer can be modeled as nodes
- public transcript, hidden transcript, and artifact updates can all live in graph state

LangGraph is especially strong if your main pain is:

- reproducibility
- durable state
- graph-level control over flow

## When To Choose AutoGen

Choose **AutoGen** if you want:

- conversational multi-agent teams
- selector-style turn routing
- termination conditions
- a more agent-chat-native setup

Why it fits:

- this framework is inherently conversational
- interviewer/candidate/observer can be modeled as a team
- selector logic can decide whether the next speaker should be interviewer, candidate, or observer

AutoGen is especially attractive if:

- you want group-chat-like orchestration
- you want role switching to stay close to dialogue semantics

## When To Choose CrewAI

Choose **CrewAI Flows** if you want:

- event-driven orchestration
- explicit state object
- pause/resume semantics
- simpler operational structure than a custom graph runtime

Why it fits:

- each interview turn can be treated as a flow step
- observer updates can be modeled as downstream events
- round outputs are artifact-centric and easy to persist

CrewAI is especially useful if:

- you want a practical automation runtime
- you care about resumable flows more than graph-level flexibility

## Recommended Hybrid Strategy

For this repository, a very practical hybrid strategy is:

### Control Plane

Use one of:

- `OpenAI Agents SDK`
- `LangGraph`

to manage:

- turn state
- handoffs
- guardrails
- tracing

### Artifact Plane

Keep repository-native markdown artifacts for:

- public transcript
- hidden transcript
- observer summary
- Q&A cards
- evidence cards
- hiring memo

This gives you:

- mature orchestration runtime
- simple repo-native outputs
- easy Git diff review

## Role Mapping

### Interviewer

Maps to:

- agent with restricted context
- question policy guardrail
- termination authority

### Candidate

Maps to:

- agent with public answer channel
- private reflection channel
- ownership-boundary guardrail

### Observer

Maps to:

- summarizer / reviewer / controller agent
- full-context reader
- artifact updater

## Guardrails This Repo Should Keep No Matter Which Runtime You Use

Do not compromise these:

1. interviewer sees only the public resume + public transcript
2. candidate public answer must be first-person spoken style
3. interviewer asks one question at a time
4. interviewer controls interview termination
5. observer alone sees both hidden channels
6. resume updates must be justified by question-trigger or evidence quality

## Bottom-Line Recommendation

If you want to implement this repo into a real runtime soon:

- **OpenAI Agents SDK** is the best default for fast alignment with current repo logic
- **LangGraph** is the best default if you want the cleanest explicit state machine
- **AutoGen** is the best default if you want richer multi-party dialogue semantics
- **CrewAI Flows** is the best default if you want resumable event-driven automation

This repo should stay framework-agnostic at the artifact layer, while borrowing mature runtime patterns from those systems.

