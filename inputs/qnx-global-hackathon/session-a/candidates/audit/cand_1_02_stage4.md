# S13 Stage 4 audit: cand_1_02 Measure-later boot (TPM off the rear-camera critical path)
Auditor: S13 Evidence Auditor, 2026-11-24. Report: /workspace/candidates/distance/cand_1_02.json; claims /workspace/corpus/staging/stage4_cand_1_02.claims.jsonl.

## 0. Limits and disclosures
- **No web access for this seat** (no search tool; web_fetch refused every URL: url_not_in_prior_context, including qnx.devpost.com and the QNX docs). My re-run is local only. Web-sourced claims cannot be verified by me and stay `unchecked`; per A4.4 they block L2.
- Order (A4S.2): record and genome read first; Q1-Q3 run before opening the report; Q4-Q5 after.
- **Contamination:** my Q3 grep of /mnt/memory printed the S6 memory note for cand_1_02 (prior-art list: coreboot, TBS, fstart, wolfTPM, QNX secure boot) before I opened the report. Q3's result is therefore not independent. Q1, Q2, Q4, Q5 are.

## 1. My own queries
| # | when | query | result |
|---|---|---|---|
| Q1 | before | grep -i 'tpm\|measured boot\|attest\|PCR' over /workspace/corpus | field_scan row 02 'none'; qemu incumbents note (swtpm + TIS exist, no SPI TIS); no past-winner hit. |
| Q2 | before | grep 'tpm\|attestation\|secure boot\|measured boot' in benchmarks/genomes of QNX India 2026 and HT6 2025 | none. |
| Q3 | before (not independent, see 0) | grep /mnt/memory for 'TPM\|measured\|attestation' | own-run notes; S6 note for this candidate; wolfTPM lists QNX. |
| Q4 | after | grep field_scan.md for rear\|camera\|boot time\|2 s | RearGuard (S3, rear image within 2 s) and Phoenix Driver (S8, rear-camera driver survives kill); nothing on TPM or boot-time measurement. |
| Q5 | after | grep stage0_feasibility_facts.md and winner_benchmarks.md for TPM/startup/boot hooks | QEMU tpm-tis + swtpm feasible (clm_s5s0_0039/0040); winner_benchmarks only has the supplied direction 02 text. |
**Closer neighbor than the hunter's nearest?** No new neighbor beyond the hunter's list; but my coding of the hunter's nearest differs (section 2). Web-side re-run not possible.

## 2. Recompute
Hunter's nearest: RearGuard (distance 3, tagline-coded). Check of the coding against gn_cand_1_02:
- **G5 miscoded.** The hunter gave 'same' for RearGuard and qbom. cand_1_02's G5 is "discrete-TPM reset/interposer attacks reproduced in 2026" (security-review window, 2026-08), not the hackathon window. Both are 'different' (or at most 'adjacent').
- RearGuard: G1 adjacent (same 2-s rear-camera stake), G2 different, G3 different, G4 different, G5 different, G6 adjacent, G7 adjacent, G8 adjacent. 0 same + floor(4/2) = **2** (hunter: 3).
- qbom: G1, G7, G8 adjacent -> floor(3/2) = 1 (hunter: 2).
- coreboot: G1, G2, G3 adjacent -> 1 (agrees). If G2 and G3 were coded 'same' (the deferral mechanism and replay receipt do exist there): 2 same + 0 = 2. fstart: G2, G3, G8 adjacent -> 1. TBS 0. wolfTPM: G1, G2, G4 adjacent -> 1. QNX docs: G1, G4, G7 adjacent -> 1.
My nearest: **2** (RearGuard; coreboot also 2 under the strict coding). Differs from the hunter by 1, from a G5 error. Same side of the threshold (<=4), no verdict change. recompute_agrees = false. Sibling note: cand_0_02 vs cand_1_02 is about 3-4 on my coding (shared swtpm/TIS resmgr/verifier/one-byte-flip core); not a public neighbor. Dedup is the lead's call.

## 3. Neighbors by kind (8)
Past winners 0. Current field 2 (RearGuard, qbom). Papers/products/repos 6 (coreboot, TF-A/U-Boot write-up, fstart PR, Microsoft TBS, wolfTPM, QNX secure boot/CAR docs). Verdict 'adjacent'. Not a fast answer (10 web queries + 5 local, neighbors outside input files). A pass would be "vs thin corpus, not proof of novelty": 25 past-event benchmark records and a one-pass field scan; the hunter itself notes that distance understates that G2 deferral and G3 replay exist publicly.

## 4. Load-bearing claims
| claim | status | note |
|---|---|---|
| _001 field: no TPM/measured-boot entry | checked | field_scan rows 15/21; reproduced (Q1/Q4). Team's one-pass scan, not independent fact. |
| _002 TPM not in top-5 clusters | checked | saturation_map.json top-5 = S3, S1, S2, S5, S4; no TPM members. |
| _003 FMVSS 111 '2.0 s' | unchecked | cornell.edu 49 CFR 571.111 not fetched. Matches my background knowledge, which is not a source check. |
| _004 TPM 200 ms p50 / 600 ms p95 | unchecked | Benchmark number. Secondary Substack summary of a Chrome study; it is a signature latency, yet G1/G2 use it to say 'the TPM is the slowest device' and to size M/D/1 (S=200 ms -> 5 req/s). PCR_Read/GetRandom are not that slow. Overreach even if the number is right; the candidate's own PCR_Extend cost is unsourced (clm_s3s1_027). |
| _005 Linux 20 ms polling backoff (TPM-FAIL) | unchecked | |
| _006 TF-A -> U-Boot deferred extend | unchecked | |
| _007 coreboot cached-then-applied log | unchecked | |
| _008 Microsoft TBS 4 priority levels | unchecked | |
| _010 wolfTPM lists QNX | unchecked | |
| _012 QNX 8.0/7.0 secure boot = verify-then-boot | unchecked | The 'no TPM measured-boot page' part is a search absence. |
| _015 Fraunhofer / tpm2-tools verifiers | unchecked | |
| _016 fstart PR 150 | unchecked | |
| _018 no past winner uses TPM/measured boot/fast boot | checked | Reproduced (Q2). |
| _019 novelty: 'no QNX implementation joins ...' | unchecked | **Circular sourcing:** the cited source is the hunter's own queries_run log. Absence only; I cannot re-run the web queries. Unsourced veto applies to this claim. |
Not load-bearing: _009 tpm-js, _011 QEMU TPM (consistent with incumbents note, not re-fetched), _013 CAR guide milestone, _014 TPM-reset paper (G5 window), _020 QNX ISO 21434 certification (all unchecked); _017 rules quote checked against the rules snapshot (l.185 lists startup and boot customization).
**Counts (load-bearing, 14): checked 3, failed 0, unchecked 11.**

## 5. Saturation
No hit (verified no hit). G2 (startup hash log + TIS resmgr priority queue + deferred replay) and G3 (host verifier PASS/FAIL + traced command counts) do not match both example genes of any top-5 cluster. RearGuard is S3 by theme only.

## 6. L1 co-sign
**Agree: at-risk.** Rules l.126 reads "built with the QNX Driver Development Kit"; this candidate itself says no free-DDK class covers TPM. The two reasonable readings (TIS resmgr as a device driver; startup hashing as a board support component) are both argued by S7 with checkable deliverables (named startup hook and TIS files, category-fit paragraph, no SDK/BSP source in repo, Q1). Add one condition: replacing procnto's startup needs custom-startup feasibility on the free SDP, which is feasibility not L1; X1 (no BSP/startup source in the repo) must hold.

## 7. L2 recommendation: **blocked**
Not 'fail' (nearest 2-3 <5, verdict adjacent, no saturation hit). Not 'pass': 11 of 14 load-bearing claims are unchecked web sources, including the novelty claim (_019, circular). Unblock by a web-enabled re-fetch of _003-_008, _010, _012, _015, _016 and a re-run of the hunter's queries 4, 8, 9, 10 for newer entries. Also drop the 'slowest device' framing or source it for the actual commands used. The 2-s framing plus the QNX composition is the only delta; every ingredient has public prior art.
