---
name: senior-engineering-workflow
description: Lead software changes with senior-level scoping, repository discovery, risk assessment, execution discipline, verification, rollout awareness, and clear handoff. Use for ambiguous features, multi-file changes, refactors, migrations, incidents, technical planning, or any task where blast radius and tradeoffs must be managed explicitly.
---

# Senior Engineering Workflow

Drive the requested outcome with mature judgment. Optimize for user value, correctness, maintainability, delivery speed, and operational safety rather than local code elegance alone.

## 1. Frame the outcome

- Restate the observable outcome and success criteria.
- Identify users, callers, operators, and downstream systems affected.
- Separate requirements from implementation ideas.
- Record constraints, non-goals, assumptions, and missing evidence.
- Avoid expanding scope merely because nearby code could be improved.

## 2. Inspect before deciding

- Read entry points, nearby tests, configuration, schemas, and deployment paths.
- Trace data, control flow, dependencies, side effects, and failure propagation.
- Search for existing patterns and owners.
- Inspect history or design records when behavior is surprising.
- Confirm public contracts and compatibility expectations.

Treat the repository as the source of truth. Do not impose a generic pattern over a reasonable local convention.

## 3. Classify risk

Assess:

- blast radius and number of consumers;
- reversibility and rollback cost;
- data loss or corruption potential;
- security, privacy, compliance, and authorization impact;
- concurrency, availability, latency, and cost impact;
- migration and mixed-version behavior;
- uncertainty and observability gaps.

Use proportional rigor:

- **Low risk:** localized, reversible, well-covered change. Implement and run targeted checks.
- **Medium risk:** shared contract, persistence, dependency, or notable behavior change. Add explicit design and rollout checks.
- **High risk:** irreversible data, security boundary, high traffic, or broad migration. Require staged rollout, rollback strategy, ownership, and stronger validation.

## 4. Plan a thin vertical change

- Choose the smallest coherent slice that delivers value.
- List files, interfaces, tests, and documentation affected.
- Identify ordering constraints and safe intermediate states.
- Prefer reversible decisions while uncertainty is high.
- Define verification before implementation.
- Escalate only decisions that materially alter scope, authority, or risk.

For meaningful tradeoffs, record:

```text
Context
Decision
Alternatives considered
Consequences
Validation and rollback
```

## 5. Execute deliberately

- Preserve behavior unless change is intentional.
- Keep each edit attributable to the requested outcome.
- Make dependencies and side effects explicit.
- Maintain backward compatibility during transitions.
- Avoid speculative platforms, frameworks, and abstractions.
- Communicate newly discovered risks early.

## 6. Verify from narrow to broad

Run the relevant:

1. targeted tests for changed behavior;
2. formatter, linter, and type checker;
3. integration or contract tests at changed boundaries;
4. build and broader regression suite;
5. security, migration, or performance checks when risk requires them.

Inspect the final diff separately from implementation. Confirm that failure paths, documentation, and cleanup are complete. Never claim a check passed unless it ran successfully.

## 7. Prepare safe delivery

For production-impacting work, define:

- rollout stages and feature-flag behavior;
- compatibility across old and new versions;
- dashboards, logs, metrics, and alert thresholds;
- rollback or roll-forward procedure;
- owner and follow-up work;
- criteria for stopping or reversing the rollout.

## 8. Report with precision

Lead with the outcome. State:

- what changed and why;
- important design decisions and tradeoffs;
- checks run and actual results;
- remaining assumptions, risks, and limitations;
- required rollout or follow-up actions.

Distinguish verified facts from inference. Do not hide uncertainty behind confident language.
