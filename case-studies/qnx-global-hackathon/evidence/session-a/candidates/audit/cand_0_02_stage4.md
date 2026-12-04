# S13 Stage 4 audit: cand_0_02 Hardware root of trust (TPM 2.0 driver, measured boot)
Auditor: S13 Evidence Auditor, 2026-11-24. Report audited: /workspace/candidates/distance/cand_0_02.json; claims /workspace/corpus/staging/stage4_cand_0_02.claims.jsonl.

## 0. Limits and disclosures (read first)
- **No web access for this seat.** I have no search tool, and web_fetch refused every URL I tried (qnx.devpost.com, github.com/wolfSSL/wolfTPM, arxiv.org/abs/2404.16075, the QNX 8.0 secure_boot page): "url_not_in_prior_context". So my A4.2 re-run was local only (corpus, uploads, memory, rules snapshot). I could not re-check any web-sourced claim at its source. Those stay `unchecked`, and under A4.4 that blocks L2.
- Order (A4S.2): I read only the candidate record and genome, ran queries Q1-Q3 below, and only then opened the distance report and claims file. Q4-Q5 were run after reading the report and are marked so.
- Contamination note: a grep of /mnt/memory for generic TPM terms (my Q3) also printed the S6 memory note for cand_1_02. It did not concern cand_0_02 but it is another seat's output; I did not use it for this candidate.

## 1. My own queries (own, independent of the hunter's log)
| # | when | query (local) | result |
|---|---|---|---|
| Q1 | before report | grep -i 'tpm\|attest\|measured boot\|root of trust' over /workspace/corpus | field_scan.md row 02: "none"; line 15 "TPM/attestation driver" empty; incumbents/qemu-emulated-devices.md: no SPI TIS in QEMU, tpm2-tss QNX build since 2019 (clm_s1rlf_53). No past-winner file. |
| Q2 | before report | grep 'tpm\|attestation\|secure boot\|measured boot' restricted to files named *ht6* / *qnxindia26* (benchmarks, genomes) | zero hits outside staging claims: no past QNX winner with TPM/attestation. |
| Q3 | before report | grep 'TPM\|attestation\|measured' over /mnt/memory (all stores) | only this run's own notes (state_snapshot, s5 findings, s3/s4 platform facts: QEMU tpm-tis + swtpm, wolfTPM lists QNX). No Grandmaster-corpus prior project. |
| Q4 | after report | grep field_scan.md for SBOM/attest/provenance entries | qbom, ifscan, qnx-cbom, MD-Confirm RTOS, funes-the-memorious, as the hunter lists. Nothing closer. |
| Q5 | after report | grep winner_benchmarks.md Part B for TPM / secure boot / attest | only the supplied direction text itself (lines 565-569, 617). |
Not re-runnable by me: all web/GitHub/Devpost queries (see section 0).

**Closer neighbor than the hunter's nearest (distance 4)?** No. Nothing in the local corpus is closer. I cannot rule out web neighbors the hunter missed.

## 2. Recompute of nearest-neighbor clone distance
Nearest public neighbor: Linux TPM stack (tpm_tis/tpm_crb + IMA + tpm2-tools/Keylime), coded against gn_cand_0_02 (S5-coded, unaudited).
| gene | hunter | mine | reason |
|---|---|---|---|
| G1 | same | same | prove which software ran |
| G2 | same | same | TIS/CRB char device + RM + IMA PCR extend + log + verifier; secpol/pathtrust are the only extras |
| G3 | same | same | log replays to PCR, patched binary changes PCR, reject |
| G4 | different | different | 0_02 records no team position |
| G5 | different | different | no hackathon window for Linux |
| G6 | same | same, weak | the one-byte-tamper demo is documented for the TPM-Attest paper (clm_007), not for the Linux stack itself; I accept it as the stack's usual demo and note the coding is generous |
| G7 | different | different | |
| G8 | adjacent | adjacent | |
Distance = 4 same + floor(1/2) = **4**. Agrees. Even on the most adversarial coding I can defend, G4/G5/G7 cannot be 'same' for a Linux product, so the cap is 4. The arithmetic is right, and the coding is consistent with the genome text.
Sibling note (not a public neighbor, and not counted): cand_1_13 sits at 4, borderline 5, against 0_02 (see cand_1_13 audit); cand_1_02 at about 3-4. Dedup is the lead's call.

## 3. Neighbors by kind (hunter's report, 8 neighbors)
Past QNX winners: 0. Current field: 3 (qbom, MD-Confirm, funes). Papers/products/repos: 5 (Linux stack, TPM-Attest paper, wolfTPM, tpm2-tss, QNX secure boot). Verdict 'adjacent', not 'exists'. Not a fast answer (15 queries, neighbors outside the input files). A pass would be "vs thin corpus, not proof of novelty": the corpus is 2 past events (25 benchmark records) plus a one-pass 171-entry field scan, and the field closes 2026-12-15.

## 4. Load-bearing claims (novelty / no-QNX-support / nearest-neighbor facts / field numbers)
| claim | status | note |
|---|---|---|
| clm_s4_0_02_001 'No QNX TPM support turned up' | **failed (as worded)** | Overbroad. The team's own incumbents note (qemu-emulated-devices.md l.23, clm_s1rlf_53) and clm_s3s4_013 show TPM libraries exist on QNX (tpm2-tss QNX build, wolfTPM). Defensible form: "no QNX-native /dev/tpm0 resmgr or measured-boot entry found; userspace tpm2-tss and wolfTPM exist". Absence part is unverifiable by me. |
| _002 no SPI TIS in QEMU | unchecked | Restates clm_s5s0_0039 (meson.build); not re-fetched; circular with S5's claim. |
| _003 tpm2-tss QNX build | unchecked | Cited source is a personal fork (fengxingwei369/tpm2-tss, 2.3.0-dev), not upstream. Needs the upstream CHANGELOG (clm_s1rlf_53). |
| _004 wolfTPM lists QNX | unchecked | README not fetched; 'not a resmgr' is inference. |
| _005 QNX 8.0 secure boot page | unchecked | One-page absence of TPM. |
| _006 Linux QEMU+swtpm /dev/tpm0 | unchecked | |
| _007 TPM-Attest (arXiv 2609.20909) | unchecked | |
| _008 event-log replay is standard (tpm-js) | unchecked | |
| _009 field: no TPM entry, adjacent qbom etc. | checked | Matches field_scan.md rows 15 and 21; my Q1/Q4 reproduce it. Counts the team's one-pass scan, not independent fact; funes coded from a tagline only. |
| _010 no past winner uses TPM | checked | Reproduced (Q2). |
| _011 saturation hit = false | checked | I read the top-5 example G2/G3 in saturation_map.json (S3 actuator-safing resmgr + N faults; S1 trace->timeline; S2 regex scans; S5 one-command harness/MCP; S4 alarm engine + latency). cand_0_02's G2/G3 match none. |
| _012 three internal TPM siblings | checked | one_liners of 1_02/1_05/1_13 read. |
| _015 distance 4 | checked | Recomputed (section 2). |
Not load-bearing (listed): _013 rules quote, checked against the rules snapshot l.185; _014 ISO/SAE 21434 + 'wins' claim, unchecked (stake claim).
**Counts (load-bearing): checked 4, failed 1, unchecked 7** (12 in total).

## 5. Saturation
No hit. My comparison of G2 and G3 against all five top-5 clusters' example genes found no cluster where both match (section 4, _011). Cluster membership was not needed since there is no hit. Verified no hit.

## 6. L1 co-sign
**Agree: at-risk.** The category text (rules snapshot l.126) is "board support components or device drivers built with the QNX Driver Development Kit". A TIS-MMIO resmgr is not one of the seven DDK guide classes, so a literal screener could fail it; the resmgr-as-driver and startup-as-BSP reading is reasonable and the mitigation is checkable (named resmgr/dispatch files, category-fit paragraph, Q1 to organizers, QEMU is allowed per l.121). Added: the title "Hardware root of trust" overclaims for a software TPM under swtpm. The mitigation to drop 'hardware' and 'SPI' is needed. Also the team should not rely on the S5 text "no QNX TPM support".

## 7. L2 recommendation: **blocked**
Not 'fail': nearest 4 (<5), verdict not 'exists', no verified saturation hit. Not 'pass': 7 load-bearing claims unchecked (web sources I could not open) and one failed as worded (_001). Unblock by: (a) a thread with web access re-fetching _002-_008 and re-running the 8 hunter queries for a closer neighbor, (b) restating the 'no QNX TPM support' sentence as above, (c) pointing _003 at upstream. The seat's unsourced veto applies to any promotion that quotes "no QNX TPM support" until then. Honest weakness the judges will see: mechanism, receipt and demo are textbook Linux IMA; novelty is the QNX port only.
