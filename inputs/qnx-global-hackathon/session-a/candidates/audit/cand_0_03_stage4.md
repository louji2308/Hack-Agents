# S13 Stage-4 audit: cand_0_03 Instant-on device for QNX 8.0 (early start + lossless handoff)

Seat S13 (Evidence Auditor), 2026-11-24. Order followed (A4S.2): record + genome read first, own queries run, THEN the S6 report and claims opened.
Tool limit: no web_search; web_fetch refused every URL not already shown to this seat. My checks use the local corpus only (field_scan.md, saturation_map.json, incumbents/*.md, benchmarks/, staging claims files including S5's s1_ht6_field.claims.jsonl). Live-page facts are left UNCHECKED, not passed.

## 1. My own queries (before opening the S6 report)
1. grep field_scan.md for early|boot|minidriver|handoff|instant|rear camera|ctucan|hotswap|restart -> gap row 22 ("none" for instant-on), host-side boot linters (BootWeave x2, BootLens, Boot Order Atlas, bootwave, ifslint, schedgate), and driver-continuity entries: Phoenix Driver (line 197), RearGuard (111), CANopy (194), ctucanfd (189), qnx-hotswap (210), cellguard, Recheck, restartproof.
2. Read incumbents/qnx-instant-device-activation.md (S5 teardown) -> QNX's own IDA minidriver product (mdriver_add, early code + RAM area + full driver "merely attaches", CAN, since QNX 6.3, 2006) is the concept-level incumbent; no 8.0 documentation.
3. grep corpus/benchmarks (QNX India 2026, Hack the 6ix 2025) for boot|minidriver|early|handoff|instant|rear -> no relevant past-winner hit.
4. grep generated candidates (cand_1_*.json) for mdriver|minidriver|early.?start|adopt -> none; no sibling of this idea in the pool.
5. Read the Phoenix Driver entry via field_scan line 197 and S5 claim clm_s1ht6_041 (restart of a synthetic rear-camera resmgr on a procmgr death pulse, frame counter in POSIX shm, 0 skipped / 0 repeated over 954 frames, QEMU) and the saturation_map SUB-restart example genes.
Own nearest neighbors: Phoenix Driver (closest), qnx-hotswap, CANopy/ctucanfd, RearGuard, and QNX IDA as concept-level incumbent. Closer neighbor than S6's nearest? NO, same neighbor (Phoenix); the difference is how I code it (section 3). Not a fast answer: S6 ran 12 queries.

## 2. S6 report opened afterwards
/workspace/candidates/distance/cand_0_03.json: verdict 'adjacent'; nearest Phoenix Driver and CANopy both at 4; qnx-hotswap 3; IDA 2 (flagged by S6 itself as a "concept-level duplicate"); QNX 8.0 boot-optimisation docs 1; RearGuard 2; Montefoschi Ubuntu quick-boot write-up 0. Saturation: no hit. S6 itself says Phoenix is "borderline 4 on a one-line scan row, 5 if G2 and G6 'same'".

## 3. Recompute of the nearest-neighbor distance (Phoenix Driver)
Source checked: field_scan line 197 plus S5's reading of the Devpost page in clm_s1ht6_041: synthetic /dev/rearcam resmgr; supervisor restart on procmgr death pulse; frame counter kept in POSIX shared memory; successor driver continues at the next frame number; 8 restarts, freeze <= 30 ms, "0 skipped and 0 repeated across 954 frames"; QEMU. Repo not opened (refused). This is richer than the "one-line row" S6 worked from, so the coding can be sharper.
Gene coding vs gn_cand_0_03:
- G1 adjacent (both rear-camera, no-lost-frame stake; candidate adds CAN and a 2.0 s start rule)
- G2 adjacent (shared region + sequence/frame counter + successor adopts the stream = the candidate's handoff half; the early-start stage and boot trigger are the candidate's only extra)
- G3 SAME (receipt of the same kind: zero skipped / zero repeated frame counter across a driver-to-driver handoff on QEMU, N = 954 frames vs N = 1,000+ boots; the trigger belongs to G2/G6, not to the receipt. S5 already filed "frames skipped/repeated, e.g. 0/0 of 954" as the SUB-restart G3 example, and the candidate's G3 tag is 'zero-loss-across-handoff')
- G4 different; G5 same; G6 adjacent (frames keep flowing through the takeover vs picture keeps going after kill -9); G7 same; G8 adjacent (small QEMU build, synthetic camera vs virtual CAN)
Count: 3 same (G3, G5, G7) + floor(4 adjacent / 2) = 2 -> 5. DISAGREES with S6 (4). With G3 coded 'adjacent' the distance would be 4; I code 'same' because the receipt genre is identical and the coding must follow the receipt, not the trigger. This is a judgement on a receipt-type boundary; I state it so the orchestrator can overrule, but I do not find a source-based reason for 'adjacent'.
Second, independent ground: QNX IDA is the candidate's own named bar and it already ships early-start code + reserved RAM area + a full driver that adopts the running device with "no blackout", for CAN (S5 table VERIFIED against the QNX page; S6 claim 001). By the plain-language test (core mechanism + same stakes exist publicly) the concept-level verdict reads 'exists'; S6 chose 'adjacent' on the strength of the 8.0 re-implementation (first-process stage because mdriver is Discontinued in 8.0) and the 1,000-boot receipt. I record this as a judgement call against S6's verdict, not as a verified fact.

## 4. Neighbor mix
Past winners: 0. Current field: 4 (Phoenix, CANopy/ctucanfd, qnx-hotswap, RearGuard). Products/papers: 3 (QNX IDA, QNX 8.0 boot-optimisation docs, Montefoschi write-up). Any non-kill result would be "vs thin corpus, not proof of novelty".

## 5. Saturation check
S6: no hit (clm_s4_0_03_012). I read saturation_map.json: candidate G2 (first process in trimmed image + handoff region + adopt-by-sequence) and G3 (zero loss over 1,000+ boots) match no top-5 (S3/S1/S2/S5/S4) pair of example genes. The gene-level overlap is with SUB-restart (not top-5, advisory, cannot kill). Saturation membership: verified_no_hit.

## 6. Claims (file /workspace/corpus/staging/stage4_cand_0_03.claims.jsonl; registry not edited)
Load-bearing set: 13. Checked 4, failed 0, unchecked 9.
| claim | status | note |
|---|---|---|
| clm_s4_0_03_001 IDA design / no blackout | unchecked | QNX page not reachable here; S5 teardown row VERIFIED it but that is a secondary file |
| clm_s4_0_03_002 30-100 ms is a requirement | unchecked | external; consistent with S5 teardown (candidate text is 'wrong as phrased') |
| clm_s4_0_03_003 mdriver Discontinued in 8.0 | unchecked | S6 itself did not re-fetch; rests on stage0_feasibility_facts clm_s5s0_0053; needs the QNX 8.0 discontinued-features page |
| clm_s4_0_03_005 8.0 primary-IFS camera doc | unchecked | external |
| clm_s4_0_03_006 QNX CAR boot guide | unchecked | search snippet only |
| clm_s4_0_03_007 Phoenix Driver | VERIFIED (existence + description) | field_scan line 197 and S5 clm_s1ht6_041 agree; repo not opened; its numbers (954 frames, 30 ms) are the entry's own self-reported claims |
| clm_s4_0_03_008 qnx-hotswap '0 failed reads, 1402 lost' | unchecked | only the tagline is in field_scan (line 210, clm_s1ht6_044); the numbers are external repo claims |
| clm_s4_0_03_009 CANopy / ctucanfd | VERIFIED (existence) | field_scan lines 189, 194; clm_s1ht6_040/042 quotes |
| clm_s4_0_03_010 RearGuard | VERIFIED (existence, truncated tagline) | field_scan line 111 |
| clm_s4_0_03_011 early-start handoff empty in field | unchecked | field_scan line 15/22 says so and my queries 1 and 4 found no such entry, but absence in a one-pass scan is not verifiable novelty; Phoenix is the near miss |
| clm_s4_0_03_013 FMVSS 111 2.0 s | unchecked | candidate-cited figure; regulation page not reachable |
| clm_s4_0_03_014 no past-winner neighbor | VERIFIED | my query 3 agrees |
| clm_s4_0_03_016 1,000-boot count has no public precedent | unchecked | absence claim |
(009 and 010 verified as existence only; counted as checked, so checked = 007, 009, 010, 014 = 4.) Not counted: 004, 012 (verified no-hit above), 015.
No quarantine needed (no pages fetched, no instruction-like text met).

## 7. L1 co-sign
AGREE with S7 'at-risk'. The as-written core, mdriver_add, is reported Discontinued in 8.0 (clm_s5s0_0053, unchecked here, so it is a reason for caution not a verified fail); the rules snapshot's "Best use of QNX-specific Technologies" bonus lists "startup and boot customization" explicitly, which supports the S7 reading that a first-IFS-process/startup component is an in-theme "board support component", while Stage One still needs a DDK-built driver: the full CAN-DDK driver (kvaser_pci / ctucan_pci in QEMU) provides that. Rules constraints: public repo with licence, DDK/BSP source not copied (IP clause), no ms-from-power-on claims (video must show the project functioning on QEMU). S7's mitigation is checkable.

## 8. L2 recommendation: FAIL
Reasons: (a) my recompute gives nearest-neighbor distance 5 (Phoenix Driver), at the kill threshold, with the receipt gene coded 'same' on source evidence (clm_s1ht6_041); (b) the concept-level incumbent (QNX IDA, the candidate's own bar) already covers the early-start + reserved-region + adopt-running-device mechanism, which supports an 'exists' reading of the verdict; (c) even without (a) and (b) the pass is unavailable because 9 of 13 load-bearing claims are unchecked. Caveat: (a) depends on a one-gene judgement (G3) and on Phoenix details I could only read via S5's quote; if the orchestrator codes G3 'adjacent' the distance is 4 and the outcome is 'blocked', never 'pass'. What is genuinely unoccupied is only the repeatable multi-boot lost-frame count (clm_s4_0_03_016, unchecked), which is a receipt, not a mechanism.
