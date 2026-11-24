# S13 Evidence Auditor, Stage 4 L2 audit: cand_1_11 (market-access risk gate in a servo-bus driver)

L2 recommendation: **BLOCKED**, with a strong lean to FAIL if the BalaM-10/arbiter README is confirmed (hunter's distance 5 and verdict 'exists' rest entirely on that one page, which I could not open and which is absent from field_scan.md and saturation_map.json).
L1 co-sign: **agree** (pass).
Any pass would only be "vs thin corpus, not proof of novelty".

## Tooling limit and one process disclosure
web_fetch refused every URL I tried (qnx.devpost.com, github.com/BalaM-10/arbiter, github.com/Tauwho/GUARD, lwn/qemu/duckduckgo/github search): "url_not_in_prior_context". No web_search tool for this seat, so external claims stay `unchecked`.
Disclosure (A4S.2): before running my queries I did a keyword grep of /mnt/memory, which surfaced the hunter's own memory note s6_stage4_cand_1_11.md (arbiter distance 5, others at 4). I read it. I then ran the queries below and recomputed from the record/genome and the local field data, but my independence on the 'arbiter is the nearest' point is reduced. I did not open the distance report or claims file until after the queries.

## Step 1: my own queries (local only), before opening the distance report
Read only cand_1_11.json + gn_cand_1_11.json first.
1. grep field_scan.md for `arbiter|dynamixel|servo|actuator|kill switch|risk gate|guard|secpol|15c3|Knight|motion` -> about 30 rows; actuator-gate entries: OmegaGate-QNX (row 129: resmgr /dev/omega_gate isolating AI/planner proposals from physical actuators, KILL>TRAP>HOLD>OPEN), GUARD (119: planner only proposes, supervisor leases, separate QNX gate stops simulated robot), Four Eyes (116), Tether (138: verified arbiter checks every command, kernel stops AI going around it), boundedagent (242), QNX-CortexCage (99), NeuroGuard-RT (133), Sentinel (131), cellguard (125), VssWarden (100), PDX Guardian (122). No Dynamixel/servo-driver row.
2. grep field_scan.md for `BalaM|dynamixel|Four Eyes|15c3-5|Knight Capital|servo` -> only Four Eyes. **No BalaM-10/arbiter row anywhere in field_scan.md or saturation_map.json.**
3. saturation_map.json: S3 (rank 1, 35 members) lists four-eyes, guard, omegagate-qnx, qnx-cortexcage (lines 36-40); Tether sits elsewhere (line 392); boundedagent and Arbiter are not S3 members.
4. grep corpus (benchmarks, genomes, incumbents) for `dynamixel|15c3|market access|servo bus` -> no hits outside the hunter's staging file; for `servo|kill switch|AI proposes|safety cage|gatekeeper` -> only bm/gn_ht6_2025_e10arm (servo sorting arm, no gate).
5. grep /workspace/candidates for Dynamixel -> only this candidate, cand_1_09 (APS driver pair), the generator files and the L1 screen (internal).
Result: locally, OmegaGate, GUARD, Four Eyes, CortexCage, Tether and boundedagent are the nearest verifiable neighbors; none uses a Dynamixel/serial-driver placement. I found no neighbor closer than the hunter's; I could not independently find the Arbiter repo.

## Step 2: hunter report (opened after Step 1)
/workspace/candidates/distance/cand_1_11.json: 10 neighbors, verdict 'exists', nearest = BalaM-10/arbiter at 5 (L2 kill), others at 4 (OmegaGate, CortexCage, GUARD, Tether), 3 (Four Eyes, boundedagent), 1 (kokeb driver-dynamixel, dynamixel_ros_control, arXiv 2604.01483). Saturation hit: claimed, advisory. fast_answer=false (13 queries).

### Recompute
Arbiter, using the hunter's gene coding (from the README it says it read; I cannot reopen it): G1 same, G5 same, G2/G3/G4/G6/G7/G8 adjacent -> 2 + floor(6/2) = **5**. Arithmetic agrees. Sensitivity is real: G7 (same rubric) and G8 (sim arm vs sim servo bus, no driver layer) are generous 'adjacent' calls; coding G8 'different' gives 4 (2 + floor(5/2)); coding G4 and G6 'different' gives 4 as the hunter says. So 5 holds only if the README supports adjacent on all six; I cannot confirm that.
Local-verifiable neighbors (taglines in field_scan.md only): OmegaGate: G1 same, G5 same, G2/G4/G7/G8 adjacent, G3/G6 different -> 2 + 2 = **4** (agrees; tagline-level evidence, repo not read). GUARD 4 and Tether 4 (hunter also marks Tether tagline-only, low confidence), Four Eyes 3, boundedagent 3 (taglines only).
So my own best verifiable recompute is 4 (OmegaGate), not 5. The kill at 5 rests on an unverified repo.

### Neighbor mix
Past winners 0 (corpus grep: only HT6 2025 e10arm, a servo arm with no gate); current field 7 (Arbiter [unverified, not in field_scan], OmegaGate, CortexCage, GUARD, Tether, Four Eyes, boundedagent); papers/products/repos 3 (kokeb driver-dynamixel, dynamixel_ros_control, arXiv 2604.01483).

### Saturation (advisory)
Hunter: hit on S3. Cluster membership: **verified** for OmegaGate, Four Eyes, GUARD, CortexCage (saturation_map.json lines 36-40, and field_scan rows 129/116/119/99 exist). Not S3 members: Arbiter, boundedagent, Tether. Gene match: candidate G2 (resmgr/driver gate, secpol-locked, latched kill, audit) matches S3 example G2 ("AI proposes, kernel-enforced gate decides (secpol, resmgr)"). Candidate G3 (10k-command campaign, count of out-of-envelope commands on the wire vs pass-through baseline, kill reaction in packets) is a count-based fault campaign but its outcome metric is wire violations, not the example's "missed deadlines or detection latency in us-ms" (candidate explicitly avoids latency). I read G3 as **not matching**, so I mark **verified_no_hit** on the both-genes rule (a looser reading would call it a hit; the map's own stage4_caution also says not to kill a driver-level direction on supervisor overlap). L2 does not depend on this either way.

## Load-bearing claim ledger
Counts: checked 4, failed 0, unchecked 12 (of 16 load-bearing: 001-014, 016, 019). Non-load-bearing, not counted: 015, 017, 018.
| id | status | note |
|---|---|---|
| clm_s4_1_11_001 | unchecked | Arbiter README facts; not reachable and Arbiter is absent from field_scan/saturation_map, so no local corroboration. Drives the L2 kill. |
| clm_s4_1_11_002 | unchecked | Arbiter secpol type-bind, F11 bypass refusal; same. |
| clm_s4_1_11_003 | unchecked | Arbiter latched stop / operator-only reset / hash-chained log; same. |
| clm_s4_1_11_004 | unchecked | Arbiter 13-scenario bench judged from arm telemetry; same. |
| clm_s4_1_11_005 | unchecked | OmegaGate: field_scan row 129 corroborates resmgr /dev/omega_gate, AI/planner isolation from actuators, KILL>TRAP>HOLD>OPEN; the latch-only-by-operator and SHA-256 chain details are not in the tagline. |
| clm_s4_1_11_006 | unchecked | CortexCage: field_scan row 99 only says 'microkernel-enforced simplex safety architecture for Physical AI'; /dev/cortex_gate, procmgr_ability stripping not corroborated. |
| clm_s4_1_11_007 | unchecked | GUARD: field_scan row 119 corroborates planner-only-proposes, supervisor leases, separate QNX gate; ablation/stopping-distance details not. |
| clm_s4_1_11_008 | **checked** | Tether (row 138), Four Eyes (116), boundedagent (242) taglines match the quotes; the claim states tagline-only scope. |
| clm_s4_1_11_009 | **checked, with correction** | 'At least six' needs Arbiter (unverified) to reach six; verified from local files: OmegaGate, CortexCage, GUARD, Four Eyes (S3 members), boundedagent (row 242) = five, plus Tether (medical). Arbiter and boundedagent are not S3 cluster members. |
| clm_s4_1_11_010 | **checked** | Membership verified; I read G3 as not matching (see saturation). Verdict: verified_no_hit. |
| clm_s4_1_11_011 | unchecked | Distance 5 to Arbiter depends on 001-004; my recompute gives 5 only on the hunter's codings and 4 on the verifiable neighbor. |
| clm_s4_1_11_012 | unchecked | 'No QNX Dynamixel driver' absence claim. Local: no Dynamixel anywhere in field_scan/corpus. External search not possible for me. Weak absence, and the hunter notes the Dynamixel half does not rescue the gate half. |
| clm_s4_1_11_013 | unchecked | kokeb-labs-drivers/driver-dynamixel; not reachable. |
| clm_s4_1_11_014 | unchecked | dynamixel_ros_control soft e-stop/bus watchdog; not reachable. |
| clm_s4_1_11_016 | unchecked | arXiv 2604.01483 15c3-5 transplant to finance AI agents; not reachable. The negative (no robotics use of 15c3-5) is one query by the hunter. |
| clm_s4_1_11_019 | **checked** | My greps of corpus/benchmarks and corpus/genomes for servo/kill switch/AI proposes/safety cage/gatekeeper return only HT6 2025 e10arm; keyword-level, as the claim says. |
Notes on non-load-bearing: 015 (17 CFR 240.15c3-5(d) 'direct and exclusive control') and 017 (Knight $440M vs candidate's $460M; sources disagree, so any pitch figure must cite its source) unchecked; 018 (Jan 2026 serial DDK, clm_s3s3_038 io-char assumption) unchecked, and stage0 facts line 7 corroborates only that the free-tier DDK guide covers Char/UART (secondary).
No claim was found fabricated or contradicted.

## Why BLOCKED, and the lean
Pass is not available (verdict 'exists' per hunter, and unchecked claims). Fail needs a confirmed neighbor >= 5 or confirmed 'exists': the Arbiter page is the only support and I cannot read it. What I can verify: five other current-field entries (OmegaGate, CortexCage, GUARD, Four Eyes, boundedagent) already ship the same "AI proposes, kernel-enforced gate decides" architecture, and OmegaGate sits at 4 by my own recompute. The only distinctive parts are the DDK-serial-driver placement and the Rule 15c3-5 taxonomy. Action: a seat with web access should fetch https://github.com/BalaM-10/arbiter and confirm claims 001-004; if it supports the hunter's coding, L2 = fail (5), otherwise nearest stays 4 and the verdict becomes 'adjacent' pending the other unchecked claims.

## L1 co-sign: agree (pass)
Rules snapshot lines 120-126: a driver/component on QNX 8.0 incl. QEMU is eligible; Low-level Software = "board support components or device drivers built with the QNX Driver Development Kit". A Dynamixel UART driver on the Serial DDK (io-char 16550) is a device driver; no hardware needed (QEMU allowed). Consistent with the Red Team's X3 note (plain-text DYNAMIXEL/Knight Capital/SEC rule names, no logos). Residual: the 'built with the DDK' claim rests on clm_s3s3_038 (assumption, unchecked) but this is a feasibility spike item, not an L1 fail.
