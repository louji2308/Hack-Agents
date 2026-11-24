# progress.md — Grandmaster run, QNX Global Hackathon (MVP mode)

## 2026-11-24 Session 1 start
- Memory stores checked: grandmaster-corpus, grandmaster-lessons, run-qnx-global-hackathon all EMPTY (no prior state, no lessons). Fresh run.
- MVP mode: active stages 0, 1, 4, 7 (tournament on supplied candidates). Skipped: 2 (arena selection; arena defaulted from team decision), 3 (blind generation; candidates supplied), 5 (spikes/feasibility), 6 (receipts/position), 7-tribunal (red-team cross-exam; S7 not in roster), 8 (evolution), 9 (Level-6 forge, Cold Reader), 10 (handoff & learning, beyond a P2 review).
- Unattended run: Checkpoint A will be posted and the run continues with defaults; assumption stated at top of dossier.
- Seats available: S5 Reverse Engineer, S13 Evidence Auditor, P2 Meta-Reviewer, U1 Cold Reader (subagents); S5, S13, S6 Prior-Art Hunter, S8 Judge Simulator (workflows). Missing: S4, S7, S9-S12, S14.
- Copied 9 candidate files into /workspace/candidates/ and created cand_0_01..09 JSON records.
- Stage 0: wrote event.json, gaps.md, fit_brief.md, zero_floor_audit.md, claims.jsonl (14 seed claims), gates.json (all null), budget.json, contracts 0/1/4/7.

## Planned workflow runs (described before start, per protocol)
- Stage 1 run "Teardown & corpus": phases (1) parallel S5 threads: QNX India 2026, Hack the 6ix 2025 QNX track, cuHacking 6, embedded/RTOS hackathon corpus expansion, current-field scan, 3 batches of tier-1 reference systems, window ledger; (2) S5 synthesis: contrast sets, revealed rubric, saturation map, principles, held-out packages; (3) S8 retrodiction on held-out packages. Then P2 certifies S8 (subagent).
- Stage 4+7 run "Gauntlet & tournament": (1) S6 distance report per candidate; (2) S13 audit per candidate; (3) L2 gate in code; (4) S8 pairwise matches, each pair twice order-swapped; (5) Principal-lens second judgments if S8 not certified. Elo computed by P1 in code.

## 2026-11-24 Stage 0 / Stage 1 progress
- S13 accepted all four contracts WITH AMENDMENTS (contract_acceptance.md); P1 adopted every blocking amendment (appended to each contract).
- S13's web_fetch refused devpost URLs; P1 fetched primary snapshots with curl -> /workspace/inputs/snapshots/. Seed claims 14/14 verified-secondary; primary re-check requested. Claims 15-18 added.
- Stage 1 launched in parallel with the tail of Stage 0 (L1 gate pending S5 + S13): Stage 1 corpus work does not depend on per-candidate L1 outcomes, and its contract is accepted. Logged as a sequencing decision.
