# S13 Stage-4 audit: cand_0_04 Foreign drivers as isolated QNX processes (shim)

Auditor: S13 Evidence Auditor, 2026-11-24. Hunter report: /workspace/candidates/distance/cand_0_04.json (verdict 'exists', contamination_flag true); claims: /workspace/corpus/staging/stage4_cand_0_04.claims.jsonl.
**L2 recommendation: FAIL.** My recompute gives CANopy 5 (in-field, this hackathon) and dev-can-linux 4-5; the hunter's verdict is 'exists'; the candidate's own text already concedes io-sock/Genode/LinuxKPI as prior art. The fail does not depend on any web-only claim I could not check: it rests on the field_scan rows for CANopy and the candidate's own supplied text.
(If someone recodes CANopy G6 to adjacent, distance falls to 4, and the 'exists' verdict plus 5 unchecked claims would still keep this from passing.)

## Tool limit (read first)
No web_search tool; web_fetch refused every URL (`url_not_in_prior_context`). Re-runs were local-corpus only. No suspicious or instructing content was met; nothing quarantined.

## Step 1: own queries, before opening the hunter's report (A4S.2)
1. grep -i `io-sock|dev-can-linux|FreeBSD|netbsd|rump|linux driver|LKL|DDE` in incumbents/, benchmarks/, genomes/, contrast/: no corpus hit (only winner_benchmarks.md text).
2. grep winner_benchmarks.md `io-sock|FreeBSD|Linux-derived|dev-can-linux|CANopy`: line 577-580 is the candidate's own thesis, which names io-sock (FreeBSD 13.2), "Genode's driver environments and FreeBSD's LinuxKPI" as "known approaches"; line 475 Termite (FreeBSD driver generation), line 480 SymDrive (Linux vs FreeBSD driver comparison).
3. grep field_scan.md `io-sock|FreeBSD|Linux-derived|dev-can-linux|CANopy|shim|foreign|compat`: row 04 ("CANopy runs QNX's libcan dev-can-linux under SLM; qshim and QSplintNX sit in front of an unmodified driver"), EtherQ (io-sock-bpf), oscraft (FreeBSD ABI OS), port entries (WAMR, zenoh, PX4).
4. Read field_scan rows for CANopy (line 194), ctucan (189), qshim (185), Phoenix (197).
Neighbours found: CANopy (+ dev-can-linux via row 04), qshim/QSplintNX, io-sock (the candidate's own bar), SymDrive/Termite. Nothing closer than the hunter's nearest. **closer_neighbor_found = false.**

## Step 2: clone-distance recompute (nearest = CANopy)
My coding of CANopy (field_scan line 194: "SLM restarts it, 100 RX and 100 TX frames match byte-exact"; row 04: it runs the Linux-derived dev-can-linux) against the cand_0_04 genome:
G1 different (incident evidence vs catalog growth), G2 adjacent (SLM-supervised Linux-derived driver vs a general shim + resmgr + secpol), G3 adjacent (same crash-restart receipt, no zero-lines or perf comparison), G4 different, G5 same (same hackathon window gene), G6 same (kill -9 the driver, it returns: the same demo), G7 same (Low-level, resmgr/isolation/DDK-style), G8 same (QEMU-only).
same = 4, adjacent = 2 -> 4 + 1 = **5**. Hunter: 5. **Agrees.** Kill threshold (>= 5) reached. Sensitivity: G6 or G7 recoded adjacent -> 4.
dev-can-linux (hunter 4): plausible recode G1 same, G2 same (it is a Linux kernel API shim with a libcan front end), G4 same (GPL licensing exposure), G8 same, G3/G7 adjacent -> 4 + 1 = 5. So two neighbours reach 5 on a plausible coding. The hunter's own recode note says the same.

## Step 3: load-bearing claims (8 as listed by the hunter)
| claim | status | note |
|---|---|---|
| clm_s4_0_04_001 (dev-can-linux, Linux CAN drivers on QNX 8.0) | unchecked | Repo unreachable (S6 got a rate-limit). Corroborated: field_scan row 04 names QNX's libcan dev-can-linux as what CANopy runs. |
| clm_s4_0_04_003 (CANopy runs it under SLM, kill/restart, byte-exact) | checked | field_scan line 194 and row 04 agree. PID numbers and the GPL note were not verified (Devpost page unreachable). |
| clm_s4_0_04_004 (QNX io-sock: "few to no code changes") | unchecked | Exact quote needs the QNX page; consistent with the candidate's own "minimal changes" claim (clm_s5s0_0047, stage0 facts line 46). |
| clm_s4_0_04_005 (ure sample shows extra changes, so not zero) | unchecked | Docs unreachable. |
| clm_s4_0_04_006 (io-sock drivers share the io-sock process) | unchecked | Inference from two doc pages; S6 notes multiple io-sock instances may be possible, which weakens the "genuine difference". |
| clm_s4_0_04_013 (empty in field is not "no prior art") | checked | field_scan row 04 quote matches; the logic (field-only absence) is sound. |
| clm_s4_0_04_014 (io-sock now FreeBSD 13.3, candidate says 13.2) | unchecked | Candidate side confirmed (winner_benchmarks.md line 580 says 13.2); the QNX release note is unreachable. Minor. |
| clm_s4_0_04_017 (clone-distance table) | checked | Recomputed above: CANopy 5 confirmed; coding is a judgement. |
Counts: **checked 3, failed 0, unchecked 5.**

## Saturation
Top-5 (S3, S1, S2, S5, S4) verified in saturation_map.json. G2 (API shim + resmgr + one driver per process + secpol/restart + conformance tests) and G3 (zero lines changed, native-vs-foreign perf, crash-restart) match no top-5 cluster's example G2/G3; overlap only with S8 (rank 7) and SUB-restart. **verified_no_hit.** Saturation is not the reason for the fail; CANopy distance and the existing-mechanism verdict are.

## Neighbour mix (hunter list, 8)
Past winners 0; current field 2 (CANopy; qshim/QSplintNX counted as one row); papers/products/repos 6 (dev-can-linux, io-sock, Genode DDE-Linux, rump kernels, Haiku, devnp-shim). Not a fast answer (14 queries), but contamination_flag is true (the idea comes from the team's own study, which cites io-sock). The zero past-winner neighbours say little: the corpus is thin. This is not a verdict that anything is "new".

## L1 co-sign: AGREE (at-risk)
Rules: line 133 allows third-party integrations only if authorised under their licence terms; line 156 requires submission to be the entrant's original, solely owned work; line 137 requires a visible OSS licence in the repo; line 126 requires DDK-built drivers (resmgr front end is the DDK link; the Network DDK sanctions the FreeBSD route). S7's mitigation (only BSD/MIT/Apache sources, SPDX table, shim and resmgr as new in-window work, Q3) is concrete and checkable. Agree.

## Recommendation
L2 = **fail** (CANopy distance 5 on my recode; dev-can-linux and io-sock already cover Linux-CAN and FreeBSD-network reuse; the hunter's verdict is 'exists'; the candidate's own "zero lines changed" edge over QNX's wording is thin). I did not ask for the repos to be opened because the fail holds on the local rows alone.
