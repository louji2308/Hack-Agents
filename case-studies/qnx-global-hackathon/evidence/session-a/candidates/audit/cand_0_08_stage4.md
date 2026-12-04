# S13 Stage-4 L2 audit: cand_0_08 Proof-carrying driver (machine-checked driver core)

Auditor: S13 Evidence Auditor. Date 2026-11-24. Hunter report: /workspace/candidates/distance/cand_0_08.json (S6). Claims: /workspace/corpus/staging/stage4_cand_0_08.claims.jsonl.
Pass is "vs thin corpus, not proof of novelty". The field scan is one-pass; absence in it is not evidence of novelty.

## 0. Tool limit (read first)
Every `web_fetch` I tried returned `url_not_in_prior_context` (qnx.devpost.com, twinbench, SymDrive, arxiv 2501.08249). I have no web_search. My own queries are therefore local-corpus and internal-candidate queries; every claim sourced to an external web page stays `unchecked`. The hunter itself asked for a GitHub code search ('kani::proof' + nto/resmgr) that I also cannot run. This is a tooling block, not evidence the claims are false.

## 1. My own queries (run BEFORE opening the report or claims file; A4S.2)
Seen first: cand_0_08.json, gn_cand_0_08.json, and the supplied direction text 08-proof-carrying-driver.md.
1. `grep -i "kani|verus|spark|formal|prove|proof|CBMC|seL4|Firecracker"` over corpus incumbents, benchmarks, genomes and contrast -> **no matches**: no past-winner project and no incumbent teardown with a proof mechanism.
2. Full read of /workspace/corpus/field_scan.md for formal/verified/proof/Rust entries -> G(E)A(L)L (Ada/SPARK/GNATprove studio, cluster 'other'), GENESIS RT (machine contract -> QNX C, "proof seal"), Tether ("small verified arbiter", ventilator), QNX Crate Atlas and qnx-ipc (Rust on QNX), Tamis (secpol proofs, section 4), Ambre and Veille ("proved by exhaustive exploration", section 4); no driver with machine-checked ring/descriptor properties.
3. Read incumbent rust-null-blk-nvme.md (the (Rust-C)/C receipt source) and stage0_feasibility_facts.md section 08 (Rust on QNX 8.0: Tier 3, no_std supported, std unconfirmed).
4. Scan of candidate one-liners -> internal siblings cand_1_04 (CBMC-proved watchdog resmgr), cand_1_05 (TLA+ model-checked TPM client-death protocol), cand_1_06 (CBMC ring proof as stretch): same "proved core + thin QNX shim" shape.
5. Web attempts refused (section 0).
Not a fast answer (hunter ran ~15 queries; neighbors outside the inputs: Firecracker, rust-vmm, Pancake, Elysium-QNX).

**Did my queries find a neighbor closer than the hunter's nearest (3)? No.** My additional field finds (Tamis, Ambre, Veille: "proof" by static analysis / exhaustive state exploration, not machine-checked driver code) are theme-adjacent and not above 2 by my reading. The hunter's Tamis/Ambre/Veille omission does not change the maximum.

## 2. Recompute of clone distance
| neighbor | same | adjacent | recompute | hunter |
|---|---|---|---|---|
| Kani on Firecracker | G2,G3 | G1,G6,G8 | 2+1 = 3 | 3 |
| rust-vmm virtio-queue Kani proofs | G2 | G1,G3,G6,G8 | 1+2 = 3 | 3 |
| Pancake / seL4 sDDF verified driver | G3 | G1,G2 | 1+1 = 2 | 2 |
| G(E)A(L)L | G5 | G1,G4,G8 | 1+1 = 2 | 2 |
| GENESIS RT | G5 | G2,G4,G6,G8 | 1+2 = 3 | 3 |
| Rust null_blk/NVMe | G3 | G2 | 1+0 = 1 | 1 |
| Elysium-QNX | 0 | G2,G4,G8 | 1 | 1 |
| Tether | G5 | G4,G8 | 1+1 = 2 | 2 |

Maximum = **3**; arithmetic agrees. Source check on the nearest (Kani/Firecracker, rust-vmm): the corpus has only the team's study text (winner_benchmarks.md Part B: Kani on Firecracker, "proofs run on every code change; found a guest-built queue overlapping MMIO that crashed Firecracker at boot"). That agrees with G2/G3 'same'. Sensitivity: coding G1 and G6 'same' for rust-vmm gives 4 same + 1 adjacent = 4; still <= 4. Pancake with G1,G2,G3 same = 3. No neighbor reaches 5. The only thing separating the candidate from these is the QNX 8.0 resmgr application; the proof method itself is public prior art.
Verdict 'adjacent' stands (not 'exists': no public QNX driver with proofs was found, but that is absence-based).

## 3. Neighbor mix
Past winners: 0. Current field: 3 (G(E)A(L)L, GENESIS RT, Tether). Papers/products/repos: 5 (Kani-Firecracker, rust-vmm, Pancake, null_blk/NVMe, Elysium-QNX). Internal siblings (not counted): cand_1_04, cand_1_05, cand_1_06. Basis is **vs thin corpus, not proof of novelty**.

## 4. Load-bearing claims
Hunter did not list them; I took novelty, neighbor-fact, field-number and 'no QNX support' claims: 001-006, 008-017 (16). Checked 7 / failed 1 / unchecked 9.

| claim | status | note |
|---|---|---|
| clm_s4_0_08_001 Kani found a virtio-queue/MMIO-gap bug and 5 rate-limiter bugs in Firecracker | unchecked | Blog (2023-08-31) not fetchable. Hunter read a search snippet only. The study cites a different blog (2022-07-13) for the MMIO-overlap bug; "5 rate-limiter bugs" appears nowhere in our corpus. |
| 002 Kani proofs run per change in Firecracker; ASE-2026 paper, 16,000 harnesses | unchecked | arXiv 2607.01504 not fetchable (future-dated ID is plausible, not checked). |
| 003 rust-vmm virtio-queue runs Kani proofs per PR | unchecked | README not fetchable. |
| 004 Pancake verifies a performant Ethernet NIC driver (arXiv 2501.08249) | unchecked | Study text lists the same paper (secondary). Primary not fetchable. |
| 005 PLOS'26: +0-10% (unverified) / +10-20% (verified) CPU over C | unchecked | PDF not fetchable; number would be quoted in a pitch, so fetch before use. |
| 006 Rust QNX 8.0 is no_std only | unchecked | Rust docs page not fetchable. Consistent with stage0 fact [0055] (S5, itself unchecked). |
| 008 "no QNX proof-carrying driver found" (10 queries) | unchecked | Absence claim; I could not repeat it; hunter asks for GitHub code search. |
| 009 field_scan row 08 closest entries + "machine-checked (Kani/Verus) driver" empty | verified (secondary) | Both quotes present in field_scan section 1 and section 2 row 08. |
| 010 G(E)A(L)L is an Ada/SPARK studio, started 2026-11-09, cluster other | verified (secondary) | Row text matches. Content of the repo not inspected. |
| 011 GENESIS RT 'proof' is a hash-linked evidence passport, not machine-checked | unchecked | Tagline says "seal proof anyone can check offline" (field_scan); the "not machine-checked" reading rests on the README, not fetchable. |
| 012 Tether 'small verified arbiter' | verified (secondary) | Tagline exact in field_scan; "verified" meaning not established (agrees with hunter). |
| 013 null_blk read IOPS +6.8% to -11.8%, avg +0.2%, "tracks C twins" | **failed (as cited)** | Hunter took it from the team study, whose cited URL (rust-for-linux.com/nvme-driver) does not carry it per our own incumbents/rust-null-blk-nvme.md (S5 found it in the May-2023 LKML/LWN cover letter) and that note says the range is stale (LWN Sep 2026: Rust slightly worse, mostly indistinguishable). Misattributed URL + stale number; must not be quoted as current. Rests on an S5 teardown, not re-fetched by me. |
| 014 Elysium-QNX: no_std Rust behind C shim, "not run on a device" | unchecked | |
| 015 no past-event project matches Kani/CBMC/SPARK/Verus | verified | My own grep (query 1) over incumbents, benchmarks, genomes, contrast returned no matches. |
| 016 not a saturation hit | verified_no_hit (one correction) | I compared G2 and G3 with the example genes of S3, S1, S2, S5, S4: no pair matches. Correction: saturation_map lists Tether in **S4** (medical), not S3 as the claim says; GENESIS RT is in S3; G(E)A(L)L is in no cluster. Conclusion unaffected. |
| 017 "the way Firecracker's virtio code does" concedes the method is known | verified | Text present in 08-proof-carrying-driver.md. |

Not load-bearing, left untouched: 007 (S-CORE issue; stale risk), 018 (internal sibling note, file quote not re-read beyond gn_cand_1_04 hits showing CBMC + resmgr + counterexample, which supports it), 019 (rules quote verified against snapshot: category sentence present).

## 5. L1 co-sign (S7: at-risk)
**Agree.** Rules snapshot: category is DDK-built drivers or board support components; Stage One is "reasonably applies the required APIs/SDKs"; Technological Implementation asks for "a working, non-trivial implementation that genuinely builds for or runs on QNX". The DDK APIs are C; a no_std Rust core with host-side proofs invites "proofs are host tooling; the driver is a toy". The repo must "show that the project genuinely builds for or runs on QNX 8.0". S7's mitigation (C resmgr/interrupt shim on a DDK framework, core in Rust or C, README mapping each harness to files, video showing the driver on the guest plus proofs, fall back to C core if Rust linking fails) fits the rules text.

## 6. L2 recommendation
**blocked.** Max distance 3 (<= 4), verdict not 'exists', no verified saturation hit, so no fail grounds. But nine load-bearing claims are unchecked (all external primaries for Kani/Firecracker, rust-vmm, Pancake, Rust-on-QNX, the "none on QNX" absence) and one (013) failed as cited. To clear: fetch the five primaries and rerun a GitHub code search for `kani::proof` with nto/resmgr; drop or re-source the null_blk number.
Flags for the lead: the delta is "first on QNX 8.0", not "new"; the candidate's text "nothing comparable in the field" is wrong as a general statement (rust-vmm, Firecracker, Pancake exist) and must be reworded; cand_1_04 and cand_1_05/1_06 share the mechanism (dedup).
