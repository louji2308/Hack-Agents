# gaps.md — missing-information log (Stage 0, P1, 2026-11-24)

| Missing | Policy action (funnel-protocol 4.4) | Assumption taken |
|---|---|---|
| Team size, skills | Ask at Checkpoint A; unattended | Plan for 3 roles (builder / prover / narrator); skills unknown |
| Team Tier | Unattended -> assume T3, also produce a T1 variant | T3 assumed (tier_source: assumed). Team says it wants "maximum engineering depth" |
| Hardware | Team decision | QEMU only; no purchases. Board/instrument-dependent proofs must have a QEMU form or rank lower |
| Prior work rules | Strictest common rule | No project-specific pre-existing code; everything built 2026-11-02..2026-12-15 |
| Judging weights | Stated equal (0.25 x4) | Revealed weights to be inferred in Stage 1 (revealed_rubric.json) |
| Scoring scale bottom | Unknown | Treat as 1-5 |
| Judges | Listed (9 QNX staff); may change | Personas from roles; label "listed, may change" |
| Benchmarks thin (<10 placed, 0 non-winners) | Corpus expansion before Stage 2 | Stage 1 includes expansion threads; all "why it won" marked survivorship-biased until non-winners are collected |
| Companion "QNX Hackathon Winning Blueprint" (current field entries) | Not supplied | Stage 1 field-scan thread searches public repos/galleries for current entries |
| Seats S4 Domain Insider, S7 Red Team, S9-S12, S14 | Not in this deployment's roster | Roles they own at Stages 0/1/4/7 are either done by available seats with the substitution logged, or recorded as not done |
| Session USD budget | Not supplied | budget.json tracks agent calls with soft caps |

## Open gaps added after S13 contract review (A0.3, A0.4)
- OPEN GAP: that each DDK framework a candidate needs (SPI, I2C, io-sock, char) runs against an emulated device on a QEMU target is not verified (no spike; Stage 5 skipped).
- UNADVERSARIED rule interpretations (S7 Red Team unavailable): (1) a QEMU-only driver for emulated hardware "reasonably applies the required APIs/SDKs" at Stage One; (2) an evidence-layer project (07/08/09) counts as "device drivers built with the DDK" only if a DDK driver is the subject; (3) judge-discretion clauses (judging methodology, AI-driven analysis) can change scoring; (4) whether a QEMU device model the team writes itself counts as "the device for which it was built" in the video.
- Primary snapshots of the official pages saved to /workspace/inputs/snapshots/ (curl by P1, 2026-11-24); agents whose web_fetch refuses devpost URLs should read these.
