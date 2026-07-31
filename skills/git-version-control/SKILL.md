---
name: git-version-control
description: Create safe, reviewable, and durable Git and GitHub history through intentional branching, staging, atomic commits, clear commit messages, pull requests, merge strategy, semantic versions, and release tags. Use when inspecting repository state, preparing or splitting commits, drafting commit messages, amending or rebasing history, pushing branches, opening pull requests, selecting merge methods, or creating version tags and releases.
---

# Git Version Control

Create history that a teammate can understand, review, test, revert, and release safely.

## Follow Repository Policy First

1. Read `CONTRIBUTING`, pull-request templates, commit templates, hooks, CI configuration, release documentation, and nearby `AGENTS.md` files.
2. Inspect recent history with `git log` to learn the repository's actual message and merge conventions.
3. Use Conventional Commits only when the repository adopts them or the user requests them.
4. Respect protected branches, required checks, signing rules, code owners, and allowed merge methods.

Repository policy overrides generic preferences.

## Establish Scope and Safety

Before changing Git state:

1. Inspect the current branch, remotes, upstream, `git status`, staged diff, and unstaged diff.
2. Preserve unrelated user work. Do not stage, rewrite, discard, or hide it merely to make the requested change look clean.
3. Scan the proposed change for secrets, personal data, caches, build output, large binaries, and accidental debug artifacts.
4. Use a topic branch from the correct base when repository policy or the requested workflow requires one.
5. Resolve exact paths, commits, branches, and tags before mutating them.

Treat pushes, pull-request creation or merge, tag creation or push, and release publication as state-changing operations. Perform them only when the user explicitly requests them or clearly places them in the authorized workflow; otherwise provide a plan or draft.

Require explicit authorization before destructive resets, branch or tag deletion, force-pushing, or rewriting shared history.

## Build Coherent Commits

Make each commit one logical, self-contained change:

- Include the tests, documentation, schema updates, generated artifacts, and lockfile changes required by that change.
- Split mechanical refactors, formatting, dependency updates, and behavior changes when each can stand and be reviewed independently.
- Keep intermediate commits buildable and testable when practical. Never knowingly create a broken intermediate state solely for a prettier history.
- Prefer a small review surface, but do not use a rigid line-count target. Cohesion matters more than size alone.
- Separate unrelated work even when it happens to touch the same file.

If a diff cannot be split safely, keep it together and explain why.

## Stage Intentionally

1. Stage explicit paths or use patch staging for mixed files.
2. Use whole-tree staging only after confirming the entire worktree belongs to the commit.
3. Review `git diff --cached --check`, the complete staged diff, and the short status before committing.
4. Verify deletions, renames, file modes, generated outputs, manifests, and lockfiles deliberately.
5. Unstage unwanted content without discarding the underlying work.

Never infer that every modified or untracked file belongs to the user's request.

## Write Durable Commit Messages

Read [Commit Message Practice](references/commit-messages.md) when drafting, reviewing, or repairing messages.

- Follow the repository's local format first.
- Write a specific, imperative summary that states the outcome.
- Add a blank line and body when the reason, user impact, constraints, tradeoffs, migration, or non-obvious implementation choices need explanation.
- Explain what changed and why; do not merely narrate filenames or restate the diff.
- Avoid messages such as `fix`, `updates`, `misc changes`, `WIP`, or `final`.
- Add issue references, sign-offs, and other trailers only when their meaning is understood and the repository expects them.

## Validate and Commit

1. Run the repository's relevant formatters, linters, type checks, tests, builds, and secret checks.
2. Do not bypass hooks with `--no-verify` unless the user explicitly authorizes it and the reason is documented.
3. Re-review the staged diff after any tool that may modify files.
4. Commit only the verified staged snapshot.
5. Inspect the resulting commit with `git show --stat` and confirm the remaining worktree state.

Report checks exactly as run. Never claim a check passed when it was skipped, unavailable, or failed.

## Maintain History Safely

- Amend, reorder, squash, or rebase only private, unpublished history unless all collaborators explicitly coordinate the rewrite.
- Use fixup commits and autosquash for private review cleanup when the repository supports that workflow.
- Do not rebase or amend shared commits merely to improve wording.
- Revert a bad shared commit when preserving public history is safer than rewriting it.
- Use force-with-lease only when rewriting the remote branch is authorized and the expected remote state has been verified.
- After conflict resolution, inspect the resolved diff, rerun relevant checks, and review the entire rewritten commit range.

## Push and Open a Pull Request

1. Push the intended topic branch and set its upstream explicitly when needed.
2. Open a draft pull request when early feedback is useful; mark it ready only when its contract is satisfied.
3. Explain the change, motivation, impact, validation, risk, rollout, and rollback in proportion to complexity.
4. Use closing keywords only when merging into the default branch should close the linked issue; otherwise use a non-closing reference.
5. Review the complete pull-request diff and required checks, not only the latest commit.
6. Do not claim the branch is published, the pull request exists, or checks pass until the remote confirms it.

## Choose a Merge Strategy

Follow repository policy:

- Use a merge commit when branch topology or a sequence of meaningful commits should remain visible.
- Squash when the pull request represents one logical change but contains review fixups or noisy local history.
- Rebase when linear history is required and every resulting commit remains coherent.

Remember that squash and rebase create new commit identities. Satisfy required reviews, checks, and branch protections before merging.

## Version and Tag Releases

Read [Versioning and Release Tags](references/versioning-and-tags.md) before recommending a version or creating a release tag.

- Define the project's public compatibility surface before classifying a change.
- Tag the exact tested, reviewed, merged release commit.
- Prefer annotated tags for releases and sign them when repository policy requires verification.
- Push the exact intended tag and verify the remote target.
- Never silently move or reuse a published release tag. Publish a new version for corrected contents.

## Report Precisely

Conclude with:

- branch and commit or tag identifiers;
- files or logical changes included;
- checks run and their results;
- remote actions actually completed;
- remaining unrelated work, risks, or follow-ups.

Do not imply that local commits, remote pushes, pull requests, merges, tags, and releases are the same operation.

## Research Basis

This workflow is grounded in the official [Git commit documentation](https://git-scm.com/docs/git-commit), [Git patch-submission guidance](https://git-scm.com/docs/SubmittingPatches), [Git history-rewrite guidance](https://git-scm.com/book/en/v2/Git-Branching-Rebasing.html), [Git tagging guidance](https://git-scm.com/book/en/v2/Git-Basics-Tagging), [GitHub protected-branch documentation](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-protected-branches/about-protected-branches), [GitHub pull-request merge documentation](https://docs.github.com/en/pull-requests/reference/pull-request-merges), [Conventional Commits 1.0.0](https://www.conventionalcommits.org/en/v1.0.0/), [Semantic Versioning 2.0.0](https://semver.org/), and [Google's engineering practices](https://google.github.io/eng-practices/review/developer/small-cls.html).
