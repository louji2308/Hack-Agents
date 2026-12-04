# Documentation

Start with the [project overview](../README.md), then choose a guide:

| Guide | Purpose |
|---|---|
| [Getting started](getting-started.md) | Offline checks, prerequisites, personal deployment, first attended run |
| [Architecture](architecture.md) | Components, specialist roster, funnel, and artifact contracts |
| [Operations](operations.md) | Budgets, approvals, reconnecting, staged runs, exports, and known limitations |
| [Security model](security-model.md) | Trust boundaries, credential handling, and limits of the controls |
| [Design decisions](decisions.md) | A short map of important decisions and their original identifiers |
| [Build report](build-report.md) | Historical implementation mapping, adaptations, reviews, and operations log |
| [Original build specification](spec/build-file.md) | Source of truth for tagged prompts and protocol blocks |
| [Builder prompts](spec/builder-prompts.md) | Original build instructions and input-preparation workflow |
| [QNX case study](../case-studies/qnx-global-hackathon/README.md) | Recorded findings, finalists, and evidence from the example event |

## Document conventions

Commands run from the repository root unless stated otherwise. `BUILD_REPORT D2` and similar comments refer to decision IDs in [the build report](build-report.md).

The specification and exported evidence retain historical names and sandbox paths. A path such as `/workspace/state/claims.jsonl` is a **remote session path**, not a missing local directory.

## Layout migration

| Previous location | Current location |
|---|---|
| `level6-hackathon-grandmaster-build-file.md` | `docs/spec/build-file.md` |
| `builder-prompts.md` | `docs/spec/builder-prompts.md` |
| `BUILD_REPORT.md` | `docs/build-report.md` |
| `inputs/qnx-global-hackathon/hackathon_brief.md` | `case-studies/qnx-global-hackathon/brief.md` |
| `inputs/qnx-global-hackathon/winner_benchmarks.md` | `case-studies/qnx-global-hackathon/benchmarks.md` |
| `inputs/qnx-global-hackathon/candidates/` | `case-studies/qnx-global-hackathon/candidates/` |
| `inputs/qnx-global-hackathon/prior-run-1/` | `case-studies/qnx-global-hackathon/evidence/prior-run-1/` |
| `inputs/qnx-global-hackathon/session-a/` | `case-studies/qnx-global-hackathon/evidence/session-a/` |
| `results/qnx-global-hackathon/README.md` | `case-studies/qnx-global-hackathon/README.md` |
| `results/qnx-global-hackathon/finalist-*.md` | `case-studies/qnx-global-hackathon/finalists/finalist-*.md` |

Archived manifests and sandbox records are preserved rather than rewritten to pretend they used the new repository layout.
