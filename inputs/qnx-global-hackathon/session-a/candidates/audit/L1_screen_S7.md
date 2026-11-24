# L1 rules screen - S7 Red Team (paper eligibility only; not feasibility, novelty or quality)

Date 2026-11-24. Grader: S7. Arena fixed: Low-level Software, QEMU only (clm_000011), QNX 8.0, async judges on repo + text + video (clm_000003, clm_000010).
Sources read: devpost_rules.txt snapshot, zero_floor_audit.md, zero_floor_audit_s5.md, stage0_feasibility_facts.md, candidate JSONs, the nine supplied direction .md files, and the gen1 genomes for cand_1_xx. I did not run any QNX tooling (none in sandbox).

## 1. The reading a strict Stage-One screener takes

1. Category text (clm_000005): "board support components or device drivers built with the QNX Driver Development Kit". Stage One (clm_000017) is pass/fail on "reasonably fits the theme and reasonably applies the required APIs/SDKs". Two operative words: *reasonably*, and *built with the DDK*.
2. The free DDK guide lists Char/UART, I2C, SPI, HID, Touch, Network, CAN (clm_s5s0_0027; clm_s3s4_001). A screener who ticks "uses one of the seven listed frameworks" passes the candidate at once. A candidate outside those seven has to argue.
3. The argument that exists (and that I count as a checkable mitigation): QNX's own Everywhere programmer's guide says QNX drivers "typically ... are implemented as resource managers" (qnx.com .../com.qnx.doc.qpg/topic/driver_Development.html, search result seen 2026-11-24), and the QNX customizing-BSP guide treats the *startup module* as the primary BSP component and lists watchdog, RTC, GPIO, PCI server, SPI etc. as BSP drivers (qnx.com/developers/docs/8.0/com.qnx.doc.neutrino.custom_bsp; BSP 8.0 driver-command pages list "Enable watchdog timer support" and an RTC utility). So a resmgr driver for a TPM/watchdog/clock, or a startup-module component, is a *reasonable* "device driver / board support component" reading. It is not the *literal* "built with the DDK" reading. Strict screener risk is real but not terminal. Hence **at-risk with a concrete mitigation**, not fail.
4. Therefore `fail` is reserved for a candidate whose headline cannot exist under (DDK driver) + (no instruments/boards) at all.
5. The mitigation I give for every non-listed-class candidate has the same checkable shape: (a) the shipped driver is a user-space resmgr/char/net driver built with QNX resmgr/io-char/io-sock/libcan libraries and the README names the headers and files; (b) the README opens with a "Category fit" paragraph quoting clm_000005 and the QNX guide sentences above; (c) the team asks organizers on Discord (questions Q1-Q2 below) and pastes the answer into the README; (d) the video shows `pidin`/`uname` on the QNX 8.0 QEMU guest and the driver process running.

## 2. Cross-cutting rule exposures (apply to several candidates; flagged per candidate below)

- **X1 DDK/SDK source provenance (Z11; clm_s5s0_0021, clm_s5s0_0020, clm_s5s0_0022).** Drivers that start from DDK sample source (ddk-char devc-ser8250, io-hid examples, libcan samples) risk committing QNX-licensed source into the public repo under an OSS licence, and the IP clause requires the submission to be solely the entrant's work. Mitigation: write against the public headers, do not copy DDK sample files, keep SDK/DDK/BSP source out of the repo, fetch via QSC in the build script, provenance log in README. Applies to 1_03, 1_06, 1_09, 1_10, 1_11, 1_08, 1_04 and every resmgr candidate.
- **X2 Patched QEMU (Z10 sharpened; clm_000004).** QEMU as a target is explicitly allowed. A custom QEMU device model or patch (0_01, 0_07, 1_03, 1_10, 1_15, 1_07 needs QEMU >= 10.2) is software, but the repo must contain the patch series and a build script that works with free tools only (M3 in S5 audit, free access until the Judging Period ends), and the patch is GPL-2.0 derived (QEMU) so the repo needs a visible top-level licence plus a per-directory licence for the patch. Judges are not required to run code (clm_000003), so the *video* must show the patched QEMU booting QNX and the driver working.
- **X3 Third-party trademarks in the video (Z7; clm_000010).** Names in plain text are fine; no logos (QNX/BlackBerry, Linux Tux, QEMU, DYNAMIXEL/Robotis, Knight Capital, SEC). Matters for 1_11 (finance and DYNAMIXEL framing) and 1_03/1_02.
- **X4 Host-only evidence (TLA+, CBMC/Kani, plugins, FMEDA generators).** Allowed, but Stage One is judged on whether the *QNX 8.0 driver* is real and runs (clm_000009). Every such candidate must show the driver running on the guest in the video; if the guest footage is thin, a screener reads "host tooling with a stub driver".
- **X5 Publishing findings about QNX-shipped drivers/benchmarks (Z11, clm_s5s0_0021).** 1_15 explicitly wants to attack QNX-shipped drivers and headline crashes; QNX numbers may be Confidential Information under the non-commercial licence, and the Sponsor is the judge panel. Mitigation: attack only the team's own drivers in the public artefact, or get written OK; follow coordinated disclosure to QNX PSIRT before publishing any stock-driver crash.

## 3. Verdicts

Severity (for ordering only): L = low, M = medium, H = high of the at-risk.

### cand_0_01 Zonal Ethernet on one SPI link (TC6 / 10BASE-T1S) - AT-RISK (M-H)
- Fit: SPI DDK + Network DDK (io-sock) are both on the DDK list (clm_s5s0_0027). Best DDK fit of the supplied nine.
- Rule problem: the supplied proof (Linux node on the same pair, zero loss over hours, wire access delay, boards) needs boards (clm_000011; Z10). QEMU has no TC6/LAN865x model (clm_s5s0_0045) and no SPI controller on x86/Arm virt (clm_s5s0_0043), so the QEMU form needs an in-repo SSI device model + an SPI master + the driver. A screener sees "driver for a device that exists only in the entrant's own QEMU patch".
- Mitigation (checkable): ship (a) the TC6 transport on the SPI DDK (the SPI DDK ships a stub driver that runs without hardware, clm_s5s0_0046), (b) the io-sock driver, (c) the QEMU LAN8650 SSI model + SPI-controller device as a patch series with build script in the repo (X2), (d) the video shows frames exchanged with the QEMU model and driver restart; README states it is a model-verified driver, no wire claims. Ask Q2.
- Zeroing rules touched: Z5 (if only the model is shown), Z10/team decision, Z4 (needs the guest to run it).

### cand_0_02 Hardware root of trust (TPM 2.0 over SPI) - AT-RISK (M)
- QEMU has TIS (ISA/sysbus/I2C) and CRB with swtpm but no TIS-over-SPI (clm_s5s0_0039, clm_s5s0_0040). The SPI transport in the supplied text cannot be demonstrated; the "hardware" in "hardware root of trust" would be a software TPM.
- DDK fit: MMIO/ISA TIS has no DDK class; I2C-TIS would be in the I2C DDK but needs a QEMU Arm machine with an I2C controller QNX drives.
- Mitigation: TIS driver as resmgr (/dev/tpm0), README names the resmgr/dispatch headers and files and the "board support component" reading (startup hook for measurement); drop "SPI" and "hardware" from the claim, call it a TPM 2.0 driver tested against swtpm; ask Q1.
- Zeroing: Z5, Z10 (SPI TPM board), honesty of claim.

### cand_0_03 Instant-on device - AT-RISK (H)
- The supplied primary mechanism (mdriver_add / minidrivers) is Discontinued in 8.0 (clm_s5s0_0053), so the candidate as written is not buildable on QNX 8.0 (Z4). The remaining form ("first process in a trimmed boot image") has no DDK class for the early stage; the second stage (full libcan driver) does. GPIO analyzer, relay, power-on timing are boards/instruments (clm_000011).
- Mitigation: drop mdriver; early stage = first IFS process / startup-time component ("board support component" reading), handoff to a full CAN-DDK driver (kvaser_pci or ctucan_pci in QEMU) with a sequence-numbered handoff region; claim counts of lost frames over N automated boots, no absolute ms-from-power-on. Needs a check that startup source/hooks are available in the free SDP (feasibility, not L1).
- Zeroing: Z4 (as written), Z5, Z10.

### cand_0_04 Foreign drivers as isolated QNX processes - AT-RISK (H)
- Two rule exposures. (1) Licence: GPL-2.0 driver code compiled against QNX libraries (Z6; rules IP clause: comply with OSS licences, entrant must build upon it; S5 audit). (2) DDK fit: the product is a shim that hosts foreign driver source; the "built with the DDK" link is only the resmgr front end, though the Network DDK itself says FreeBSD drivers should work under io-sock (clm_s5s0_0047), so the FreeBSD route is sanctioned.
- Mitigation (checkable): restrict the shipped foreign drivers to BSD/MIT/Apache or dual-licensed sources, record the SPDX id of each in a LICENSES/ directory and README table; no GPL driver source copied into the repo; the resmgr front end and shim are the entrant's new work (Nov 2 - Dec 15); the video shows 2-3 foreign drivers running on QNX in QEMU. Ask Q3.
- Zeroing: Z6, Z3 (foreign code is not new work - must be listed as third-party), Z5.

### cand_0_05 Zero-loss driver resurrection - AT-RISK (M)
- As written: "MINIX scale on real hardware" (board; clm_000011), HAM (Deprecated, clm_s5s0_0054). Product is a stable front resmgr + journal + supervisor; the DDK link exists only through the driver it protects.
- Mitigation: ship a real DDK driver (devc serial or libcan on a QEMU device) as the supervised component with the front/journal layers in the repo; supervisor = QPLMS or own, not HAM; claim fault counts in QEMU, no "real hardware" language.
- Zeroing: Z5 (if the driver below is a stub), Z4 (HAM dependency).

### cand_0_06 DMA you cannot escape (smmuman) - AT-RISK (H)
- No DMA/PCI DDK class in the free guide (clm_s5s0_0027). smmuman availability in the free SDP and its behaviour on QEMU intel-iommu/SMMUv3 are UNVERIFIED (clm_s5s0_0048..0051; day-one spikes). The QNX licensing page says some portfolio parts are commercial-licence-only (clm_s5s0_0022); if smmuman is one, using it is blocked and a Commercial licence would trigger Z2 (clm_s5s0_0001).
- Mitigation: (1) day-one spike: `find $QNX_TARGET -name 'smmu*'` + run smmuman on q35 -device intel-iommu; if absent => FAIL (convert to fail at that point); (2) pair the containment layer with a driver in a listed class (io-sock NIC or char) so Stage One sees a DDK driver; (3) README quotes the smmuman page and names the DDK class used.
- Zeroing: Z5, Z4, Z2 (only if commercial-licensed parts are needed).

### cand_0_07 Trace-equivalent driver - AT-RISK (M)
- Evidence layer; the supplied hardware leg (logic analyzer) is out. Category stands only if a QNX driver in a DDK class is shipped. A device that QEMU models and QNX lacks is required; ctucan_pci is taken (feasibility).
- Mitigation: choose the DUT from the listed classes (virtio-input via HID DDK, SJA1000/kvaser_pci via CAN DDK, virtio-net via io-sock); the diff/normalizer is host tooling and a secondary deliverable; QEMU trace patch/plugin follows X2.
- Zeroing: Z5, Z10 (logic analyzer).

### cand_0_08 Proof-carrying driver (Rust core + proofs) - AT-RISK (M)
- Rust on QNX 8.0 is Tier 3, no_std only confirmed (clm_s5s0_0055); the DDK APIs are C. A Rust "driver" that is a thin C shim around proofs invites "the proofs are host tooling, the driver is a toy". Performance parity on silicon dropped (clm_000011).
- Mitigation: the resmgr/interrupt shim in C against a DDK framework (char or net), no_std Rust or C core behind it, README maps each proof harness to the file and the shim to DDK headers; proofs run in CI and are shown, plus the driver on the guest. If Rust toolchain linking fails, ship the core in C (Kani/CBMC) - still eligible.
- Zeroing: Z5, Z4 (toolchain), X4.

### cand_0_09 Silicon-truth latency observatory - FAIL
- Headline proof is an external instrument (signal generator, logic analyzer), a Pi board and 24-72 h silicon tails, against an arena that is QEMU-only (clm_000011) and where QEMU latency numbers are exactly what the candidate declares worthless (candidate text: "every latency number in the hackathon field comes from QEMU"). The remaining QEMU form (in-guest timestamps of QNX paths) is the thing the candidate is positioned against.
- Rules angle: it ships no device driver or BSP component; it measures one. A Low-level entry needs a DDK-built driver (clm_000005) and Stage One checks that (clm_000017). Z10 also bites: instruments/boards the Sponsor may ask to inspect.
- Mitigation inside the rules: none that keeps the candidate. Any rescue (a DDK driver plus in-guest virtual-time path comparison) is a different idea (it resembles cand_1_08/1_03 designs). Only legal re-route of the same artefact would be another category, which the arena rules out. Fail.
- Zeroing: Z5, Z10, team decision clm_000011.

### cand_1_02 Measure-later boot (TPM off the camera path) - AT-RISK (M)
- ddk_framework field already admits "no free-DDK class; Stage One fit must be argued". Components: startup-module hashing (board support component), TIS resmgr (/dev/tpm0), host verifier. Needs startup customization with the free SDP (feasibility).
- Mitigation: Category-fit paragraph with the BSP-startup reading (custom_bsp guide: startup is the primary BSP module); keep the startup hook and TIS driver as the two QNX deliverables and name files; no BSP/startup source copied (X1); ask Q1. Stronger than 0_02 because the "board support component" half is real.
- Zeroing: Z5, Z11.

### cand_1_03 Bit-time CAN - PASS
- CAN DDK is a listed class (clm_s5s0_0027) and the driver is a libcan driver for SJA1000/kvaser_pci in QEMU (CAN models exist, clm_s5s0_0041). Everything is QEMU-native. Host RTA calculator is secondary.
- Notes (not blockers): X1 (do not copy the CAN sample, which is Pi4-specific, clm_s5s0_0042); X2 (the QEMU timing patch is a big share of the work and is GPL-2.0; ship patch + script; video shows patched QEMU). Check that the CAN DDK framework accepts a PCI-attached controller (feasibility).

### cand_1_04 Bite (watchdog board-support component) - AT-RISK (L-M)
- Own record says "no free-DDK class". The strongest "board support component" case on the list: arming/locking a hardware watchdog in startup is textbook BSP content (BSP docs list watchdog support as a startup option and a watchdog driver; custom_bsp guide).
- Mitigation: README Category-fit paragraph quoting the BSP guide; resmgr /dev/wdt built with resmgr libs; startup component named by file; i6300esb is a QEMU model, so the video shows the QEMU watchdog bite on the QNX guest; CBMC proofs are secondary evidence (X4). Ask Q1.
- Zeroing: Z5, Z11 (do not commit SDK startup source).

### cand_1_05 TPM TIS + TLA+ client-death model - AT-RISK (M)
- Same TIS driver issue as 0_02 (no DDK class, "char/resmgr side of DDK"), but the *selling point* is TLA+ trace validation, which is host tooling (X4); a screener may read "formal-methods project with a minimal driver". Raw command pass-through only (genome G8).
- Mitigation: the TIS resmgr (multi-open, IRQ+polling, abort on client death) is a real shipped component with file names in README; the instrumented-kernel trace capture runs on the QNX guest in the video; Category-fit paragraph; ask Q1.
- Zeroing: Z5, Z4 (needs instrumented kernel/tracelogger in the free SDP - feasibility).

### cand_1_06 virtio-input HID driver + hostile device + double-fetch plugin - PASS
- HID DDK is listed (clm_s5s0_0027); the DDK page says a new HID device driver is an io-hid client/DLL (qnx.com DDK HID architecture page; devh-*.so). `devh-virtio.so` is that, for a QEMU-native device. Best DDK fit of the 21.
- Notes: the QNX-published HID demo is open source on GitLab (hid-input-demo) - if reused, record provenance (X1). QEMU plugin and Rust vhost-user adversary are host tooling (X4); they run beside the unmodified QNX guest, no QEMU fork needed.

### cand_1_07 VMClock paravirtual clock driver - AT-RISK (M)
- No DDK class (resmgr/char-style per its record). Device is ACPI/MMIO-discovered; QEMU `-device vmclock` needs QEMU >= 10.2 (distro QEMU from mkqnximage's Ubuntu 22.04/24.04 host is likely older - feasibility), so X2 applies: the README must carry a QEMU build step.
- Mitigation: frame as a clock/time board-support component (BSP guides list an RTC utility among BSP drivers); resmgr driver with named headers/files; the demo (savevm once, loadvm twice) shown on the guest; ask Q1. Weakness: a screener who wants a DDK class may find none; the mitigation is argument + organizer answer only.
- Zeroing: Z5, Z4 (if the guest cannot discover the device).

### cand_1_08 Supervised watchdog manager, icount replay - AT-RISK (M-H)
- The product is a supervision service (alive/deadline/sequence checkpoints) plus a replay harness; the driver content is a small resmgr over i6300esb/ib700 (port I/O). A strict screener reads "supervisor application", not "driver". Also QEMU record/replay is only third-party-reported for the shape needed (-kernel, 1 CPU, no network; feasibility).
- Mitigation: make the watchdog hardware driver (resmgr for the QEMU watchdog device, kicks over port I/O) an explicit first-class deliverable with its own files and test; README leads with the driver; consider merging the evidence with cand_1_04, which already carries the BSP-component argument. Ask Q1.
- Zeroing: Z5, Z7 (video must show the bite on the guest, not just a hash table).

### cand_1_09 1+1 protection-switched driver pair - PASS
- Serial DDK (io-char) driver binary run as working/protection instances (clm_s5s0_0027), plus a selector resmgr. Fully QEMU-native (virtio-console or 16550 chardev, host-side witness). No physical hardware.
- Notes: X1 (do not copy devc-ser8250 source); the new virtio-console front end is a new devc driver, which is better DDK evidence than a repackaged 16550; HAM is only the baseline for the comparison, not a dependency (clm_s5s0_0054). Make sure the DDK-built driver is a substantial, named deliverable, not just the thing being killed.

### cand_1_10 Self-grading serial driver (BIT + measured DC) - PASS
- Serial DDK io-char 16550 (clm_s5s0_0027). QEMU serial.c patch for fault injection is host-side, X2 (GPL-2.0 patch, buildable). Video must show the BIT reaction on the guest.
- Notes: X1; avoid ISO 26262 compliance claims (not a rule, but a screener reads overclaims as misrepresentation); logos/trademarks (X3).

### cand_1_11 Market-access risk gate in a servo-bus driver - PASS
- Serial DDK 16550 driver speaking DYNAMIXEL Protocol 2.0 (clm_s5s0_0027); host servo simulator on QEMU serial chardev (no hardware, matches clm_000011). The secpol/ability-locking story needs secpol in the free SDP (feasibility).
- Notes: X1; X3 (use plain-text "DYNAMIXEL", "Knight Capital", "SEC Rule 15c3-5", no logos); the "AI planner" can be fixtures. Not at risk on category: a servo bus on a UART is an io-char driver.

### cand_1_13 TPM measured boot + secpol-gated broker - AT-RISK (M)
- Same class as 1_02/0_02: resmgr + MMIO TIS, no DDK class, plus a pre-kernel startup client (board support component). Only supervision of one TPM in QEMU swtpm; no SPI/I2C.
- Mitigation: same as 1_02 (Category-fit paragraph, startup-component file named, resmgr files named, Q1). Strongest on "QNX-specific technologies" bonus (not an L1 matter).
- Zeroing: Z5, Z11.

### cand_1_15 Logical-time hostile-device harness - AT-RISK (M-H)
- Product is a test harness (custom QEMU PCI device + replay + containment oracle). Its ddk_framework field says "custom PCI device (no exact DDK class)". The DDK-built driver is the *target*, and the candidate even allows the team's own first-draft driver or QNX-shipped drivers. A screener reads "Developer Tooling" content in a Low-level entry.
- Mitigation: ship at least one hardened driver in a listed DDK class (e.g. HID devh or io-char) as a co-equal deliverable, with the harness attacking it; attack only team-written drivers in the public artefact (X5); host-side minimiser/replay stays secondary. Alternatively declare the harness in the README as test infrastructure of the driver and keep the driver front and centre in the video.
- Zeroing: Z5, X2 (custom QEMU PCI model), X5 (QNX-shipped drivers findings are Confidential Information risk and the judges are QNX staff).

## 4. Questions to ask organizers (Discord / written clarification; rules s11 requires written, pre-deadline)

Q1. For Low-level Software: does "device drivers or board support components built with the QNX DDK" cover (a) a resource-manager driver for a device outside the seven DDK guide classes (TPM TIS, hardware watchdog, paravirtual clock) and (b) a startup-module / BSP component (e.g. arm-and-lock a watchdog, hash the IFS into an event log in startup)? Which DDK headers/libraries count as "built with the DDK"?
Q2. Is a driver for a QEMU-emulated device, including a device model the entrant writes and ships as a QEMU patch (no such model exists upstream), in scope as a Low-level entry? (S5 clarification #3.)
Q3. May an entry include or compile BSD/MIT-licensed or GPL-2.0 driver source from another OS and link it with QNX libraries, and what do the rules' "solely owned" and OSS sentences mean for the third-party code in the repo?
Q4. May the public repo contain files derived from DDK sample source (e.g. ddk-char serial driver, io-hid demo) or startup/BSP source, and may entrants publish QNX measurements and crash findings in QNX-shipped drivers under the non-commercial licence? (S5 clarification #2; clm_s5s0_0021.)
Q5. Is smmuman / libsmmu part of the free QNX Everywhere SDP, and does it work in a plain QEMU guest with emulated VT-d / SMMUv3? (Only for 0_06; it can also be answered by the day-one spike.)

## 5. Tally
PASS: cand_1_03, cand_1_06, cand_1_09, cand_1_10, cand_1_11.
AT-RISK (mitigation given, counts as pass if executed): cand_0_01, 0_02, 0_03, 0_04, 0_05, 0_06, 0_07, 0_08, 1_02, 1_04, 1_05, 1_07, 1_08, 1_13, 1_15.
FAIL: cand_0_09.
Highest at-risk (most likely to flip to fail on a spike or organizer answer): 0_06 (smmuman availability), 0_03 (primary mechanism removed), 0_04 (GPL + shim), 1_08 and 1_15 (read as supervisor / tooling).

## 6. Proposed claims (not written to claims.jsonl, per task scope; lead may register)
- QNX Everywhere programmer's guide: QNX drivers are typically implemented as resource managers running in user space. Source: https://www.qnx.com/developers/docs/qnxeverywhere/com.qnx.doc.qpg/topic/driver_Development.html (search result, 2026-11-24).
- QNX 8.0 customizing-BSP guide: the startup module is the primary module to adapt for a new target; BSP drivers include serial, SPI, I2C, watchdog, RTC etc. Source: https://www.qnx.com/developers/docs/8.0/com.qnx.doc.neutrino.custom_bsp/topic/dev_process.html and BSP 8.0 driver-command pages (search results, 2026-11-24).
- QNX DDK HID architecture: writing a new HID device driver means connecting to io-hid via libhiddi / a devh DLL. Source: https://www.qnx.com/developers/docs/qnxeverywhere/com.qnx.doc.ddk/topic/hid/driver_HID_arch.html (search result, 2026-11-24).
- Caveat on all three: seen via search snippets, not fully fetched pages (the DDK about page fetch was refused by the tool). Status: unchecked.
