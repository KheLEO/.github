<div align="center">

<!-- Add the official emblem here when assets/kheleo-logo.png is supplied: -->

<img src="https://raw.githubusercontent.com/KheLEO/.github/main/assets/d7579144-c13d-42a1-b79f-763067d03c4a (1).png" alt="KheLEO Golden Lion" width="160" />


# KheLEO

**Decentralized Athletic Talent Discovery, On-Device Edge-AI Biomechanics, and Real-Time IoT Injury Prevention for Grassroots Sports.**

![Focus: Grassroots sports](https://img.shields.io/badge/Focus-Grassroots_sports-C99725)
![Designed for: Low-end Android and rural India](https://img.shields.io/badge/Designed_for-Low--end_Android_%26_rural_India-285943)
![Stack: NestJS, Next.js, PostGIS, Edge-AI, IoT](https://img.shields.io/badge/Stack-NestJS_·_Next.js_·_PostGIS_·_Edge--AI_·_IoT-253B56)
[![Contributions welcome](https://img.shields.io/badge/Contributions-Welcome-285943)](../CONTRIBUTING.md)

</div>

## Talent deserves a fair playing field

We are building an Edge-AI and IoT platform for athlete discovery, injury prevention, and fair tournament matchmaking, with grassroots access as a design priority.

- **Invisible rural talent → discoverable performance.** Grassroots Talent Index (GTI) leaderboards and scout alerts help surface athletes beyond established academies.
- **Preventable injuries → timely safety signals.** On-device pose feedback and live wearable match-pause alerts support athletes and organizers. Software signals support human decisions; they do not establish medical clearance.
- **Sandbagging → fair entry.** Government-ID-bound sports passports and skill ceilings help keep experienced athletes out of lower-skill brackets without publishing raw identity evidence.
- **Solo player drop-off → complementary teams.** Role-aware free-agent matchmaking connects available players to balanced rosters.

## Ecosystem

| Repository | Primary stack | Status | Responsibility |
| --- | --- | --- | --- |
| [kheleo-core-backend](https://github.com/KheLEO/kheleo-core-backend) | NestJS, PostgreSQL/PostGIS, Redis/BullMQ, Socket.IO | Active | Identity, GTI, fair entry, matchmaking, telemetry and authorization |
| [kheleo-web-dashboards](https://github.com/KheLEO/kheleo-web-dashboards) | Next.js App Router, Tailwind CSS, MediaPipe Pose, Web Bluetooth | Active | Athlete, organizer, scout and policy dashboards; browser pose analysis |
| `kheleo-mobile-app` | Flutter, TensorFlow Lite | Planned | Android-first athlete experience and on-device inference |
| `kheleo-iot-telemetry` | Go / FastAPI | Planned | Dedicated wearable ingestion and safety-event processing |
| `kheleo-ai-models` | PyTorch / TensorFlow | Planned | Biomechanical pose models and drill reference research |

The three planned repositories are currently private and are listed as roadmap context. Active means development is underway; deployment, device performance and safety validation remain release-specific. Repository license availability is tracked in [the owner checklist](../OWNER_CHECKLIST.md).

## System architecture

```mermaid
flowchart TB
  Athlete["Athletes"] --> Web["Web Edge-AI · local pose inference"]
  Athlete --> Mobile["Mobile Edge-AI · planned"]
  Athlete --> Wearable["Smartwatches / BLE sensors"]
  Web -->|"Validated aggregates · no raw video"| API["kheleo-core-backend · NestJS"]
  Mobile -.->|"Planned aggregate submission"| API
  Wearable -->|"Web Bluetooth gateway · signed telemetry"| API
  API <--> DB[("PostgreSQL / PostGIS")]
  API <--> Queue["Redis / BullMQ"]
  API <--> Socket["Authenticated WebSockets"]
  Socket --> Organizer["Organizers · Match-Pause Command Center"]
  API --> Scout["Scouts · GTI leaderboards and alerts"]
  API --> Policy["Policy makers · aggregated gender-equity heatmaps"]
```

## Contribute

1. Find a scoped [good first issue](https://github.com/search?q=org%3AKheLEO+is%3Aissue+is%3Aopen+label%3A%22good+first+issue%22&type=issues), or ask for a task in [Discussions](https://github.com/KheLEO/.github/discussions).
2. Read [Contributing](../CONTRIBUTING.md), the target repository's setup instructions and its license terms before starting.
3. Fork and create a `feat/`, `fix/`, `docs/` or `chore/` branch under the [Git Flow policy](../CONTRIBUTING.md#branching-and-commits).
4. Submit a linked pull request, disclose AI assistance, and pass the repository's CI checks before requesting review.

Read our [Code of Conduct](../CODE_OF_CONDUCT.md), [Security Policy](../SECURITY.md), [AI Usage Policy](../AI_USAGE_POLICY.md), [Support guide](../SUPPORT.md) and [Governance](../GOVERNANCE.md).

## Founding engineering team

**Rishav Raj · Rewas Khatri · Divyansh Gupta**

Hi-Tech Institute of Engineering & Technology, Ghaziabad, Uttar Pradesh, India.

[Community discussions](https://github.com/KheLEO/.github/discussions) · [Maintainer contact](https://github.com/rishav-raj-genx) · [Scout and partnership inquiries](mailto:m25.rishav.raj@msot-hiet.org)
