---
name: production-readiness
description: Assess and improve software for secure, observable, resilient, and reversible production operation. Use before releases or when changing authentication, data, infrastructure, dependencies, background jobs, high-traffic paths, deployment behavior, monitoring, incident response, or operational ownership.
---

# Production Readiness

Treat successful deployment as the start of operation, not the end of implementation. Match controls to user impact, data sensitivity, and failure blast radius.

## Establish operational requirements

Define:

- service-level indicators and objectives;
- expected traffic, data volume, and dependency limits;
- recovery time and recovery point objectives where relevant;
- data classification, privacy, retention, and compliance needs;
- on-call owner, escalation path, and support expectations;
- acceptable degraded behavior.

Do not invent strict SLOs without product and operational context. Make missing requirements visible.

## Review security and privacy

- Map trust boundaries, identities, and sensitive data flows.
- Authenticate identities and authorize every protected action server-side.
- Apply least privilege to users, services, data, and infrastructure.
- Validate input and encode output at system boundaries.
- Store secrets outside source control and rotate them safely.
- Protect data in transit and at rest as required.
- Avoid sensitive data in logs, traces, errors, analytics, and test fixtures.
- Verify dependency, artifact, and deployment provenance where supported.
- Define abuse controls, rate limits, and audit records for sensitive actions.

Model credible threats and prioritize mitigations by impact and exploitability.

## Design resilient behavior

For every dependency and background process, define:

- timeouts, cancellation, and bounded retries;
- idempotency and duplicate handling;
- circuit breaking, load shedding, or graceful degradation;
- backpressure and queue limits;
- poison-message and dead-letter handling;
- startup, shutdown, and restart behavior;
- recovery from partial completion;
- capacity and regional or zonal failure assumptions.

Avoid infinite retries, unbounded queues, and silent fallback.

## Make the system observable

Instrument user outcomes and important internal boundaries with:

- structured logs with correlation identifiers;
- metrics for traffic, errors, latency, saturation, and business outcomes;
- traces across remote calls and asynchronous work;
- dashboards that support rollout and incident decisions;
- actionable alerts tied to user impact or SLO risk.

Avoid noisy alerts and duplicate logging. Redact sensitive fields. Ensure operators can distinguish dependency failure, bad release, overload, and data-quality problems.

## Prepare the release

- Separate deploy from release with flags when useful.
- Use staged exposure for meaningful risk.
- Define health checks that reflect ability to serve safely.
- Keep old and new versions compatible during rollout.
- Verify configuration and secrets before serving traffic.
- Define rollback or roll-forward steps and decision thresholds.
- Confirm database changes remain safe if application rollback occurs.
- Assign an owner to observe the release.

Prefer automated, repeatable delivery over manual production changes.

## Protect data changes

- Use additive, backward-compatible schema evolution.
- Make backfills bounded, resumable, observable, and idempotent.
- Reconcile source and destination counts or checksums.
- Rate-limit migrations to protect serving traffic.
- Preserve auditability for sensitive mutations.
- Test backup restoration, not only backup creation.
- Define deletion and retention behavior explicitly.

## Prepare operations

Document only what operators need:

- service purpose and dependencies;
- dashboards and alert meanings;
- common failure modes and diagnostic steps;
- safe mitigation, rollback, and recovery procedures;
- ownership and escalation;
- known limits and follow-up work.

Automate repeated manual recovery when its risk and frequency justify it.

## Make a readiness decision

Report:

- **Ready:** required controls and evidence are present.
- **Ready with conditions:** bounded risks have owners and explicit follow-up.
- **Not ready:** a credible risk can cause unacceptable user, data, security, or operational impact.

List evidence, gaps, owners, and blocking versus non-blocking actions. Do not give a readiness label based only on code review.
