---
name: implementation-quality
description: Implement and refactor production code for clarity, correctness, cohesion, strong contracts, boundary-value safety, explicit resource lifetimes, deliberate dependencies, predictable errors, and repository quality gates. Use when writing functions, classes, domain logic, adapters, data access, error handling, dependency changes, or focused refactors without requiring a broader architecture redesign.
---

# Implementation Quality

Write code that the next engineer can safely understand, test, operate, and change. Fit the repository before applying personal preferences.

## Understand the local contract

- Read callers, tests, types, configuration, and nearby implementations.
- Confirm observable behavior and compatibility requirements.
- Trace external input, state changes, side effects, and returned errors.
- Reuse a reasonable established pattern before inventing another.

## Keep responsibilities cohesive

- Make each function perform one coherent task.
- Split code when responsibilities change for different reasons, not for arbitrary line counts.
- Keep related behavior close to the data and capability it owns.
- Prefer feature or domain names over vague technical buckets.
- Keep public interfaces small and implementation details private.
- Avoid god objects, generic utility dumping grounds, and circular dependencies.

## Make code communicate intent

- Use domain nouns for data and verbs for actions.
- Include units and time basis in names where ambiguity exists.
- Prefer positive boolean names.
- Replace repeated conditions and magic values with precise named concepts.
- Comment constraints, tradeoffs, and workarounds; do not narrate obvious code.
- Choose straightforward control flow over compressed cleverness.

## Use strong contracts

- Type public boundaries and important domain concepts.
- Model valid states with enums, tagged unions, value objects, or validated constructors.
- Keep nullability and optional behavior explicit.
- Validate untrusted input once at the boundary.
- Avoid unchecked casts, dynamic maps, and boolean flags that create unrelated modes.
- Do not weaken types merely to silence tools.

## Protect boundary-value correctness

- Model money with decimal or integer minor units when exact arithmetic matters; define currency and rounding.
- Include units in names and types, and convert at one explicit boundary.
- Use timezone-aware timestamps and define UTC storage, local display, clock source, and inclusive or exclusive ranges.
- Define behavior for empty input, minimum and maximum values, overflow, collection size, and pagination limits.
- Handle Unicode normalization, case folding, locale, and text length only according to domain requirements.
- Preserve original wire values when signatures, hashes, audit records, or exact identifiers depend on them.
- Do not silently coerce ambiguous values; reject them with an actionable error.

## Control dependencies and side effects

- Pass meaningful dependencies explicitly.
- Keep infrastructure creation out of business logic.
- Separate pure decisions from persistence, network, clock, randomness, and file I/O.
- Make transaction and mutation boundaries visible.
- Avoid global mutable state and hidden work in constructors or accessors.
- Introduce interfaces only for a real boundary, volatility, or testing need.

Prefer composition over inheritance and focused adapters over vendor types leaking through the codebase.

## Manage resource lifetimes

- Make ownership of files, streams, sockets, database sessions, transactions, cursors, locks, temporary files, and background tasks explicit.
- Acquire and release resources in structured scopes using the language's context, defer, disposal, or `try/finally` mechanism.
- Clean up successfully acquired resources when later initialization or work fails.
- Propagate cancellation and apply timeouts at blocking or remote boundaries.
- Commit, roll back, unlock, close, join, or cancel on every exit path.
- Do not depend on garbage collection or finalizers for timely cleanup.
- Make shutdown behavior deterministic when a component owns long-lived resources.

## Manage dependencies deliberately

- Search the standard library and existing repository dependencies before adding another package.
- Justify a new dependency by capability, maintenance health, security history, license, compatibility, size, and operational cost.
- Prefer stable public APIs and isolate vendor-specific types behind a focused boundary when replacement or testing warrants it.
- Follow repository policy for version ranges, lockfiles, checksums, and update tooling.
- Update manifests and lockfiles together; never hand-edit generated lock data unless the tool requires it.
- Remove unused dependencies, imports, feature flags, and adapters after migration.
- Distinguish generated code from source code and regenerate it through the documented toolchain.

## Handle errors intentionally

Distinguish validation, authorization, not-found, conflict, domain, dependency, and unexpected failures.

- Fail clearly when an invariant breaks.
- Catch only when recovering, translating, or adding useful context.
- Preserve the original cause.
- Keep secrets and internals out of user-facing errors.
- Avoid silent fallback and broad catch-all handling.
- Retry only transient, idempotent operations with bounded attempts and timeouts.

## Protect data and concurrency

- Use parameterized queries and explicit transaction ownership.
- Avoid query-per-item patterns and unbounded result sets.
- Make concurrent access, ordering, and atomicity requirements explicit.
- Bound parallel work and support cancellation where practical.
- Design retried writes for idempotency.
- Preserve invariants across partial failures.

## Refactor safely

- Preserve behavior unless change is requested.
- Add characterization tests around unclear legacy behavior.
- Use small, reversible steps.
- Keep structural cleanup separable from behavior change when practical.
- Avoid repository-wide renames and speculative generalization.
- Remove obsolete paths once migration completes.

## Use repository quality gates

- Discover required commands in repository instructions, package scripts, build files, and CI configuration.
- Use the repository's configured tool versions and rules instead of introducing competing formatters or settings.
- Run targeted checks first, then the relevant formatter, linter, type checker, tests, build, and generated-file verification.
- Treat warnings as failures unless the repository explicitly accepts and documents them.
- Fix the underlying issue instead of disabling a rule, weakening a type, deleting a test, or broadening an ignore.
- Regenerate and inspect tracked artifacts, schemas, clients, manifests, and lockfiles when their sources change.
- Report every command actually run, its result, and any required check that could not run.

## Finish the change

- Add or update tests for meaningful behavior and failure paths.
- Review the diff for unrelated churn, duplication, dead code, and missing docs.
- Report actual verification results and remaining uncertainty.
