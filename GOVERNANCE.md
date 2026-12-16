# Governance

KheLEO is maintained by Rishav Raj, Rewas Khatri and Divyansh Gupta, Hi-Tech Institute of Engineering & Technology, Ghaziabad, India. Named project roles do not automatically grant GitHub access.

| Role | Responsibility |
| --- | --- |
| Owners | Organization security, billing, access, team membership and final escalation |
| Core Maintainers | Technical direction, reviews, releases, RFC decisions and conduct enforcement |
| Triagers | Reproduce reports, label issues and help scope onboarding tasks; no implied merge authority |
| Contributors | Propose changes, explain implementation and provide verification evidence |

## Reviews and releases

Every PR requires at least **one independent maintainer approval**, passing required checks and resolved review conversations. Authors cannot approve their own changes. Sensitive changes also require independent line-by-line human verification under [AI_USAGE_POLICY.md](AI_USAGE_POLICY.md). Request fresh review after material changes. Owners configure branch rules to enforce these requirements; this document alone does not enforce them. Releases are maintainer-approved, versioned and accompanied by migration/security notes where applicable. An emergency security fix uses private coordination and retrospective review without exposing exploit details.

## RFC process

For major architectural changes, GTI formulas/weights, identity contracts or safety semantics, open a `RFC: <title>` Discussion before implementation. Include the problem, alternatives, API/data changes, fairness/privacy/safety impact, compatibility/migrations, evaluation evidence, rollout and rollback. Keep public examples synthetic.

Allow at least **7 calendar days** for feedback. A core maintainer records accepted, rejected or deferred, the rationale, responsible implementer and unresolved risks. Seek consensus; unresolved technical disputes escalate to owners, who record a decision and any dissent. An RFC does not bypass code review or authorize production deployment. Keep a link from implementation PRs to the decision.

## Access and conflicts

Owners appoint maintainers/triagers based on sustained contribution and review access periodically. Grant repository access explicitly by team and need. Reviewers disclose conflicts; another uninvolved maintainer handles appeals and reports concerning a maintainer. Conduct enforcement follows [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md).
