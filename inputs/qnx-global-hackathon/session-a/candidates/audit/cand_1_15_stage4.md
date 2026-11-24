# S13 Stage-4 audit: cand_1_15 Logical-time hostile-device harness (replay seeds + containment ledger)

Auditor: S13 Evidence Auditor, 2026-11-24. Hunter report: /workspace/candidates/distance/cand_1_15.json; claims: /workspace/corpus/staging/stage4_cand_1_15.claims.jsonl.
**L2 recommendation: BLOCKED.** The novelty claim ("nothing in the QNX tool set makes a device hostile on purpose") is unverified: qshim and TwinBench, the two closest in-field entries, were never opened by anyone (S6 said so; I could not either). My recompute gives nearest distance 4 (hunter 3): inside the bound, but with a one-gene margin.
Any pass for this candidate would be "L2 pass vs thin corpus, not proof of novelty".

## Tool limit (read first)
No web_search tool; web_fetch refused every URL (`url_not_in_prior_context`), including github.com/Class-now/qshim style URLs that the hunter asked me to fetch. My re-runs were local-corpus only. No suspicious or instructing content was met; nothing quarantined.

## Step 1: own queries, before opening the hunter's report (A4S.2)
1. grep -i `fuzz|hostile|replay|adversar|glitch|fault.inject` in field_scan.md and saturation_map.json: qshim (record/replay in front of an unmodified QNX driver), resfuzz, ChaosPulse, siege-qnx, resmgrcheck, recovery-lab, ChaosBrake, Deadline Lab, Stitched Blackbox, TwinBench, edu-kit, dosekeeper; saturation S7 (7 members) and SUB-restart.
2. grep -i `virtio|fuzz|hostile|device model|replay` in benchmarks/, genomes/, contrast/: no match, so no past-winner neighbour.
3. Read incumbents/symdrive.md and agamotto.md, grep incumbents for `malicious|emulated device|USB`: SymDrive (hostile-device-scenario receipt suggested for QNX), Agamotto (patched-QEMU device fuzzing + checkpoints), syzkaller, difuze, thunderclap (adversarial device model).
4. Read field_scan rows for qshim (line 185), TwinBench (158, 16/21 PASS in row 26), resfuzz (187), edu-kit (190), CANopy (194).
Neighbours found: qshim, TwinBench, resfuzz, CANopy, siege-qnx/ChaosBrake (process-level), SymDrive/Agamotto. Nothing closer than the hunter's nearest. **closer_neighbor_found = false.** (Hunter's Permute, Jolt, PeriScope, USBFuzz, Fuzzware are not in the local corpus, so I could not re-find them; Permute and Jolt do not appear in field_scan.md.)

## Step 2: clone-distance recompute (nearest = resfuzz)
Coding from the field_scan tagline plus S6's claim text (repo unopenable):
G1 adjacent, G2 adjacent (both fuzz-with-oracles on QNX drivers; client-message side vs device side), G3 adjacent (replay 3/3 + minimiser vs seed replay + ledger), G4 adjacent, G5 same (same hackathon window; the hunter used 'same' for in-field neighbours on the supplied candidates but 'adjacent' here, which is inconsistent), G6 adjacent, G7 different (Developer Tooling vs Low-level), G8 adjacent (both QEMU).
same = 1, adjacent = 6 -> 1 + 3 = **4**. Hunter: 3. **Does not agree (4 vs 3).** Both are <= 4, but the margin is one gene: if G3 were coded same and G7 adjacent the result is 5 (kill). The coding choice is a judgement; I flag it for the lead. qshim and TwinBench could be higher still if their repos model device-side misbehaviour with replay seeds; TwinBench (device model in QEMU plus fault injection, and a member of the top-5 S5 cluster) is the one to read first.

## Step 3: load-bearing claims (8 checked as a set)
| claim | status | note |
|---|---|---|
| clm_s4_1_15_001 (no hostile-device tool for QNX) | unchecked | Novelty / 'no QNX support' claim. Cannot be verified while qshim and TwinBench are unread. **Unsourced veto applies to any promotion that relies on it.** |
| clm_s4_1_15_002 (PeriScope delta: QNX target + oracle; deterministic replay not new) | unchecked | NDSS paper unreachable. |
| clm_s4_1_15_003 (PeriScope/PeriFuzz facts; 15/9 numbers) | unchecked | S6 saw the 15/9 figures only on a third-party mirror. |
| clm_s4_1_15_004 (resfuzz: 271 -> 2 ops, 3/3 replay) | unchecked | Tagline matches field_scan line 187; the 271/2/3-of-3 receipt quote is web-only. |
| clm_s4_1_15_006 (qshim tagline) | checked | Quote matches field_scan line 185 exactly; claim is tagline-only, as it says. |
| clm_s4_1_15_012 (TwinBench tagline) | checked | Quote matches field_scan line 158 (truncated mid-word there); what it models is unknown. |
| clm_s4_1_15_013 (no saturation hit) | checked | See saturation. |
| clm_s4_1_15_015 (2025 kernel-fuzzing survey: RTOS rehosting hard) | unchecked | arXiv unreachable; S6 itself notes the quote does not support "under-served". |
Counts: **checked 3, failed 0, unchecked 5.**

## Saturation
Top-5 (S3, S1, S2, S5, S4) verified in saturation_map.json. TwinBench is a member of S5 (QEMU run/test harnesses), whose example genes are G2 "one-command build+boot+run / MCP bridge" and G3 "8/8 tests pass, boot ~16 s". cand_1_15's G2 (logical-time device adversary + containment oracle) and G3 (seed-replay line + containment ledger) do not match either; theme overlap only (S7, SUB-restart, both outside the top 5). **verified_no_hit.**

## Neighbour mix (hunter list, 10)
Past winners 0; current field 7 (resfuzz, CANopy, qshim, TwinBench, Permute, Jolt, QSplintNX; qshim and TwinBench coded from taglines only); papers/products/repos 3 (PeriScope, USBFuzz, Fuzzware). Not a fast answer (15 queries logged). Distance <= 4 is vs a thin hackathon corpus; it is not proof of novelty. Both halves of the idea already exist publicly: mechanism (PeriScope/USBFuzz) and receipt shape (resfuzz replay + minimise); the delta is the QNX pairing plus the containment ledger.

## L1 co-sign: AGREE (at-risk)
Rules: category line 126 requires drivers built with the DDK; the candidate's own record says "custom PCI device (no exact DDK class)", so the harness alone reads as Developer Tooling (line 127), which is not the arena. S7's mitigation is concrete and checkable: ship a hardened driver in a listed class (HID or io-char) as a co-equal deliverable; attack only team-written drivers in the public artefact (the licence/Confidential-Information exposure of publishing crashes in QNX-shipped drivers is real, and the judges are QNX staff); QEMU PCI-model patch with a build script and visible licence (lines 137-138, 144). Agree.

## Recommendation
L2 = **blocked**. Unblock by: (a) reading qshim and TwinBench repos; (b) a primary check of resfuzz's receipt and PeriScope; (c) agreeing a consistent G5 convention (a 'same' G5 for resfuzz gives 4, 'adjacent' gives 3).
