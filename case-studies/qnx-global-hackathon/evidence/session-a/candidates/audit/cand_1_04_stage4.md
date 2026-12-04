# S13 Evidence Audit, Stage 4 (L2): cand_1_04 Bite (startup-locked hardware watchdog, model-checked kick logic)
Auditor S13, 2026-11-24. Report audited: /workspace/candidates/distance/cand_1_04.json (S6) + /workspace/corpus/staging/stage4_cand_1_04.claims.jsonl.

**L2 recommendation: BLOCKED.** Nearest neighbor is 4 (at or below the limit), verdict 'adjacent', and no claim failed. But the two load-bearing claims that matter most are unverifiable here: "QNX 8.0 ships no i6300esb/QEMU watchdog support" and novelty of the combination. S6 itself says the first "needs a check on the actual SDP 8.0 install". Under A4.4 an unchecked load-bearing claim blocks.
Even a later pass would read "L2 pass vs thin corpus, not proof of novelty".

## 0. Tooling limit (disclosed)
In this thread web_fetch refused every URL I tried (url_not_in_prior_context), and S13 has no web_search. My re-run queries are local-corpus queries plus background knowledge. External claims stay 'unchecked'. Only local-file citations are 'verified', and the facts inside them are still S5's or the teams' self-reports.

## 1. Own queries (run BEFORE opening the S6 report, A4S.2)
Read only: candidates/cand_1_04.json, genomes/gn_cand_1_04.json.
1. grep field_scan.md for i6300|ib700|sbsa|wdt|hardware watchdog|CBMC|icount|record/replay|priority inheritance. No entry names a hardware watchdog device, CBMC or icount. Only mini-ecu ("priority inheritance, a heartbeat watchdog") and qshim / Replique (replay) hit.
2. Read the S3 cluster (35 members) in saturation_map.json and field_scan. Software watchdogs and supervisors only: qsentry, Sentinel, Latewatch, QNX Deterministic Edge Watchdog (jeffrey-graham), mini-ecu, towerwatch, SafeDash, VitalPulse ("APS & HAM self-healing"), dosekeeper ("watchdog restart"). None arms a hardware watchdog or carries a proof.
3. Proof-flavoured neighbors for the G2/G3 proof gene. In the field scan: GENESIS RT ("proof seal"), Tether ("verified arbiter"), G(E)A(L)L (Ada/SPARK), and **Tradoooo/ambre** (EDR whose bounded-deadline durability is proved "by exhaustively exploring every po[ssible]..." state) and **Tradoooo/veille** (patient monitor, alarm latency "bounded and proved by exhaustive exploration of failure states"). Ambre and Veille are not in S6's report. By tagline, both are model-checking-style receipts on QNX 8.0, so the candidate's G4 claim "none ... carries a proof" is overstated. Neither is a watchdog or driver, so by tagline their distance is est. 3 or less, not closer than S6's nearest.
4. Corpus benchmarks: the QNX India ECU-watchdog family (bitflippers finalist: software heartbeat supervisor, saturated). winner_benchmarks.md line 535 says the Pi 5 BSP release notes list "watchdog" among the working drivers: watchdog support in QNX BSPs is not absent in general.
5. winner_benchmarks.md Part B line 548 gives CBMC/Frama-C for a C core as the team's own suggested method, and line 554 says machine-checked proof is "ground nobody holds yet". Treat that sentence as the team's belief, not a sourced field fact.
6. Memory facts (S3/S2 notes, unaudited): QEMU icount is not cycle-accurate; the i6300esb model does not implement interrupt-mode expiry.
**Closer neighbor than S6's nearest (4)? No.** I found Ambre/Veille (additional, est. 3 or less on tagline only), Deterministic Edge Watchdog and mini-ecu (software, not coded by S6).
S6 report is not a fast answer: 13 query lines (9 web + 4 local), 7 neighbors.

## 2. Neighbor mix (A4.7)
7 neighbors: past winners 0 (bitflippers was searched but is not a coded neighbor); current field 3 (arbiter, qsentry, GENESIS RT); products 2 (QNX wdtkick + BSP watchdog support; QEMU icount docs); non-field repos 2 (Linux i6300esb.c / QEMU wdt_i6300esb.c; MaJerle/lwwdg). No papers.
BalaM-10/arbiter is labelled 'current field' but is **not** in field_scan.md or in the saturation_map S3 member list (I grepped both). Its membership in this hackathon rests on a README snippet S6 saw; treat as unverified.
Thin corpus: 25 past projects, one scan of the field, still growing.

## 3. Clone-distance recompute for the nearest neighbor (A4.3)
S6 nearest = BalaM-10/arbiter = 4: same=2 (G4, G5), adjacent=5, so 2 + 2 = 4. Arithmetic correct.
My coding against what is visible (README snippet via S6, field/cluster context):
| Gene | S6 | S13 | Why |
|---|---|---|---|
| G1 | adjacent | adjacent | safety-supervisor stake family |
| G2 | adjacent | adjacent | software death-notice/heartbeat watchdog vs hardware watchdog + startup lock + health-contract FSM + CBMC |
| G3 | different | different | arbiter: "prove function only, never timing"; candidate: proof report + mutation check + icount campaign |
| G4 | same | **adjacent** | The candidate's G4 positions itself AGAINST the software-watchdog cluster that arbiter belongs to. Shared field, opposite stance |
| G5 | same | same | shared event window |
| G6 | adjacent | adjacent | kill-a-process-and-it-safes vs a deliberate reboot |
| G7 | adjacent | adjacent | |
| G8 | adjacent | adjacent | |
Result: same=1 (G5), adjacent=6, so 1 + 3 = **4**.
**S13 recompute = 4 = S6 (agrees)**, by a slightly different coding path. Under either coding the nearest is at or below 4, and no neighbor reaches 5. Caveat: the arbiter coding rests on a README snippet S6 saw; I could not read the repo.

## 4. Saturation
S6: no hit. My check against saturation_map.json S3 example genes: G2 is "a supervisor/arbiter process or resmgr that stops/safes an actuator on a missed heartbeat or deadline"; G3 is "N injected faults / M missed deadlines or detection latency in us-ms under QEMU".
- The candidate's G2 contains the S3 mechanism (a client's contract lapses, so kicks stop and the system resets). It adds a startup arm-and-lock, a CBMC-verified FSM and QEMU trace equivalence, none of which are in the S3 example G2.
- Its G3 is led by a proof report with a mutation check. The 1,000-run icount campaign overlaps the S3 "N injected faults" example only.
**Verified no hit** (not a hit; G2 and G3 do not both match the example genes). This is the closest of my four to a hit. Cluster membership of qsentry, mini-ecu and Deterministic Edge Watchdog in S3 is verified in the local file. Advisory only.

## 5. Claim audit (load-bearing = LB). 'unchecked' = external, fetch refused
| id | LB | status | note |
|---|---|---|---|
| clm_s4_1_04_001 QNX 8.0 ships wdtkick, board-specific kickers in BSPs | LB (no-QNX-support) | unchecked | external QNX 8.0 utilities page. winner_benchmarks 535 independently lists "watchdog" among Pi 5 BSP drivers (local corroboration, not the same page) |
| 002 x86_64 generic BSP says run watchdog early | LB | unchecked | 'no lock feature' is absence from a snippet, so even if the page is fetched, a 'no lock' claim needs a full-page read |
| 003 hypervisor wdt-ib700 / wdt-sp805 vdevs | LB | unchecked | the cited page is 7.0; 8.0 page seen only as a snippet |
| 004 Linux i6300esb arm+lock via nowayout | LB (prior art) | unchecked | the code line is plausible and matches my background knowledge of the driver, but I did not fetch it |
| 006 lwwdg kick-only-if-all-healthy | LB (NN fact) | unchecked | |
| 007 QEMU icount determinism | LB (prior art) | unchecked | consistent with my background knowledge and the unaudited memory note |
| 008 arbiter (nearest neighbor) | LB (NN fact) | unchecked | snippet only; field membership unverified |
| 009 qsentry 800+200 drives | LB (NN fact) | unchecked | field_scan row 101 confirms the tagline "hard-deadline watchdog ... lying sensors" only. The 800/200 numbers are external |
| 010 GENESIS RT tagline | LB (NN fact) | **verified** | field_scan line 113: "Compile a machine contract into QNX 8.0 native C, verify it on target, and seal proof anyone can check offline" |
| 011 novelty by absence from 9 queries | LB (novelty) | unchecked | My local re-run agrees: field_scan has no hardware-watchdog, CBMC or icount entry. That is absence in a one-pass scan, not novelty, and I found proof-by-exhaustive-exploration neighbors (Ambre, Veille) S6 missed. Novelty must be stated as 'the combination', never 'no proof on QNX' |
| 012 'QNX 8.0 ships no i6300esb driver' not confirmed or refuted | LB (no-QNX-support) | unchecked | needs a grep of the real SDP BSP tree or the 8.0 docs. I cannot do either from this thread. Blocks L2 |
| 013 'process can disable it after boot' answered by lock/nowayout | LB | unchecked | |
| 014 8! = 40,320; 1000/40,320 = 2.48% | LB (number) | **verified** | I recomputed it. The k=8 event count is the generator's assumption, not a measurement |
| 015 saturation no-hit | LB | **verified** | see section 4 |
| 016 internal overlap with cand_1_08 | LB (dedup) | **verified** | gn_cand_1_08 G2 "kicks the hardware watchdog only if all clients pass", G8 "watchdog resmgr for QEMU ib700 or i6300esb", QEMU -icount + record/replay. Dedup or merge consideration stands |
| 005 aember PR demo precedent | not LB | unchecked | Linux guest |
Load-bearing counts: checked (verified or failed) 4, failed 0, unchecked 11 (001, 002, 003, 004, 006, 007, 008, 009, 011, 012, 013).
Candidate claims S6 did not register, still unchecked and load-bearing for G4/G5: "QEMU's i6300esb is already used in safety-community (ELISA) demos" and "QNX 8.0 and its DDK are free" (clm_s3s1_053/056).

## 6. L1 co-sign: AGREE with S7 'at-risk (L-M)'
Rules line 126 limits Low-level to "board support components or device drivers built with the QNX Driver Development Kit". No DDK class covers a watchdog, so Stage One's "reasonably fits ... reasonably applies the required APIs/SDKs" (line 175) must be argued. S7's mitigation is concrete and checkable:
- Name the startup component and the resmgr /dev/wdt by file.
- Add a README "Category fit" paragraph quoting the BSP guide.
- The video shows the QEMU i6300esb bite on the QNX guest; CBMC is secondary.
- Do not copy startup or SDK source into the repo (S7 X1); ask Q1.
My added point: the BSP-watchdog argument is stronger than for most non-DDK candidates, since QNX BSP pages list watchdog support, and S6's wdtkick finding supports this. The same finding weakens the novelty premise.

## 7. L2 reason
Distance fine (4, agrees), verdict 'adjacent', saturation no hit, no claim failed. Blocked because the 'no QNX support' claim and the novelty claim are unverified. Two follow-ups would unblock:
(a) grep the real SDP 8.0 BSP/startup tree and docs for i6300esb/ib700 kicker modules.
(b) read arbiter, Ambre and Veille to confirm the proof and hardware-watchdog absence.
Restate novelty as 'the combination: startup lock + health-contract FSM + CBMC + icount-reproducible bite'.
