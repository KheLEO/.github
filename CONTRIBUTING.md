# Contributing to KheLEO

Read the [Code of Conduct](CODE_OF_CONDUCT.md), [AI Usage Policy](AI_USAGE_POLICY.md), [Security Policy](SECURITY.md) and target repository README first. Confirm its license terms; a public repository alone does not grant an open-source license.

## Branching and commits

Use strict Git Flow through pull requests: `main` is the stable, protected target; never push application changes directly to it. Use `feat/<issue>-<summary>`, `fix/<issue>-<summary>`, `docs/<summary>` or `chore/<summary>` branches. If a repository maintains `develop`, target it for integration and let maintainers promote reviewed releases to `main`; otherwise target `main`. The owner's branch protection setup must enforce this policy.

Use Conventional Commits, for example `feat(matchmaking): balance complementary roles`, `fix(auth): reject revoked sessions`, `audit(security): verify signature handling`, or `docs(setup): clarify Redis requirements`. Keep changes scoped; discuss architectural changes through the [RFC process](GOVERNANCE.md).

## Engineering requirements

- Support a **360px viewport** and low-end Android. Use cursor pagination, bounded lists, slim payloads and explicit loading/error states. Measure relevant browser/device paths.
- Keep raw camera video on-device. Never upload raw video, identity proofs, biometric samples or tokens into issues, tests or logs. Pose submission must follow the reviewed aggregate/signature contract.
- Mutations must be idempotent: retries must not duplicate registrations, rewards, telemetry effects or financial operations. Preserve operation keys across retries.
- TypeScript must be strict with no explicit or inferred `any`. Validate external input, handle errors explicitly, and audit authorization and data minimization.
- Use **pnpm** for JavaScript/TypeScript and **uv** for Python. Follow each repository's pinned runtime and lockfile. Flutter and Go use their native toolchains.
- Run all required CI checks before review: `build`, `typecheck` and `test:e2e` where provided, plus repository-specific lint, unit and integration checks. Use `pnpm build`, `pnpm typecheck`, `pnpm test:e2e` only where those scripts exist. Backend currently provides `pnpm build` and `pnpm test`; do not claim nonexistent scripts passed. Document missing coverage and the actual commands/results.

## Pull requests

Find a `good first issue` or discuss scope before large work. Fork, branch, implement, verify and complete the PR template. Explain the cause, behavior change and evidence. Use synthetic data and redact logs. Disclose AI assistance and manually audit every submitted line. Security-critical changes require the additional human review in [AI_USAGE_POLICY.md](AI_USAGE_POLICY.md). A maintainer approval and passing required checks are necessary before merge.

For this documentation repository run `uv run --with PyYAML==6.0.3 python scripts/validate.py` and `git diff --check`; application build/E2E checks do not apply.
