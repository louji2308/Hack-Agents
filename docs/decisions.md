# Design decisions

This is a reading guide to the original decision log, not a replacement specification. Original D/B/X identifiers are preserved in [the build report](build-report.md); the build file also has a separate Appendix D.

| Decision IDs | Choice | Reason |
|---|---|---|
| D1 | Keep the lead body equal to the Part 12.3 block | Prevent drift between specification and extracted prompts |
| D2, B1, B10 | Server bash policy plus local approval rules, including on the lead | Reduce accidental publication, credential copying, and out-of-scope actions |
| D8, X8, B14 | Audit thread histories locally; return paths, hosts, counts, and scope notes | Avoid copying full logs into the agent context |
| B2, D16 | Evidence Auditor fetches sources without discovery search; lead web tools are off | Separate verification from discovery and reduce privileged exposure |
| B3, D18 | Bundle schema contracts in writing seats' skills | Validate generated artifacts where they are produced |
| B4, B16 | Keep keys local; limit scored attempts and warn on reuse | Avoid exposing held-out answers through shared storage or repeated queries |
| B6 | Require provenance fields in schema artifacts | Make authorship, stage, and timestamp auditable |
| B7, D20 | Restrict evaluator context; use a fresh Cold Reader thread per persona | Reduce anchoring and correlated judgments |
| B9 | Use higher effort for lead, judge, and integration roles | Allocate reasoning depth to orchestration and evaluation |
| B11, B19 | Handle early stops, transient errors, and open workflows deliberately | Avoid treating an idle lead as completed background work |
| B17 | Penalize incomplete and tied rankings fairly | Stop partial rankings from outperforming meaningful predictions |
| B18 | Escape hidden characters and retain review edits across retries | Make persistent lesson approval explicit and recoverable |
| X1–X4, X12 | Adapt deployment syntax and mount paths to platform behavior | Keep source intent while recording implementation differences |

## Repository organization — 2026-12-04

- Use **Hack-Agents** as the public identity; retain original terminology in protected source material.
- Separate reusable runtime definitions from human documentation and event-specific case studies.
- Keep the original specification byte-for-byte when moving it to `docs/spec/build-file.md`.
- Preserve exported evidence, manifests, timestamps, and remote sandbox paths.
- Keep account lockfiles as deployment history; use ignored local lockfiles for new users.
- Run configuration/specification validation and fake-SDK tests in CI without credentials or paid APIs.
- Use MIT for project-owned software and documentation; do not claim rights over external sources.

## Deferred rather than silently fixed

The routing mismatch involving `red-team`, shared-state concurrency, API drift, and incomplete full-funnel validation remain explicit [operational limitations](operations.md#known-limitations). This cleanup does not change agent behavior to hide those issues.
