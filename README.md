# KheLEO organization infrastructure

This public repository hosts the [organization profile](profile/README.md), community health defaults, governance, AI policy, and contribution templates for [KheLEO](https://github.com/KheLEO).

Start with [CONTRIBUTING.md](CONTRIBUTING.md), [SUPPORT.md](SUPPORT.md), or [SECURITY.md](SECURITY.md). Operational gaps and owner configuration are tracked in [OWNER_CHECKLIST.md](OWNER_CHECKLIST.md).

GitHub inherits supported community files only when a repository has no local override. Issue forms, PR templates and funding configuration live under `.github/`; organization profile content lives under `profile/`. Governance and AI policy are linked policies, not automatically enforced settings. Workflows, branch protections, team access and licenses are not inherited.

Validate this repository with `uv run --with PyYAML==6.0.3 python scripts/validate.py`. The `Community files` workflow runs the same validation on pushes and pull requests.
