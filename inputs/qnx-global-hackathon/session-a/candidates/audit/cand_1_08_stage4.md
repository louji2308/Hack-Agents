# S13 Evidence Audit, Stage 4 (L2): cand_1_08 Supervised watchdog manager with icount-replayable priority-inversion evidence
Auditor S13, 2026-11-24. Report audited: /workspace/candidates/distance/cand_1_08.json (S6) + /workspace/corpus/staging/stage4_cand_1_08.claims.jsonl.

**L2 recommendation: BLOCKED.** Nearest neighbor is 2 (agrees with S6), verdict 'adjacent', no saturation hit. It cannot pass because:
- The candidate's own G5 novelty/window claim ("nobody has used [icount] to make RTOS scheduling claims reproducible for QNX") is an absence claim with no source. S6 reports it is contradicted by deadline-ci (this hackathon). I could not re-fetch that README, so I record it as provisionally contradicted, not as a failed claim.
- The window citation (arXiv 2608.07143) could not be fetched by S6 or by me. The **Unsourced veto applies** to any promotion that relies on it.
- 11 load-bearing claims are unchecked.
Restate novelty as the combination only (hardware-watchdog resmgr in the loop + 'WDT bite @ icount N' + record/replay hash identity). Any pass would read "vs thin corpus, not proof of novelty".

## 0. Tooling limit (disclosed)
In this thread web_fetch refused every URL I tried (url_not_in_prior_context), including arxiv.org/html/2608.07143. S13 has no web_search. My re-run queries are local-corpus queries plus background knowledge. External claims stay 'unchecked'. Only local-file citations are 'verified', and the facts inside them are still S5's or the teams' self-reports.

## 1. Own queries (run BEFORE opening the S6 report, A4S.2)
Read only: candidates/cand_1_08.json, genomes/gn_cand_1_08.json.
1. grep field_scan.md for i6300|ib700|wdt|hardware watchdog|CBMC|icount|record/replay|déterminist|priority inheritance. Hits: mini-ecu ("priority inheritance, a heartbeat watchdog"), qshim (record/replay in front of a driver), **Tradoooo/replique** (line 218: time machine for QNX 8.0: freeze the trace at the crash, explain the deadlock, "rejouer l'ordonnancement de façon déterministe"). No hardware-watchdog entry.
2. Read the S1 cluster (32 members, saturation_map.json) for priority inversion. About 20 entries show a priority inversion on QNX: Pathfinder, kevscope x2, QNX-PulseScope, kevlint, DeadlineLens, Deadline Lens, Deadline CI, qnx-trace-lens, QNX Trace Studio, qnx-pulse and others. The "PI off vs on" demo beat is everywhere in this field.
3. Replay/deterministic neighbors in the field scan: Replique, Stitched Blackbox ("deterministic audit & replay debugger"), Deadline Lab ("replayable regression tests"), qshim. None was coded by S6. By tagline they overlap the G2/G6 replay half, not the watchdog half.
4. Corpus benchmarks: bitflippers (QNX India finalist; pulse-heartbeat supervisor, priority-ordered restart; rated saturated).
5. winner_benchmarks.md Part B (lines 550, 552): latency "on silicon" and kernel-trace evidence, nothing about icount or deterministic replay on QNX. Memory notes (unaudited): QEMU icount is not cycle-accurate; record/replay is only third-party-reported for -kernel, 1 CPU, no network. A feasibility risk for a QNX disk or IFS guest, not a novelty point.
**Closer neighbor than S6's nearest (2)? No.** Missed neighbors Replique, Stitched Blackbox, Deadline Lab and qshim are estimated at 2 or less by tagline, so none beats the nearest. They do weaken "nobody has used deterministic replay for QNX scheduling".
S6 report is not a fast answer: 12 query lines (6 searches + 3 refused fetches + 3 local), 9 neighbors.

## 2. Neighbor mix (A4.7)
9 neighbors: past winners 1 (bitflippers, QNX India 2026 finalist); current field 6 (deadline-ci, siege-qnx, kevscope, qnx-trace-studio, Sentinel, mini-ecu); non-QNX repos 2 (qemu-replay-mcp, keystone-scheduler). No papers or products coded. The candidate's own cited paper (arXiv 2608.07143) is unverified.
Thin corpus: 25 past projects, none with icount or replay. One field scan, still growing.
Link note: S6 cites qnx-trace-studio under puranikyashaswin/. The field scan lists the entry as NikhilGogu/qnx-trace-studio. The S6 link is probably a copy; use the field-scan owner as the neighbor of record.

## 3. Clone-distance recompute for the nearest neighbor (A4.3)
S6 nearest = 2, several ties:
- deadline-ci: G1-G5 adjacent, G6-G8 different, so adjacent=5, 0 + 2 = 2.
- siege-qnx: adjacent G1, G2, G3, G7, G8, so 2.
- kevscope and qnx-trace-studio: adjacent G1, G2, G3, G6, so 2.
- bitflippers: adjacent G1, G2, G6, G8, so 2.
- mini-ecu: adjacent G1, G2, G7, G8, so 2 (tagline-coded, low confidence).
My check against the sources, for deadline-ci as the representative nearest:
| Gene | S6 | S13 | Why |
|---|---|---|---|
| G1 | adjacent | adjacent | "honest emulated time" stake in common; candidate adds watchdog supervision |
| G2 | adjacent | adjacent | icount lever shared; no watchdog resmgr, no PI harness, no replay in deadline-ci |
| G3 | adjacent | adjacent | deterministic numbers versus replay-hash table |
| G4 | adjacent | adjacent | same 'emulator honesty' stance |
| G5 | adjacent | adjacent | the candidate's G5 is a paper-based window; deadline-ci shares the icount lever |
| G6 | different | different | CI dashboard versus 'WDT BITE @ icount N' replay beat |
| G7 | different | different | |
| G8 | different | different | host checker versus resmgr + harness |
Result: same=0, adjacent=5, so 0 + 2 = **2**.
**S13 recompute = 2 = S6 (agrees).** My own estimate for Replique (tagline only): adjacent on G1, G2, G4, G6, so 2. The nearest stays at or below 2 or 3 under any reasonable coding. No ≥5 anywhere.

## 4. Saturation
S6: no hit. Verified against saturation_map.json:
- S3 (35 members) example G2: "a supervisor/arbiter process or resmgr that stops/safes an actuator on a missed heartbeat or deadline". The candidate's G2 (supervision engine kicks the hardware watchdog only if all clients pass) matches.
- S3 example G3: "N injected faults / M missed deadlines or detection latency in us-ms under QEMU". The candidate's G3 is a scenario x {PI on, PI off} table with icount of bite and replay-hash identity, "zero microsecond numbers". Does not match.
- S1 (32 members): G2 is trace analysis; the candidate does not analyze traces, but its G6 demo beat is the S1 one.
**Verified no hit.** Cluster membership: mini-ecu, Sentinel, Latewatch and QNX Deterministic Edge Watchdog are S3 members in the local file; kevscope, Trace Studio and Deadline CI are S1 members. The theme overlap is heavy, but theme alone is not a hit.

## 5. Claim audit (load-bearing = LB). 'unchecked' = external, fetch refused
| id | LB | status | note |
|---|---|---|---|
| clm_s4_1_08_001 candidate G5 'nobody has used icount for QNX' is contradicted by deadline-ci | LB (novelty) | unchecked | deadline-ci exists in the field (field_scan row 42, started 2026-11-09, tags include tracelogger). The icount usage and the "0.5 us at p99" quote are S6-only. The candidate's own G5 claim has no source and is an absence claim. Provisionally contradicted |
| 002 deadline-ci details | LB (NN fact) | unchecked | S6-only snippet |
| 003 siege-qnx PINV=none/inherit, 15 runs | LB (NN fact) | unchecked | siege-qnx is in the field_scan GitHub table (line 238), tagline only |
| 004 kevscope _NTO_CHF_FIXED_PRIORITY, 55/300 over budget | LB (NN fact) | unchecked | two kevscope entries confirm only "find priority inversions" locally |
| 005 trace-studio lo/hog/hi scenario | LB (NN fact) | unchecked | owner mismatch noted in section 2 |
| 006 Sentinel S3 supervisor | LB (NN fact) | **verified (core)** | field_scan line 131 tagline: per-job deadline timers, latches the actuator into a safe state. The /dev/sentinel resmgr and SIGEV_PULSE details are S6-only |
| 007 saturation S3 35 members, G2 match, G3 no match | LB | **verified** | see section 4 |
| 008 HAM deprecated / QPLMS replaces it | LB (no-QNX-support) | **verified (file citation)** | stage0_feasibility_facts.md lines 10 and 56 say so. The underlying QNX 8.0 notice (clm_s5s0_0054) is external and unchecked. The 'open seam' conclusion is inference |
| 009 wdtkick in BSPs; hypervisor wdt-ib700/sp805 | LB (no-QNX-support) | unchecked | the 'no QNX-native supervised watchdog manager for the plain i6300esb/ib700' point is absence in search only |
| 010 QEMU record/replay requires icount | LB | unchecked | consistent with my background knowledge; not fetched |
| 011 qemu-replay-mcp icount time-travel | LB | unchecked | |
| 013 keystone-scheduler +83% / 0.21% | LB (number) | unchecked | a different project's self-report |
| 014 bitflippers | LB (past winner) | **verified** | bm_qnxindia26_bitflippers_ecu.json: finalist; 100 ms pulse heartbeats from 3 ECU processes; 3 missed beats = fault; priority-ordered restart; detection 300-400 ms; rerating note "Saturated: >=7 public repos" (S5's inference) |
| 015 mini-ecu | LB (NN fact) | **verified (tagline)** | quote exact at field_scan line 130. The claim itself notes the repo was never fetched |
| 016 'QEMU CI cannot give timing' overstated | LB | unchecked | QEMU doc quote is external |
| 017 inherited candidate claims: arXiv 2608.07143, i6300esb interrupt mode unimplemented, no APS on 8.0, ChannelCreate _NTO_CHF_FIXED_PRIORITY | LB (window, mechanism) | unchecked | clm_s3s2_044/045 give the arXiv URL, title and a quote; S6 and I both had the fetch refused. A citation I cannot open cannot support the G5 window. **Unsourced veto applies.** The i6300esb point agrees with my background knowledge of QEMU's model, but is not a source |
| 012 Xilinx QNX -icount hang | not LB | unchecked | informational feasibility |
Load-bearing counts: checked (verified or failed) 5, failed 0, unchecked 11 (001-005, 009, 010, 011, 013, 016, 017).

## 6. L1 co-sign: AGREE with S7 'at-risk (M-H)'
Rules line 126: Low-level Software is "board support components or device drivers built with the QNX Driver Development Kit". The product here is a supervision service plus a scenario/replay harness, and only a small resmgr drives a port-I/O watchdog. A Stage One screener (line 175: "reasonably fits the theme and reasonably applies the required APIs/SDKs") may read "supervisor application". S7's mitigation is checkable:
- Ship the QEMU watchdog driver (resmgr, port-I/O kick) as a first-class deliverable with its own files and test.
- README and video lead with the driver, and the video shows the bite on the guest, not a hash table.
- Consider merging with cand_1_04, which carries the BSP-component argument (the overlap is verified in cand_1_04 clm_s4_1_04_016, confirmed against both genomes).
- Ask Q1.
Feasibility note (outside L1): record/replay of a QNX disk or IFS guest is unproven.

## 7. L2 reason
Distance 2 (agrees), 'adjacent', no saturation hit, no failed claim. Blocked because:
- the G5 absence claim is unsourced and provisionally contradicted;
- the arXiv window citation is unverifiable here (Unsourced veto);
- 11 load-bearing claims are unchecked.
To unblock: (a) fetch arXiv 2608.07143 and the deadline-ci README, (b) restate novelty as the combination only, (c) fold into cand_1_04 if the lead merges them.
