# Hack-Agents

**Evidence-first hackathon ideation with a team of specialist AI agents.**

[![CI](https://github.com/louji2308/Hack-Agents/actions/workflows/ci.yml/badge.svg?branch=main)](https://github.com/louji2308/Hack-Agents/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![Python 3.11+](https://img.shields.io/badge/Python-3.11%2B-blue.svg)](docs/getting-started.md)

Hack-Agents turns an event brief and past-project benchmarks into researched, challenged, and testable project directions. Instead of asking one model for a list of ideas, it separates generation, prior-art research, evidence auditing, feasibility testing, and judging.

This is a personal engineering project built on **Claude Managed Agents**, originally named **Level-6 Hackathon Grandmaster**. The original name remains in the specification and agent prompts.

## Why this exists

A convincing pitch is not proof of novelty or feasibility. Hack-Agents makes those separate questions:

- **Does it already exist?** Compare each candidate against prior art.
- **Can this team build it?** Test the riskiest assumption with a small executable spike.
- **Is the evidence trustworthy?** Record sources, measurements, uncertainty, and dissent.
- **Does it fit this event?** Evaluate rules, judging criteria, scope, and the demo.

It does not guarantee originality, a finished product, or a hackathon win.

## How it works

```mermaid
flowchart TD
    A[Event brief + winner benchmarks] --> B[Orchestrator]
    B --> C[Intake, teardown + evaluator calibration]
    C --> D[Blind generation by specialist seats]
    D --> E[Prior-art search + evidence audit]
    E --> F[Feasibility gates + executable spikes]
    F --> G[Tribunal, tournament + refinement]
    G --> H[Evidence-backed dossier + runners-up]
    I[Claims, schemas, memory + budget controls] --- B
```

The full configuration contains **16 specialist seats**, **7 skills**, **10 JSON Schemas**, and separate full and six-seat MVP orchestrators. The protocol covers Stages 0–9 and a Stage 10 retrospective. See the [architecture](docs/architecture.md) for the roster and stage map.

## Try the offline checks

No API key, cloud deployment, or paid session is needed:

```sh
git clone https://github.com/louji2308/Hack-Agents.git
cd Hack-Agents
python -m pip install -r requirements-dev.txt
python tests/validate.py
python tests/test_client.py
```

Use Python 3.11 or newer, preferably in a virtual environment. The validator checks extracted prompts against the specification, configuration against vendored platform schemas, schema consistency, and client safety rules. Client tests use a fake SDK.

**Want to run the agents?** Follow [Getting started](docs/getting-started.md). Live execution requires Managed Agents access, your own deployment IDs, and a budget. The example configuration defaults to **15,000 US cents ($150)**; set an explicit smaller budget for an initial experiment. This is a spending limit, not a quoted run price.

## Case study: QNX Global Hackathon

The [QNX case study](case-studies/qnx-global-hackathon/README.md) documents a real run recorded on November 24, 2026:

| Recorded result | Outcome |
|---|---|
| Candidate pool | 21 candidates: 9 supplied and 12 generated |
| Shortlist | 4 finalist directions |
| Practical work | One Stage 5 spike per finalist |
| Recorded session spend | $20.95 + $65.50 = **$86.45**, excluding a separate $0.04 web probe |
| Stopping point | After Stage 5; Stages 6–9 did not run |

The finalists cover a hardened virtio-input driver, a timed CAN bus, a self-testing serial driver, and a TPM broker.

**Important limits:** the spikes ran in Linux/QEMU or host prototypes, not on QNX. The final dossiers were written outside the platform from recorded evidence. The recommendation is engineering judgment, not a completed tournament result. Some full logs remain local and are not included in a clone.

## Repository map

```text
.
├── agents/                 # Full/MVP orchestrators and specialist seat definitions
├── skills/                 # Reusable protocol, research, calibration, and dossier skills
├── client/                 # Python session runner, scoring, export, and lesson review
├── schemas/                # JSON Schema contracts; copies bundled in skills/schemas/
├── memory/                 # Corpus and lessons memory-store definitions
├── rubrics/                # Dossier grading rubric and session-excluded check draft
├── templates/              # Blank event brief and winner-benchmark templates
├── tests/                  # Offline checks and vendored platform schemas
├── docs/                   # Guides, architecture, decisions, and original build material
├── case-studies/            # Curated event inputs, finalists, and exported evidence
├── .github/                # CI and contribution templates
├── environment.yaml        # Managed Agents cloud environment and allowed hosts
└── config.example.env      # Documented local configuration variables
```

## Documentation

- [Documentation index](docs/README.md)
- [Getting started](docs/getting-started.md) · [Architecture](docs/architecture.md)
- [Operations](docs/operations.md) · [Security model](docs/security-model.md)
- [Design decisions](docs/decisions.md) · [Known limitations](docs/operations.md#known-limitations)
- [Original specification](docs/spec/build-file.md) · [Build report](docs/build-report.md)

## Contributing and safety

Read [CONTRIBUTING.md](CONTRIBUTING.md) before changing prompts or schemas: tagged specification blocks must stay verbatim. See [SECURITY.md](SECURITY.md) for sensitive reporting and credential handling.

Secrets, private answer keys, queued lessons, and local session logs are excluded from Git. Existing deployment lockfiles identify the author's deployments; they are **not credentials** and must not be reused as your own configuration.

## License

[MIT](LICENSE). Third-party research, linked projects, and external platform services retain their own terms; this license does not relicense them.
