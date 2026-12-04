# Hardened virtio-input driver for QNX 8.0: the device lies, the driver reads once

A keyboard and mouse driver for QNX 8.0 on QEMU, built on the free HID DDK. It reads input events from QEMU's virtio-input device and passes them to io-hid.
The driver is written on the assumption that the device may lie. A hostile vhost-user device feeds it wrong lengths, flipped indices and floods of events, and a QEMU TCG plugin watches the unmodified QNX binary to catch any read of shared ring memory that happens twice.
A naive build of the same driver is the baseline: the plugin flags it, and it crashes while the rest of QNX keeps running.
Today the plugin works only at QEMU level, on a synthetic bare-metal guest. No QNX driver has been written yet.

Citations in brackets use the short names listed under Sources.

## Page 1 — The verdict

### 1. Category of one
**Public pitch (the wording the Evidence Auditor requires):** "A virtio-input guest driver for QNX 8.0 on QEMU, built on the free HID DDK (libhiddi client of io-hid), shipped with a hostile vhost-user device and a TCG plugin that checks the driver never double-fetches ring memory." [AUDL2 §3]. Never say "first", "QNX has no virtio-input" or "devh-virtio.so" [AUDL2 §3; L2J].

**Internal category sentence (scoped to the evidence):** the only entry found in this hackathon's field scan that ships a QNX DDK driver together with a hostile-device test and a measured double-fetch check on the shipped binary. "Only" refers to a one-pass, search-based scan with no virtio-input, HID or double-fetch entry in it, and absence is not proof [VERIFIED as scoped: AUDL2 §2, clm_s4_1_06_017]. Keep "only" out of public material.

**Counterfactual.** Without the hardening, a driver that reads a device-written length twice can be steered past its buffer. In the spike's synthetic readers, a naive handler let the device overrun the buffer in 53 to 100 of 160 invocations per handler shape, and the hardened handlers in 0 [SPIKE: LOG]. The same threat against an RTOS virtio-input driver is already a public bug report: RT-Thread #11327 says `virtio_input_isr()` trusts the device-written used-ring id and len [VERIFIED: AUDL2 §2, clm_s4_1_06_012].

### 2. Level verdict (Tier: not stated in the brief [BRIEF §6]. Inferred T3, because the build needs a virtio transport, io-hid integration and a QEMU plugin [INFERENCE].)

| Gate | Status today | Evidence | What the build must prove |
|---|---|---|---|
| L1 Fit and Floor | **Pass** (S7, co-signed by S13) | L1S cand_1_06 "best DDK fit of the 21"; AUD4 L1 co-sign | That io-hid accepts a non-USB device through libhiddi (feasibility, not eligibility [AUD4]); no DDK sample source copied without provenance (X1) [L1S] |
| L2 White space | **Conditional pass** | AUDL2 ("PASS, conditional on the reworded pitch"); nearest DMARacer at distance 2; contingency 3 if kodebooth/qnx-virtio already holds a virtio-input driver; no saturation hit; "pass vs a thin corpus" | Use the reworded pitch everywhere; list kodebooth/qnx-virtio `src/` and re-read Toile's README before Dec 15 [AUDL2 §5] |
| L3 Demonstrated mechanism | **Not yet** | The plugin spike passed, but at QEMU level on a synthetic bare-metal guest with author-written readers [LOG] | The same plugin flagging the naive build and clearing the hardened build of the **real QNX driver**, under a hostile backend, on QNX 8.0 in QEMU |
| L4 External validation | **Not yet** | None | Someone outside the team runs verify.sh on the QNX build, or an independent tool agrees [PLANNED] |
| L5 Non-replicable | **Not yet** | Every ingredient exists publicly [DIST delta]; the team states no advantage [BRIEF §6]; one agent wrote the plugin spike in about 18 minutes (10:39–10:57Z) [LOG] | A working QNX virtio-input driver on the HID DDK, plus plugin support for QNX processes (CR3 filter, ring physical address, handler symbols) |
| L6 Inevitable choice | **Not yet** | No Deliberation Simulation run | At least 2 of 3 cold readers repeat the claim, cite a receipt, say why it is the only one and answer the hardest question [LADDER §1.4] |

**Level reached today: L2, conditional.** L1 passes. L2 passes only with the reworded pitch. L3 has QEMU-level evidence for the checker only.

### 3. Why now, and why us
**Window:** DMARacer (ACM CCS 2025) defined three shared-memory invariants for drivers and found "817 problematic memory accesses and 344 vulnerable operations" in Linux drivers. Those are Linux numbers [VERIFIED: AUDL2 §2, clm_s4_1_06_001]. NQC2 (RAPIDO 2024, arXiv 2026-01) showed coverage tracing from a QEMU plugin that "does not require target-software instrumentation" [VERIFIED: clm_s4_1_06_019]. The QNX DDKs arrived in QNX Everywhere in Jan 2026 (team report, a secondary source) [BRIEF appendix "Key dates"]. In the team report's category playbook, judges look for a driver "robust under errors" (secondary source) [BRIEF appendix "Low-level Software"].
**Advantage:** the team has none on record. What exists is a working plugin, a seeded harness and a verify.sh that prints seeds and a sha256 of the output [SPIKE: LOG].

### 4. The receipt in one line
At QEMU level, in 40 seeds run twice each, the plugin flagged 800 of 800 double-fetching handler invocations and 0 of 480 snapshot-once invocations, and every seed gave byte-identical output [SPIKE: LOG, clm_s10_1_06_002, _007].

### 5. Memory token
**"The device lies, the driver reads once."** On screen: the plugin prints "ring[3].len read twice", the naive driver dies, and the QNX shell keeps answering [GEN G6].

## Body

### 6. Fit to the judging criteria, the category and the bonus
- **Technological Implementation:** a virtio 1.x PCI transport with eventq and statusq in user space, a libhiddi client registered with io-hid, a hostile vhost-user backend and a plugin [GEN G2, G8; AUDL2 §3] [PLANNED]. The rules require that the project "genuinely builds for or runs on QNX 8.0" [VERIFIED: BRIEF §5].
- **Design:** one command runs the attack matrix and writes a report (seed, mutation, flagged bytes, crash or clean) [GEN G7] [PLANNED].
- **Potential Impact:** mixed-criticality vehicles, where a cluster or safety domain takes input from a less-trusted domain through virtio-input, lose integrity if a buggy or compromised device can crash the input path [GEN G1]. QNX's market is "more than 275 million vehicles", medical devices and factory floors [VERIFIED: BRIEF §2]. Why QNX: the driver is a user-space process, so a crash is a contained event, not a panic [GEN G4] (to be shown on QNX).
- **Innovation & AI Creativity:** the weak line. Hostile-virtio-device testing of guest drivers is established (VIA, Intel TDX guest hardening) [VERIFIED in part: clm_s4_1_06_011]. The contribution is the QNX driver plus the combination [DIST delta]. There is no AI in the product, so AI-tool use must be disclosed honestly [BRIEF §5].
- **Category (DDK).** HID is one of the seven free DDK classes [VERIFIED: FEAS §A, clm_s4_1_06_020]. The DDK page describes a HID driver as an io-hid client through libhiddi, with QNX's hid-input-demo as the reference [VERIFIED: AUDL2 §2 _020]. The PCI transport underneath has no DDK class (inferred: no PCI DDK in the free guide) [FEAS §A]. Keep the libhiddi client as the named DDK deliverable.
- **Bonus:** Best Use of QNX-specific Technologies ($3,500) names microkernel architecture, resource managers and security policies [VERIFIED: BRIEF §3]. The build shows crash containment, and minimal abilities through secpol as a stretch goal [GEN G7]. A project may win only one bonus [BRIEF §3].

### 7. Zero-floor audit
| Rule | Plan |
|---|---|
| Genuinely builds for/runs on QNX 8.0 (Z4) | qcc build; `mkqnximage --type=qemu --arch=x86_64` [FEAS §A]; `uname`, `pidin` and typed keys reaching io-hid on video |
| DDK requirement (Z5) | HID DDK (libhiddi client); S7 pass [L1S]. Feasibility: io-hid with a non-USB device [AUD4] |
| New public repo with a licence (Z3, Z6) | No SDK/DDK/BSP source committed; if hid-input-demo patterns are reused, record provenance (X1) [L1S]. The plugin and adversary are host tooling (X4) that runs beside the unmodified guest, with no QEMU fork [L1S; AUD4] |
| Third-party code | Forking rust-vmm vhost-device-input or reusing kodebooth/qnx-virtio's MIT transport needs the organizers' answer to Q3 (third-party code and "solely owned") [L1S §4] |
| Video under 3 minutes, public on YouTube, no logos or music (Z7) | QEMU screen capture only [BRIEF §5] |
| QEMU allowed | "on any target hardware QNX supports, including QEMU" [VERIFIED: BRIEF §7] |
| Attack targets | Only team-written drivers; no findings published about QNX-shipped drivers (judges are QNX staff; Confidential Information risk; X5 for the sibling cand_1_15) [L1S] |
| Publishing numbers | The non-commercial licence treats "performance data, benchmark results" as Confidential (clm_s5s0_0021, unchecked) [S5CLM]. Our numbers are counts from our own driver, but ask the organizers (L1S Q4) first |
| AI disclosure, eligibility (Z1, Z2, Z12) | List the tools, including the agent-written spike code; the team confirms eligibility [BRIEF §5; ZFA] |

### 8. Mechanism, kill shot, spike results
**Mechanism (planned):** (1) a QNX driver on the HID DDK that maps the virtio-input PCI device, copies each used-ring entry and event buffer **once** into private memory, validates it, then reports keys and pointer moves to io-hid. (2) A vhost-user backend that lies: wrong used.len, out-of-range descriptor ids, index changes between reads, event floods [GEN G2]. (3) A TCG plugin that keys guest reads by physical address and flags any ring byte read twice inside one handler with no intervening driver store [LOG]. (4) A naive build of the same driver as the control.

**Kill-shot statement:** "If the QNX-specific part is removed, what remains is a generic DMARacer-style double-fetch checker as a QEMU TCG plugin that works on any x86 guest, plus a hostile vhost-user input device: the plugin does not depend on QNX at all." QNX contributes the target and the process-filtering problem [SPIKE: LOG kill_shot]. So the driver must be the product and the plugin its proof. Built the other way round, the entry reads as tooling (S7's warning for sibling cand_1_15) [L1S].

**Spike results** [SPIKE: LOG]. QEMU master 11.1.91 (git 2bfbe39), x86_64-softmmu, TCG, a real plugin (df_plugin.c), a synthetic multiboot guest, 2026-11-24. 9 handler shapes × 40 seeds × 4 slots = 160 invocations per shape. Each seed was run twice.
| What was measured | Result | Interval |
|---|---|---|
| 5 naive shapes (plain, u32-then-u8 partial re-read, `rep movsl` copy, second read through a virtual alias, device write by real edu DMA) | flagged 800/800 | Wilson 95% [0.995, 1.0] |
| 3 snapshot-once hardened shapes | flagged 0/480 | [0, 0.0079] |
| Hardened reader that legitimately re-polls the index field | flagged 160/160 under the strict rule; 0/160 once the index field is declared exempt | [0, 0.023] with the exemption |
| The original pitch's rule ("no intervening device write") | detects only 451/800 of naive reads, because the attack *is* the device write | [0.529, 0.598] |
| DMA writes seen by the plugin | 0 CPU-visible device stores in 160 DMA runs; value change still visible in 114/160 | [0.638, 0.777] |
| Virtual-address keying on the alias reader | 0/160 detected; physical keying 160/160 | — |
| Buffer overrun actually exploited | naive 53–100 per shape (of 160); hardened 0 | — |
| Determinism | 0 of 40 seeds differed between runs; results.json sha256 43b22971…c14c | — |

**Conditions the spike found:** zero false positives requires per-driver annotation of index fields. Keying must use physical addresses, so the plugin needs system mode and TCG, not KVM. Handler boundaries came from ELF symbols and an x86 RET heuristic. The plugin API changed between QEMU releases, so the QEMU version must be pinned [clm_s10_1_06_003–008]. A bug in the spike's own plugin first produced 29/160 false positives on a hardened reader [LOG hostile_input]. The readers were written by the spike author, so 100% and 0% describe 9 synthetic shapes, not real drivers.
**Existence checks:** QEMU master has virtio-keyboard-pci, virtio-mouse-pci and virtio-input-host-pci (`-device help` on a running build), and `vhost-user-input-pci` exists in source (hw/virtio/vhost-user-input-pci.c:17). The rust-vmm vhost-device-input README says it is "tested with QEMU's vhost-user-input-pci", but its cargo build was not run [SPIKE: clm_s10_1_06_009, _010].
**Not yet run on QNX:** a QNX x86_64 guest under TCG seeing virtio-input (expect 1af4:1052); io-hid accepting a libhiddi client for a non-USB device; the plugin following a QNX user process (CR3 filter, ASLR, ring physical address from the driver); handler symbols in a QNX binary; a hostile vhost-user backend [LOG day_one_checks].

### 9. Receipt stack
1. **Live demo:** on QNX in QEMU, typed keys reach io-hid; under attack, the naive build is flagged and crashes, and the hardened build stays clean [PLANNED].
2. **Benchmark against baseline:** N seeds × M mutation kinds, naive vs hardened, with flagged-byte counts and Wilson intervals, plus verify.sh with seeds and sha256 [PLANNED; the QEMU-level values are in §8].
3. **External receipt:** the plugin's verdicts are deterministic per seed, so a stranger can re-run verify.sh and get the same hash [SPIKE determinism]. An outside runner is still to be found [PLANNED].
4. **One disclosed limit, stated last:** under x86 TSO, QEMU hides missing memory barriers; there is no IOMMU and no KVM; index fields need annotation; and with an out-of-process backend, crash timing is a rate, while only the plugin's flags are deterministic [GEN qemu_cannot; LOG] [INFERENCE for the last point].

### 10. Live ablation
Toggle `SNAPSHOT=off`: the same driver source, compiled to read ring fields in place. The same seeds and the same hostile backend. Expected, from the spike: **off** is flagged on every invocation and overruns in a large share of runs; **on** is flagged 0 times with 0 overruns [SPIKE, synthetic]. The values must be re-measured on QNX. Second toggle: remove the index-field exemption, and the legitimate poller is flagged 160/160. This shows the audience the annotation honestly [SPIKE].

### 11. Distance report
Gene codes from DIST and AUDL2 §4 (S = same, A = adjacent; distance = same + 0.5 × adjacent):
| Neighbour | Link | Distance | Gene-wise delta |
|---|---|---|---|
| DMARacer (CCS 2025) | https://download.vusec.net/papers/dmaracer_ccs25.pdf | 2 | G1, G2, G3, G5 A. Same invariants, Linux only, LLVM instrumentation, no driver |
| kodebooth/qnx-virtio | https://github.com/kodebooth/qnx-virtio | 2 (3 if `src/` holds virtio-input) | QNX 8 virtio transport and a GPIO sample; `src/` never inspected |
| **Toile (this hackathon)** | https://github.com/GaiaSG94/toile | 2 | virtio-gpu on QNX 8.0; virtio-input sits in its 3-month "C" tier with an empty `guest/input/` [VERIFIED: _006] |
| **Patchbay (this hackathon)** | https://github.com/Marc-Dvci/Patchbay | 2 | DDK virtio I2C/SPI with a simulated back end; no adversary |
| **resfuzz (this hackathon)** | https://github.com/itulo/resfuzz | 2 | Fuzzes resmgr messages from the client side, not the device side |
| virtio-villain | https://github.com/phip1611/virtio-villain | 1 | Same malformed-virtqueue idea, roles reversed |
| VIA + Intel TDX hardening | https://intel.github.io/ccc-linux-guest-hardening-docs/tdx-guest-hardening.html | 1 | Hostile virtio device against Linux drivers |
| RT-Thread #11327 | https://github.com/RT-Thread/rt-thread/issues/11327 | 1 | The same threat against an RTOS virtio-input driver, reported, not fixed |
| QNX QAVF (SDP 7.1) | https://www.qnx.com/developers/articles/rel_6937_0.html | — (not coded) | QNX's commercial hypervisor shares input via a host-side virtio-input vdev [VERIFIED: _005] |

**Siblings.** cand_1_15 (logical-time hostile-device harness) and cand_0_06 sit in the same cluster at "G2/G3 adjacent only". cand_0_07's trace-equivalence layer, whose best target is this driver, is the recorded Stage-8 crossover [FIN].

### 12. Backwards build plan (QEMU only; roles: builder = driver, prover = plugin + adversary + harness, narrator = README + video)
- **Dec 15 (before 14:00 ET):** final check; no edits are possible after the deadline [BRIEF §5].
- **Dec 13–14:** submit early; three cold readers review page 1 and the video.
- **Dec 11–12:** record the video with labelled fallback takes; publish on YouTube.
- **Dec 9–10:** README (category fit, file map, provenance, AI disclosure, limits), licence, verify.sh against the QNX guest.
- **Dec 6–8:** attack matrix: naive vs hardened builds, N seeds; containment shot (naive driver dies, `pidin` shows io-hid and the shell alive).
- **Dec 3–5:** plugin on the QNX guest: CR3 filter, the driver prints its ring physical address, handler symbols, index exemptions.
- **Nov 30–Dec 2:** hostile backend: fork vhost-device-input (QEMU built with vhost-user) or a minimal own backend; lying used.len, bad ids, index flips, floods.
- **Nov 26–29 (top risk retired by day 6 of 21):** virtio-pci transport + eventq; libhiddi registration; keys typed in the QEMU window reach an io-hid consumer.
- **Nov 25:** install the SDP; boot the x86_64 image with `-device virtio-keyboard-pci`; `pci-tool -v` shows 1af4:1052; build hid-input-demo; **decide own transport vs the MIT library today**; send Q1–Q4 in writing; create the public repo.
- **Nov 24 (today):** adopt the rewording; list kodebooth `src/`; re-read Toile.

### 13. Not-Build list
No virtio-gpu or Screen work, no multitouch, no USB or hardware HID, no virtio-mmio/Arm port, no IOMMU, no KVM, no live migration [GEN G8]. Also: no claims about DMARacer invariants 2 and 3 unless they are implemented (the spike tested invariant 1 only); no CBMC proof (stretch goal, cut); no attacks on QNX-shipped drivers; no exploit development; no Linux comparison run; no "first" [LOG; L1S; AUDL2].

### 14. Demo script (2:50)
- **0:00–0:25** Cold open: the naive build under the hostile backend. The plugin prints "double fetch: used.ring[3].len @pc", the driver dies with SIGSEGV, and `pidin` in the QNX shell shows io-hid still running. Caption: "QEMU, TCG".
- **0:25–1:05** The hardened build under the full matrix: counters show flagged 0, crashes 0, malformed events dropped K.
- **1:05–1:35** Ablation live: SNAPSHOT=off, flagged; on, clean. The diff is shown (copy once, then validate).
- **1:35–2:05** Typing in the QEMU window produces key and pointer events through io-hid. The driver is real.
- **2:05–2:30** verify.sh re-run: same seeds, same sha256.
- **2:30–2:50** File map; disclosed limits (TSO, no IOMMU or KVM, annotated index fields); repo URL.
- **Fallback:** a labelled, timestamped recorded take of the same commands.

### 15. Champion kit (20 seconds)
"It's a keyboard-and-mouse driver for QNX on QEMU, built on the HID DDK, that assumes the device might lie. We attack it with a hostile device and a QEMU plugin that catches every double read of shared memory. The naive build is flagged and crashes, and QNX keeps running. The hardened build stays clean, and the run is reproducible. That's robust under errors, and the microkernel doing its job." Until the QNX run exists, the numbers are QEMU-level and synthetic.

### 16. Kill-shot Q&A
1. **"Isn't this DMARacer or VIA, ported?"** The method, yes: we cite both [DIST]. The new part is a working QNX driver on the free HID DDK, hardened, plus a check that runs on the unmodified QNX binary instead of a recompiled kernel [clm_s4_1_06_002].
2. **"The plugin knows nothing about QNX."** Correct [LOG kill_shot]. The plugin is the proof, the driver is the product, and QNX's user-space driver model is what makes the crash survivable on screen.
3. **"Doesn't QNX already have virtio-input?"** io-hid 8.0 documents only devh-usb.so and devh-ps2ser.so. QNX's commercial QAVF shares input through a host-side virtio-input vdev (SDP 7.1). We did not find a QNX 8.0 guest driver for QEMU's virtio-input, and we make no "first" claim [AUDL2 §3].
4. **"Zero false positives, really?"** Only on 9 synthetic shapes and only with the index field annotated. Without the annotation, a legitimate poller is flagged 160/160. We show that toggle in the demo [SPIKE].
5. **"QEMU hides real hardware races."** Agreed: TSO hides missing barriers, and there is no IOMMU or real timing [GEN qemu_cannot]. Our claim is about reads of device-writable memory, which the plugin sees exactly.

### 17. Stakes
The person who loses is the integrator of a mixed-criticality vehicle or hypervisor system whose safety domain takes input through virtio. The OEM loses if a compromised guest can crash or corrupt that input path [GEN G1]. The bug class is real in RTOS virtio-input code: RT-Thread #11327, opened 2026-04-13, and maintainers there call virtio experimental [VERIFIED: AUDL2 §2]. No cost figure is claimed. **Real practitioner story: none obtained.** [PLANNED]: ask on the QNX Discord (https://discord.gg/Jj4EkkrFTT). Nothing will be fabricated.

### 18. Hedges and uncontrollables
- **Eliminated:** "first", "QNX ships none", "devh-virtio.so"; the wrong "intervening device write" rule; hardware dependency.
- **Reduced:** the tooling read (driver first in the README and the video); the non-USB io-hid risk (decided Nov 26 with hid-input-demo); plugin churn (pin QEMU).
- **Cannot control:** Toile pulling virtio-input into its deliverable; what kodebooth `src/` contains; how judges weigh a QNX-agnostic plugin; organizer reply times; judges scoring only from the video [BRIEF §4].
- **Strongest dissent:** "Risk that judges see the plugin as decoration around a QNX driver: real, because the plugin itself is QNX-agnostic" [LOG demo_ware_risk]. It is overruled only if the driver works on QNX by Nov 29 and leads the video.

### 19. Evidence Auditor conditions still open
1. Use the required one-liner (§1). No "first", no "QNX has no virtio-input", no "no one has applied DMARacer/NQC2 to a microkernel" [AUDL2 §3].
2. Say "HID driver registered with io-hid through libhiddi", not "devh-virtio.so DLL" [AUDL2 §3].
3. Call DMARacer's numbers Linux numbers [AUDL2 §3].
4. Drop the second clause of clm_s4_1_06_014 (cputlb slow path) [L2J].
5. List kodebooth/qnx-virtio `src/` and re-read Toile before the deadline [AUDL2 §5].
6. Replace "without an intervening device write" with "same byte read twice in one handler, no intervening driver store" [SPIKE clm_s10_1_06_004].
7. Label the 800/800 and 0/480 results QEMU-level, synthetic, 9 shapes, and keep them out of present-tense claims about the QNX driver [LOG].
8. Run the vhost-device-input build before relying on it [clm_s10_1_06_010].

## Sources
All paths are under `C:\Users\LOUJAN B\Workspace\grandmaster\`. SESS = `client\runs\sesn_01URhNys9ke1LgALWYmxs9hZ\`; RUN = `SESS\workspace\workspace\`.
- BRIEF: `inputs\qnx-global-hackathon\hackathon_brief.md` (§2–7, plus the appendix sections "Key dates" and "Low-level Software")
- LADDER: [build specification](../../../docs/spec/build-file.md) §1.3–1.4; template `skills\dossier-template\SKILL.md`; rubric `rubrics\level6-dossier.md`
- GEN: genome `devh-virtio-hostile` (S2 generator, written as `/workspace/candidates/gen1/S2/devh-virtio-hostile.json`), recorded in `SESS\threads\sthr_01Hs2dnPezAwXcaZQCkHRass.jsonl` (the file is not in the local snapshot)
- FIN: `state/finalists.md` and the reworded pitch, as written by the lead and recorded in `SESS\events.jsonl` (2026-11-24T10:26Z and 10:36Z)
- DIST: `RUN\candidates\distance\cand_1_06.json`
- AUD4: `RUN\candidates\audit\cand_1_06_stage4.md`; AUDL2: `RUN\candidates\audit\cand_1_06_L2_unblock.md`; L2J: `RUN\candidates\audit\L2_unblock.json`; L1S: `RUN\candidates\audit\L1_screen_S7.md`
- CLM: `RUN\corpus\staging\stage4_cand_1_06.claims.jsonl`
- FEAS: `inputs\qnx-global-hackathon\prior-run-1\state\stage0_feasibility_facts.md`; ZFA: `...\prior-run-1\state\zero_floor_audit.md`; S5CLM: `...\prior-run-1\corpus\staging\stage0_s5.claims.jsonl`
- LOG: `SESS\threads\sthr_01ASnaz1WnLbKJdmz7Sh17kF.jsonl` (spike brief, code, outputs, the result JSON with kill_shot, hostile_input, day_one_checks and demo_ware_risk, and claims clm_s10_1_06_001–011, all as recorded in the log; the sandbox files are not in the local snapshot)
- URLs, as recorded in the evidence files and not re-fetched: https://qnx.devpost.com/rules, https://download.vusec.net/papers/dmaracer_ccs25.pdf, https://arxiv.org/pdf/2601.02238, https://github.com/kodebooth/qnx-virtio, https://github.com/GaiaSG94/toile, https://github.com/Marc-Dvci/Patchbay, https://github.com/itulo/resfuzz, https://github.com/phip1611/virtio-villain, https://intel.github.io/ccc-linux-guest-hardening-docs/tdx-guest-hardening.html, https://github.com/RT-Thread/rt-thread/issues/11327, https://www.qnx.com/developers/articles/rel_6937_0.html, https://www.qnx.com/developers/docs/8.0/com.qnx.doc.neutrino.utilities/topic/i/io-hid.html, https://www.qnx.com/developers/docs/qnxeverywhere/com.qnx.doc.ddk/topic/hid/driver_HID_arch.html, https://github.com/rust-vmm/vhost-device/blob/main/vhost-device-input/README.md, https://github.com/qemu/qemu/blob/master/docs/devel/tcg-plugins.rst, https://arxiv.org/pdf/1711.01254, https://discord.gg/Jj4EkkrFTT
