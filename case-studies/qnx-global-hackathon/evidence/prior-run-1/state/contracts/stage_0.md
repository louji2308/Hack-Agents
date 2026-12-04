# Stage 0 contract — Intake & Calibrate (L1)
Status: ACCEPTED WITH AMENDMENTS by S13 (2026-11-24); amendments adopted below. Originally proposed by P1 (orchestrator), awaiting acceptance by S13 Evidence Auditor.

## Inputs
/mnt/session/uploads/hackathon_brief.md, /mnt/session/uploads/winner_benchmarks.md, /workspace/candidates/*.md (9 team-supplied directions).

## Outputs
- /workspace/inputs/event.json (schema-valid), /workspace/inputs/gaps.md
- /workspace/state/zero_floor_audit.md — every disqualifier and how each candidate complies or is at risk
- /workspace/state/fit_brief.md — per rubric line: point source, proof type, rule that could zero it; Judging Router; Tier profile
- /workspace/state/revealed_objectives.md — sponsor's revealed objective per prize, with evidence (S5)
- /workspace/state/claims.jsonl seeded; gates.json all null; progress.md; world_model.md; budget.json

## Gate (L1)
Per criterion the team can state the point source and the rule that could zero it. Per candidate: no rule makes it ineligible under the QEMU-only, Low-level Software, DDK-built constraints, or the risk is named with a mitigation.
Graders: S7 Red Team (rules) + S13 Evidence Auditor. S7 is NOT in this deployment's roster -> L1 flips on S13 alone and is labeled "S13-only (S7 seat unavailable)".

## Kill criteria
A candidate that cannot satisfy "built with the QNX DDK" + "runs on QNX 8.0 in QEMU" + license rules without hardware is marked L1 fail.

## Budget
<= 4 agent calls (S5 rules/objectives pass, S13 audit+acceptance, P2 stage review).

## Verification
event.json and gates.json validate against /workspace/skills/schemas; S13 checks every Stage-0 claim against its URL or file; S13 records verdicts in /workspace/state/audit_stage0.md.

## Amendments adopted (P1, after S13 acceptance 2026-11-24; see contract_acceptance.md)
- A0.1: fit_brief.md now carries a gate table (Stage One + 4 criteria) with claim ids per cell.
- A0.2: L1 per candidate = pass | fail | at-risk+mitigation, in zero_floor_audit.md and gates.json (by ["S13"]). At-risk passes only if the mitigation is a concrete, checkable action.
- A0.3: L1 is relabelled "paper eligibility, not feasibility". DDK availability for QEMU: clm_000015 (resources page lists a Driver Development Kit guide) + clm_000016 (overview: "No target hardware required; QEMU works"). That the DDK frameworks needed by each candidate run on a QEMU target is an OPEN GAP (gaps.md).
- A0.4: gates.json L1 evidence string must include "S13-only (S7 seat unavailable)". Unadversaried rule interpretations listed in gaps.md.
- A0.5: single verdict path: /workspace/state/audit_stage0_seed.json (seed claims) and /workspace/state/audit_stage0_L1.md (L1 verdicts).
- A0.6: claims whose only source is the brief/team report are secondary. Primary snapshots of the official pages were fetched by P1 with curl on 2026-11-24 and saved to /workspace/inputs/snapshots/devpost_{rules,overview,resources,updates}.{html,txt}; claims checked against them are primary (snapshot).
