# S13 Stage-4 L2 audit: cand_1_10 Self-grading serial driver (BIT + measured ISO 26262 diagnostic coverage via QEMU UART fault injection)

Auditor: S13 Evidence Auditor. Date 2026-11-24. Hunter report: /workspace/candidates/distance/cand_1_10.json (S6). Claims: /workspace/corpus/staging/stage4_cand_1_10.claims.jsonl.
Pass is "vs thin corpus, not proof of novelty". The field scan is one-pass; absence in it is not evidence of novelty.

## 0. Tool limit (read first)
Every `web_fetch` I tried returned `url_not_in_prior_context` (qnx.devpost.com, twinbench, SymDrive, arxiv). I have no web_search. My own queries are local-corpus and internal-candidate queries; every claim sourced to an external web page stays `unchecked`. The hunter's own fetches of arXiv 2603.21770, TwinBench and qshim were also refused. This is a tooling block, not evidence the claims are false.

## 1. My own queries (run BEFORE opening the report or claims file; A4S.2)
Seen first: cand_1_10.json and gn_cand_1_10.json only.
1. `grep -i "FMEDA|diagnostic coverage|BIT\b|built-in test|UART|16550|serial"` over /workspace/corpus -> field_scan hits only on tagline text of S1/S5 rows (qnx-agent-bridge uses serial as a transport; Icebound; fluent-bit); no field entry with BIT, FMEDA or a UART device model. Past-event genomes: none.
2. Full read of field_scan for fault-injection mechanisms: cluster S7 (qshim, resfuzz, Faultline, ChaosPulse, PulseProof, Recheck, Continuum), TwinBench (modeled sensors + injection), qnx-recovery-lab, ChaosBrake, and the Telltale tagline ("reads the pixels back... catches the lie"); none patches a QEMU device model for a DDK serial driver.
3. `grep "CAN\b|fault|ISO 26262|FMEDA|diagnostic"` over corpus/benchmarks -> QNX India placed bitflippers_ecu (keyboard-injected faults, measured detect/restart times) and non-winner poojith_ecu; these are the "built-in injector + measured numbers" receipt, with no DC or confidence interval.
4. Read incumbent symdrive.md ("let the device lie": a QEMU device model as adversary is the cheapest credible receipt) and the candidate list -> internal sibling cand_1_14 (FMEDA-from-injection on a custom QEMU PCI sensor device), absorbed.
5. Web attempts refused (section 0).
Not a fast answer (hunter ran 13 queries; neighbors outside the inputs: BitVaSim, FIES, MKamel7, nandhukp, Infineon).

**Did my queries find a neighbor closer than the hunter's nearest (3)? No.** One item the hunter handled only inside a claim, not as a neighbor: qnx-ctucanfd "ships its own fault injector for a QEMU CAN model" (hunter clm_013). By field_scan tagline it pairs a QNX driver with a QEMU-model fault path in this hackathon; I estimate distance about 3 (G5, G7 same; G2, G8 adjacent), so not closer.

## 2. Recompute of clone distance
| neighbor | same | adjacent | recompute | hunter |
|---|---|---|---|---|
| Telltale (field) | G5,G8 | G1,G3,G6 | 2+1 = 3 | 3 |
| qshim (field) | G5,G8 | G1,G2,G7 | 3 | 3 |
| TwinBench (field) | G5,G8 | G1,G2,G4 | 3 | 3 |
| BitVaSim (paper) | G4 | G1,G2 | 1+1 = 2 | 2 |
| MKamel7 harness (repo) | 0 | G1,G2,G3,G6,G8 | 2 | 2 |
| FIES (paper) | 0 | G1,G2,G4 | 1 | 1 |
| nandhukp FMEDA calc (repo) | G1 | G3 | 1 | 1 |
| QNX India bitflippers_ecu (past winner) | G8 | G3,G5,G6 | 1+1 = 2 | 2 |
| Infineon safety UART loopback | 0 | G1,G2 | 1 | 1 |

Maximum = **3**; arithmetic agrees. Source check on the nearest: the corpus carries only field_scan taglines for qshim and TwinBench ("fault injection, record and replay in front of an unmodified QNX 8 driver"; "official QNX 8.0 hardware samples unchanged in QEMU against modeled sensors, inject faults at the target"); neither says anything about a patched device model, BIT or DC, consistent with G3 different. Telltale's "200 faults, 50 per class" is in the hunter's dev.to quote only (not fetchable by me); field_scan has just the tagline. The past-winner coding (bitflippers) is S5-coded and unaudited. Sensitivity: stricter coding of BitVaSim (G1, G2, G4 same) gives 3; MKamel7 with G1, G3 same plus 3 adjacent gives 3; no route to 5.
Verdict 'adjacent' stands. Hunter's delta (the composition on a QNX driver; each half public) is consistent with what I could see.

## 3. Neighbor mix
Past winners: 1 (bitflippers_ecu, QNX India 2026 placed). Current field: 3 (Telltale, qshim, TwinBench). Papers/products/repos: 5 (BitVaSim, FIES, MKamel7, nandhukp, Infineon). Internal sibling (not counted): cand_1_14. Basis is **vs thin corpus, not proof of novelty**.

## 4. Load-bearing claims
Hunter did not list them; I took novelty, neighbor-fact, field-number, stake-number and Stage-One-critical assumption claims: 18 claims: 001-008 and 010-019 (009 and 020 excluded). Checked 5 / failed 1 / unchecked 13.

| claim | status | note |
|---|---|---|
| clm_s4_1_10_001 BitVaSim: QEMU fault injection for BIT software | unchecked | Semantic Scholar abstract only; not fetchable by me. |
| 002 QEMU UART stuck-at / bit-flip / transient injector exists | unchecked | **Attribution unresolved** (a related-work blurb on another paper's page). Unpinned citation: must not be cited as a paper until title/authors are found. |
| 003 FIES (Hoeller et al.) QEMU FI for self-tests under IEC 61508 | unchecked | GitHub page not fetchable. |
| 004 MKamel7 harness: 29 faults / 24 detected / 5 residual; "a campaign cannot produce a DC number" | unchecked | README not fetchable. Important: this is the strongest attack on the candidate's hero line ("DC measured, not guessed"); the lead should treat it as a live objection, not a settled fact. |
| 005 nandhukp FMEDA calculator: estimated vs validated DC | unchecked | |
| 006 Telltale injects 200 faults (50 per class), 0 missed, ms-level detect | unchecked | dev.to article not fetchable. Field_scan tagline for Telltale is present and does not mention the numbers. |
| 007 qshim tagline | verified (secondary) | Quote exact in field_scan S7 row. Content of repo not inspected (hunter also could not fetch). |
| 008 TwinBench tagline, 16/21 PASS | verified (secondary) | Tagline exact in field_scan S5 row; "16/21 PASS" is in the field_scan section 2 row 07 and is the entry's self-report (team's claim, not fact). |
| 010 spicefault/CERTA: Clopper-Pearson DC bounds, analog | unchecked | GitHub issue not fetchable. |
| 011 arXiv 2603.21770: DC traditionally expert-estimated; fault simulation desirable | unchecked | Not fetchable. Scope is ASIC FMEDA per hunter. |
| 012 candidate G1 "driver-level DC is ad hoc / expert-estimated" has no QNX-specific source | **failed (unsourced)** | This is the candidate's G1 stake sentence. Its only sources (clm_s3s3_021..023, clm_s3s3_036) are ASIC-FMEDA literature and a vendor page about QNX products, not evidence about driver-level practice at QNX integrators. UNSOURCED: the sentence cannot go in a pitch as fact; rephrase as the team's inference. |
| 013 qnx-ctucanfd ships a QEMU-model fault injector (section 8 of README) | unchecked | README not fetchable; field_scan tagline does not mention it. |
| 014 QEMU-based FI for peripherals exists (Xilinx QEMU docs, ARCHIE, Bekele survey) | unchecked | |
| 015 ASIL D SPFM >= 99% target | unchecked | Secondary again (a GitHub README). ISO 26262-5 not read. The candidate quotes the number in G1, so a primary (standard or TUV/vendor note) is needed. |
| 016 not a saturation hit | verified_no_hit | I compared G2 (BIT detectors + QEMU 16550 injector + campaign runner/FMEDA table) and G3 (DC with CI over >=1000 injections) with S3's example G2 (supervisor/arbiter safes an actuator on a missed heartbeat) and G3 (N injected faults / detection latency in us-ms); S3's G3 overlaps partially but G2 does not. Not in any top-5 pair. S7 (fault-injection labs, rank 8) is the mechanism neighbor and is not top-5. |
| 017 bitflippers_ecu: built-in injector + measured times is "table stakes" | verified (secondary) | The sentence "this is table stakes, not a separating gene" is present in gn_bm_qnxindia26_bitflippers_ecu.json; it is S5-coded and unaudited, so this is the corpus's own opinion, not an independent finding. |
| 018 no public project combines (a)+(b)+(c) in 12 queries | unchecked | Absence claim; I could not repeat it and my local queries found nothing either (consistent, not independent evidence). |
| 019 assumption: QNX Serial DDK io-char accepts a 16550 driver; QEMU serial.c patchable via QMP; QNX QEMU image uses a 16550-class UART | unchecked | Stage-One critical. Hunter notes aarch64 virt uses PL011 and x86 uses legacy ISA serial; a day-one spike is needed. |

Not load-bearing, left untouched: 009 (Infineon titles), 020 (internal sibling estimate).

## 5. L1 co-sign (S7: pass)
**Agree.** Rules snapshot: category = DDK-built drivers; Serial DDK (io-char) is a DDK class listed in the guide (clm_s5s0_0027: Char I/O & UART). The Project Requirements allow "driver ... that runs on QNX 8.0 ... including QEMU". The patched QEMU serial model is host-side software (GPL-2.0-derived: needs visible licence + build script; the rules require the repo to be open source with a detectable licence). Two cautions from the rules text, not blockers: the video "must not include third-party trademarks" and must show the Project functioning on the device (so the BIT reaction must be shown on the guest); and ISO 26262 compliance wording should stay out (overclaim risk under the IP/representations clause is S7's point, I concur).

## 6. L2 recommendation
**blocked.** Max distance 3, verdict not 'exists', no verified saturation hit: no fail grounds. But 13 load-bearing claims are unchecked (all external primaries and the absence claim) and one (G1 "ad hoc / expert-estimated at driver level") failed as unsourced. To clear: fetch BitVaSim, FIES, MKamel7, arXiv 2603.21770 and the ASIL D target source; resolve the claim-002 attribution; run the serial/PL011 spike for 019; reword G1.
Flags for the lead: (a) MKamel7's argument that a synthetic fault list yields detection coverage, not DC, threatens the hero phrase "measured, not guessed"; (b) the Telltale/qshim/TwinBench trio means the "N injected / detected per class under QEMU" receipt is already in the field; the delta is the patched 16550 model + DC table + FMEDA export on a DDK driver.
