# S13 L2 unblock: cand_1_03 (Bit-time CAN: virtual-time arbitration for QEMU's SJA1000 + priority-ordered QNX libcan driver vs CAN response-time bound)
Auditor: S13 Evidence Auditor, evidence = local snapshots in /workspace/evidence/fetch/, 2026-11-24. web_fetch refused every URL again, including raw.githubusercontent.com/qemu/qemu/master/hw/net/can/can_sja1000.c, which is NOT in the pre-fetched set (index.json has no entry for it). No embedded instructions met; nothing quarantined.

**UPDATE (re-check against QEMU master sources curled by the orchestrator, qemu_hw_net_can_can_sja1000.c/.h, qemu_net_can_can_core.c, qemu_hw_net_can_can_kvaser_pci.c): clm_s4_1_03_012 is now VERIFIED and _001 is verified as scoped to QEMU master. FINAL L2 = PASS, conditional on the rewording in section 3 (nearest distance 4).** The original "BLOCKED" text below was the pre-recheck state.

### Re-check result (2026-11-24 master snapshot)
- `can_sja_mem_write()`, PeliCAN `SJA_CMR` case (lines 476-538) handles only bit 0x01 (transmission request), 0x04 (release receive buffer) and 0x08 (clear data overrun). **There is no 0x02 (abort transmission) branch.** BasicCAN `SJA_BCAN_CMR` (580-636) likewise: 0x01, 0x04, 0x08 only. Verified: no abort handling.
- TX is synchronous inside the register write: on 0x01 the model clears the TX status bits, calls `can_bus_client_send()` and sets transmission-complete/TX-buffer-free again, then raises the interrupt, all in the same call (lines 488-501; Basic 591-605). `can_bus_client_send()` in can_core.c loops over bus clients and calls `peer->info->receive()` immediately: no arbitration, no queue, no delay, no loopback to the sender ("No loopback support for now"). A grep for `timer|QEMU_CLOCK|bitrate|bit_time|abort` over all four files returns nothing. Bus Timing 0/1 registers (6, 7) read as 0 "not support now". Error frames are rejected by `frame2buff_*`. Verified: no TX timing, no bus time, no arbitration in the SJA1000/can_core path on master.
- Design consequence (not a claim problem): the TX buffer is never pending after a write, so an abort-and-swap driver has nothing to abort until the patch adds a TX-pending state and a virtual-time completion event; the patch must also implement the abort command (CMR 0x02) it relies on. The candidate's G2 part (1) already plans both.
- kvaser_pci: vendor 0x10e8, device 0x8406, three I/O-space BARs (lines 50-55, 243-247), writes forwarded to `can_sja_mem_write()`: the QNX driver must use port I/O BARs.
- Scope of _001: verified for QEMU master (fetched 2026-11-24) and the CTU model via the 6.2 READMEs; **unmerged qemu-devel patches / out-of-tree forks were not searched** and stay unchecked: word the pitch as "master has no bus timing", not "no public patch exists".

(Pre-recheck text follows.)
~~**L2 recommendation: BLOCKED.** Blocking claim: clm_s4_1_03_012; related _001.~~ Superseded.

## 1. Independent prior-art checks (own)
1. IFS_vHIL PR #178 snapshot (merged 2026-10-07): VhilCanBus replaces Renode's CAN hub; models lowest-ID arbitration, exact frame time incl. stuff bits + intermission, RX at the next-to-last EOF bit, ACK errors with TEC to error-passive, CCCR.DAR cancel, per-node TX order; deterministic virtual time; 8 tests incl. a bus-flood case; tests show "a full TX FIFO drops heartbeats uncounted" in firmware. So a timed arbitrated virtual CAN bus is already public (Renode/STM32 FDCAN, not QEMU/QNX). Issue #174 itself returned 404: its quoted text is unchecked, but the PR makes it unnecessary.
2. Tindell 2020 post (snapshot): "the CAN frame queueing in the CAN driver must be by CAN ID value"; for controllers with few buffers "the software drivers must keep a bigger priority queue in memory and then shuffle the frames"; "It's simpler to just use a single buffer and use the abort mechanism when a low-priority frame needs to be pre-empted"; demo on real PyBoards. The candidate's driver design is therefore a published fix. Zephyr #26541: "The drivers in the CAN subsystem suffer from priority inversion. This causes urgent frames to be delayed arbitrarily". Stevie1704/sil #153: planned timed-CAN FMU, "wait until the next arbitration opportunity" (present).
3. NikhilGogu/qnx-ctucanfd README read in full: QNX 8.0 libcan driver for ctucan_pci; "QEMU 6.2 has no bit timing, error counters, fault confinement or bus timing"; "There is no arbitration, acknowledgement or bit timing between them, and any timing is QEMU timing"; **an order test walks 311,040 sequences of TX wait events and a negative control with fixed buffer priorities "breaks order 996 times in 1000 frames"**; a compile-in fault injector; 43 tests. puranikyashaswin/qnx-ctucanfd is a GitHub **fork** of it ("forked from NikhilGogu / qnx-ctucanfd"), not a second independent entry. field_scan.md CAN rows: ctucanfd, CANopy, CANSHIELD, SafeDash, PHANToM GRID, Kuksa feeder, SafePulse; none times the bus.
**Closer neighbour than the recorded ones found? No, but NikhilGogu moves up in coding (section 4).** Unreadable: qemu-devel archive, can_sja1000.c, Deniz-Eren/dev-can-linux, CANopy repo.

## 2. Load-bearing claims (ids from stage4_cand_1_03.claims.jsonl)
| claim | status | note |
|---|---|---|
| _001 no public QEMU timed-CAN patch | **verified for QEMU master only (re-check); unmerged patches unchecked** | Pre-recheck note: Absence; qemu-devel not searchable. The only corroboration is two READMEs about **QEMU 6.2 (Dec 2021) and the CTU model**. Current master and the SJA1000 model are not covered. |
| _002 IFS_vHIL PR #178 | **verified** | Matches in every listed particular (Renode, STM32 FDCAN). |
| _003 IFS_vHIL issue #174 text | unchecked | 404 snapshot; superseded by _002. |
| _004 Tindell prescribes the design | **verified** | Exact sentences above; the cited demo is on real STM32 PyBoards. |
| _005 Zephyr #26541 / mbed #4090 | verified (Zephyr); mbed unchecked | Zephyr sentence present; mbed issue not fetched. |
| _006 NikhilGogu README: no bit/bus timing in QEMU 6.2 | **verified** | Quote wording is "any timing is QEMU timing" (the claim wrote "all times"; the fork uses "all times"): meaning unchanged. |
| _007 second ctucanfd entry, 41/41 | **verified, but not independent** | Fork of NikhilGogu; 41/41 was the older suite, now 43. Count "two public hackathon entries" as one codebase. |
| _008 CANopy runs dev-can-linux on kvaser_pci; an SJA1000 QNX driver exists | unchecked | Only field_scan/saturation_map text (S5 single-label); dev-can-linux and CANopy repos unread. Needed only to say the driver half is a variant of existing work; keep the pitch silent on novelty of the SJA1000 driver. |
| _009 G5 DDK-CAN citation | **verified, with correction** | DDK guide TOC (QNX Everywhere DDK guide, page updated 2026-09-24) lists "Controller Area Network (CAN) DDK" next to Char/UART, I2C, SPI, HID, Touch, Network; the January 2026 page quoted by the candidate did not list CAN. The "2026-01 DDK documents CAN" window is wrong as cited. |
| _010 other CAN entries are application-level | verified (QNX India repo sentence present) | Quote "we started by proving CAN routing and priority separation ..." found; scope is that repo only. |
| _011 saturation: no hit | **verified_no_hit** | SUB-can not in top-5; G2+G3 match no top-5 pair (S2's "PASS/FAIL in CI" shape is closest, its G2 differs). |
| _012 QEMU SJA1000 transmits immediately, no abort-transmission handling | **VERIFIED (after re-check, see top)** | Superseded pre-recheck note: raw source not available; the candidate's quoted `if (0x01 & val) { /* Send transmission request. */ ... can_bus_client_send(...)` line does not prove absence of an abort branch. G2 part (1) and G1's "QEMU's CAN models transmit instantly" depend on it. |
| _013 135 bits; 16 x 135 = 2160 bit-times; ~4.3 ms at 500 kbit/s | **verified (arithmetic)** | 34 + 64 + 13 + floor(97/4) = 135; derived, not measured. Davis 2007 bibliographic entry (Real-Time Systems 35, 239-272) is present in arXiv 1302.1306's reference list; that arXiv paper is a different paper from Davis 2007, so cite the journal, not the arXiv link. |
| _014 Stevie1704/sil #153 planned | verified | "next arbitration opportunity" sentence present. |

## 3. Required rewording
- G1 "Nobody can catch it in emulation because QEMU's CAN models transmit instantly" -> "Not in QEMU as far as we found: a timed, arbitrated virtual CAN bus exists for Renode (IFS_vHIL PR #178, 2026-10); the QEMU 6.2 CTU model has no bus timing per the ctucanfd README; QEMU master's SJA1000 model (can_sja1000.c, fetched 2026-11-24) transmits synchronously inside the CMR write with no timer, no arbitration and no abort command." (verified)
- G4 "Two communities that rarely meet" -> remove (IFS_vHIL is an emulator team doing exactly this; Tindell addresses driver authors). Position = "first on QEMU + QNX libcan, with a response-time-bound check", only if _001/_012 later verify.
- G2: present Tindell 2020 as the source of the abort-and-swap driver design; the new element is the QEMU timing patch + bound check, not the driver idea.
- G5 "The free DDK now documents CAN-class drivers ... guide updated 2026-01" -> "the free QNX Everywhere DDK guide lists a CAN DDK (page updated 2026-09-24)"; the window is not a January-2026 event.
- Do not count two ctucanfd entries; say "one hackathon CAN FD driver codebase (and a fork)".
- 135-bit / 4 ms numbers: label "derived from the Davis formula, not measured".

## 4. Clone distance (recompute)
NikhilGogu/qnx-ctucanfd: G5, G7 same; with the verified README (TX-order invariant test with a FIFO-style negative control, a fault injector) I code G1 adjacent and G3 adjacent (hunter: different) plus G2, G4, G8 adjacent -> 2 + floor(5/2) = **4** (hunter 3). IFS_vHIL: strict coding G2 same -> 3. Tindell/Zephyr 3 (G1 same, G2 same strict). CANopy 3. Davis 1, sil 0. Nothing reaches 5; no route to 5 without G3 'same', which would need a neighbour that checks measured response against an analytic bound.
**nearest_distance = 4** (hunter 3). Verdict 'adjacent'.

## 5. Unblock list (closed)
1. DONE: can_sja1000.c read; no abort branch, no timer (see top). "No public patch exists" must not be claimed (only master was checked).
2. Still open, non-blocking: dev-can-linux/CANopy README for the kvaser_pci/SJA1000 driver statement (_008): keep the pitch silent on whether an SJA1000 QNX driver exists.
