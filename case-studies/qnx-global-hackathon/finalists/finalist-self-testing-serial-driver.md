# Level-6 Dossier: Self-testing serial driver (cand_1_10)
QNX Global Hackathon, category Low-level Software. Written 2026-11-24, 21 days before the deadline (Dec 15, 2026, 2:00 PM ET). Not reviewed by a person.

**Summary in plain English**
1. We build a QNX 8.0 serial (16550 UART) driver with the QNX DDK. It tests itself at power-on, all the time while running, and on request.
2. We patch QEMU's 16550 so faults (stuck bits, lost or extra interrupts, corrupted bytes) can be fired from outside the guest, on command, thousands of times.
3. A host script fires 1,000+ faults and prints, for each failure mode, how often the driver caught it, with a 95% interval. It also exports FMEDA-style rows.
4. Today this exists as a model-level campaign plus a patched QEMU running a test guest. **Nothing has run on QNX yet.**

Status printed at the top, as the run's rules require (`contract_acceptance_sessionA.md` A9.5). L2 passed only with the reworded pitch, and only against a thin corpus (no proof of novelty). L3 is conditional: no QNX leg yet. L4 not yet. L5 not yet; team advantage unknown. L6 not run. Team tier is not stated (`hackathon_brief.md` §6), so it is assumed, not confirmed. Short file names refer to the full paths under Sources.

---

## Page 1 — The verdict

### 1. Category of one
**"The only QNX DDK serial driver we found that measures its own built-in tests: 1,000+ faults fired from outside the guest into a patched QEMU 16550, reported as detection coverage per failure mode with 95% intervals. It is for engineers who must back an FMEDA coverage entry with evidence."**
The word "only" rests on a limited search, so the pitch must say "we did not find" [VERIFIED: `stage4_cand_1_10.claims.jsonl` clm_s4_1_10_018; `cand_1_10_L2_unblock.md` §2]. Today the claim holds only for a model and a QEMU test guest [SPIKE].

**Counterfactual.** The nearest entry in this hackathon is Telltale. It injects 200 faults into a display read-back monitor on QNX 8.0 under QEMU and reports 0 missed, with timings in milliseconds. It has no coverage interval, no device-model injector and no DDK driver [VERIFIED: `cand_1_10_L2_unblock.md` §1, clm_s4_1_10_006]. The nearest safety-evidence tool, MKamel7's harness, runs 29 faults against a Python motor-controller model and builds an FMEDA. It has no QNX, no QEMU and no driver [VERIFIED: same file].

### 2. Level verdict, gate by gate
| Gate | Today | Evidence | What the build must prove |
|---|---|---|---|
| L1 Fit and floor | **Passed (paper only)** | `L1_screen_S7.md` (PASS); S13 co-sign in `cand_1_10_stage4.md` §5 | The driver uses the io-char DDK. The QEMU patch and a build script are in the repo with a GPL-2.0 licence. The video shows the BIT reaction on the QNX guest. No DDK sample source is copied. No compliance wording. Organizers answer Q2 and Q4. |
| L2 White space | **Passed only with the reworded pitch.** Nearest distance 3; "vs thin corpus, not proof of novelty" | `cand_1_10_L2_unblock.md`; `distance/cand_1_10.json` | Keep every required rewording (section 19). Read the qshim and TwinBench repos before submitting. |
| L3 Mechanism | **Conditional: proven below QNX only** | Spike log: model campaign of 14 modes × 120; QEMU-level injector demo | The io-char driver runs on QNX 8.0 x86_64 under the patched QEMU. At least 1,000 QMP injections hit that driver. A per-mode table with Clopper-Pearson intervals is produced. A same-seed baseline with BIT off is run. 30 replays give identical output. Hostile inputs (noisy line, bad QMP values) are tested. |
| L4 External | **Not yet (planned)** | Only ASIC-scope literature supports the stake (arXiv 2603.21770, clm_s4_1_10_011) | One outside party or independent data confirms the delta or the stake. "L4 planned, no external confirmation" (`contract_acceptance_sessionA.md` A6.1). |
| L5 Position | **Not yet; team advantage unknown** | Every half of the idea is public (`distance/cand_1_10.json` delta_statement) | Show that cloning costs a rival the timing-correct device model and the seeded dataset built during the event. This is a judgement, not a measurement. |
| L6 Inevitable | **Not yet** | No Deliberation Simulation has run | At least 2 of 3 cold readers repeat the claim, cite the receipt, say why it is the only one, and answer the MKamel7 objection. |

**Level today: L2 (conditional). L3 is partly evidenced, but only at model and QEMU level, not on QNX.** A model campaign in a Linux sandbox is not proof on QNX. An equal-weight pooled coverage is not a certification diagnostic coverage (DC). The tool itself notes: "pooled over equal-weight modes: NOT a failure-rate-weighted DC" [SPIKE: spike log @11:02:47Z].

### 3. Why now / why us
- **Window:** "the free DDK guide lists a Character I/O and UART DDK (page updated 2026-09-24)" [VERIFIED: `cand_1_10_L2_unblock.md` §2 claim _019, §3]. The event runs Nov 2 – Dec 15, 2026 [VERIFIED: `hackathon_brief.md` §1]. The generator's "Serial DDK published Jan 2026" is unchecked and must not be used (`contract_acceptance_sessionA.md` A6.2).
- **Why us:** the brief states no team advantage (`hackathon_brief.md` §6). The advantage the build itself creates [INFERENCE]:
  - a timing-correct, fault-injectable 16550 model;
  - a seeded campaign dataset.

  The spike found that stock QEMU completes a transmit inside the register write. That makes TEMT-stuck faults invisible, and a "TEMT must clear" check would false-alarm [SPIKE: spike log @11:05:26Z]. A late rival has to rediscover this.

### 4. The receipt in one line
[SPIKE] On a register-level 16550 model with stock-QEMU transmit timing, the BIT core flagged **1,418 of 1,680** injected faults (14 modes × 120) within 512 character-times. That is **0.844, 95% CI [0.826, 0.861]**, with 0 alarms in 600 fault-free runs. The BIT-off build flags none. None of this has run on QNX yet.

### 5. Memory token
**"The driver that grades its own report card"** (`s3-bit-fmeda-uart.json` G6). The moment: one QMP command flips a bit inside the virtual UART, and the QNX driver names that bit. The red rows (what it misses) stay on screen.

---

## Body

### 6. Fit to judging, category and bonus
- **Technological Implementation** (decides ties, `hackathon_brief.md` §4). The build uses an io-char DDK driver, InterruptAttachThread, timers and pulses for continuous tests, devctl for on-demand tests, and secpol_resmgr_attach. These match the brief's Low-level playbook. It adds a QEMU patch and statistics. Risk: the playbook rewards "real-time claims backed by measured latency"; we report counts in character-times instead, and say why [INFERENCE].
- **Design.** Three surfaces: the driver log, a `/dev/serN.bit` verdict, and a campaign report (CSV/HTML FMEDA rows). On-screen failure states are the product itself.
- **Potential Impact.**
  - Market: QNX OS for Safety, certified to ISO 26262 ASIL D, IEC 61508 SIL 3 and IEC 62304 Class C [VERIFIED secondary: `hackathon_brief.md` appendix, team report].
  - User: the functional-safety engineer filling an FMEDA.
  - Why QNX: the driver is an isolated user-space process that can restart without taking the OS down [VERIFIED: `hackathon_brief.md` appendix, "How QNX works"].
- **Innovation & AI Creativity.** Avionics-style BIT plus FMEDA-format evidence in a QNX driver, with faults injected from the device side. The product contains no AI, so AI use in the build is disclosed honestly. This criterion is our weakest [INFERENCE].
- **Category.** Char/UART is a listed DDK class, the strongest Stage-One position (`L1_screen_S7.md` §1).
- **Bonus.** Best Use of QNX-specific Technologies, whose text names resource managers, microkernel architecture, real-time services and security policies. A project can win at most one bonus [VERIFIED: `hackathon_brief.md` §3].

### 7. Zero-floor audit
- **QNX 8.0 genuinely used.** The repo must show the project "genuinely builds for or runs on QNX 8.0" [VERIFIED: `hackathon_brief.md` §5]. Plan: qcc build files, an mkqnximage target, and uname/pidin on the guest in the video (`zero_floor_audit_s5.md` Z4). **Not yet done.**
- **DDK.** The free DDK lists Char/UART [VERIFIED: `cand_1_10_L2_unblock.md` claim _019; `stage0_feasibility_facts.md` §A]. Write against public headers. Never commit DDK sample source such as devc-ser8250 (`L1_screen_S7.md` X1).
- **Repo and licence.** Start a new public repo during the event, with an OSI licence GitHub detects. The QEMU patch is GPL-2.0-derived, so it needs its own directory licence and a build script (`L1_screen_S7.md` X2). Keep free access until Jan 29, 2027 (`zero_floor_audit_s5.md` M3).
- **Video.** Under 3 minutes, public on YouTube, showing the project working on QEMU, with no logos and no music [VERIFIED: `hackathon_brief.md` §5; `zero_floor_audit_s5.md` Z7].
- **QEMU.** QEMU is an allowed target (`hackathon_brief.md` §7). Whether a custom QEMU patch is in scope is open: ask Q2 (`L1_screen_S7.md` §4).
- **Instructions.** Name QNX 8.0, QEMU x86_64 and the qcc toolchain [VERIFIED: `hackathon_brief.md` §5].
- **AI disclosure.** The form asks "Which AI tools did you use on the project?" [VERIFIED: `hackathon_brief.md` §5]. This field is not on the primary pages (`zero_floor_audit_s5.md` Z12). The spike code was AI-written: list every tool.
- **Open question: publishing numbers.** Licence v6 treats "performance data, benchmark results" as Confidential Information (`zero_floor_audit_s5.md` Z11). **Ask the organizers in writing** whether coverage tables, and any comparison against a stock driver, may be published. Until they answer, keep stock-driver results out of the public repo (`L1_screen_S7.md` X5).
- **Safety wording.** Always "detection coverage over a declared fault list" and "evidence in the FMEDA format". Never "certified", "compliant" or "ASIL-rated". Entries use the free non-safety SDP [VERIFIED: `hackathon_brief.md` appendix].
- **Provenance.** The spike code was written on 2026-11-24 (inside the window). No benchmark code is reused. Eligibility and the commercial-licence question are for the team to confirm (`zero_floor_audit.md` Z1–Z2).

### 8. Mechanism, kill-shot and spike results
**Mechanism.**
- **Driver (BIT core), modelled in C** [SPIKE: spike log @10:46:36Z]:
  - PBIT at power-on: scratch walking ones and zeros, FIFO bits in IIR, an MCR loopback with six patterns, and a config read-back.
  - CBIT while running: a TX-progress watchdog, an LSR error-rate window, a lost-IRQ age check, a spurious-IRQ storm guard, and a config shadow check.
  - IBIT: run periodically when idle, and on request.
- **Reactions:** fall back to polling, inhibit TX, or restart itself (`s3-bit-fmeda-uart.json` G2). HAM is deprecated in QNX 8.0 (replaced by QPLMS), so the "notify HAM" step must change [VERIFIED: `stage0_feasibility_facts.md` §A].
- **Injector:** a patched `hw/char/serial.c` with 12 run-time fault knobs and 2 counters, set through QMP `qom-set` [SPIKE: spike log @11:05:47Z]. Gotcha: `DEFINE_PROP` properties are rejected after realize, so the knobs are QOM pointer properties (@11:05:26Z).

**Kill-shot.**
- Remove QNX, and the portable BIT core (it has "No QNX headers") plus the QEMU injector would still work on Linux.
- What stays QNX-only is the integration: io-char DDK, devctl IBIT, InterruptAttachThread, secpol, and a driver process that restarts without taking the OS down. This is a judgement, not a measurement (`contract_acceptance_sessionA.md` A5.5).
- So that integration must be real and visible. Otherwise a screener reads "host tooling with a stub driver" (`L1_screen_S7.md` X4).
- Remove the BIT, and the same seeds give zero detections.

**QEMU level** (real QEMU 11.1.91, master commit 2bfbe39, x86_64; a real-mode probe guest, **not QNX**) [SPIKE: spike log @10:56:22Z]:
- 9 of 10 injected faults changed what the guest reads. Examples: LSR 0x60→0x40, SCR 0xA5→0xAD, loopback 0x55→0x45, IIR 0xC1→0x01. Every fault healed when cleared.
- TEMT stuck-at-1 changed nothing, because stock QEMU's transmit is synchronous.
- Three hostile QMP values were rejected cleanly.
- Repeatability: in one 10-run repeat, 6 runs gave identical hashes and 4 crashed on a QMP socket race (fixed later). The second repeat had not finished when the budget stopped the run (@11:08:49Z).
- IRQ faults were never run at QEMU level.

**Model level** (C core against a register-level 16550 model, stock-QEMU TX profile, n = 120 per mode) [SPIKE: spike log @11:02:47Z]:

| Mode | Caught ≤512 / 120 | Coverage [95% CP] | Latency p50/p95 (char-times) | BIT-off run failed |
|---|---|---|---|---|
| M01 tx_stall | 120 | 1.0 [0.970, 1.0] | 29/52 | 100% |
| M02 thre_stuck0 | 120 | 1.0 [0.970, 1.0] | 43/62 | 100% |
| M03 temt_stuck1 | **0** | 0.0 [0.0, 0.030] | — | 0% |
| M04 dr_stuck1 | 120 | 1.0 [0.970, 1.0] | 1/9 | 100% |
| M05 lsr_err_stuck1 | 120 | 1.0 [0.970, 1.0] | 72/112 | 0% |
| M06 irq_drop | **46** | 0.383 [0.296, 0.477] | 344/1438 | 36.7% |
| M07 irq_storm | 120 | 1.0 [0.970, 1.0] | 11/20 | 0% |
| M08 irq_dup | 120 | 1.0 [0.970, 1.0] | 19/47 | 0% |
| M09 loopback_broken | 105 | 0.875 [0.802, 0.928] | 3/726 | 0% |
| M10 scratch_stuck | 120 | 1.0 [0.970, 1.0] | 9/59 | 0% |
| M11 rx_data_corrupt | 100 | 0.833 [0.754, 0.895] | 99/857 | 100% |
| M12 tx_data_corrupt | 103 | 0.858 [0.783, 0.915] | 10/1088 | 100% |
| M13 iir_fifo_bits_stuck0 | 120 | 1.0 [0.970, 1.0] | 1/6 | 0% |
| M14 cfg_register_flip | 104 | 0.867 [0.793, 0.922] | 18/58 | 8.3% |
| Fault-free control | 0 alarms / 600 | [0.0, 0.006] | — | — |
| **Pooled (equal weight)** | **1,418 / 1,680** | **0.844 [0.826, 0.861]** | | |

**How to read the log's columns.**
- "stockfail" is the share of same-seed runs in which the BIT-off core failed functionally (TX/RX mismatch or a hung drain).
- "bitund" counts runs in which the BIT-on core failed and did not flag it in time: 20 for M11 and 17 for M12.
- "man" is coverage counted only over runs where the BIT-off core failed.
- The baseline is the same core with BIT off, which detects nothing by construction. It is **not** QNX's own devc-ser8250 driver.

**Derived figures.**
- With silicon-like TX timing the pooled figure is 1,540/1,680 = 0.917 [0.902, 0.929]. That profile replayed 30 times with an identical hash; the QEMU-timing table above ran once in the log [SPIKE: @11:06:48Z].
- Of the 654 injections where the BIT-off core failed, BIT caught 594 in time: 0.908 [0.884, 0.929] [INFERENCE: recomputed from the "man" column].
- M14 split by register: MCR 11/21 missed, IER 5/13, LCR 0/23, divisor 0/63 [SPIKE: @11:03:49Z].
- Hostile noisy line: a fault-free UART with 30% byte errors was flagged in 17/300 runs, and at 60% in 298/300. BIT cannot tell a very noisy line from a device fault [SPIKE: @11:02:39Z].

**Not yet run on QNX:** everything. No spike result JSON was written. Only `demo.py` and `qmp.py` exist locally; the patch, model and `verify.sh` exist only in the sandbox and the log.

### 9. Receipt stack
1. **Live demo** [PLANNED]: the QNX driver detects QMP-injected faults on the patched QEMU.
2. **Benchmark vs baseline** [SPIKE today, PLANNED on QNX]: the per-mode table against the same-seed BIT-off build. A devc-ser8250 column is added only if the licence question is answered yes.
3. **External receipt** [PLANNED]: published seeds plus `verify.sh` let a third party re-run and get identical counts. No outside reviewer has been found yet.
4. **Disclosed limit:** this is detection coverage over our own fault list, inside an emulator. DC and failure rates stay FMEDA inputs. There are no millisecond claims. IRQ-drop coverage is 0.38 in the model.

### 10. Live ablation
Toggle: `bit=off` (build flag or devctl), with the same seed and the same fault.
- Expected from the model for tx_stall [SPIKE]: BIT-on flags all 120 runs (p50 29 character-times). BIT-off flags none, and TX fails in 120/120.
- For rx_data_corrupt, corrupted bytes reach the client silently with BIT off.
- Control: 0/600 fault-free alarms.

### 11. Distance report
| Neighbour | Link | Gene match | Distance | Delta |
|---|---|---|---|---|
| Telltale (this hackathon) | https://devpost.com/software/telltale-islt6u | G5, G8 same; G1, G3, G6 adjacent | 3 | Display read-back, not a DDK driver; ms timings; no CI/FMEDA |
| qshim (this hackathon) | https://github.com/Class-now/qshim | G5, G8 same; G1, G2, G7 adjacent | 3 | Sits in front of an unmodified driver; tagline only |
| TwinBench (this hackathon) | https://github.com/Wertyk/twinbench | G5, G8 same; G1, G2, G4 adjacent | 3 | Modelled sensors; PASS/FAIL 16/21 (self-reported) |
| qnx-ctucanfd (this hackathon) | https://github.com/NikhilGogu/qnx-ctucanfd | G2 at most adjacent | ≤3 | Fault injection built into the driver (`make FI=1`), not a QEMU model patch |
| MKamel7 harness | https://github.com/MKamel7/fault-injection-harness | G1, G2, G3, G6, G8 adjacent | 2 | Python model; 29/24/5; FMEDA; "campaign cannot produce a DC number" |
| FIES | https://github.com/ahoeller/fies | G1, G2, G4 adjacent | 1 | QEMU fault injection for self-tests; CPU/RAM/register faults only |
| nandhukp FMEDA calculator | https://github.com/nandhukp/FMEDA-Calculator---Diagnostic-Coverage | G1 same | 1 | Consumes validated DC; injects nothing |
| bitflippers_ecu (QNX India 2026) | corpus genome, no URL | G8 same | 2 | Built-in injector plus timings, called "table stakes" |

Sources: `distance/cand_1_10.json`; `cand_1_10_L2_unblock.md` §1, §4. **Delta:** the new part is the combination on a QNX driver. Each half is public [VERIFIED: `distance/cand_1_10.json`]. BitVaSim stays unchecked and must not be cited.

### 12. Backwards build plan (QEMU only)
Estimate only; assumes a team of 3 at tier T3, not confirmed (`contract_acceptance_sessionA.md` A5.4). Roles: a builder (driver), a prover (patch, campaign, statistics), a narrator (README, video, questions to organizers).

| Days | Block | Exit test |
|---|---|---|
| Dec 15 | Buffer only | Already submitted |
| Dec 13–14 | Devpost text, AI disclosure, rules re-fetched, repo public | Submitted Dec 14 |
| Dec 11–12 | Video, fallback recording, file map, MKamel7 concession | Video under 2:55 |
| Dec 8–10 | Full QNX campaign of 1,680+ injections, 30 replay hashes, ablation, hostile tests, FMEDA CSV | Table v1.0 |
| Dec 4–7 | CBIT, IBIT via devctl, `/dev/serN.bit`, reactions, secpol, side channel, 200-injection pilot | Pilot table |
| Dec 1–3 | Patch v2: delayed TX so TEMT is observable; IRQ faults run at QEMU level | M03 detectable |
| **Nov 27–30** | **PBIT in an io-char driver on a second 16550 (COM2); first QMP fault detected on QNX** | **Top risk retired** |
| Nov 24–26 | SDP install; mkqnximage x86_64 boots on the patched binary; check which UART the image binds (claim _019); find io-char headers; send Q2, Q4 and the publishing question | Boot log |

COM2 avoids breaking the console, which runs on the first serial port (`hackathon_brief.md` appendix) [INFERENCE]. **Kill rule:** if no io-char driver can drive a 16550 on QNX by Nov 30, stop. The entry would fail Stage One.

### 13. Not-Build list
- No certification, SPFM/PMHF or compliance claim.
- No FIT-rate modelling.
- No real hardware.
- No wall-clock latency claims.
- No HAM dependency.
- No second device class.
- No GUI beyond a terminal and a static HTML report.
- No aarch64/PL011 port.
- No copied DDK sample source.
- No public findings about QNX-shipped drivers without written permission.
- No upstreaming of the QEMU patch.
- No AI feature added for show.

(Based on `s3-bit-fmeda-uart.json` G8 and `L1_screen_S7.md`.)

### 14. Demo script (2:50)
- **0:00–0:20** QNX 8.0 shell in QEMU (`uname`). Run `faultctl inject lsr.thre_stuck0`. The driver logs "CBIT FAIL: THRE stuck → TX inhibit", and the finished per-mode table appears.
- **0:20–0:45** One sentence. A diagram shows the injector inside QEMU, outside the guest.
- **0:45–1:25** The hard part, run for real:
  - an IRQ storm, after which the driver switches to polling and the shell still responds;
  - broken loopback, caught by PBIT at restart;
  - RX corruption, caught by `cat /dev/ser2.bit` (IBIT).
- **1:25–1:55** Live ablation: same seed with BIT off. Bad bytes reach the client and nothing is flagged.
- **1:55–2:30** The campaign, in a time-lapse labelled as such. The table fills; the residual rows are named; the FMEDA CSV shows a DC column labelled "input".
- **2:30–2:50** What QEMU cannot prove: detection coverage is not DC; counts are given in character-times. Then the file map.
- **Disclosed fallback:** a recording of the same commands, stamped with its date and labelled as recorded.

### 15. Champion kit (20 seconds)
"It's a QNX DDK serial driver that tests itself the way avionics boxes do: at power-on, continuously, and on demand. They patched QEMU's 16550 so faults come from outside the guest. They fired over a thousand and printed coverage per failure mode with confidence intervals, including the modes it misses. That's real DDK work for Tech, and the FMEDA evidence safety teams need for Impact. And they never say 'certified'."

### 16. Kill-Shot Q&A
1. **"A campaign can't produce DC."** Agreed. That exact sentence is MKamel7's, and it is correct [VERIFIED: clm_s4_1_10_004]. We measure detection coverage over a declared fault list. DC and failure rates stay FMEDA inputs. Open tools already separate estimated DC from validated DC (clm_s4_1_10_005).
2. **"QEMU faults aren't silicon."** True, and our list of what QEMU cannot prove (`s3-bit-fmeda-uart.json` qemu_cannot_prove) says so. Detection is logical and counted in character-times. We even found where QEMU's timing differs from hardware (TEMT) [SPIKE].
3. **"Isn't this Telltale or TwinBench?"** The distance is 3. Ours puts the injector in the device model, a BIT structure in a DDK driver, and a per-mode table with intervals. Telltale reports milliseconds with no intervals [VERIFIED: `cand_1_10_L2_unblock.md` §1].
4. **"Compared to what?"** The same seeds with BIT off flag nothing, and that build failed silently in 100% of tx_stall, thre_stuck0, dr_stuck1 and data-corruption runs [SPIKE]. A comparison against the stock driver waits for the licence answer.
5. **"Why QNX and not Linux?"** The BIT logic is portable. What is QNX's own is the safe state: a user-space driver that restarts itself without taking the OS down, gated by secpol and inspected through devctl. That is a judgement, not a measurement.

Analogy for novelty: the built-in test of an avionics line-replaceable unit, applied to one UART.

### 17. Stakes
- **Market.** QNX runs in 275M+ vehicles (QNX's claim) and sells QNX OS for Safety [VERIFIED secondary: `hackathon_brief.md` §2 and appendix]. The ASIL D target is SPFM ≥ 99% [VERIFIED secondary, two repos: clm_s4_1_10_015; the ISO 26262-5 standard itself was not read].
- **Who loses.** In published FMEDA practice, DC is typically assigned from tables or expert judgement (arXiv 2603.21770, ASIC scope). **We have no source on how QNX integrators handle driver-level DC** (claim _012 failed).
- **Stakes receipt:** none obtained. [PLANNED] Ask one functional-safety practitioner for permission to quote a public review.

### 18. Hedges and uncontrollables
- **Eliminated:** hardware risk, millisecond attacks.
- **Reduced:** Stage-One risk (a listed DDK class); the UART-binding risk (day-one check); the licence question (written question to the organizers).
- **Cannot control:**
  - judges who prefer happy-path demos (the generator flagged this as a deliberate bet);
  - judges who score from the video alone;
  - organizer answers to Q2 and Q4;
  - a live field (Telltale, qshim, TwinBench);
  - AI-generated ideas, a contamination flag the hunter raised (`distance/cand_1_10.json`).

### 19. Evidence Auditor conditions still open
- Use the reworded hero line: "per-failure-mode detection coverage measured over a declared fault list, with Clopper-Pearson intervals, exported as validated-coverage evidence into an FMEDA table whose failure rates and DC claims remain inputs". Concede MKamel7's point in the README.
- Delete G1's "driver DC is ad hoc", or reword it to the arXiv/ASIC version.
- G4: say qnx-ctucanfd and TwinBench already pair drivers with fault injection.
- G5: use the 2026-09-24 DDK guide, not "Jan 2026".
- Keep "1,000+" and "stock-driver baseline" in future tense until they run on QNX.
- Do not cite BitVaSim or claim _002. Fetch a primary source for ASIL D. Run the 16550-binding check (claim _019). Re-read qshim and TwinBench.
- L1 conditions: X1 (no DDK sample source), X2 (GPL patch plus build script), X3 (no logos), BIT reaction shown on the guest, no compliance claims. (`cand_1_10_L2_unblock.md` §3, §5; `cand_1_10_stage4.md` §5–6; `L1_screen_S7.md`.)

---

## Sources
Root: `C:\Users\LOUJAN B\Workspace\grandmaster\`. WS = `client\runs\sesn_01URhNys9ke1LgALWYmxs9hZ\workspace\workspace\`.
- `hackathon_brief.md` = `inputs\qnx-global-hackathon\hackathon_brief.md`
- [Build specification](../../../docs/spec/build-file.md) (Parts 1.3, 1.4); `skills\dossier-template\SKILL.md`; `rubrics\level6-dossier.md`
- `s3-bit-fmeda-uart.json` = WS`candidates\gen1\S3\s3-bit-fmeda-uart.json` (the source of cand_1_10, per the spike log @10:39:26Z: `source_genome`). WS`candidates\gen1\S4\fmeda-measured-dc.json` became the absorbed variant cand_1_14.
- `distance/cand_1_10.json` = WS`candidates\distance\cand_1_10.json`
- `cand_1_10_stage4.md`, `cand_1_10_L2_unblock.md`, `L1_screen_S7.md` = WS`candidates\audit\`
- `stage4_cand_1_10.claims.jsonl` = WS`corpus\staging\stage4_cand_1_10.claims.jsonl`
- WS`candidates\spikes\cand_1_10\qemu_demo\demo.py`, `qmp.py`
- `contract_acceptance_sessionA.md` = WS`state\contract_acceptance_sessionA.md`
- `stage0_feasibility_facts.md`, `zero_floor_audit.md`, `zero_floor_audit_s5.md` = `inputs\qnx-global-hackathon\prior-run-1\state\`
- Spike log = `client\runs\sesn_01URhNys9ke1LgALWYmxs9hZ\threads\sthr_01Cjk74r9RVPEHWsYutx1FKi.jsonl` (timestamps are `processed_at` values of tool calls)
- URLs: https://qnx.devpost.com/rules ; https://devpost.com/software/telltale-islt6u ; https://dev.to/edycutjong/a-heartbeat-cant-tell-you-the-speedometer-is-lying-reading-the-glass-back-on-qnx-80-1gbd ; https://github.com/Class-now/qshim ; https://github.com/Wertyk/twinbench ; https://github.com/NikhilGogu/qnx-ctucanfd ; https://github.com/MKamel7/fault-injection-harness ; https://github.com/ahoeller/fies ; https://github.com/nandhukp/FMEDA-Calculator---Diagnostic-Coverage ; https://arxiv.org/html/2603.21770 ; https://github.com/qemu/qemu/blob/master/hw/char/serial.c
