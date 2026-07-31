# Contributing

Thank you for improving this collection.

## Add or update a skill

Place every skill in `skills/<skill-name>/` and use lowercase hyphenated names. At minimum, include:

```text
skills/<skill-name>/
├── SKILL.md
└── agents/
    └── openai.yaml
```

Add `references/`, `scripts/`, or `assets/` only when the skill needs them. Keep repository documentation at the root rather than inside individual skill folders.

## Preserve module boundaries

Before adding guidance, choose the module that owns the decision:

- workflow owns scope, risk, execution, verification, and handoff;
- architecture owns system boundaries, contracts, data ownership, and migration design;
- implementation owns code-level clarity, contracts, dependencies, state, and errors;
- testing owns risk-based verification strategy and test-suite quality;
- production readiness owns security, reliability, observability, rollout, and operations;
- performance owns measurement, capacity, latency, throughput, and resource efficiency;
- review owns finding validation, prioritization, and reporting;
- version control owns Git state, branches, staging, commit history, pull requests, merge strategy, and release tags.

Keep a rule in one owning skill. Add a brief cross-reference or umbrella routing entry instead of copying the full rule into multiple skills.

Create a new skill only when it has:

- a distinct triggering context;
- a cohesive responsibility;
- enough specialized procedure to justify independent loading;
- a boundary that can be explained without relying on hidden context.

## Authoring guidelines

- Give `SKILL.md` frontmatter exactly two fields: `name` and `description`.
- Include what the skill does and when it triggers in `description`.
- Write instructions in imperative form.
- Keep `SKILL.md` focused and below 500 lines.
- Move large or conditional details into one-level-deep references.
- Link every reference directly from `SKILL.md` and state when to read it.
- Avoid duplicating instructions between skills or references.
- Prefer explicit decision rules and verifiable outcomes over slogans.
- Make safety and process proportional to impact, uncertainty, and reversibility.
- Do not claim private company practices or imply company endorsement.
- Do not include secrets, credentials, caches, or machine-specific paths.

## Validate changes

Before opening a pull request:

1. Confirm the folder name matches the skill's frontmatter `name`.
2. Check that descriptions are specific enough to route correctly without overlapping unnecessarily.
3. Search for duplicated guidance across skills.
4. Check all relative links and YAML metadata.
5. Run `quick_validate.py` for every changed skill when the helper is available.
6. Exercise changed skills on representative requests and inspect whether they route and respond as intended.
7. Review the diff for placeholders, unrelated changes, and unsupported claims.

Example:

```text
quick_validate.py skills/software-architecture
quick_validate.py skills/code-review
```

## Pull requests

Describe:

- which module owns the change and why;
- what behavior or guidance changed;
- how the change improves agent decisions or output;
- how it was validated;
- any overlap, compatibility, or migration considerations.
