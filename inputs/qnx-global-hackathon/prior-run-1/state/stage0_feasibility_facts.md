# Stage-0 Feasibility Facts - QEMU-only form of the nine candidates (S5)

Date 2026-11-24. No ranking, no recommendation. "VERIFIED" = a source I read says it (claim id in brackets, clm_s5s0_NNNN shortened). "INFERRED" = my reasoning from verified facts; needs a spike. Claims in /workspace/corpus/staging/stage0_s5.claims.jsonl.

## A. Common platform facts (all candidates)
- VERIFIED: mkqnximage builds a QNX 8.0 VM image for QEMU on x86_64 or aarch64le [0037]; QSTI-for-QEMU needs an Ubuntu 22.04/24.04 host [0038]; QNX Hypervisor 8.0 (qvm) is in the free Everywhere licence [0050].
- VERIFIED: free-tier DDK guide = Char/UART, I2C, SPI, HID, Touch, Network, CAN [0027]. INFERRED: no PCI/USB/DMA/audio/graphics DDK there.
- VERIFIED: QEMU device models exist for: TPM TIS (ISA on pc/q35, sysbus on Arm virt, I2C on Arm machines) + CRB with swtpm backend [0039, 0040]; CAN: SJA1000 (kvaser_pci, pcm3680_pci, mioe3680_pci), CTU CAN FD (ctucan_pci), ZynqMP/Versal CAN, FlexCAN [0041]; Intel IOMMU (q35) and SMMUv3 (Arm virt) [0051]; 'edu' PCI device with a DMA engine [0052]; SPI controllers only on SoC boards (e.g. raspi BCM2835 SPI0, pl022, imx_spi) and NOT on Arm virt [0043].
- VERIFIED negatives (absence from QEMU master meson files / searches, 2026-11-24): no SPI TPM (TIS-over-SPI) model [0039]; no MCP2515 model [0041]; no TC6/LAN8650/LAN8651 model [0045, search-only].
- VERIFIED: discontinued/deprecated in QNX 8.0: minidrivers/IDA and mdriver = Discontinued [0053]; HAM/High Availability Framework = Deprecated, replaced by QPLMS [0054].
- VERIFIED: the QNX SPI DDK ships a stub SPI driver + client that runs without SPI hardware [0046]; the QNX CAN sample can-mcp2515 is Raspberry-Pi-4-specific (io-spi + GPIO/IRQ) [0042].
- VERIFIED (community, 2024): QNX Pi4 image on QEMU raspi4b boots only partially and needed patched QEMU [0044] -> treat a raspi-QEMU route as fragile; the official route is mkqnximage --type=qemu.
- Field overlap (search-based) [0035]: ctucan_pci CAN FD driver + restart supervisor, virtio-gpu, 9P/virtio shared folders, SMBus I2C, hot-swap, fault-injection lab, contract checker, trace tools already exist as public entries. No public entry found for TPM, smmuman, TC6, Rust proofs.

## B. Per-candidate (QEMU-only)

### 01 Zonal Ethernet on one SPI link (TC6 / LAN865x)
VERIFIED
- No QEMU model of a TC6/LAN865x MAC-PHY found [0045]. QEMU has no SPI controller on Arm virt or x86 [0043]; SoC boards with SPI exist (raspi BCM2835 SPI0) but QNX-on-raspi4b-in-QEMU is fragile [0044].
- QNX side tools exist: SPI DDK with stub/no-hardware example [0046]; io-sock follows FreeBSD driver model [0047]; PLCA/PTP are chip features (not checked).
- Linux mainline LAN865x/TC6 driver exists (study text; LWN/lkml results seen in search).
INFERRED
- A QEMU-only form needs three new pieces: (1) a QEMU SSI device model of LAN8650 incl. OA-TC6 chunk protocol, (2) an SPI master that QNX can drive (QEMU board with SPI + a QNX spi-master driver, or a custom QEMU SPI-controller device + QNX driver), (3) the QNX TC6 + io-sock driver. Piece (1)+(2) are not the entry; they are scaffolding the entry would have to author and defend.
- Strongest proof lost: interop on a real 10BASE-T1S wire, zero loss over hours at line rate, PLCA delay on the wire. Kept: protocol correctness against a Linux guest using the same model, restart-under-traffic recovery.
Verdict: LOW feasibility for keeping the headline proof; confidence MEDIUM (negative search; a fork model could exist).

### 02 Hardware root of trust (TPM 2.0)
VERIFIED
- QEMU TPM TIS (x86 ISA at 0xfed40000 on pc/q35; sysbus on Arm virt; I2C on Arm machines) and CRB, backed by swtpm [0039, 0040]. No TIS-over-SPI device [0039].
- QNX I2C and SPI DDKs exist [0027]; secpol/pathtrust are SDP features (study text; not re-verified).
INFERRED
- Attestation proof (golden image passes, 1-byte driver change fails; event log replays to PCRs) is fully reproducible with swtpm: this is software-TPM, so 'hardware root' is a claim about the transport, not silicon. The SPI transport story (TCG PTP over SPI on QNX SPI DDK) is lost; the TIS-MMIO or TIS-I2C transport is available instead, with QNX DDK-fit risk for MMIO TIS (no DDK for it in the free guide) - the I2C-TIS route would use the I2C DDK but needs a QEMU Arm machine with an I2C controller that QNX can drive.
- tpm2-tss port to QNX 8.0 not checked: unverified; depth-of-port risk from the study stands.
Verdict: MEDIUM-HIGH feasibility of the attestation proof, transport differs from the candidate text; confidence MEDIUM.

### 03 Instant-on device
VERIFIED
- Minidrivers/IDA and mdriver are Discontinued in 8.0 [0053]: the candidate's primary mechanism (mdriver_add) no longer exists.
- QNX CAN sample is Pi-4-specific [0042]; QEMU has CAN PCI models (kvaser_pci, ctucan_pci) bridged to host SocketCAN [0041]; a CAN FD driver for ctucan_pci already exists as a public entry [0035].
INFERRED
- Alternative 'earliest start' = first process in a trimmed boot image; zero-frame-loss handoff is testable in QEMU with a virtual CAN bus over many automated boots; absolute 'ms from kernel entry / power-on' numbers and GPIO-analyzer timing are not meaningful under QEMU (clock is host/emulator time) and the relay/analyzer parts are impossible.
Verdict: LOW feasibility as written (core API removed + external timing lost); a reduced 'fast-adopt handoff' stays testable; confidence HIGH on the API removal, MEDIUM on the rest.

### 04 Foreign drivers as isolated QNX processes
VERIFIED
- QNX's own Network DDK says FreeBSD drivers 'should work under io-sock' with minimal changes [0047] (QNX sanctions and has done this; weakens 'novel' for the FreeBSD route; 'zero lines changed' is a stronger claim than QNX makes).
- QEMU models many devices Linux/FreeBSD drivers already target (e1000, virtio, CAN PCI [0041]) so hardware-free conformance runs are possible.
- Prior art for Linux CAN drivers on QNX exists on GitHub (dev-can-linux) - seen as a search result only, not read.
- Licence risk (GPL-2.0 vs QNX libs) unchanged (rules s4 IP; zero_floor_audit_s5.md Z6).
INFERRED
- Shim + resmgr front end + secpol + crash/restart are all demonstrable in QEMU; the 'performance vs a native QNX driver' proof is weaker in QEMU (emulated devices) but comparable relatively.
Verdict: MEDIUM feasibility; QEMU keeps most of the strongest proof; novelty and licence are the exposure; confidence MEDIUM.

### 05 Zero-loss driver resurrection
VERIFIED
- HAM is Deprecated (use QPLMS) [0054]; the candidate text names HAM or 'your own' supervisor, so use QPLMS or custom.
- A public entry already restarts a CAN FD driver and states that frames in the dead driver's queues are lost [0035] - the exact gap this candidate targets; a hot-swap entry covers planned upgrades only (per study).
- QEMU CAN/virtio devices give a device twin with host-side fault injection (SocketCAN bridge) [0041].
INFERRED
- Needs no special hardware; 100,000-fault campaigns run faster and more repeatably in QEMU than on a board (a strength); 'on real hardware' receipts (MINIX-scale on silicon) are not available.
Verdict: HIGH feasibility; QEMU keeps the strongest proof (counts of faults/losses/duplicates); confidence HIGH. Overlap with the CAN FD field entry must be handled by novelty (journal + replay contract).

### 06 DMA you cannot escape
VERIFIED
- smmuman supports x86 VT-d and ARM SMMUv3, programs per-device allowed regions, retains records of rejected DMA, loggable via slogger2 [0048]. QEMU emulates Intel IOMMU and SMMUv3 [0051]; QEMU 'edu' device has a DMA engine usable as the adversary base [0052].
- smmuman inside a QNX *hypervisor* guest relies on vdev-smmu and hardware two-stage IOMMU [0050] - not the plain-QEMU case.
- UNVERIFIED (day-one spikes): (a) smmuman/smmu-vtd.so/smmu-armsmmuv3.so are part of the free Everywhere SDP [0049]; (b) the QNX 8.0 x86_64 or aarch64le QEMU guest finds the emulated DMAR/IORT and smmuman initialises and records faults; (c) QEMU's emulated VT-d/SMMUv3 fault reporting is surfaced by QNX's library.
INFERRED
- If (a)-(c) hold, the whole proof (malicious DMA blocked + logged, canaries intact, revocation time) is reproducible; throughput cost of IOMMU translation under TCG is not a hardware number. DDK-fit risk: no DMA/PCI DDK in the free guide [0027] -> pair with a real driver (e.g. a custom PCI DMA device driver) so Stage One passes.
Verdict: MEDIUM feasibility, gated by two day-one spikes (find smmu* in SDP; boot QNX on q35 with -device intel-iommu and start smmuman); confidence LOW-MEDIUM until run.

### 07 Trace-equivalent driver
VERIFIED
- Components exist: one QEMU device model usable by Linux and QNX guests (CAN models are documented as tested with Linux drivers [0041]); QEMU has -trace infrastructure (community article uses -trace "sd*" [0044]); QNX tracing exists (TraceEvent doc seen in search).
- A QNX driver for the CAN FD model already exists in the field [0035]; a QNX driver for another QEMU-modelled device would be new work.
INFERRED
- The proof is native to QEMU ('test without the device'); the hardware leg (logic analyzer on SPI/I2C) is dropped; the equivalence claim then rests on MMIO/DMA traces only. Biggest risk (study): finding a device QEMU models that QNX lacks - candidates seen: ctucan_pci (taken), kvaser_pci/SJA1000, virtio devices, TPM TIS, intel-iommu.
Verdict: MEDIUM-HIGH feasibility; QEMU keeps the strongest proof; confidence MEDIUM.

### 08 Proof-carrying driver
VERIFIED
- SDP 8.0 ships rustc modified for QNX with targets x86_64-pc-nto-qnx800 and aarch64-unknown-nto-qnx800; upstream marks QNX 8.0 Tier 3, no_std supported, full std unconfirmed, and an upstream issue reports std link failures on 8.0 [0055].
- Proof tools (Kani etc.) run on the host; no QNX dependency (study).
- Driver still needs a DDK-style resmgr shim (C or Rust FFI) [0027].
INFERRED
- Core can be no_std Rust or C with proofs in CI; 'performance parity on silicon' is replaced by QEMU-relative numbers; Rust-vs-C comparison under QEMU is still meaningful for allocation/bounds overhead but not hardware parity. Toolchain friction (target names differ between SDP rustc and upstream) is a real day-one risk.
Verdict: HIGH feasibility for the proof layer, MEDIUM for the Rust-on-QNX shim; confidence MEDIUM-HIGH.

### 09 Silicon-truth latency observatory
VERIFIED
- The candidate text itself states every latency number in the field comes from QEMU (study) [0056].
INFERRED
- QEMU-only removes the external instrument, the real interrupt path, the Pi/RP1 finding and the 24-72 h silicon tails: the headline proof is lost, not weakened. What remains is in-guest timestamp comparison of QNX paths (ISR thread vs pulse vs MsgDeliverEvent) under emulator jitter, which is the thing the candidate is positioned against.
Verdict: LOW feasibility (proof lost); confidence HIGH.

## C. Day-one spikes that decide the feasibility rows above (not run by S5; no QNX SDP in this sandbox)
1. After install: find $QNX_TARGET -name 'smmu*' ; ls sbin for smmuman (cand 06).
2. mkqnximage --type=qemu --arch=x86_64 boots; add -device intel-iommu / -device edu / -device tpm-tis + swtpm; check pidin/pci-server sees them (06, 02, 07).
3. Check the SDP 8.0 startup library for any early-hook alternative to mdriver (03).
4. rustc --target x86_64-pc-nto-qnx800 build of a no_std 'hello' linked with qcc and run in the guest (08).
5. Confirm can-mcp2515 / SPI stub driver builds and runs on the QEMU image (01, 02 SPI-DDK fit).
