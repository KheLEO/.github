# Security policy

## Report privately

Do **not** open a public issue, discussion or pull request describing a vulnerability. On the affected public repository use **Security → Advisories → Report a vulnerability** (GitHub Private Vulnerability Reporting). For example: [backend private reporting](https://github.com/KheLEO/kheleo-core-backend/security/advisories/new) or [web private reporting](https://github.com/KheLEO/kheleo-web-dashboards/security/advisories/new).

If the button is unavailable, the repository is private, or the reporting flow fails, email the founding maintainer at **m25.rishav.raj@msot-hiet.org** with subject `KheLEO private security report`. Request an agreed secure transfer method before sending identity evidence or biometric data. Never publish a report to obtain attention.

Provide the affected repository/revision, impact, minimal synthetic reproduction, prerequisites and suggested mitigation. Do not include live tokens, raw government IDs or athlete recordings. Test only systems/data you are authorized to access; stop when sufficient evidence is collected.

## High-sensitivity scope

- Government-ID one-way hashing, identity binding and protection against enumeration.
- HMAC-SHA256 drill signatures, replay resistance and server-only signing keys.
- Supabase integrations where deployed, JWT auth guards, session/refresh revocation and role authorization. Validate the current repository contract rather than assuming the identity provider.
- IoT biometric safety telemetry webhooks, signatures, thresholds, provenance and match-pause authorization.
- GTI integrity, private scouting data, database migrations and access controls.

## Response targets

Maintainers target acknowledgement within **48 hours** of receipt. These are operating targets, not a staffed support guarantee. Initial triage determines severity and scope; targets below run from confirmed triage.

| Severity | Initial mitigation target | Remediation plan target |
| --- | --- | --- |
| Critical: identity compromise, remote code execution, safety bypass | 24 hours | 72 hours |
| High: privilege escalation, sensitive data exposure | 72 hours | 7 days |
| Medium: constrained impact | 14 days | 30 days |
| Low: limited hardening | Next planned release | 90 days |

Maintainers coordinate a fix, regression evidence, affected versions and disclosure date with the reporter. If a target cannot be met, communicate the reason, interim mitigation and revised date privately. Only the latest maintained default branch is covered until version-specific support is published. Do not assume deployed instances have been updated.
