---
name: testing-strategy
description: Design and implement risk-based software testing across unit, integration, contract, end-to-end, migration, resilience, and performance levels. Use when creating test plans, adding coverage, reproducing defects, reducing flaky tests, validating system boundaries, or deciding what evidence is needed before release.
---

# Testing Strategy

Build confidence in user-visible behavior and important contracts. Spend test effort according to risk, not raw coverage percentage.

## Start from a risk inventory

Identify:

- critical user journeys and business invariants;
- security and authorization boundaries;
- data integrity and migration risks;
- remote dependencies and partial failure;
- concurrency, ordering, and retry behavior;
- compatibility across versions and consumers;
- performance or capacity limits;
- areas with weak observability or frequent incidents.

Rank risks by impact, likelihood, detectability, and reversibility.

## Choose the lowest useful test level

- **Unit:** pure business rules, validation, calculations, state transitions, and edge cases.
- **Integration:** databases, storage, brokers, serialization, framework wiring, and infrastructure adapters.
- **Contract:** APIs, events, schemas, shared clients, and independently deployed consumers.
- **End-to-end:** a small set of critical journeys across the deployed stack.
- **Migration:** old and new schemas, backfills, mixed versions, restartability, and rollback.
- **Resilience:** timeouts, retries, duplicate delivery, dependency failure, and degraded modes.
- **Performance:** latency, throughput, saturation, resource use, and behavior under realistic load.

Do not use an expensive end-to-end test when a lower level proves the same contract reliably.

## Test behavior, not implementation

- Name tests after observable outcomes.
- Assert returned results, state changes, persisted data, emitted events, and external contracts.
- Avoid tests that only verify internal method calls.
- Prefer simple fakes at stable boundaries over deep mocking.
- Cover negative paths and invariants, not only happy paths.
- Reproduce a defect with a failing test before fixing it when practical.

## Keep tests deterministic

Control:

- time and time zones;
- randomness and generated identifiers;
- concurrency and scheduling;
- network and external service availability;
- environment configuration;
- test data ownership and cleanup.

Never hide flaky tests with retries alone. Find and fix shared state, timing assumptions, nondeterministic ordering, resource leaks, or environment dependence.

## Design representative test data

- Use small builders or factories with valid defaults.
- Make behavior-relevant differences explicit in each test.
- Include boundary values, malformed input, duplicates, and large values where relevant.
- Avoid production personal data and secrets.
- Keep fixtures versioned with the contracts they represent.

## Verify changed boundaries

For each changed interface, test:

- valid and invalid inputs;
- error mapping and status semantics;
- compatibility with existing consumers;
- timeout, cancellation, retry, and idempotency;
- serialization and schema evolution;
- authorization and tenant isolation;
- limits, pagination, and ordering.

## Validate releases, not only code

For risky changes, combine pre-merge tests with:

- canary or staged rollout checks;
- shadow or replay validation where privacy permits;
- migration progress and data reconciliation;
- production metrics, logs, traces, and alerts;
- explicit rollback criteria.

A passing suite is evidence, not proof. State what the tests do not cover.

## Maintain the suite

- Keep fast tests fast and run them early.
- Quarantine only with an owner and repair deadline.
- Delete redundant tests that add cost without confidence.
- Track test duration, flake rate, and failure usefulness.
- Treat test code as production-quality code.

## Report the strategy

Summarize the risks covered, selected test levels, fixtures or environments required, commands run, results, and residual gaps. Do not equate line coverage with release confidence.
