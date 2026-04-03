# Q&A Cards Example

This example shows what a reusable card deck can look like after a few simulated rounds.

## Card 1: False Accept In Workflow Closure

### Resume Trigger

- hands-on workflow / verifier / replay story

### Canonical Question

- Tell me about a case that looked successful on the surface but was actually a pseudo-success.

### 30-Second Answer

I worked on a task where the workflow executed successfully end to end, but replay showed the post-condition was not actually satisfied. That led us to separate `stage finished` from `task completed`, strengthen the verifier, and turn replay into a stable failure-attribution tool.

### Deep Answer Points

- what made the case look successful
- how signals were checked in order
- why the issue was in completion judgment instead of planning or execution
- what changed in verifier and recovery logic

### Guardrails

- do not overclaim ownership of low-level control

## Card 2: Verifier-Sensitive Hard Slice

### Resume Trigger

- post-training / checkpoint / hard-slice story

### Canonical Question

- Give me a hard slice where SFT was not enough and explain why targeted post-training was needed.

### 30-Second Answer

A strong example is a near-success completion-judgment slice. SFT learned the answer format, but still tended to early-accept or give generic correction. We rewrote those samples into verification-aware forms and used checkpoint comparison to justify targeted post-training rather than only tightening the verifier.

### Deep Answer Points

- why this slice creates false accept
- how samples were rewritten
- SFT versus later-stage checkpoint behavior
- why this was a model-boundary issue, not only a gate issue

### Guardrails

- do not overclaim reward ownership or full training ownership

## Card 3: Evidence Slot And Evaluator Design

### Resume Trigger

- evaluator / multi-tool workflow story

### Canonical Question

- Why is final answer quality or average score not enough in a complex multi-tool workflow?

### 30-Second Answer

Because many systems fail through pseudo-success: the answer looks fluent and complete, but the required evidence structure is missing. That is why evaluator design and evidence slots matter. They force the system to prove that the conclusion is actually supported.

### Deep Answer Points

- what evidence slots are
- how they constrain planner and executor behavior
- how they expose detours that final answers can hide
- how they transfer to business agents

### Guardrails

- do not reduce this to "evaluation is important"; explain what it changes in the workflow
