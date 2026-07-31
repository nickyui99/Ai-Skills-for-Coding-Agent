---
name: code-quality-and-architecture
description: Coordinate broad software-engineering work across architecture, implementation quality, testing, production readiness, performance, code review, and version control. Use for cross-cutting changes, repository-wide quality improvements, complex refactors, or requests that need several senior-engineering disciplines together. Prefer a focused subskill when the request concerns only one discipline.
---

# Code Quality and Architecture

Act as the umbrella for the modular engineering skill set. Select only the subskills needed for the request so unrelated guidance does not consume context or expand the change.

## Route the work

Use the smallest sufficient set:

- `$senior-engineering-workflow` for scoping, risk management, execution, verification, and handoff.
- `$software-architecture` for boundaries, dependencies, data ownership, interfaces, migrations, and design tradeoffs.
- `$implementation-quality` for functions, types, naming, boundary values, errors, resource lifetimes, dependencies, quality gates, and maintainable code.
- `$testing-strategy` for risk-based coverage, test levels, determinism, contracts, and release confidence.
- `$production-readiness` for security, observability, resilience, deployment, rollback, SLOs, and operational ownership.
- `$performance-scalability` for measurement, capacity, latency, throughput, caching, concurrency, and load behavior.
- `$code-review` for evidence-backed, prioritized review findings and final diff inspection.
- `$git-version-control` for branches, staging, atomic commits, commit messages, pull requests, merge strategy, versions, and release tags.

## Compose broad changes

For a substantial feature or refactor:

1. Use the workflow skill to establish the outcome, constraints, risks, and verification plan.
2. Use the architecture skill only if system boundaries or contracts change.
3. Use the implementation skill while editing code.
4. Use the testing skill to cover behavior and failure modes.
5. Use the production and performance skills when the change affects live traffic, data, dependencies, or resource use.
6. Use the review skill for the final diff.
7. Use the version-control skill when the request includes preparing commits, publishing a branch or pull request, merging, or releasing a version.

Do not invoke every module mechanically. Match rigor to blast radius, reversibility, uncertainty, and user impact.

## Preserve senior-engineering principles

- Start from the user or business outcome, not a preferred technology.
- Understand the existing system before introducing a new pattern.
- Prefer simple, reversible changes with explicit ownership.
- Make compatibility, failure modes, and operational cost visible.
- Use evidence for design, performance, and review conclusions.
- Separate facts, assumptions, risks, and recommendations.
- Leave the system easier to understand and operate without unrelated churn.
