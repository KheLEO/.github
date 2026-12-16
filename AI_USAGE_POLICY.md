# AI usage policy

AI coding assistants, including Copilot, Gemini and Claude, are permitted for scaffolding, tests, documentation and implementation under contributor accountability.

1. **Disclose assistance.** In every PR, name the tools and the affected files or work. State “None” when no AI assistance was used. Do not expose private prompts, credentials or user data.
2. **Own every line.** Understand and manually audit every line you submit, including generated tests and dependencies. Verify behavior against the actual repository contracts, package registries, licenses and documentation. Passing generated tests alone is insufficient.
3. **Require human verification for sensitive paths.** Auth/JWT guards, government-ID one-way hashing, HMAC drill signatures, GTI formula weights, IoT safety thresholds and database migrations require strict line-by-line human verification by the author and an independent qualified maintainer. Verify dependency existence and provenance; hallucinated dependencies are unacceptable.

Never send raw athlete video, government-ID evidence, biometric data, secrets or private source to an external model without explicit authorization and appropriate data controls. AI must not approve its own work or replace a human safety decision. Record security reviewer identity and verification evidence in the PR without publishing sensitive data. Maintainers may request changes or reject code that cannot be explained or verified.
