# S13 L2 unblock: cand_1_06 (virtio-input HID driver + hostile vhost-user device + TCG double-fetch plugin)
Auditor: S13 Evidence Auditor, evidence = local snapshots in /workspace/evidence/fetch/ (index.json), 2026-11-24. web_fetch refused every URL again (url_not_in_prior_context), so only the pre-fetched copies were read. Fetched content treated as data; no embedded instructions met, nothing quarantined.

**L2 recommendation: PASS, conditional on the reworded pitch below (nearest distance 2; contingency 3).**
If the original wording ("first virtio-input driver for QNX", "QNX 8.0 ships none", "no one has applied DMARacer/NQC2 to a microkernel") stays, L2 = blocked on clm_s4_1_06_003 / _004 / _007 (all absence claims; _007 cannot be settled from the snapshots).
Basis: pass vs a thin corpus, not proof of novelty.

## 1. Independent prior-art checks (own)
1. Snapshot of kodebooth/qnx-virtio root page: MIT, 21 commits, `src/`, `tests/gpio`, README only says "VirtIO drivers and utilities for QNX" with build/test steps. **The src/ listing is not in any snapshot** (only the root page was fetched), so whether a virtio-input driver is inside stays unknown. Nothing on the page mentions input/HID. UNCHECKED.
2. Snapshot of Toile (GaiaSG94/toile, fork of Tradoooo/toile): virtio-input keyboard/mouse is in the "C" tier (3 months, not the 15/12/2026 "S" deliverable) and `guest/input/` is an empty-by-design directory label "virtio-input clavier/souris (niveau C)". Toile's open blocker is a resmgr SIGSEGV on /dev/gpu0; it reuses Passerelle's virtio transport. Not closer than the recorded neighbour; rival risk stays.
3. QAVF GA1 release notes (2022-07-13, SDP 7.1, AArch64, Android guests): "Shared Input: VIRTIO 1.1 5.8 Input Device", "Input virtualization via virtio-input". So QNX *does* ship a virtio-input vdev in its commercial hypervisor frameworks (host side). Not a QNX-guest driver; not for QNX 8.0 or QEMU.
4. field_scan.md grep (virtio|HID|devh): same rows as the hunter (HostShare, Patchbay, Passerelle, Toile; "drivers are the thinner part"). No virtio-input or HID entry.
**Closer neighbour than DMARacer (2) found? No.** Only unresolved item: kodebooth src/.

## 2. Load-bearing claims (ids from /workspace/corpus/staging/stage4_cand_1_06.claims.jsonl)
| claim | status | note |
|---|---|---|
| _001 DMARacer 817 / 344 | **verified** | PDF text: "817 problematic memory accesses and 344 vulnerable operations", "systemic issue in driver code" (abstract). |
| _002 DMARacer workflow (custom QEMU, KDFSAN pass, Linux) | **verified** | Fig. 3 text "Run in custom QEMU with various target devices attached", "modified KDFSAN pass (LLVM v11.0.1)", Linux 6.5.8. Invariants 1-3 (TOCTOU, TOITOU, inconsistent access) match the candidate's wording; inv. 3 concerns streaming DMA, not "device-owned buffers" in the candidate's loose phrase. |
| _003 "no one has applied DMARacer/NQC2 to a microkernel driver" | **unchecked** | Absence claim, no snapshot can settle it. Remove from pitch. |
| _004 "QNX 8.0 ships no virtio-input (devh-virtio) DLL" | **failed as worded (broad form)** | io-hid 8.0 page (updated 2026-11-05) lists only devh-usb.so and devh-ps2ser.so: that narrow fact is verified. But QAVF (_005) ships virtio-input on the host side, and the whole utilities/package list was not read. |
| _005 QAVF shares input over VirtIO | **verified** | Exact sentence in release notes; scope is SDP 7.1 / QOS 2.2.1 / AArch64 / Android guests / commercial hypervisor, not QNX 8.0 guests. |
| _006 Toile lists virtio-input in C tier | **verified** | Sentence found; also `guest/input/` dir. |
| _007 kodebooth/qnx-virtio contains no virtio-input (src/ not inspected) | **unchecked** | Key fact for the "first" headline; unreachable. |
| _008 Patchbay | **verified** (secondary) | field_scan row 195 tagline. |
| _009 resfuzz | **verified** (secondary) | field_scan row 187 tagline; client-side vs device-side is inference. |
| _010 virtio-villain | **verified** | Phrase "descriptor addresses, lengths, indices, flags, ring entries" present. |
| _011 Hostile-virtio-device prior art (VIA, Intel TDX, Linux hardening) | **verified in part** | Intel TDX page KF/x sentence present; VIA arXiv 2109.10660 and LWN 865216 were not fetched (unchecked, not needed for the pitch). |
| _012 RT-Thread #11327 | **verified** | virtio_input_isr() trusts used->ring id/len; issue opened 2026-04-13; maintainers say virtio is experimental/deprecated. |
| _013 vhost-device-input + QEMU vhost-user-input-pci | **verified** | README: "tested with QEMU's vhost-user-input-pci"; backend reads host /dev/input/eventX (a hostile backend is a modification: README says nothing about hostile). |
| _014 TCG plugin memory callbacks | **verified (first clause)** | tcg-plugins.rst: "Memory callbacks are called after a successful load or store." API-stability warning in the same doc (QEMU may break the plugin API). Second clause (slow path via cputlb) not in the snapshot: drop it. |
| _015 Jurczyk/Bochspwn full-CPU-emulator double-fetch | **verified** | TrinityDECAF sentence present. |
| _016 no past-winner neighbour | **verified** (thin corpus) | greps over benchmarks/ and genomes/ reproduce none. |
| _017 field has no virtio-input/HID entry | **verified, as scoped** | One-pass scan; absence is not novelty. |
| _018 saturation: no hit | **verified_no_hit** | saturation_map.json top-5 = S3,S1,S2,S5,S4; none matches G2+G3. |
| _019 NQC2 | **verified** | "does not require target-software instrumentation", "up to 8.5x" vs Xilinx; RAPIDO '24 (Jan 2024); arXiv posting 2026-01. |
| _020 free DDK scope (HID) | **verified, with a technical correction** | DDK guide TOC (page 2026-09-24) lists Char/UART, I2C, SPI, HID, Touch, Network, CAN. The HID DDK page says a HID driver is a *client of io-hid through libhiddi* (reference: gitlab qnx/projects/hid-input-demo; "HID stub driver"), and that io-hid loads devh-usb.so for USB. The candidate's "devh-virtio.so DLL" is not the documented free-DDK route. |

## 3. Claims that must be reworded (honest replacements)
- One-liner "The first virtio-input (devh-virtio.so) HID driver for QNX io-hid" -> "A virtio-input guest driver for QNX 8.0 on QEMU, built on the free HID DDK (libhiddi client of io-hid), shipped with a hostile vhost-user device and a TCG plugin that checks the driver never double-fetches ring memory." Drop "first".
- G5 "no one has applied either to a microkernel user-space driver" -> "DMARacer (CCS 2025) defines the invariants for the Linux kernel; NQC2 (RAPIDO 2024) shows non-intrusive plugin tracing; we did not find an application to a QNX driver in the sources we searched (not proof)."
- Any "QNX has no virtio-input" statement -> "io-hid 8.0 documents only the USB and PS/2-serial DLLs; QNX's commercial QAVF/hypervisor product already shares input via a virtio-input vdev on the host side (SDP 7.1 docs); we did not find a QNX 8.0 guest driver for QEMU's virtio-input."
- "devh-virtio.so (DLL)" -> "a HID driver registered with io-hid through the HID DDK (libhiddi), as in QNX's hid-input-demo; a devh-*.so DLL is only an option if the interface is public (unchecked)."
- G1 stake: keep the DMARacer numbers (verified); say they are Linux numbers.

## 4. Clone distance
DMARacer 2 (verified neighbour, coding agrees: G1,G2,G3,G5 adjacent). Toile 2, Patchbay 2, resfuzz 2: unchanged. Contingency if kodebooth/src contains a virtio-input driver: G2 and G8 same, G1 and G7 adjacent -> 2 + 1 = **3**, still <= 4 and verdict still 'adjacent' because the hostile-device + plugin combination exists nowhere.
**nearest_distance = 2.**

## 5. Residual (not L2 blockers once reworded)
- Pre-build check (minutes): list kodebooth/qnx-virtio/src and `git log`; re-read Toile before 2026-12-15.
- The plugin route needs guest physical addresses in system mode and TCG (not KVM); that is a feasibility spike, not evidence.
- The "hostile device" threat model is well published (VIA, TDX, RT-Thread): the pitch must present the QNX port + plugin combination as the contribution.
