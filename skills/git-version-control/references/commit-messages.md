# Commit Message Practice

## Choose the Local Convention

Before drafting a message:

1. Read repository contribution rules and commit templates.
2. Check hooks and release automation for machine-readable requirements.
3. Inspect recent accepted commits for capitalization, punctuation, scopes, issue references, and body style.
4. Follow that convention consistently.

Do not introduce Conventional Commits into a repository merely because they are popular. Adopt them when maintainers or automation use the convention.

## Write the Summary

Make the first line:

- imperative: describe what the commit does when applied;
- specific: name the affected behavior or component;
- concise enough to scan in logs and review tools;
- understandable without opening the diff.

The Git project recommends a roughly 50-character soft limit for its own submissions, but this is not a universal standard. Follow the repository's documented limit.

Good summaries:

```text
Preserve task completion timestamps
auth: Reject expired refresh tokens
docs: Explain selective skill installation
```

Weak summaries:

```text
Fix bug
Updates
Change files
WIP
Final changes
```

## Add a Useful Body

Separate the body from the summary with a blank line. Include only context that helps future maintainers:

- what behavior changed;
- why the change is necessary;
- user or operational impact;
- the selected approach and meaningful alternatives;
- compatibility, migration, security, or rollout implications;
- measured performance evidence when performance is the claim.

Do not narrate every changed file. Preserve enough rationale that the commit remains useful if an external issue link disappears.

Example:

```text
Reject expired refresh tokens

Validate the token expiry before rotating credentials so an expired
session cannot receive a new access token. Keep the existing response
shape to avoid breaking API clients.

Refs: #482
```

## Use Conventional Commits Conditionally

When the repository adopts Conventional Commits 1.0.0, use:

```text
<type>[optional scope][optional !]: <description>

[optional body]

[optional footer trailers]
```

Core release signals are:

- `fix` for a backwards-compatible bug fix, normally a SemVer PATCH;
- `feat` for a backwards-compatible feature, normally a SemVer MINOR;
- `!` or a `BREAKING CHANGE:` footer for an incompatible change, normally a SemVer MAJOR.

Other types such as `docs`, `test`, `refactor`, `build`, `ci`, `perf`, `style`, `chore`, and `revert` are useful only when the project defines or accepts them. They do not automatically imply a SemVer increment.

Examples:

```text
fix(parser): Preserve escaped delimiters
feat(cli): Add JSON output
refactor(storage)!: Remove legacy record adapter
```

Split a commit when it contains unrelated changes that need different types. Do not select a type solely to trigger a desired release.

## Use References and Trailers Deliberately

- Put issue-closing language in the pull-request description when the merged pull request—not every individual commit—should close the issue.
- Use a non-closing reference such as `Refs: #482` when association is useful but closure is not intended.
- Add `Signed-off-by` only when the project defines the sign-off's legal or process meaning. A sign-off is not a cryptographic signature.
- Add co-author, review, provenance, and backport trailers according to repository policy and with accurate identities.

## Repair Messages Safely

- Amend the latest commit only when it is private or the coordinated workflow explicitly allows rewriting it.
- Use interactive rebase with `reword` for older private commits.
- Use fixup commits and autosquash to retain review progress before cleaning private history.
- Do not rewrite shared history merely to improve wording; preserve it or coordinate with every affected collaborator.

## Official Sources

- [Git: Submitting Patches](https://git-scm.com/docs/SubmittingPatches)
- [Git: git-commit](https://git-scm.com/docs/git-commit)
- [Conventional Commits 1.0.0](https://www.conventionalcommits.org/en/v1.0.0/)
- [Google: Good CL Descriptions](https://google.github.io/eng-practices/review/developer/cl-descriptions.html)
- [GitHub: Linking a pull request to an issue](https://docs.github.com/en/issues/tracking-your-work-with-issues/using-issues/linking-a-pull-request-to-an-issue)
- [GitHub: About commit signature verification](https://docs.github.com/en/authentication/managing-commit-signature-verification/about-commit-signature-verification)
