# S13 Evidence Audit, Stage 4 (L2): cand_0_05 Zero-loss driver resurrection
Auditor S13, 2026-11-24. Report audited: /workspace/candidates/distance/cand_0_05.json (S6) + /workspace/corpus/staging/stage4_cand_0_05.claims.jsonl.

**L2 recommendation: FAIL.** Verdict 'exists' is confirmed. The kill is carried by that verdict, not by the distance number (my recompute is 4, S6's is 5; see section 3).
A pass would in any case read "L2 pass vs thin corpus, not proof of novelty". This is not a pass.

## 0. Tooling limit (disclosed)
In this thread web_fetch refused every URL I tried (error url_not_in_prior_context). Tried: github.com (Recheck, ctucanfd, restartproof), api.github.com, qnx.devpost.com, usenix.org, arxiv.org. No web_search tool exists for S13. My A4.2 re-run queries were therefore run over local corpus files plus background knowledge. External claims below are 'unchecked' (I could not fetch them), never 'verified'. Only citations to local files that I read are marked 'verified', and for those the underlying facts are still the teams' or S5's self-reports.

## 1. Own queries (written and run BEFORE opening the S6 report, A4S.2)
Read only: candidates/cand_0_05.json, genomes/gn_cand_0_05.json.
1. grep field_scan.md for restart|resurrect|replay|journal|zero-loss|supervis. Hits: qnx-ctucanfd, CANopy, Phoenix Driver, cellguard, RearGuard, qnx-hotswap, Recheck, restartproof, qnx-recovery-lab, Faultline, ChaosBrake, qshim, qnx-faultlab. Field scan row 05 itself says "most crowded".
2. Read saturation_map.json fully (top-5 S3/S1/S2/S5/S4 example genes; sub-cluster SUB-restart, 8 members + 4 adjacent). Candidate G2 does not match the S3 example G2 (supervisor safes an actuator on a missed heartbeat); S3's example G3 only overlaps on "N injected faults". No top-5 hit. SUB-restart is not top-5.
3. grep corpus/incumbents for shadow driver|MINIX|journal|replay|hotswap: 0 hits (no incumbent file). winner_benchmarks.md Part B lines 462-463 and 544-545 do hold MINIX 3 and shadow drivers. Row "Transparent replay" (line 545) states this candidate's G2 almost verbatim: a stable front process owns the path, journals configuration and in-flight requests, classes each operation replayable or not, replays the journal into the new driver. It credits shadow drivers (OSDI 2004). Local proof that the mechanism is prior art and that the team knew it.
4. grep corpus/benchmarks + genomes for watchdog/restart: only the QNX India 2026 ECU-watchdog family (bitflippers finalist; supervisor/heartbeat restart, rated saturated).
5. grep memory stores: no prior note on this candidate.
**Closer neighbor than S6's nearest? No.** I found the same set (hotswap, Phoenix, CANopy, ctucanfd, Faultline, restartproof, shadow drivers, bitflippers). Field-scan-only rows S6 did not code: cellguard, RearGuard, qshim, qnx-recovery-lab, ChaosBrake. They are in SUB-restart or S7 and adjacent by tagline, none evidently closer.
S6 report is not a fast answer: 12 query lines, >5 neighbors, neighbors outside the input files.

## 2. Neighbor mix (A4.7)
12 neighbors in the report: past winners/finalists 1 (QNX India bitflippers); current field 8 (hotswap, Phoenix, safepulse-lab, CANopy, ctucanfd, Faultline, qnx-faultlab, restartproof); papers 2 (shadow drivers, MINIX 3); products 1 (QNX HA client recovery library).
The corpus holds only 25 past QNX projects, so a low distance to past winners is weak evidence of novelty. The current field was scanned once and is still growing until 2026-12-15.

## 3. Clone-distance recompute for the nearest neighbor (A4.3)
Nearest per S6: qnx-hotswap = 5 and Phoenix Driver = 5. S6 arithmetic is right: hotswap has same=2 (G5, G8) and adjacent=6, so 2 + floor(6/2) = 5.
My coding, checked against what the local sources say (field_scan row, clm_s1ht6_041/044, S6 README quotes):

| Gene | S6 | S13 | Why |
|---|---|---|---|
| G1 | adjacent | adjacent | hotswap: planned upgrade; Phoenix: same stake (0 lost, 0 duplicated) |
| G2 | adjacent | adjacent | stable front shell shared; journal and replay contract absent in both |
| G3 | adjacent | adjacent | counted-continuity receipt of the same kind, tiny scale (4 clients, 954 frames) |
| G4 | adjacent | **different** | the candidate's G4 reads "No team-specific position recorded" (a null gene). Nothing to match. S6's "both are generic hackathon positioning" is not a position |
| G5 | same | same | the event window is shared by every field entry |
| G6 | adjacent | adjacent | kill-and-continue beat, counters differ |
| G7 | adjacent | adjacent | hotswap category unverified by S6 itself |
| G8 | same | adjacent | the candidate scope is a DDK driver + journal + injector + campaign; hotswap is a small resmgr "accel". Both QEMU-only is not the same scope |

hotswap: same=1, adjacent=6, so 1 + 3 = **4**. Phoenix: same=2 (G1, G5), adjacent=5, so 2 + 2 = **4**.
**S13 recompute = 4, S6 = 5: recompute does not agree.** The swing is G4/G8. S6's own sensitivity note says the same, and S6 coded the same neighbor (hotswap) differently in its cand_1_09 report (G8 adjacent there, G4 same).
Consequence: no kill by distance is established. The kill stands on the verdict.

## 4. Verdict 'exists': confirmed
The test is core mechanism plus same stakes publicly present.
- Mechanism: shadow drivers (record in-flight requests and config, replay into the restarted driver). The candidate's own supplied text and the team's Part B name it as the bar, and Part B row 545 is the candidate's G2 (local, verified).
- Stakes and receipt shape on QNX in this same hackathon: Phoenix (0 skipped / 0 repeated of 954 frames across 8 restarts) and hotswap (0 failed reads, 0 sequence breaks). Both are self-reported by the teams and I could not re-fetch them. Two independent seats (S5 scan, S6 README quotes) agree on hotswap's tagline. The team's own study (winner_benchmarks.md line 587) also names hotswap.
- Residual delta, as S6 says: scale (1e5) plus the replayable/non-replayable contract on a DDK driver. That is execution scale, not an idea.
Caveat: the 'exists' call relies partly on facts I could not re-fetch. If the lead re-opens, the facts to check first are Phoenix's 0/0 result and hotswap's behavior on a mid-request crash.

## 5. Saturation
S6 claims no hit. I verified in saturation_map.json that candidate G2 (stacked front resmgr + journal + replay + supervisor + injector) does not match the S3 example G2, and that the real overlap is SUB-restart (8 members), which is not top-5. **Verified no hit** (cluster example genes read from the local file). Advisory only and not a kill reason.

## 6. Claim audit (S6 claims; load-bearing = LB)
Local files cited are marked verified. 'unchecked' = external source, fetch refused.
| id | LB | status | note |
|---|---|---|---|
| clm_s4_0_05_001 MINIX 3: 2.4M faults | LB (benchmark) | unchecked | Local concordance only: winner_benchmarks.md line 462 states the same, citing a different URL (vusec login-2010.pdf vs usenix 61781-tanenbaum.pdf). 'In every trial' comes only from winner_benchmarks, not from S6's snippet, so treat that wording as unsupported |
| 002 shadow drivers: 12 s to 0.5 s | LB (benchmark) | unchecked | Mechanism confirmed locally (Part B 463/545) and via S6's LWN quote. The 12 s / 0.5 s numbers come only from winner_benchmarks. Do not quote them |
| 003 ctucanfd loses queued frames | LB (NN fact) | unchecked | S5 clm_s1ht6_042 and S5 clm_s5s0_0035 give the verbatim README line. S6 saw only the supervisor and restart-under-load text |
| 004 hotswap shell + rollback, 0 failed reads | LB (nearest-neighbor fact) | unchecked | Existence, tagline, planned-upgrade scope and the 2026-11-08 date are confirmed in three local files (field_scan, clm_s1ht6_044, winner_benchmarks 587). The README details (hold requests, rollback, 1402 reads) are S6-only |
| 005 Phoenix 0/0 of 954 | LB (NN fact) | unchecked | Matches field_scan lines 24 and 197 (team self-report via S5). S6 never fetched it |
| 006 CANopy 100 RX/100 TX | LB (NN fact) | unchecked | S5 clm_s1ht6_040 and S6 agree, two seats |
| 007 faultlab / restartproof dup suppression | LB (NN fact) | unchecked | S5 clm_s1ht6_043 corroborates restartproof (QNX guest run marked unverified by that README) |
| 008 safepulse-lab 50-crash marathon | LB (NN fact) | unchecked | single seat. The repo is not in the field_scan table, so I could not confirm its field membership locally |
| 009 Faultline nine faults | LB (NN fact) | unchecked | field_scan row 184 confirms the tagline only |
| 010 QNX HA client library (6.5 docs) | LB (no-QNX-support) | unchecked | 6.5 doc, not 8.0. S5 says HA is deprecated in 8.0 |
| 011 HAM deprecated, QPLMS replaces | not LB | unchecked | stage0_feasibility_facts.md line 10 lists it as "VERIFIED" at Stage 0. That lists a source I could not refetch, so I leave it unchecked |
| 012 hotswap: 'software emulation makes timing numbers meaningless' | not LB | unchecked | Matters for the candidate's G3 histogram. The candidate text 'faster and more repeatable in QEMU' is not supported |
| 013 field max about 50 injected crashes | LB (field number) | unchecked | The candidate quote 'MINIX scale on real hardware' is verified in 05-zero-loss-driver-resurrection.md line 6. The absence claim is search-based |
| 014 novelty: the fusion not found | LB (novelty) | unchecked | not verifiable; the pitch is already 'exists' |
| 015 saturation no-hit | LB | **verified** | see section 5 |
| 016 bitflippers finalist, supervisor, saturated | LB (past winner) | **verified** | bm_qnxindia26_bitflippers_ecu.json: placement finalist, 'detection 300-400 ms, restart 1-3 ms', rerating note 'Saturated: >=7 public repos'. The rating is S5's inference |
Load-bearing counts: checked (verified or failed) 2, failed 0, unchecked 12 (001-010, 013, 014).

## 7. L1 co-sign: AGREE with S7 'at-risk'
Rules snapshot: line 126 "Low-level Software: board support components or device drivers built with the QNX Driver Development Kit"; line 121 allows QEMU as a target; line 175 Stage One is pass/fail on "reasonably fits the theme and reasonably applies the required APIs/SDKs".
- The product is a front resmgr + journal; the DDK link exists only through the protected driver. Mitigation is concrete and checkable: ship a real DDK driver (devc serial or libcan on a QEMU device) as a co-equal deliverable.
- The one-liner and thesis say "on real hardware", which the QEMU-only arena forbids as a claim. Strike it from the README and video; counts are "in QEMU".
- Supervisor must be QPLMS or own code, not HAM.

## 8. L2 reason
Verdict 'exists' (mechanism = shadow drivers per the team's own Part B; stakes and a 0-loss receipt already shown on QNX by Phoenix and hotswap in this field). Distance is 5 by S6 and 4 by my recompute. Recomputing the number does not rescue it: pass needs a verdict that is not 'exists'.
