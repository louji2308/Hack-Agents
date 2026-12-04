# Architecture

Hack-Agents separates proposing an idea from verifying its claims. The orchestrator routes work and enforces gates; specialists perform research, generation, evaluation, and practical tests.

## Components

| Directory / file | Responsibility |
|---|---|
| `agents/orchestrator.md` | Full protocol, budget/gate coordination, fixed specialist lists |
| `agents/orchestrator-mvp.md` | Reduced mode: Stages 0, 1, 4, and the Stage 7 tournament |
| `agents/seats/` | 16 specialist definitions; seats do not delegate |
| `skills/` | Seven protocol/reference packages mounted as agent skills |
| `client/run.py` | Upload inputs, start/follow sessions, approvals, custom-tool dispatch, reconnect, download |
| `client/score.py` | Local scoring against keys the agents cannot read |
| `client/apply_lessons.py` | Operator review before lessons are written to memory |
| `client/export_session.py` | Reconstruct written/edited files from session events |
| `client/seed_corpus.py` | Seed shared research memory while rejecting recognizable answer keys |
| `memory/` | Persistent corpus and lessons definitions |
| `schemas/` | Ten JSON Schema 2020-12 artifact contracts |
| `environment.yaml` | Cloud packages and restricted destination allowlist |

The deployment has one delegation level: the lead can call approved subagents and workflow agents, but seats have no `multiagent` block. The two lead configurations are alternatives, not two layers of delegation.

## Specialist seats

| Seat | Primary job |
|---|---|
| Bottleneck Mathematician | Generate from limiting resources and re-architecture |
| Paper-to-Proof Translator | Turn research mechanisms into buildable candidates |
| Mechanism Importer | Transfer mechanisms from other domains |
| Domain Insider | Ground ideas in practitioner workflows and stakes |
| Reverse Engineer | Teardown benchmarks, extract genomes, and expand the corpus |
| Prior-Art Hunter | Search for existing equivalents and measure candidate distance |
| Red Team Bench | Attack rules fit, assumptions, and gaming opportunities |
| Judge Simulator | Calibrated pairwise candidate ranking |
| 48-Hour Realist | Backward feasibility planning at the team's engineering tier |
| Glue Master | Execute small tests of the riskiest assumptions |
| Demo Engineer | Design an honest 90-second demonstration |
| Kill-Scope Commander | Protect the core and maintain the Not-Build List |
| Evidence Auditor | Verify claims and sources; flag untrusted material |
| Principal Engineer | Synthesize disagreeing expert lenses and integrate evidence |
| Meta-Reviewer | Evaluate calibration, decorrelation, certification, and lessons |
| Cold Reader | Test whether a fresh reader understands the result |

The MVP uses Evidence Auditor, Reverse Engineer, Prior-Art Hunter, Judge Simulator, Meta-Reviewer, and Cold Reader. It skips the rest of the full funnel; running it is not a full-system certification.

## Protocol stages

| Stage | Purpose |
|---|---|
| 0 | Intake, rules, constraints, and initial calibration |
| 1 | Benchmark teardown, corpus work, and evaluator certification |
| 2 | Arena selection; human Checkpoint A |
| 3 | Blind generation with separate information diets |
| 4 | Prior-art gauntlet and evidence audit |
| 5 | Mechanism, feasibility, and executable spikes |
| 6 | Strengthen receipts and candidate positioning |
| 7 | Tribunal and tournament |
| 8 | Evolution and hybrid refinement |
| 9 | Final dossier, demonstration, and defense; human Checkpoint B |
| 10 | Retrospective and proposed lessons |

This is a design map, not a statement that every stage has run successfully. The public QNX record stops after Stage 5.

## Data and state

```mermaid
flowchart LR
    A[Brief + benchmarks] --> B[Session uploads]
    B --> C[Shared workspace]
    D[Corpus + lessons stores] --> C
    C --> E[Claims, candidates, distance reports + spike results]
    E --> F[Validated evidence pack + dossier]
    G[Local private answer keys] --> H[Client scoring]
    H -->|Metrics only| C
    C --> I[Proposed lessons]
    I --> J[Local review queue]
    J -->|Human approval| D
```

Schemas cover Event, BenchmarkRecord, Genome, Candidate, Claim, MatchRecord, SeatScorecard, DistanceReport, SpikeResult, and gates. The same schema files are bundled in `skills/schemas/` so agents can validate session artifacts.

The remote sandbox uses `/workspace` for shared working state, `/mnt/session/uploads` for inputs, `/mnt/session/outputs` for deliverables, and `/mnt/memory` for mounted memory. Local event history and downloaded results live in ignored `client/runs/`.

## Specification integrity

The [build specification](spec/build-file.md) is kept intact. `tests/validate.py` compares protected blocks, agent frontmatter, schemas, model settings, and explicit adaptations against that source. [Design decisions](decisions.md) explain why some extracted configuration differs intentionally.
