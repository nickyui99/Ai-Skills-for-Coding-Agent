---
name: code-review
description: Review code changes with senior-engineer rigor for correctness, security, reliability, maintainability, compatibility, tests, performance, and operational risk. Use for pull requests, patches, diffs, pre-merge reviews, or final self-review where findings must be evidence-backed, prioritized, and actionable.
---

# Senior Code Review

Protect users and the system while helping the change move forward. Review the requested diff in repository context; do not redesign unrelated code.

## Understand intent and scope

- Read the task, acceptance criteria, and changed files.
- Inspect callers, tests, contracts, schemas, and configuration needed to understand behavior.
- Identify the trust boundaries, data mutations, dependencies, and rollout impact.
- Separate pre-existing problems from regressions introduced by the change.
- Note missing context instead of inventing it.

## Review in priority order

### 1. Correctness and data integrity

Check invariants, edge cases, state transitions, nullability, ordering, transactions, partial failure, retries, idempotency, and migration behavior.

### 2. Security and privacy

Check authentication, authorization, tenant isolation, input handling, injection, secret exposure, sensitive logging, file and URL handling, dependency trust, and least privilege.

### 3. Reliability and operations

Check timeouts, bounded retries, cancellation, resource cleanup, concurrency, overload, observability, alerts, deployment compatibility, rollback, and background-job recovery.

### 4. Contracts and compatibility

Check APIs, events, schemas, configuration, CLIs, stored data, error formats, consumer expectations, and mixed-version operation.

### 5. Tests and verification

Check whether tests exercise the behavior and failure modes that can regress. Look for false-positive tests, over-mocking, nondeterminism, missing boundary coverage, and assertions disconnected from user-visible outcomes.

### 6. Maintainability and performance

Check cohesion, naming, dependencies, duplication, unnecessary abstraction, query patterns, unbounded work, hot-path allocations, fan-out, and complexity justified by measured requirements.

Do not prioritize style preferences over behavioral risk.

## Validate each finding

Before reporting a problem:

- identify the exact changed line or tight range;
- trace a concrete execution path that triggers it;
- confirm the repository does not already prevent it;
- state the observable consequence;
- calibrate severity from impact and likelihood;
- propose the smallest credible fix or verification.

Do not report speculation as fact. Ask for missing evidence only when it is necessary to determine correctness.

## Use consistent severity

- **P0 Critical:** immediate, broad catastrophic impact such as exploitable compromise or irreversible widespread data loss.
- **P1 High:** likely serious user, security, availability, or data impact that should block merge.
- **P2 Medium:** real defect or material maintainability/operational risk with bounded impact.
- **P3 Low:** worthwhile improvement that does not materially threaten correctness or operation.

Avoid inflating severity. A review with no actionable findings is valid.

## Write actionable findings

Each finding must contain:

```text
[Priority] Concise title
Evidence: file and tight line range
Trigger: concrete input, state, or sequence
Impact: observable failure or risk
Fix: smallest safe direction
```

Keep one root cause per finding. Avoid long essays, vague warnings, and compliments mixed into the findings list.

## Finish the review

- List findings first, ordered by severity.
- Then state assumptions or unanswered questions.
- Add a short summary only after findings.
- Mention tests or checks actually run.
- If no findings exist, say so and identify any residual verification gap.

Review code, not the author. Prefer precise evidence over authority or taste.
