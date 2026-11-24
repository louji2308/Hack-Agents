# S13 Stage 4 audit: cand_1_13 TPM measured boot + secpol-gated resource-manager broker
Auditor: S13 Evidence Auditor, 2026-11-24. Report: /workspace/candidates/distance/cand_1_13.json; claims /workspace/corpus/staging/stage4_cand_1_13.claims.jsonl.

## 0. Limits and disclosures
- **No web access for this seat** (no search tool; web_fetch refused every URL: url_not_in_prior_context). wolfTPM, tpm2-abrmd, go-tpm2, Fraunhofer, QSplintNX README, QNX docs and the CRA sources could not be opened. Their claims stay `unchecked` and block L2 under A4.4.
- Order (A4S.2): record and genome first; Q1-Q3 before opening the report; Q4-Q5 after.

## 1. My own queries
| # | when | query | result |
|---|---|---|---|
| Q1 | before | grep -i 'tpm\|secpol\|measured boot\|attest\|broker' over /workspace/corpus | field_scan row 02 none; QSplintNX listed in section 4 (secpol-gated interposing resmgr for QNX 8 drivers); Blueprint, Four Eyes, Tamis, secforge (secpol tools); qemu incumbents (swtpm + TIS exist). |
| Q2 | before | grep 'secpol\|broker\|pathtrust' in benchmarks/genomes/contrast (past winners) | no match. No past QNX winner is a secpol broker or TPM project. |
| Q3 | before | grep /mnt/memory for TPM/measured/attestation | own-run notes: QEMU tpm-tis + swtpm, wolfTPM lists QNX (clm_s3s4_013). Also showed me the S6 note for cand_1_02 (not this candidate; not used). |
| Q4 | after | grep devpost_rules.txt for 'startup and boot customization' | l.185 confirms the bonus text (security policies, resource managers, startup/boot customization named). |
| Q5 | after | read saturation_map top-5 G2/G3 | S3 G2 'supervisor/arbiter or resmgr that safes an actuator; AI proposes, kernel gate decides (secpol, resmgr)' with G3 'N injected faults / missed deadlines': 1_13's G3 (ATTEST OK/FAIL, handle leak counts, policy denial) differs. |
**Closer neighbor than the hunter's nearest (4, internal sibling cand_0_02; public nearest 2, wolfTPM)?** No. QSplintNX (distance 1) is the in-field neighbor for the secpol-gated broker trick; no closer one exists in the local corpus.

## 2. Recompute
Nearest neighbor: internal sibling cand_0_02 (S5-coded gn_cand_0_02, unaudited). It is not public prior art, but the hunter listed it as a neighbor, so it is scored.
G1 adjacent; G2 adjacent (same skeleton: startup PCR extend + event log, TIS resmgr over swtpm, host verifier, secpol; 1_13 adds TAB/RM per-OCB handles and per-command-class gating); G3 adjacent (same core: one-byte flip -> FAIL, log replay equals quote; 1_13 adds handle-leak and policy-denial receipts); G4 different; G5 different (0_02: hackathon window; 1_13: CRA dates + DDK opening, so 'adjacent' is defensible); G6 same (the one-byte-flip split screen); G7 same; G8 adjacent.
My coding: 2 same (G6, G7) + floor(4/2 adjacent: G1, G2, G3, G8) = **4**. With G5 adjacent: 2 + floor(5/2) = 4. With G2 'same': 3 + floor(3/2) = 4; with G2 and G3 both 'same': 4 + floor(2/2) = **5**. So the result is 4 on the hunter's and my coding, and 5 under a strict G2+G3 coding. **Agrees (4), borderline.** This is a dedup question inside the team's pool and the lead should rule on it: if internal siblings count as neighbors, 0_02 and 1_13 are close to a clone pair. Public nearest: wolfTPM 2 (agrees: G1, G2, G4, G5 adjacent -> 2); abrmd 1; go-tpm2 1; Fraunhofer 1; QSplintNX 1.

## 3. Neighbors by kind
Hunter's 10: internal siblings 3 (cand_0_02, cand_1_02, cand_1_05; unpublished, not prior art); public 7: past winners 0; current field 2 (QSplintNX, MD-Confirm); papers/products/repos 5 (wolfTPM, tpm2-abrmd, go-tpm2, Fraunhofer measured-boot-tools, QNX secure boot). Verdict 'adjacent'. Not a fast answer (8 web + 4 local queries, the hunter notes what it did not search). A pass would be "vs thin corpus, not proof of novelty".

## 4. Load-bearing claims
| claim | status | note |
|---|---|---|
| _001 wolfTPM lists QNX | unchecked | README not opened. |
| _002 tpm2-abrmd / kernel RM isolate per connection | unchecked | |
| _003 tpm2-tss-engine 'Fix QNX build issues' | unchecked | |
| _004 go-tpm2 | unchecked | |
| _005 Fraunhofer / TPMSpy | unchecked | |
| _006 QSplintNX secpol-gated broker | unchecked | Existence, hackathon membership and gist ('virtual patching ... at the message-passing layer') match field_scan.md section 4; the secpol/devctl detail is from the README and was not fetched. The hunter says it only searched the web; the repo is in field_scan.md. |
| _007 field: TPM cell empty | checked | field_scan rows 15/21; reproduced (Q1). |
| _008 no past winner mentions TPM/measured boot/attest | checked | Reproduced (Q2); the hunter's keyword-miss caveat stands. |
| _009 sibling 0_02 at distance 4 (borderline 5) | checked | Recomputed (section 2). |
| _010 QNX secure boot = verify-then-execute | unchecked | One-page absence. |
| _011 'no QNX-shipped TPM driver/resmgr' (candidate's own, conf 0.4) | unchecked | Cannot be checked without the QNX Software Center package list / 8.0 utilities reference (the hunter did not search either). A closed-source QNX or BSP-vendor TPM driver would kill the novelty. This is the key open 'no QNX support exists' claim for the team. |
| _012 one-liner 'The only QNX TPM 2.0 stack ...' | **failed** | Self-contradicted locally: the candidate's own G4 text names wolfTPM's QNX support as nearest prior art, and its own clm_s3s4_013 registers it. 'Only' is unsupportable; restate as "a QNX-native resource-manager broker with startup measurement and secpol command gating". |
| _013 saturation: no hit | checked | Q5 / all five clusters. |
Not load-bearing (listed): _014 CRA dates (2026-09-11 reporting, 2027-12-11 obligations) and QNX ISO 21434, unchecked; _015 candidate G3 receipts are design targets, not results (assumption).
**Counts (load-bearing, 13): checked 4, failed 1, unchecked 8.**

## 5. Saturation
No hit (verified no hit). Theme overlap only (resmgr/secpol with S3, secpol linters with S2).

## 6. L1 co-sign
**Agree: at-risk.** Rules l.126 reads "built with the QNX Driver Development Kit"; this candidate has no DDK class (ddk_framework 'resmgr + MMIO TIS, no natural DDK class'). Reasonable-fit reading: TIS resmgr as device driver + pre-kernel startup client as board support component. S7's mitigation is checkable (category-fit paragraph, named files such as startup/tpm_measure.c, drv/tpm_rm.c, policy/tpm.secpol, host/verify.py, no SDK/BSP source in repo (X1), Q1). Extra condition from this audit: any 'only QNX TPM stack' wording must go, since a screener can falsify it in one search.

## 7. L2 recommendation: **blocked**
Not 'fail' (public nearest 2; sibling 4 (5 under strict coding), verdict adjacent, no saturation hit). Not 'pass': one failed load-bearing claim (_012), 8 unchecked (web sources and the key 'no QNX-shipped TPM driver' claim _011). Unblock by: web-enabled re-fetch of _001-_006 and _010, a check of the QNX Software Center / 8.0 docs for a shipped TPM driver (_011), rewording _012, and the lead's dedup ruling on the 0_02/1_02/1_13 cluster (the 5 vs 4 borderline). Seat veto 'Unsourced' applies to any promotion that quotes 'only' or 'no QNX-shipped equivalent'.
