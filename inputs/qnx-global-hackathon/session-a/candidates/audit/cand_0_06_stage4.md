# S13 Stage-4 audit: cand_0_06 "DMA you cannot escape" (smmuman containment + adversarial device)

Auditor: S13 Evidence Auditor, 2026-11-24. Hunter report: /workspace/candidates/distance/cand_0_06.json; claims: /workspace/corpus/staging/stage4_cand_0_06.claims.jsonl.
**L2 recommendation: BLOCKED** (nearest neighbour is within bounds, but 8 of 13 load-bearing claims could not be checked by me; see "Tool limit").
Any pass for this candidate would be "L2 pass vs thin corpus, not proof of novelty".

## Tool limit (read first)
I had no web_search tool. web_fetch refused every URL with `url_not_in_prior_context` (tried qnx.devpost.com, github API, the nife PR and others). So I could not open any primary web source. My re-run queries were over the local corpus only (field_scan.md, saturation_map.json, incumbents/*.md, benchmarks/, genomes/, contrast/, winner_benchmarks.md, stage0 facts). Local incumbent notes written by S5 corroborate several web claims, but they come from the same family of sources and are themselves unaudited, so I count them as "corroborated", not "verified". No injected or suspicious instructions were seen; nothing was quarantined.

## Step 1: own queries, run before opening the hunter's report (A4S.2)
Read only the record and genome first. All four were local, because no web access was available.
1. grep -i `smmu|iommu|VT-d|DMAR|thunderclap` in benchmarks/, genomes/, incumbents/, contrast/: matched only the incumbents (qnx-smmuman, thunderclap, qemu-emulated-devices); no past-winner hit.
2. grep field_scan.md `typed.?mem|canary|rejected|containment|smmu|iommu|DMA`: row 06 ("none"; adjacent fs-9p/passerelle/hostshare, vcockpit, MD-Confirm), plus the "Empty in the visible field" line naming IOMMU/smmuman DMA containment.
3. grep field_scan.md `edu|MD-Confirm|vcockpit|dma-buf`: found edu-kit (S8, 2026-11-15, QNX PCI-driver codelab on QEMU edu).
4. Read incumbents/thunderclap.md and qnx-smmuman.md, qemu-emulated-devices.md: Thunderclap (paper), smmuman (product), QEMU vIOMMU models (VT-d on q35, SMMUv3 on virt).
Neighbours I found: edu-kit, HostShare/fs-9p/passerelle, Thunderclap, smmuman. I found nothing closer than the hunter's nearest. **closer_neighbor_found = false.** (Web queries were not possible, so this is weak; S6's web finds such as nife PR #1676 could not be re-found by me.)

## Step 2: clone-distance recompute (nearest = edu-kit)
My coding vs the actual source (field_scan row for edu-kit; the repo was not openable):
G1 different, G2 adjacent (same QEMU edu device, same PCI-driver shape; no IOMMU shown), G3 different, G4 different, G5 same (same hackathon window gene), G6 different, G7 same (Low-level, same rubric lines), G8 same (QEMU-only; the hunter said adjacent).
same = 3 (G5, G7, G8), adjacent = 1 (G2) -> 3 + floor(1/2) = **3**. Hunter: 3. **Agrees.**
Coding sensitivity: nife PR #1676 (hunter 2, PR unreadable to me). Plausible recode G1 same, G3 same (canary escape test), G8 same, G2 adjacent, G6 adjacent -> 3 + 1 = 4. Still <= 4, but it is the real margin, and out-of-hackathon neighbours are structurally capped near 2-4 by the fixed definition. The hunter's dissent note (veto prong "core mechanism plus same stakes exist publicly") is left for the lead; I do not overrule it. No neighbour reaches 5 on my coding.

## Step 3: load-bearing claims (13 checked as a set)
Checked = compared with an accessible local source; unchecked = source is web-only and unreachable.
| claim | status | note |
|---|---|---|
| clm_s4_0_06_001 (no QNX entry uses smmuman) | checked, as scoped | Supported by field_scan row 06 and my greps (no match in field, benchmarks, genomes). Scope: one-pass scan; absence is not evidence of novelty. S6's 9 web queries not re-run. |
| clm_s4_0_06_002 (smmuman docs: unrestricted until programmed) | unchecked | Primary doc unreachable. Corroborated by incumbents/qnx-smmuman.md (S5, same wording). |
| clm_s4_0_06_003 (rejected-DMA records via smmu_xfer_notify) | unchecked | Same. Teardown confirms records retrievable by clients; API names not confirmed. |
| clm_s4_0_06_004 (TI BSP 'smmu' option) | unchecked | No local corroboration. |
| clm_s4_0_06_005 (VT-d granularity limit) | unchecked | Corroborated by qnx-smmuman.md "VERIFIED (limit)" (S5); not primary-checked. |
| clm_s4_0_06_006 (Thunderclap four-OS claim) | unchecked | Corroborated by incumbents/thunderclap.md, which also marks the Windows "defeat" OVERSTATED. Consistent with S6's note. |
| clm_s4_0_06_007 (Thunderclap QEMU e1000e adversary) | unchecked | Corroborated by thunderclap.md; thunderclap-qemu repo not opened. |
| clm_s4_0_06_009 (nife #1676: same mechanism + canary under QEMU) | unchecked | The closest mechanism neighbour. Search-snippet only; S6 itself asks for the PR to be opened. Nobody has read it. |
| clm_s4_0_06_013 (edu-kit) | checked | field_scan line 190 tagline matches the quote and date. Whether edu-kit uses DMA/IOMMU stays open (S6 says so). |
| clm_s4_0_06_014 (HostShare/fs-9p/passerelle, no IOMMU) | checked | field_scan rows (lines 191, 215), saturation SUB-virtio9p membership (3 members) and row 06 agree. |
| clm_s4_0_06_015 (no past-winner neighbour) | checked | My grep over benchmarks/, genomes/, contrast/ returned no match. Keyword grep over a thin corpus. |
| clm_s4_0_06_016 (no saturation hit) | checked | See saturation. |
| clm_s4_0_06_018 (smmuman in free SDP; QNX guest on plain QEMU vIOMMU) | unchecked | An open assumption by design (S5 clm_s5s0_0049 and 0051 say the same). Cannot be settled by reading; needs the day-one spike. It decides whether the candidate has any receipt. |
Counts: **checked 5, failed 0, unchecked 8.** An unchecked load-bearing claim blocks L2 (A4.4).

## Saturation
Top-5 clusters per saturation_map.json: S3 (35), S1 (32), S2 (31), S5 (19), S4 (16), all in_saturation_top5 true; S8 drivers is rank 7 (12), not top-5. cand_0_06's G2 (smmuman grants + typed memory + sealed shm + adversarial device) and G3 (blocked-and-logged counts, canary intact) match none of those clusters' example G2/G3. **verified_no_hit.**

## Neighbour mix (hunter list, 10)
Past winners 0; current field 2 (edu-kit, the HostShare/fs-9p/passerelle group); papers/products/repos 8 (nife, Markuze 2016, mmurtl-rs, Thunderclap, smmuman, TI BSP, VFIO, BU DATE 2024). Not a fast answer (14 queries logged, neighbours outside the input files). A distance <= 4 is vs a thin hackathon corpus (past events are Pi-hardware heavy); it is not proof of novelty.

## L1 co-sign: AGREE (at-risk)
Rules snapshot: Low-level category = "device drivers built with the QNX Driver Development Kit" (line 126); drivers must run on QNX 8.0 incl. QEMU (line 121); repo must show it genuinely builds/runs on QNX (line 138); video must show the project functioning (line 144). The free DDK list has no DMA/PCI class (stage0 facts line 7, S5-coded), so Stage One fit must come from pairing with a listed-class driver, as S7 says. The mitigation is checkable (day-one `find $QNX_TARGET -name 'smmu*'` plus a run on q35 -device intel-iommu; convert to fail if absent). Q5 is the right question. Agree.

## Recommendation
L2 = **blocked**. Needed to unblock: (a) open nife PR #1676 and the edu-kit repo; (b) primary-check smmuman docs (002-005); (c) run the day-one spike (018). If the spike fails, convert to fail.
