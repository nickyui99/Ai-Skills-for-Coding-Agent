# Versioning and Release Tags

## Define the Compatibility Surface

Semantic Versioning applies to a declared public API. Identify what consumers depend on before classifying a change. Depending on the project, that surface can include:

- exported functions, types, endpoints, and protocols;
- CLI commands, flags, documented output, and exit codes;
- configuration keys and environment variables;
- schemas, events, stored formats, and serialized data;
- skill names, triggers, instructions, and promised behavior.

Document the surface when it is ambiguous. Without one, version selection becomes guesswork.

## Select the Version

For `MAJOR.MINOR.PATCH`:

- increment MAJOR for incompatible changes;
- increment MINOR for backwards-compatible functionality or a public deprecation;
- increment PATCH for backwards-compatible fixes;
- reset lower components to zero after a higher component increments;
- use prerelease identifiers for unstable candidates and build metadata for build information.

Versions below `1.0.0` communicate initial development under SemVer, but users still need clear compatibility expectations. A leading `v` in a Git tag such as `v1.4.2` is a repository convention, not part of the semantic version itself.

If the repository uses Conventional Commits, `fix` normally signals PATCH, `feat` normally signals MINOR, and a breaking-change marker normally signals MAJOR. Repository release policy still decides the actual version.

## Prepare and Publish a Release Tag

1. Confirm release scope, version policy, changelog requirements, and whether the repository prefixes tags with `v`.
2. Fetch the relevant remote state.
3. Confirm required tests, builds, reviews, and release automation succeeded.
4. Resolve the exact merged commit to release.
5. Confirm that neither the local nor remote tag already exists.
6. Create an annotated tag with a concise release message.
7. Cryptographically sign the tag when repository policy requires it.
8. Inspect the tag object and its peeled commit.
9. Push the exact tag, not every local tag.
10. Verify the remote tag resolves to the intended commit before reporting success.

Typical commands, adjusted for repository policy:

```bash
git tag -a v1.4.2 <release-commit> -m "Release v1.4.2"
git show --no-patch --decorate v1.4.2
git push origin v1.4.2
git ls-remote --tags origin refs/tags/v1.4.2 refs/tags/v1.4.2^{}
```

Avoid `git push --tags` when publishing one release because it can expose unrelated local tags.

## Preserve Published Releases

Semantic Versioning requires released contents to remain immutable. Therefore:

- do not silently move, replace, or reuse a published version tag;
- correct a released artifact by publishing a new version;
- delete or replace a remote release tag only with explicit authorization, coordinated recovery, and clear communication;
- distinguish the Git tag from an optional GitHub Release and its attached artifacts.

## Choose Tag Type and Verification

- Prefer annotated tags for releases because they store tagger, date, message, and optional signature.
- Use lightweight tags only for temporary or private markers when repository policy permits.
- Treat a cryptographic commit or tag signature separately from a `Signed-off-by` trailer.
- Verify the signature when provenance is part of the release contract.

## Official Sources

- [Semantic Versioning 2.0.0](https://semver.org/)
- [Git: Tagging](https://git-scm.com/book/en/v2/Git-Basics-Tagging)
- [Git: git-tag](https://git-scm.com/docs/git-tag)
- [GitHub: About commit signature verification](https://docs.github.com/en/authentication/managing-commit-signature-verification/about-commit-signature-verification)
