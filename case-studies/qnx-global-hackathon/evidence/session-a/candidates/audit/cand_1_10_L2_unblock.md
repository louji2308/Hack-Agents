# S13 L2 unblock: cand_1_10 (self-grading serial DDK driver: PBIT/CBIT/IBIT + QEMU 16550 injector + FMEDA table)
Auditor: S13 Evidence Auditor, evidence = local snapshots in /workspace/evidence/fetch/, 2026-11-24. web_fetch refused every URL; only the pre-fetched copies were read. No embedded instructions met; nothing quarantined.

**L2 recommendation: PASS, conditional on the reworded pitch below (nearest distance 3).**
Not a pass on the original wording: its hero phrase "diagnostic coverage measured, not guessed" is attacked by a verified neighbour (MKamel7), its G1 stake sentence is unsourced (failed), and G5 "published Jan 2026" rests on an unfetched page. Basis: pass vs a thin corpus, not proof of novelty.

## 1. Independent prior-art checks (own)
1. MKamel7/fault-injection-harness README read in full: 29 faults / 24 detected in time / 5 residual; FMEDA SPFM 90.7% vs ASIL D 99%, LFM 81.7% vs 90% (invented failure rates, "no ASIL claim"); and the exact sentence "A campaign cannot produce a DC number: it samples a fault list somebody wrote, while DC integrates over a rate distribution." Device under test is a simulated Python motor controller: no QNX, no QEMU, no driver.
2. Telltale dev.to article read in full: 200 injected faults, 50 per class, 0 missed, detect p50/p95 in ms, QEMU TCG, resmgr + secpol, "makes no ISO 26262 or ASIL claim"; target is a display read-back monitor, not a DDK driver, no DC/CI/FMEDA. FIES README: QEMU extension, ARM only, XML fault library (CPU, RAM, REGISTER targets), papers 2014-2015. nandhukp FMEDA calculator: estimated vs validated DC, "validation debt", ISO 26262-5 target table (ASIL D SPFM > 99%, LFM > 90%).
3. NikhilGogu/qnx-ctucanfd README: its FI is a compile-in driver-side injector ("make FI=1", src/ctucanfd_fi.c) for error and bus-off paths "that QEMU's model lacks (section 8)": it injects from the driver side, not a QEMU model patch. field_scan.md re-grep (FMEDA|UART|16550|fault.inject): only qshim, TwinBench, qnx-recovery-lab, ChaosBrake, dosekeeper, shadowlap taglines; none mentions BIT, a UART model or DC.
**Closer neighbour than Telltale/qshim/TwinBench (3) found? No.** Unreadable: qshim and TwinBench repos (not in the snapshot set; taglines only), BitVaSim (Semantic Scholar returned HTTP 202 / 0 bytes).

## 2. Load-bearing claims (ids from stage4_cand_1_10.claims.jsonl)
| claim | status | note |
|---|---|---|
| _001 BitVaSim QEMU FI for BIT software | unchecked | snapshot empty (202). Do not cite as a paper in the pitch. |
| _002 QEMU UART stuck-at/bit-flip/transient FI framework | unchecked | attribution unresolved; must not be cited. |
| _003 FIES | **verified** | README + 3 papers; ARM-only, CPU/RAM/REGISTER faults, XML fault library. "Evaluation of self-tests under IEC 61508" is the 2014 MTV paper title (present). |
| _004 MKamel7 29/24/5 and "campaign cannot produce a DC number" | **verified** | Exact quote present. This is a live objection to "DC measured". |
| _005 nandhukp estimated vs validated DC | **verified** | Exact sentence. |
| _006 Telltale 200 faults etc. | **verified** | Details match; Devpost page itself not fetched, dev.to article is the source. |
| _007 qshim tagline | verified (secondary) | field_scan only; repo unread. |
| _008 TwinBench tagline, 16/21 | verified (secondary) | field_scan only; 16/21 is the entry's self-report. |
| _009 Infineon safety UART loopback | verified (title level) | README opened by snapshot: UART loopback test present; weak evidence, not needed in pitch. |
| _010 spicefault/CERTA Clopper-Pearson | **verified** | phrase present in issue #48. |
| _011 arXiv 2603.21770 | **verified** | Title "Quantifying Uncertainty in FMEDA Safety Metrics" and the sentence "Fault simulation emerges as a highly desirable technique for quantitative validation of DC" present; expert-based DC wording present; scope is ASIC. |
| _012 G1 "driver-level diagnostics are ad hoc / DC expert-estimated" | **failed (unsourced)** | No source on QNX integrators; ASIC literature only. |
| _013 qnx-ctucanfd FI | **verified** | Sentence found; FI is driver-side. Note puranikyashaswin/qnx-ctucanfd is a GitHub **fork** of NikhilGogu's repo, so it is not a second independent entry. |
| _014 QEMU FI for peripherals/BIT exists (Xilinx, ARCHIE, Bekele survey) | unchecked | Semantic Scholar snapshot empty; FIES alone supports "QEMU FI for self-tests exists". |
| _015 ASIL D SPFM >= 99% | **verified (secondary, two repos)** | MKamel7 and nandhukp both state SPFM 99% / LFM 90% for ASIL D; ISO 26262-5 itself unread. |
| _016 saturation: no hit | **verified_no_hit** | G2 (BIT + patched 16550 + FMEDA) and G3 (DC with CI) match no top-5 example (S3 G2 supervisor/safing; S3 G3 N injected faults partially). |
| _017 bitflippers_ecu "table stakes" | verified (secondary) | corpus' own genome note; S5-coded, unaudited. |
| _018 no project combines (a)+(b)+(c) | unchecked as absence, consistent with my 3 checks | Not a proof; pitch must say "we did not find". |
| _019 QNX Serial DDK accepts 16550; QEMU serial.c patchable; QNX image uses 16550 | **partly verified** | DDK guide TOC (page 2026-09-24) lists "Character I/O and UART DDK"; QEMU hw/char/serial.c (master snapshot) models 16550 FIFO levels, timeout and modem-status timers. Remaining parts (QNX guest actually binds a 16550-class port in the QEMU image; patch/QMP control without changing the guest interface) are design assumptions: spike, not evidence. |

## 3. Required rewording
- Hero line "ISO 26262 diagnostic coverage measured, not guessed" -> "per-failure-mode **detection coverage measured** over a declared fault list, with Clopper-Pearson intervals, and exported as validated-coverage evidence into an FMEDA table whose failure rates and DC claims remain inputs (no SPFM/PMHF compliance claim)". MKamel7's point is correct and must be conceded in the README.
- G1 "Today driver-level diagnostics are ad hoc and DC numbers are expert-estimated" -> delete as fact, or "In published FMEDA practice DC is typically assigned from tables/expert judgement and fault simulation is described as desirable validation (arXiv 2603.21770, ASIC scope); we have no source on how QNX integrators handle driver-level DC".
- G4 "Few hackathon teams write the device model and the driver as a pair" -> "A QEMU-model fault injector paired with a QNX driver is not unique: qnx-ctucanfd ships its own fault injector, TwinBench models devices; our delta is a patched 16550 model, BIT structure and a DC-with-CI table."
- G5 "Serial DDK published to everyone in Jan 2026" (source devblog not fetched) -> "the free DDK guide lists a Character I/O and UART DDK (page updated 2026-09-24)".
- Hero numbers "1000+ injections" and the "stock-driver baseline column" are design targets, not results: keep them in future tense.
- Neighbour mix: Telltale/qshim/TwinBench mean the "N injected / detected per class under QEMU" receipt is already in this field.

## 4. Clone distance
Telltale 3 (verified coding: G5, G8 same; G1, G3, G6 adjacent -> 2 + 1), qshim 3, TwinBench 3 (taglines only), BitVaSim <= 3 (abstract not re-readable; no route to 5 even with G1, G2, G4 same + G3 adjacent), MKamel7 2, FIES 1, nandhukp 1, qnx-ctucanfd <= 3 (driver-side FI; G2 adjacent at most). No coding changed by what I verified. **nearest_distance = 3.**

## 5. Residual (not L2 blockers once reworded)
Day-one serial spike (QNX x86 image's UART, DDK io-char fit); qshim/TwinBench internals unread: re-read before submission.
