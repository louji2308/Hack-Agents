# S13 Evidence Auditor, Stage 4 L2 audit: cand_1_07 (VMClock paravirtual clock driver, clone-safe snapshot signal)

L2 recommendation: **BLOCKED** (nearest neighbor recomputed 4, verdict 'adjacent', but 8 of 10 load-bearing claims could not be checked: no outbound web access for this seat).
L1 co-sign: **agree** (at-risk).
A pass here would only be "vs thin corpus, not proof of novelty".

## Tooling limit (affects every external claim)
web_fetch refused every URL I tried (qnx.devpost.com, lwn.net/Articles/1053075/, qemu.org vmclock spec, github.com search, DuckDuckGo): "url_not_in_prior_context". No web_search tool is available to this seat. I could therefore only query local files (field_scan.md, saturation_map.json, corpus/incumbents, benchmarks, genomes, state/claims.jsonl, the stage0 facts, the L1 screen). Every claim whose source is an external URL stays `unchecked`. I did not treat the hunter's quotes as verification.

## Step 1: my own queries, run BEFORE opening the distance report (A4S.2)
Read only cand_1_07.json + gn_cand_1_07.json first. Queries (all local):
1. grep /workspace/corpus (excl. staging claims) for `vmclock|vm.?gen|generation.?counter|snapshot|loadvm|entropy|reseed|clone-safe` -> only incumbents/agamotto.md (generic QEMU savevm/loadvm remark for fuzzing) and field_scan.md line 62 (QNX 8 IPC Wait Audit: "snapshots" of message-wait state, unrelated).
2. grep field_scan.md for `clock|time sync|rtc|ptp|random|entropy|uuid|virtual ECU|hypervisor` -> only latency/trace tools (S1 cluster), Elvrek ("one clock" CPR controller) and StarSync (RT clock sync via PTP, line 257). None is a VM-generation/clone-safety signal.
3. grep corpus/incumbents for `clock|rtc|entropy|vmclock|snapshot|hypervisor|vdev` -> agamotto, smmuman, qemu-emulated-devices etc. (read qemu-emulated-devices.md: lists TPM/CAN/TC6/IOMMU only, no vmclock row).
4. grep corpus/benchmarks (past winners) for `clock|rtc|entropy|vmclock|snapshot|rng` -> no matches.
5. grep saturation_map.json for clock/entropy/snapshot terms -> only S1 latency/timing members; no clock-driver or snapshot cluster.
6. grep state/claims.jsonl (long lines omitted by tool) and L1_screen_S7.md for cand_1_07 -> L1 text only; stage0 facts show no vmclock fact.
Result: **no neighbor closer than the hunter's nearest found locally**. This is a local-corpus result only; I could not run the external searches (Linux, Firecracker, AWS-LC, etc.), so I take the hunter's external neighbor list as the hunter's, not as mine.

## Step 2: hunter report (opened after Step 1)
/workspace/candidates/distance/cand_1_07.json: 8 neighbors, verdict 'adjacent', nearest = Firecracker snapshot-safety docs at 4; fast_answer=false (13 queries listed). Saturation hit: no.

### Recompute of nearest-neighbor distance
Genes vs Firecracker (random-for-clones.md, VMGenID, VMClock issue #5575), coded from the hunter's quoted evidence (source not re-read by me): G1 same (clone-safety, reseed after restore), G2 same (generation signal -> notify guest -> reseed /dev/random), G3 adjacent (doc describes a procedure, no restore-twice receipt), G4 different (Linux microVM vs first QNX driver), G5 same (Dec-2025 VMClock issue), G6 different, G7 different, G8 adjacent. = 3 same + floor(2/2) = **4**. Arithmetic agrees. Coding sensitivity: reaching 5 needs two more adjacent calls (e.g. G6 and G4 both adjacent); not unreasonable but not supported by the quoted evidence. Other neighbors by my arithmetic of the hunter's codings: ptp_vmclock 3, AWS-LC 3, intar 3, rand#1843 3, sysgenid 2, devr-virtio 2, Patchbay 2. Contested point: G2 'same' for Linux ptp_vmclock/Firecracker holds only for the signal-to-reseed core; the QNX pulse/resmgr part is the delta.
Recompute agrees on arithmetic (4). The gene codes against the actual sources are **unverified** (no web).

### Neighbor mix (hunter's list, my count)
Past winners 0; current field 1 (Patchbay/HostShare, row 191/195 of field_scan.md confirmed to exist, entries are virtio drivers, not clock/RNG); papers/products/repos 7 (Linux ptp_vmclock, Firecracker, AWS-LC, sysgenid/Brooker paper, intar #334, rand #1843, QNX devr-virtio). The hunter's report says 6 for the last field; the neighbor list contains 7 external entries (miscount, no effect on distance).

### Saturation
Hunter: no hit. I **verified_no_hit**: top-5 = S3,S1,S2,S5,S4 (saturation_map.json lines 21-27); example G2/G3 of those clusters (lines 111-112, 200-201, 287-288, 350-351, 407-408) are supervisors, trace analysers, linters, harness/MCP, medical monitors; none matches a vmclock resmgr + restore-twice receipt. S8 drivers (G2 'resmgr + virtio/PCI driver on the DDK') is rank 7, outside the top 5.

## Load-bearing claim ledger (claim id, status, note)
Counts: checked 2, failed 0, unchecked 8 (of 10 load-bearing). Also not counted as load-bearing: 011 and 012.
| id | status | note |
|---|---|---|
| clm_s4_1_07_001 | unchecked | 'No QNX VMClock/VMGenID driver' is an absence claim. My local queries agree (no hit in field, winners, incumbents), but QNX docs/Foundry27/GitHub/QNX Hypervisor guest-generation mechanism not searched by me (no web). Hunter's own note says the QNX Hypervisor may have its own mechanism and was not checked. Blocks. |
| clm_s4_1_07_002 | unchecked | Linux ptp_vmclock + LWN 1053075 quote. Nearest-neighbor fact; URL not reachable. |
| clm_s4_1_07_003 | unchecked | Firecracker docs + issue #5575. Nearest neighbor (the distance-4 one); not reachable. |
| clm_s4_1_07_004 | unchecked | AWS-LC PR #3418; not reachable. |
| clm_s4_1_07_005 | unchecked | sysgenid LWN 844797 / arXiv 2102.12892; not reachable. |
| clm_s4_1_07_006 | unchecked | intar-dev #334 numbers (0/~530 vs 428-455/~512); not reachable. Treat as the hunter's reported figure. |
| clm_s4_1_07_007 | unchecked | rand #1843 / botan #6049; not reachable. |
| clm_s4_1_07_008 | unchecked | QNX devr-virtio.so doc. Secondary corroboration only: memory note s3_s2_verified_facts.md (line 4) says QNX 8.0 ships devr-virtio.so (virtio RNG -> random service); that is a prior seat's note, not the primary doc. |
| clm_s4_1_07_009 | **checked** | field_scan.md has no vmclock/vmgenid/snapshot/clone-safety entry; the only 'snapshot' hit is IPC Wait Audit (line 62), unrelated; Patchbay (191/195) and HostShare/passerelle/toile (215/216) rows exist as described. One-pass scan, so absence is not evidence of novelty. |
| clm_s4_1_07_010 | **checked** | See saturation above; membership/rank verified from saturation_map.json. |
| clm_s4_1_07_011 | unchecked (non-load-bearing for novelty) | QEMU 10.2.2 lacks vm_generation_counter (OpenSSL PR #33286, via clm_s3s2_036). Feasibility flag: candidate G2/G3 key on a generation counter ('generation 3->4') that may not exist in a QEMU build the team can run; disruption_marker also fires on migration. Pass to the spike. |
| clm_s4_1_07_012 | unchecked (non-load-bearing) | ClockBound / vmclock-updater; not reachable. |
No fabricated or contradicted claims found among the claims I could test; nothing failed. Internal consistency note: hunter's own recode says all 8 genes match the generator's coding.

## Why BLOCKED rather than pass
Distance 4 (<=4) and verdict 'adjacent' (not 'exists') would allow a pass, but pass needs every load-bearing claim verified; 8 are unchecked, including the 'no QNX support' claim and all nearest-neighbor facts. A seat with outbound web should verify 001-008 (priority: 003 Firecracker, 002 Linux, 001 QNX absence). If they confirm, L2 would be pass at 4 with a contamination note (the idea was built from the Linux patch series; its mechanism, stakes and receipt are published on Linux; the delta is only the QNX port).

## L1 co-sign: agree (at-risk)
Rules snapshot (devpost_rules.txt lines 120-122): a Project may be "an application, driver, library, or component that runs on the QNX 8.0 RTOS ... including QEMU". Category text (line 126): Low-level Software = "board support components or device drivers built with the QNX Driver Development Kit". cand_1_07's record says 'resmgr/char-style (no named DDK class)', so eligibility is fine but the category fit is arguable; at-risk with the Red Team's mitigation (frame as clock/time BSP component, named headers, QEMU >= 10.2 build step, ask Q1) is justified. Not a fail: category is a self-selection, not an eligibility gate in the snapshot lines I read.

## Delta for the lead
Nothing public found by me on QNX; the hunter's external search found the whole mechanism published on Linux/Firecracker/AWS-LC. If it survives, the delta is the QNX port only.
