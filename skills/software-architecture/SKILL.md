---
name: software-architecture
description: Design and evolve software architecture with clear boundaries, dependency direction, data ownership, contracts, failure isolation, compatibility, and explicit tradeoffs. Use for system design, service or module decomposition, API and event design, persistence choices, migrations, build-versus-buy decisions, or architecture reviews.
---

# Software Architecture

Choose the simplest design that satisfies current requirements and preserves credible evolution paths. Treat architecture as decisions about boundaries, ownership, contracts, and change cost.

## Establish the design context

Identify:

- users and core use cases;
- functional requirements and non-goals;
- scale, latency, availability, durability, consistency, security, and cost needs;
- existing system constraints and team ownership;
- expected evolution over the relevant time horizon.

Do not optimize for hypothetical scale. Quantify important assumptions when possible.

## Define boundaries and ownership

- Organize around cohesive business capabilities.
- Assign one clear owner for each source of truth.
- Keep business rules independent of frameworks and vendor SDKs.
- Direct dependencies toward stable domain or application contracts.
- Avoid circular dependencies and shared mutable state.
- Keep delivery adapters thin and infrastructure replaceable where volatility justifies it.

Prefer a modular monolith until independent deployment, scaling, security isolation, reliability, or organizational ownership clearly justifies a service boundary.

## Design contracts deliberately

For APIs, events, queues, commands, and shared libraries:

- define inputs, outputs, errors, timeouts, limits, and idempotency;
- validate at boundaries;
- make ordering and delivery guarantees explicit;
- use stable identifiers and version only when necessary;
- preserve backward compatibility through additive evolution;
- avoid leaking storage or vendor models into public contracts.

Treat public contracts as long-lived commitments.

## Design data ownership and consistency

- Choose the authoritative owner of each datum.
- Define transaction boundaries and invariants.
- Select consistency based on user-visible requirements.
- Plan deduplication, retries, reconciliation, and partial failure.
- Avoid distributed transactions unless their cost is justified.
- Design schema changes for mixed-version deployment.
- Define retention, deletion, privacy, and audit needs.

## Model failure and resilience

For every remote boundary, consider:

- timeout and cancellation;
- bounded retry with backoff and jitter;
- idempotency and duplicate delivery;
- circuit breaking, load shedding, or graceful degradation;
- backpressure and queue growth;
- dependency unavailability and stale data;
- recovery objectives and operational ownership.

Do not add resilience mechanisms without defining their failure behavior.

## Evaluate alternatives

Compare a small number of viable options using decision-relevant criteria:

```text
Option
Benefits
Costs and complexity
Failure modes
Migration and reversibility
Operational burden
When it becomes the wrong choice
```

Prefer boring, well-understood technology unless a measured requirement demands otherwise. Include build-versus-buy cost, lock-in, staffing, and exit strategy.

## Plan evolution and migration

- Use expand-and-contract for schemas and public contracts.
- Deploy compatible readers before new writers where needed.
- Separate data backfill from serving-path changes.
- Make migration progress observable and restartable.
- Preserve rollback until the new path is proven.
- Remove compatibility code only after consumers migrate.

## Produce an actionable design

Deliver:

- context and success criteria;
- component and data-flow boundaries;
- contracts and ownership;
- key decisions and rejected alternatives;
- security, reliability, performance, and cost implications;
- migration, rollout, rollback, and observability plan;
- unresolved risks and validation steps.

Match documentation depth to decision longevity and blast radius.
