# Contributing

Thanks for contributing.

This repository is still early-stage, so the most helpful contributions are usually one of these:

- clearer prompt design
- better round orchestration
- stronger artifact templates
- cleaner runtime abstractions
- more realistic interview evaluation logic
- better documentation and examples

## Before You Open A PR

- read `README.md`
- read `docs/quickstart.md`
- read `docs/workflow.md`
- prefer small, reviewable changes over large mixed refactors

## Contribution Guidelines

- keep the public/private/observer separation intact
- preserve the one-question-at-a-time interview pattern
- prefer changes that improve realism, reuse, or observability
- avoid adding user-specific material or private interview data
- keep examples sanitized and reusable

## Code Style

- keep Python modules small and easy to inspect
- prefer explicit data models and clear artifact boundaries
- update docs when behavior changes
- add comments only when they clarify non-obvious logic

## Pull Requests

Good PRs usually include:

- what changed
- why it matters
- what files or flows are affected
- how it was validated

If a PR changes prompts, templates, or scoring logic, include a short note about the expected effect on interview realism or artifact quality.
