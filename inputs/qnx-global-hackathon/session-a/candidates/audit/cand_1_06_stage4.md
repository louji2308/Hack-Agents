# S13 Stage-4 audit: cand_1_06 virtio-input HID driver + hostile vhost-user device + double-fetch plugin

Auditor: S13 Evidence Auditor, 2026-11-24. Hunter report: /workspace/candidates/distance/cand_1_06.json; claims: /workspace/corpus/staging/stage4_cand_1_06.claims.jsonl.
**L2 recommendation: BLOCKED.** Nearest neighbour is within bounds, but the headline "first virtio-input / devh-virtio for QNX" rests on unverified absence claims (clm_004, 006, 007) that nobody has checked.
Any pass for this candidate would be "L2 pass vs thin corpus, not proof of novelty".

## Tool limit (read first)
No web_search tool; web_fetch refused every URL (`url_not_in_prior_context`). My re-runs were local-corpus only. Web-only sources (DMARacer paper, QNX docs, kodebooth/qnx-virtio, Toile README, NQC2) were not reachable. No suspicious or instructing content was met; nothing quarantined.

## Step 1: own queries, before opening the hunter's report (A4S.2)
Read only the record and genome first.
1. grep -i `virtio|vhost|devh-|hid` in field_scan.md and saturation_map.json: virtio hits are only HostShare, fs-9p, passerelle, Toile, Patchbay (I2C/SPI), SUB-virtio9p. No virtio-input or HID entry.
2. grep -i `HID|devh|io-hid|input driver|keyboard|TCG|plugin|double.?fetch|TOCTOU|race` in field_scan, incumbents, saturation_map: **zero matches**. No HID or double-fetch/plugin work in the visible field or the incumbent notes.
3. grep -i `virtio|vhost|hostile|malicious|emulated device|USB` in incumbents/: Agamotto (USB/PCI fuzzing in patched QEMU), symdrive.md (QEMU device model as adversary, the "cheap receipt"), ixy (virtio leg), lionsos, thunderclap. No QNX item.
4. grep -i `virtio|fuzz|hostile|device model|replay` in benchmarks/, genomes/, contrast/: no match, so no past-winner neighbour.
Neighbours found: Patchbay, Toile, HostShare family (field); SymDrive, Agamotto, Thunderclap (incumbents). Nothing closer than the hunter's nearest. **closer_neighbor_found = false** (local only; the hunter's web-found DMARacer, virtio-villain, VIA, RT-Thread and kodebooth could not be re-found by me).

## Step 2: clone-distance recompute (nearest = DMARacer, CCS 2025)
Gene text vs the neighbour's role (a Linux research tool: same three invariants, LLVM/KDFSAN instrumentation, Linux-only, no driver or demo):
G1 adjacent (systemic shared-memory races in drivers; different integrator stake), G2 adjacent (same invariants; TCG plugin on unmodified binary vs compile-time pass), G3 adjacent (violation counts vs benchmark table), G4 different, G5 adjacent (it is the window the candidate cites), G6 different, G7 different, G8 different.
same = 0, adjacent = 4 -> 0 + 2 = **2**. Hunter: 2. **Agrees.**
Contingency the hunter flagged and I cannot settle: if kodebooth/qnx-virtio src/ already holds a virtio-input driver, qnx-virtio's G2 and G8 become same and its distance rises to about 3-4 (still <= 4), but the "first virtio-input driver for QNX" headline dies. Toile lists virtio-input on a 3-month roadmap (per S6; the field_scan row I can see only shows its virtio-gpu tagline).

## Step 3: load-bearing claims (11 checked as a set: the hunter's 9 plus 008, 009)
| claim | status | note |
|---|---|---|
| clm_s4_1_06_001 (DMARacer 817 / 344) | unchecked | Paper unreachable. Same figure appears in candidate claim clm_s3s2_017 (same family, not independent). |
| clm_s4_1_06_003 (no one has applied DMARacer/NQC2 to a microkernel driver) | unchecked | Absence claim; S6 itself says it must not be marked verified. |
| clm_s4_1_06_004 (QNX 8.0 ships no virtio-input / devh-virtio) | unchecked | The 'no QNX support exists' claim. Needs an SDP install check (`ls devh-*.so`, grep virtio) or the 8.0 utilities index. QAVF (clm_005) suggests QNX-side virtio-input plumbing exists in the hypervisor product. |
| clm_s4_1_06_005 (QAVF shares input devices over VirtIO) | unchecked | QNX 7.1-era release note; applicability to 8.0 unknown. |
| clm_s4_1_06_006 (Toile lists virtio-input in its C tier) | unchecked | Toile exists (field_scan line 216, 2026-11-12); the roadmap sentence needs the README. A rival could pull it into scope before 2026-12-15. |
| clm_s4_1_06_007 (kodebooth/qnx-virtio; src/ not inspected) | unchecked | S6 admits src/ listing never fetched. This is the key fact for the "first" headline. |
| clm_s4_1_06_008 (Patchbay) | checked | field_scan line 195 matches the quoted tagline (virtio I2C+SPI, DDK, simulated back end). |
| clm_s4_1_06_009 (resfuzz) | checked | field_scan line 187 matches the quoted tagline; client-side not device-side is an inference from the tagline, consistent with it. |
| clm_s4_1_06_016 (no past-winner neighbour) | checked | My grep over benchmarks/, genomes/, contrast/ found nothing. Thin corpus. |
| clm_s4_1_06_017 (field scan has no virtio-input/HID/double-fetch entry) | checked, as scoped | My greps reproduce it. One-pass scan; absence is not evidence of novelty. |
| clm_s4_1_06_019 (NQC2 non-intrusive plugin, 8.5x) | unchecked | arXiv unreachable; S6 did not re-fetch it either. The candidate cites it as the plugin precedent. |
Counts: **checked 4, failed 0, unchecked 7.** The three "does anything QNX-side already do this" claims (004, 006, 007) are the ones the headline depends on.

## Saturation
G2 (hostile vhost-user backend + TCG-plugin double-fetch checker) and G3 (violations/crashes benchmark, naive vs hardened) match none of the top-5 clusters' (S3, S1, S2, S5, S4) example genes; top-5 membership verified in saturation_map.json. Nearest non-top-5: S7 (rank 8), S8 (rank 7). **verified_no_hit.**

## Neighbour mix (hunter list, 9)
Past winners 0; current field 3 (Patchbay, Toile, resfuzz); papers/products/repos 6 (DMARacer, kodebooth/qnx-virtio, virtio-villain, VIA/TDX hardening, RT-Thread issues, SymDrive/Bochspwn). Not a fast answer (15 queries logged). Distance <= 4 is vs a thin hackathon corpus, not proof of novelty. Note the hunter reports the hostile-virtio-device threat is already well published (VIA 2021, Intel TDX hardening, RT-Thread #11327): the novelty is the QNX port and the combination.

## L1 co-sign: AGREE (pass)
Rules: category line 126 (DDK driver); free DDK list includes HID (stage0 facts line 7); repo must be public with a visible OSS licence (line 137) and show it truly runs on QNX 8.0 (line 138); video must show the project functioning (line 144). A QEMU TCG plugin runs beside the guest (no QEMU fork needed), so the GPL-patch exposure S7 lists as X2 does not arise. Residual, not an L1 failure: X1 provenance if io-hid demo source is reused; and the DDK HID page is described as USB-based (clm_020), so whether a non-USB devh DLL is accepted by io-hid is a feasibility item, not eligibility.

## Recommendation
L2 = **blocked**. Unblock by: (a) listing kodebooth/qnx-virtio src/; (b) checking an SDP 8.0 install and QAVF for a shipped virtio-input driver; (c) re-reading Toile's README; (d) re-fetching DMARacer and NQC2 for the cited numbers.
