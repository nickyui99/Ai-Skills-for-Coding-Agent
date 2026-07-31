# AI Skills for Coding Agents

A modular collection of software-engineering skills for building clear, reliable, secure, and scalable systems.

The guidance is based on publicly documented practices common in mature, large-scale engineering organizations and senior/staff-level software engineering. It is not affiliated with, endorsed by, or a reproduction of any company's private internal standards.

## Skill suite

| Skill | Responsibility |
| --- | --- |
| [`code-quality-and-architecture`](skills/code-quality-and-architecture/SKILL.md) | Umbrella router for broad, cross-cutting engineering work. |
| [`senior-engineering-workflow`](skills/senior-engineering-workflow/SKILL.md) | Scope work, assess risk, execute deliberately, verify, and hand off. |
| [`software-architecture`](skills/software-architecture/SKILL.md) | Design boundaries, contracts, data ownership, dependencies, and migrations. |
| [`implementation-quality`](skills/implementation-quality/SKILL.md) | Write cohesive code with safe values, resources, dependencies, and quality gates. |
| [`testing-strategy`](skills/testing-strategy/SKILL.md) | Build risk-based confidence across test levels and release stages. |
| [`production-readiness`](skills/production-readiness/SKILL.md) | Prepare secure, observable, resilient, and reversible releases. |
| [`performance-scalability`](skills/performance-scalability/SKILL.md) | Measure and improve latency, throughput, capacity, and resource use. |
| [`code-review`](skills/code-review/SKILL.md) | Produce evidence-backed, prioritized, actionable review findings. |
| [`git-version-control`](skills/git-version-control/SKILL.md) | Create safe branches, atomic commits, durable messages, pull requests, and release tags. |

## Why the suite is modular

The original broad skill grew beyond 1,000 lines and loaded unrelated guidance for focused tasks. The suite now uses two levels:

1. The umbrella skill routes broad requests and explains how to compose modules.
2. Each subskill is independently triggerable, installable, testable, and maintainable.

Use the narrowest skill that covers the task. Combine skills only when a change crosses responsibility boundaries.

```text
code-quality-and-architecture (umbrella)
├── senior-engineering-workflow
├── software-architecture
├── implementation-quality
├── testing-strategy
├── production-readiness
├── performance-scalability
├── code-review
└── git-version-control
```

Every skill follows the same package shape:

```text
skills/<skill-name>/
├── SKILL.md
└── agents/
    └── openai.yaml
```

- `SKILL.md` defines triggering and working instructions.
- `agents/openai.yaml` defines Codex-facing display metadata.
- Optional `references/`, `scripts/`, and `assets/` directories can be added without coupling unrelated skills.

## Engineering principles

The suite emphasizes practices expected from experienced engineers working on consequential systems:

- start with user outcomes, constraints, and measurable success;
- inspect the existing system before proposing a pattern;
- match process rigor to blast radius, uncertainty, and reversibility;
- prefer simple designs with explicit ownership and contracts;
- preserve compatibility through staged, observable migrations;
- design for failure, safe rollout, rollback, and operations;
- measure performance before optimizing;
- test risks and behavior rather than chasing coverage numbers;
- review with concrete evidence and calibrated severity;
- distinguish verified facts, assumptions, and residual risk.

## Install

### Install the complete suite in Codex

```powershell
git clone https://github.com/nickyui99/Ai-Skills-for-Coding-Agent.git
New-Item -ItemType Directory -Force "$env:USERPROFILE\.codex\skills" | Out-Null
Copy-Item -Recurse `
  ".\Ai-Skills-for-Coding-Agent\skills\*" `
  "$env:USERPROFILE\.codex\skills\"
```

On macOS or Linux:

```bash
git clone https://github.com/nickyui99/Ai-Skills-for-Coding-Agent.git
mkdir -p ~/.codex/skills
cp -R ./Ai-Skills-for-Coding-Agent/skills/* ~/.codex/skills/
```

Restart Codex after installation so the skills are discovered.

### Install selected skills

Copy only the folders you need. For example, install architecture and review:

```powershell
$repository = ".\Ai-Skills-for-Coding-Agent\skills"
$destination = "$env:USERPROFILE\.codex\skills"
New-Item -ItemType Directory -Force $destination | Out-Null
Copy-Item -Recurse "$repository\software-architecture" $destination
Copy-Item -Recurse "$repository\code-review" $destination
```

When installing the umbrella skill, install the subskills you expect it to route to. The umbrella references them by name but does not duplicate their instructions.

### Other coding agents

Agents that support folder-based Markdown skills can use the same directories. Copy the selected folders into the agent's configured skills location and consult that agent's documentation for discovery rules.

## Use

Invoke a focused skill:

```text
Use $testing-strategy to design coverage for this payment migration.
Use $git-version-control to split this diff into atomic commits and draft the messages.
```

Compose related skills explicitly:

```text
Use $software-architecture and $production-readiness to review this event-driven design and rollout plan.
```

Use the umbrella for broad work:

```text
Use $code-quality-and-architecture to refactor this service, preserve compatibility, add tests, and prepare a safe rollout.
```

## Example project

[`examples/task-tracker`](examples/task-tracker/README.md) is a dependency-free
Python CLI built with the modular skill suite. It demonstrates domain
invariants, explicit persistence boundaries, deterministic dependencies, atomic
JSON writes, risk-based tests, and a complete CLI smoke-test path.

## Contribute

See [CONTRIBUTING.md](CONTRIBUTING.md) for module-boundary rules, authoring conventions, Conventional Commits, and validation steps.
