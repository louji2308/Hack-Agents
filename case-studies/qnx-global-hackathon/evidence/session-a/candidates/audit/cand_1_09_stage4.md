# S13 Evidence Audit, Stage 4 (L2): cand_1_09 1+1 protection-switched driver pair with device-ledger reconciliation
Auditor S13, 2026-11-24. Report audited: /workspace/candidates/distance/cand_1_09.json (S6) + /workspace/corpus/staging/stage4_cand_1_09.claims.jsonl.

**L2 recommendation: FAIL.** The kill rests on verdict 'exists' for the idea, not on clone distance. S6 says 5; my recompute is 4, with G4 and G5 the soft genes.
No pass: pass needs a non-'exists' verdict and every load-bearing claim verified, and neither holds. Any pass would read "vs thin corpus, not proof of novelty".

## 0. Tooling limit (disclosed)
In this thread web_fetch refused every URL I tried (url_not_in_prior_context), and S13 has no web_search. My re-run queries were local-corpus queries plus background knowledge. External claims stay 'unchecked'. Only local-file citations are marked 'verified', and the facts inside them are still S5's or the teams' self-reports.

## 1. Own queries (run BEFORE opening the S6 report, A4S.2)
Read only: candidates/cand_1_09.json, genomes/gn_cand_1_09.json.
1. grep field_scan.md for restart|resurrect|replay|journal|supervis. Hits: Phoenix, CANopy, ctucanfd, cellguard, Recheck, restartproof, qnx-hotswap, qshim, Faultline.
2. grep field_scan.md for failover|standby|upgrade|shadow|redundan|hot-swap|live update. Hits: **qnx-hotswap** (line 210: "Upgrade a running QNX 8.0 driver without its clients noticing", 2026-11-08), **Tradoooo/relais** (line 219: bounded-latency failover between two QNX computers, actuator as arbiter issuing mandate numbers), Continuum (line 188, shadow-run an update in a separate worker), qnx-shadow-deploy (line 235), shadowlap (line 234).
3. winner_benchmarks.md Part B (lines 462-464, 544-545, 587): shadow drivers (replay into restarted driver), PROTEOS live update (state transfer between hardware-isolated processes), and the team's own note that qnx-hotswap "covers planned upgrades, not crashes".
4. saturation_map.json: SUB-restart (8 members + 4 adjacent) is the real comparison set. No top-5 cluster has both G2 and G3 matching: S3 example G2 is a supervisor that safes an actuator on a missed heartbeat; S3 G3 "N injected faults" overlaps G3 only.
5. grep corpus/benchmarks for standby/failover/restart: only the QNX India ECU-watchdog family (restart by supervisor, no pair).
**Closer neighbor than S6's nearest? No.** hotswap, Phoenix and Relais were all found by S6. I added Continuum, qnx-shadow-deploy and shadowlap (adjacent by tagline, update-validation tools, not closer). S6 report is not a fast answer: 16 query lines, 9 neighbors.

## 2. Neighbor mix (A4.7)
9 neighbors: past winners 0; current field 6 (hotswap, ctucanfd, Phoenix, Relais, restartproof, Recheck); papers 1 (Swift et al. shadow drivers / UW TR1634); products and specs 2 (QNX Neutrino HA cookbook, vhost-user inflight spec).
Zero past-winner neighbors says little: the corpus holds only 25 past projects and none are driver-level. The current-field scan is one pass and still growing.

## 3. Clone-distance recompute for the nearest neighbor (A4.3)
S6 nearest = qnx-hotswap = 5. S6 recoded G4 and G5 from the generator's values (diff_genes 2), so S6's coding is used. Arithmetic is correct: same=2 (G4, G5), adjacent=6, so 2 + 3 = 5.
My coding against the local sources (field_scan row, S5 clm_s1ht6_044, S6 README quotes):
| Gene | S6 | S13 | Why |
|---|---|---|---|
| G1 | adjacent | adjacent | hotswap: upgrade without client noticing; candidate adds lost/duplicated command stake |
| G2 | adjacent | adjacent | shared stable-shell-owns-the-path; no active standby, checkpoint or ledger in hotswap |
| G3 | adjacent | adjacent | same counted-continuity receipt shape; scale differs (tens of reads vs 1000 kills) |
| G4 | same | **adjacent** | The candidate's position is differentiation on ledger reconciliation, which hotswap lacks (its README concedes state changed by a crashed core is lost). Shared QNX front-shell niche, so adjacent |
| G5 | same | same | the shared event window |
| G6 | adjacent | adjacent | |
| G7 | adjacent | adjacent | hotswap category unverified |
| G8 | adjacent | adjacent | |
Result: same=1, adjacent=7, so 1 + floor(7/2) = **4**. Phoenix, by the same convention: same=2 (G5, G6), adjacent=5, so 4.
**S13 recompute = 4 versus S6 = 5: does not agree** on the number, because G4 is a judgement call that S6 itself flagged as the one-gene margin. S6 also coded the same neighbor G8 'same' in the cand_0_05 report and G4 'same' here: coding is not consistent between reports.
No kill by distance is established.

## 4. Verdict 'exists': S13 view
Both halves of the candidate have public occupants:
- Shell, fd survival, upgrade: hotswap (same hackathon). QNX's own HA cookbook documents the same-pathname hot/warm standby pattern (6.5/7.0 docs, S6 only, unchecked).
- Kill with 0 lost / 0 repeated: Phoenix (team self-report).
- Replay of in-flight requests: shadow drivers (2004).
- Ledger reconcile against the used index: vhost-user inflight tracking and SPDK/DPDK resubmit (non-QNX, S6 only, unchecked; consistent with my background knowledge of the spec, but not fetched).
The combination (active standby + checkpoint + used-index reconciliation in a QNX DDK driver) was not found by S6 or me. That is a recombination of known items plus an implementation, not a new idea. I accept 'exists' at the idea level. The residual delta is the QNX/DDK transplant, plus the independent host witness and the 1000-kill scale. S6 and I agree on this.
If the lead would rather call it 'adjacent', the outcome is 'blocked', not pass: see section 6.

## 5. Saturation
S6: no hit. I verified in saturation_map.json that G2 (working/protection pair + selector + ledger) does not match the S3 example G2, and that no top-5 cluster matches both G2 and G3. **Verified no hit** (advisory anyway). SUB-restart (8 members + 4 adjacent) membership was verified in the local file: it includes hotswap, CANopy, Phoenix, Recheck, restartproof, ctucanfd, cellguard, RearGuard.

## 6. Claim audit (load-bearing = LB). 'unchecked' = external, fetch refused
| id | LB | status | note |
|---|---|---|---|
| clm_s4_1_09_001 hotswap shell + swappable core | LB (NN fact) | unchecked | README text is S6-only. Tagline and scope confirmed in field_scan 210, clm_s1ht6_044 and winner_benchmarks 587 |
| 002 hotswap rollback, 0 failed reads, 1402 reads lost | LB (NN fact) | unchecked | S6-only README quote |
| 003 hotswap field entry, 2026-11-08, SUB-restart | LB | **verified** (core) | field_scan line 210 and saturation_map SUB-restart members. The sub-claim "runs on the SDP QEMU quickstart image" is not locally confirmable |
| 004 Phoenix 0/0 of 954 | LB (NN fact) | **verified as a team self-report** | S6 quotes field_scan lines 24 and 197 accurately. The underlying numbers are S5's relay of the team's claim |
| 005 Relais mandate numbers, 1020 simulated runs | LB (NN fact) | unchecked | field_scan line 219 confirms the tagline only. 1020 runs and "QNX layer never compiled with the SDP" are S6-only |
| 008 QNX HA cookbook hot/warm standby | LB (no-QNX-support) | unchecked | 6.5/7.0 docs, not the 8.0 cookbook |
| 010 vhost-user F_INFLIGHT_SHMFD / SPDK resubmit | LB (NN fact) | unchecked | |
| 013 'None reconciles against a device-side ledger' not true in general | LB (novelty) | unchecked | agrees with the vhost-user fact above; the QNX-side absence is search-based |
| 014 gap already being worked (8-member SUB-restart) | LB | **verified** | saturation_map SUB-restart member_count 8, 4 adjacent. The classification is S5's inference |
| 015 candidate: DDKs opened Jan 2026; secpol_resmgr_attach | LB (window) | unchecked | S6 did not check. Registered as an assumption |
| 016 candidate: 'MINIX 3 restarts without client rebinding' | LB (NN fact) | unchecked | not checked by anyone. MINIX 3's reincarnation server behavior is nuanced (transparent for block drivers, not generally for char or network), so treat as overstated until sourced |
| 017 field scan: direction 05 'most crowded' | LB | **verified** | field_scan line 24 says exactly this |
| 018 saturation no-hit | LB | **verified** | see section 5 |
| 019 distance arithmetic | LB | **verified (arithmetic)** | 2 + floor(6/2) = 5 is correct under S6's coding. The coding is disputed (section 3) |
Load-bearing counts: checked (verified or failed) 6, failed 0, unchecked 8 (001, 002, 005, 008, 010, 013, 015, 016).
Non-load-bearing: 006, 007, 009, 011, 012 not individually audited (S6 external citations, unchecked).
**Candidate wording risk (no claim failed):** genome G1 says "the public QNX 8.0 CAN FD driver documents that frames ... are lost". The cited repo (clm_s3s3_003) is an entrant's driver (NikhilGogu/qnx-ctucanfd), not a QNX-published driver. Do not present it as QNX's driver in the README or video.

## 7. Untrusted content (quarantine)
S6 reports that Relais PR pages (github.com/BaptisteFaisy/relais/pull/41 and /pull/38) contain committed agent-prompt text addressed to other agents. I did not see the passage (fetch refused), and this task limits my writes to the audit files. I did not write /workspace/quarantine/. The lead should quarantine those two URLs. S6 did not follow the instructions, and neither did I.

## 8. L1 co-sign: AGREE with S7 'pass'
Serial DDK (io-char) is one of the seven listed classes (clm_s5s0_0027, DDK guide). Rules line 126 ("device drivers built with the QNX DDK") and line 175 (Stage One "reasonably applies the required APIs/SDKs") are met if the shipped devc driver is substantial. Make the DDK-built virtio-console devc driver a named, tested deliverable, not just the thing being killed. QEMU-only is allowed (line 121). Do not copy DDK sample source into the public repo (S7 X1).

## 9. L2 reason
Idea 'exists' (all four ingredients public, two in this very hackathon). Distance is 4 by my recompute, 5 by S6. Kill reason is the verdict. If re-opened, the candidate's genuine delta is the ledger reconciliation plus the host witness. Novelty is not sourced; the QNX-side absence is search-based and 8 load-bearing claims are unchecked.
