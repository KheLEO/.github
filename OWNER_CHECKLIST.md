# Owner configuration and audit

Audit date: 2026-12-16. This records organization infrastructure work, not an application security certification or production-readiness audit.

## Repository visibility

| Repository | Visibility at audit | Change |
| --- | --- | --- |
| `.github` | Newly created public | Public profile and community defaults |
| `kheleo-core-backend` | Public | Preserved |
| `kheleo-web-dashboards` | Public | Preserved |
| `kheleo-mobile-app` | Private | Preserved |
| `kheleo-iot-telemetry` | Private | Preserved |
| `kheleo-ai-models` | Private | Preserved |

## Infrastructure delivered

- Public organization profile, repository directory, Mermaid architecture, onboarding and founder credits.
- Contributor Covenant v2.1, contribution, governance, security, support and AI usage policies.
- YAML issue forms, private-report/support routing, PR checklist and inactive funding placeholders.
- `Community files / validate` automation validates YAML, issue-form fields and local Markdown links on pushes and PRs. It uses read-only permissions and commit-pinned actions. Application workflows are not inherited from this repository.
- Organization name, description, location, project flags and default member permission (`read`) configured.
- Four closed functional teams created; no users invited and no repository permissions granted implicitly.
- Backend/frontend descriptions and topics standardized; ten shared labels applied to all six repositories so inherited forms have their target labels.
- Community Discussions and private vulnerability reporting enabled for the public repositories.

## Required owner follow-up

- [ ] **Choose licenses explicitly.** Neither public application repository has a root `LICENSE` or `LICENSE.*` file, and GitHub's license endpoint returns 404 for both. No license was added or overwritten. Confirm rights with all founders before selecting licenses, including for `.github`. GitHub does not inherit licenses. Until licensed, public visibility alone is not an open-source reuse grant.
- [ ] **Supply the approved Golden Lion emblem** at `assets/kheleo-logo.png` and uncomment the 160px hero image. It was unavailable in the local workspace; see [assets/README.md](assets/README.md).
- [ ] **Set branch rules** on each repository's default branch: require PRs, at least one independent approval, dismissal of stale approvals, resolved conversations, passing required checks, and prevent force pushes/deletion. Confirm administrator bypass policy. This delivery documents the review policy; it does not change repository branch rules or disrupt existing release paths.
- [ ] **Select actual CI check contexts.** `.github`: `validate`; backend: `verify (22)` and `verify (24)`; frontend: `verify` (workflow names distinguish similarly named jobs). Confirm names against current successful runs before requiring them. Backend currently has no `typecheck` or `test:e2e` package script; its workflow runs TypeScript directly, the test suite, build, native-service smoke and container checks. Do not claim the named scripts exist.
- [ ] **Assign team members and repository access deliberately.** `core-maintainers`, `backend-engineers`, `web-engineers`, `ai-iot-engineers` currently have no new memberships or access assignments from this setup. Verify GitHub identities and grant the minimum appropriate role. Default `read` allows organization members to read private repositories; review whether stricter `none` is appropriate for future membership changes.
- [ ] **Confirm report ownership and contact coverage.** The public maintainer email used is `m25.rishav.raj@msot-hiet.org` from Rishav Raj's GitHub profile. Confirm it is monitored for the 48-hour acknowledgement target, and establish an independent private conduct-report channel for reports involving that maintainer. No email or external message was sent during setup.
- [ ] **Review Discussions categories**, moderation assignments and the RFC process; pin a welcome thread when a maintainer is ready. No discussion or issue announcement was posted by this setup.
- [ ] **Review inheritance in each repository.** Existing local community files override corresponding defaults; a local issue-template directory/config disables inherited issue forms. The two public application repositories had only workflows under `.github` at audit. Check private repositories for overrides before promising identical behavior.
- [ ] **Verify security reporting and review targets operationally.** Policies and enabled private reporting do not establish a staffed incident response service. Test the report button as an external reporter without submitting a dummy vulnerability.
- [ ] **Verify patent/research and device claims before publishing them.** No patent-pending or research-validation badge was added because no filing or evidence was supplied. The profile describes design goals and distinguishes planned work.
- [ ] **Enable sponsorship only after verification.** Funding entries are commented placeholders; confirm destination ownership before activating them.
- [ ] **Review org security controls** (owner recovery, 2FA, token/app access, Actions policy and secret handling) in organization settings. No membership enforcement or destructive security-setting change was made.

## Validation boundary

Local validation checks YAML syntax, required issue-form structure, duplicate field IDs, support configuration and relative Markdown links/anchors. Remote validation is recorded by the Actions run linked from the delivered commit. No application code changed or application tests were rerun for this documentation/metadata delivery. Physical device performance, clinical safety, production capacity and legal claims are outside this setup's evidence.
