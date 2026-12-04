# S13 Stage-4 L2 audit: cand_0_07 Trace-equivalent driver (register-level equivalence to a reference driver)

Auditor: S13 Evidence Auditor. Date 2026-11-24. Hunter report: /workspace/candidates/distance/cand_0_07.json (S6). Claims: /workspace/corpus/staging/stage4_cand_0_07.claims.jsonl.
Pass is "vs thin corpus, not proof of novelty". The field scan is one-pass and absence in it is not evidence of novelty.

## 0. Tool limit that shapes this audit (read first)
Every `web_fetch` I tried returned `url_not_in_prior_context` (qnx.devpost.com, github.com/Wertyk/twinbench, the SymDrive USENIX page, arxiv 2501.08249; the URLs were in the lead's message or the hunter's files, but the tool does not count those). I have no web_search. So my own queries are **local-corpus and internal-candidate queries only**, and every claim whose source is an external web page stays `unchecked`. Unchecked load-bearing claims block L2 by the contract; this is a tooling block, not a finding that the claims are false.

## 1. My own queries (run BEFORE opening the distance report or claims file; A4S.2)
Seen first: only cand_0_07.json and gn_cand_0_07.json.
1. `grep -i "trace|equivalen|reference driver|differential"` over /workspace/corpus (excluding field_scan) -> hits only in incumbents (mmiotrace, symdrive, qemu-emulated-devices, ixy, asahi-gpu, oa-tc6, osadl) and saturation_map; no past-winner genome with a register/trace-diff mechanism.
2. Full read of /workspace/corpus/field_scan.md (171 Devpost rows + section 4 repos) looking for MMIO/register trace capture, Linux-vs-QNX comparison, or "reference"/"shadow" comparisons -> section 2 row 07 (TwinBench, qshim, edu-kit, Patchbay: none diffs traces); section 4 has `lk-nyoka/shadowlap` ("testing brake-controller updates in shadow mode") and `SungJaeYu/qnx-shadow-deploy` ("validate candidate outputs and timing before switching versions") = app-level new-vs-reference comparison on QNX in the same field.
3. Read incumbents mmiotrace.md, symdrive.md, qemu-emulated-devices.md: SymDrive's tracing tool compares two drivers' I/O, including across two OSes (S5 teardown, cites its own primary check); mmiotrace teardown calls normalise+diff "commoditized"; device pool (ctucan_pci taken; kvaser_pci, TIS, virtio, intel-iommu).
4. Scan of all 25 candidate one-liners in /workspace/candidates -> internal sibling cand_1_12 ("BLAST for drivers", Smith-Waterman alignment of QEMU MMIO traces vs Linux reference driver) is the same mechanism (absorbed variant, not prior art).
5. Web attempts (4) refused by tool (see section 0).
Not a fast answer (hunter ran 15 queries and has neighbors outside the input files: SymDrive, RevNIC, mmiotrace/LWN, PeripheralLab).

**Did my queries find a neighbor closer than the hunter's nearest (clone distance 3)? No.** I found one thing the hunter did not list: `qnx-shadow-deploy` (field_scan section 4) next to Shadow Lap. It has the same shape as Shadow Lap (app-level new-vs-reference) so it would sit at about 3 as well; it does not change the maximum.

## 2. Recompute of clone distance (distance = #same + floor(#adjacent/2))
I recomputed every neighbor from the hunter's gene_match (arithmetic) and checked the nearest neighbor's coding against the corpus text of its source (symdrive.md; field_scan rows). I could not open the primary pages.

| neighbor | same | adjacent | recompute | hunter |
|---|---|---|---|---|
| SymDrive (paper) | 0 | G1,G2,G3,G8 = 4 | 2 | 2 |
| TwinBench | G5,G8 | G1,G7 | 3 | 3 |
| Patchbay | G5,G7,G8 | G2 | 3 | 3 |
| edu-kit | G5,G8 | G1,G2,G7 | 3 | 3 |
| qshim | G5,G8 | G2,G7 | 3 | 3 |
| qnx-ctucanfd | G5,G7,G8 | 0 | 3 | 3 |
| PeripheralLab | G7,G8 | G1 | 2 | 2 |
| Shadow Lap | G5,G8 | G1,G2,G3 | 3 | 3 |
| mmiotrace / QEMU -trace | 0 | G1,G2,G8 | 1 | 1 |
| RevNIC | 0 | G1,G2,G8 | 1 | 1 |

Maximum = **3**; arithmetic agrees. Source check on the nearest (SymDrive): symdrive.md says the execution-tracing tool records driver I/O so two driver versions "or two operating systems' drivers" can be compared, and that 2 interface violations were found by Linux-vs-FreeBSD comparison. That supports G1/G2/G3 adjacent and could justify G2 and G3 "same" on a stricter reading: 2 same + 2 adjacent gives 3. Even if G1, G2, G3 and G8 were all coded same the distance is 4, still <= 4 (G4-G7 are different by source: an academic 2012 paper, not this hackathon, no Devpost rubric). Note: G5 "same" for every same-event entry is generous and inflates hackathon neighbors by 1; it does not change any verdict.
No neighbor >= 5 by my recompute. Verdict 'adjacent' is not contradicted ('exists' is not reached: no neighbor does the two-guest/one-model diff with classified divergences, but absence is search-limited).

## 3. Neighbor mix
Past winners: 0. Current field (this hackathon): 6 (TwinBench, Patchbay, edu-kit, qshim, qnx-ctucanfd, Shadow Lap). Papers/products/repos: 4 (SymDrive, RevNIC, mmiotrace, PeripheralLab). Plus internal sibling cand_1_12 (not counted). Verdict basis is **vs thin corpus (171 field entries, 25 past-event projects with no driver entry), not proof of novelty**.

## 4. Load-bearing claims (hunter list: 001, 003, 004, 008, 009, 010, 015, 018)
Checked 5 / failed 1 / unchecked 3. (Field entries' taglines are the teams' own claims; "verified" below means the quote exists in the corpus file and says what the claim says, not that the entry's content was inspected.)

| claim | status | note |
|---|---|---|
| clm_s4_0_07_001 SymDrive compares Linux and FreeBSD drivers, 39 bugs | unchecked | USENIX page not fetchable by me. Corroborated by the S5 teardown symdrive.md (which records a primary check: 39 bugs, 26 drivers, 21 Linux + 5 FreeBSD, tracing tool compares drivers). That teardown is our own earlier note, so I do not count it as independent evidence. |
| clm_s4_0_07_003 novelty "No QNX entry checks behavior against a reference" | **failed (broad form)** | Contradicted inside the field: field_scan section 4 lists Shadow Lap (shadow-mode testing of brake-controller updates) and qnx-shadow-deploy (validate candidate outputs vs the running version). Narrow form ("driver register-level behavior vs a reference driver") is absence-based and unverifiable by me. The team's study text must not claim the broad form. |
| clm_s4_0_07_004 field_scan says reference-driver trace equivalence is empty; closest are TwinBench, qshim, edu-kit, Patchbay | verified (secondary) | Quote present in field_scan section 1 and section 2 row 07. Verifies the citation only; the header says absence is not novelty. |
| clm_s4_0_07_008 qnx-ctucanfd, ctucan_pci taken | verified (secondary, partial) | field_scan S8 row ("A native QNX 8.0 driver for QEMU's CTU CAN FD controller", tags libcan, qemu) and saturation_map SUB-can agree that the device is taken. The "41/41 tests" and README details were not checked. |
| clm_s4_0_07_009 dev-can-linux ports kvaser_pci | unchecked | Second-hand from a README quote; repo not opened. Load-bearing for "kvaser_pci already has a QNX driver". Needs a fetch of Deniz-Eren/dev-can-linux. |
| clm_s4_0_07_010 QNX 8.0 ships devb-virtio / devc-virtio | unchecked | QNX docs page; not fetchable. Shrinks the "device QNX lacks" pool; 'no QNX virtio-input driver' is absence only. |
| clm_s4_0_07_015 teardown says normalise+diff is commoditized, trace diff shows model not silicon | verified (secondary) | Quote present in incumbents/mmiotrace.md. It is S5 inference, never run; it must not be used as external evidence of "commoditized". |
| clm_s4_0_07_018 no saturation hit | verified_no_hit | I compared G2 (two-guest MMIO trace capture + normaliser + diff) and G3 (scenario equivalence + classified divergences) with the example genes of S3, S1, S2, S5, S4 in saturation_map.json. S1 needs a kernel-trace input, S5 is build/boot/run; no match on both. Counts of cluster members are S5 single-label inference. No kill possible from saturation. |

Non-load-bearing claims left untouched: 002 (Asahi half unchecked), 005/006/011 (field_scan taglines, second-hand; repos never opened by hunter or me), 007, 012, 013, 014, 016 (rules quote present in snapshot: category text and QEMU clause verified), 017.

## 5. L1 co-sign (S7: at-risk)
**Agree.** Checked against devpost_rules.txt: category = "board support components or device drivers built with the QNX Driver Development Kit"; Stage One = pass/fail on "reasonably applies the required APIs/SDKs"; the video "should include footage that shows the Project functioning on the device" and must not include third-party trademarks. The candidate's value is a host-side diff of traces; a Stage-One reader may see Developer Tooling unless a QNX DDK driver is the shipped, demonstrated artefact. S7's mitigation (DUT from a listed DDK class; diff as secondary; patch + build script for QEMU tracing; no logic-analyzer leg) is consistent with the rules text. The risk that remains open: finding a device that is both modelled by QEMU and lacking a QNX driver (ctucan_pci taken; kvaser_pci doubtful; virtio-block/console/net exist).

## 6. L2 recommendation
**blocked.** No neighbor >= 5 (max 3), verdict not 'exists', no verified saturation hit. But three load-bearing claims are unchecked (001 SymDrive primary, 009 dev-can-linux/kvaser_pci, 010 QNX virtio drivers) because web fetch was refused, and one load-bearing candidate claim failed in its broad form (003). To clear: fetch the SymDrive abstract, the dev-can-linux README and the QNX devb-virtio/devc-virtio pages; reword the candidate's novelty line to the narrow form.
Dissent / flags for the lead: (a) the strongest delta (two-guest diff with classified divergences) rests entirely on the team finding a free device; (b) Shadow Lap and qnx-shadow-deploy contradict the study's "no QNX entry checks behavior against a reference".
