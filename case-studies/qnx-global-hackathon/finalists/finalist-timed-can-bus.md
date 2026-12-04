# Timed CAN bus: a QNX 8.0 CAN driver checked against the CAN response-time bound on QEMU (finalist cand_1_03)

QEMU's CAN controllers send every frame instantly, so a CAN driver that queues frames in the wrong order looks perfect in emulation.
We give QEMU's SJA1000 model a bus clock: frames take bit-times, compete in arbitration, and can be aborted while pending.
On that bus a QNX 8.0 CAN-DDK driver runs in two modes, first-in-first-out (FIFO) and priority-ordered with abort-and-swap (Tindell's 2020 fix).
Every measured response is checked against the published bound (Davis, Burns, Bril, Lukkien 2007). Today this works in a Linux-sandbox model and in patched QEMU, not yet on QNX.

Labels: [VERIFIED: file/URL]; [SPIKE: ev.N] = measured in the Stage-5 Linux sandbox, event N (0-based line) of the spike log `sthr_012ugMLfbkG9y5UwEczw3b1s.jsonl`, not yet on QNX; [PLANNED]; [INFERENCE]. Team tier: T3, assumed, not confirmed (`hackathon_brief.md` §6 gives none; build file Part 1.2 default).

## Page 1 — The verdict

### 1. Category of one
Target claim, true only after the build [PLANNED]: **"The only QNX 8.0 CAN driver whose every message is measured against the CAN response-time bound on a QEMU bus that models arbitration in virtual time, for driver authors who have no CAN bench."**

Required qualifier, used everywhere: "Not in QEMU as far as we found: a timed, arbitrated virtual CAN bus exists for Renode (IFS_vHIL PR #178, 2026-10); the QEMU 6.2 CTU model has no bus timing per the ctucanfd README; QEMU master's SJA1000 model (can_sja1000.c, fetched 2026-11-24) transmits synchronously inside the CMR write with no timer, no arbitration and no abort command." [VERIFIED: `cand_1_03_L2_unblock.md` §3]

Counterfactual: the nearest entry in this hackathon, NikhilGogu/qnx-ctucanfd, tests transmit *order* on QEMU's untimed bus and states "any timing is QEMU timing". IFS_vHIL times the bus, but on Renode with STM32 firmware, with no QNX driver and no analytic bound. Tindell shows the fix on real boards with an analyzer. [VERIFIED: `cand_1_03_L2_unblock.md` §1–2]

### 2. Level verdict: L2 today (conditional on the reworded pitch)

| Gate | Status today | Evidence | What the build must prove |
|---|---|---|---|
| L1 Fit and floor | Passed on paper | `L1_screen_S7.md` (PASS: CAN DDK is a listed class); S13 co-sign with a flag, `cand_1_03_stage4.md` §5 | The CAN DDK (libcan) can drive a PCI, port-I/O SJA1000 (kvaser_pci). This feasibility check is still open. The repo must genuinely build and run on QNX 8.0 (Stage One). |
| L2 White space | Passed, conditional on rewording. Basis: "vs thin corpus, not proof of novelty" | `cand_1_03_L2_unblock.md` (final PASS, nearest distance 4); `distance/cand_1_03.json` | Every §19 rewording appears in the README, the description and the video. |
| L3 Mechanism | **Not passed (conditional).** Evidence is model-level and QEMU-device-level only | Spike log ev.93, 98, 231, 246 | On a QNX 8.0 guest running on patched QEMU: at least 30 seeded runs per discipline with bit-identical reruns; FIFO exceeds the bound; priority+abort stays inside a bound that includes driver latency; one hostile input fails gracefully. |
| L4 External | Not yet: "L4 planned, no external confirmation" of our measurement. The stake has outside support (Tindell, Zephyr verified) | `cand_1_03_L2_unblock.md` §2; `contract_acceptance_sessionA.md` A6.1 | One independent check (§9, item 3). |
| L5 Position | Not yet. Team advantage unknown | `contract_acceptance_sessionA.md` A6.5 | A judgement (not a measurement) that rivals cannot clone driver + campaign + sound bound by Dec 15. Weak today (§18). |
| L6 Inevitable | Not yet | Deliberation Simulation not run | At least 2 of 3 cold readers, given page 1 and §14, repeat the claim, cite a receipt, say why it is the only one and answer the hardest question. |

### 3. Why now / why us
**Dated window.** The free QNX Everywhere DDK guide lists a CAN DDK (page updated 2026-09-24). On 2026-10-07 an emulator team merged timed CAN arbitration for Renode (IFS_vHIL PR #178). QEMU master, fetched 2026-11-24, still has none. [VERIFIED: `cand_1_03_L2_unblock.md` claims _009, _002, _012; these are the dated facts that `contract_acceptance_sessionA.md` A6.2 allows.] So QEMU, the target the rules sanction ("including QEMU", `hackathon_brief.md` §7), cannot show CAN priority inversion today, while the idea is current elsewhere.

**Why us.** The brief states no team advantage. The build creates three: (a) a compiling, tested 172-line QEMU patch already exists [SPIKE: ev.236]; (b) a seeded, hash-printed campaign anyone can rerun [SPIKE: ev.246]; (c) a measured driver-latency term that the textbook bound misses (§8). Only (c) is hard to copy [INFERENCE].

### 4. The receipt in one line
Same seed, same timed bus, one driver switch: FIFO put the brake frame over its bound in 53 of 60 runs, priority+abort in 0 of 60 [SPIKE: ev.246, model-level; the build must reproduce this on QNX].

### 5. Memory token
**"The brake frame stuck behind eight radio frames."** FIFO worst brake response 5,820 µs against a 640 µs bound (9.1×); priority+abort 538 µs [SPIKE: ev.93]. Eight worst-case 8-byte frames take 8 × 135 bits × 2 µs = 2.16 ms, more than the brake's 2 ms deadline (derived from the Davis formula, not measured).

## Body

### 6. Fit to judging criteria, category and bonus
- **Technological Implementation.** A libcan driver on QNX 8.0 plus a QEMU device-model patch with tests. The brief names "real-time claims backed by measured latency and jitter" as strong evidence [VERIFIED: `hackathon_brief.md` appendix, criteria table].
- **Design.** One script builds patched QEMU and the QNX image, runs the campaign and draws one plot; the README has a file:function map (rule M5, `zero_floor_audit_s5.md`) [PLANNED].
- **Potential Impact.** Automotive CAN. QNX software is in 275 million+ vehicles (Counterpoint estimate, Dec 2025) [VERIFIED: `hackathon_brief.md` appendix]. The problem is published: "urgent frames to be delayed arbitrarily" (Zephyr #26541) [VERIFIED: `cand_1_03_L2_unblock.md`]. Why QNX: the bound only holds if the driver's own latency is small and bounded [INFERENCE].
- **Innovation & AI Creativity.** The brief lists "real domain knowledge (CAN, ...)" as a strength. The novelty is integration (QEMU timing + QNX libcan + bound check), not the driver idea [VERIFIED: `cand_1_03_L2_unblock.md` §3]. AI is not part of the product; disclose AI-tool use honestly.
- **Category.** The CAN DDK is one of seven free-DDK classes [VERIFIED: `stage0_feasibility_facts.md` §A, clm_s5s0_0027].
- **Bonus: Best Use of QNX-specific Technologies.** Expose the driver as a resource manager under /dev, with a devctl() switch for the transmit discipline, InterruptAttachThread(), secpol_resmgr_attach() and explicit thread priorities [PLANNED; all are listed in the brief's Low-level playbook]. Odds are moderate, because message passing is used but is not the backbone [INFERENCE].

### 7. Zero-floor audit
| Rule | How the plan complies |
|---|---|
| Genuinely builds for or runs on QNX 8.0 (rules §4, Stage One) | qcc build against public headers; mkqnximage --type=qemu image; the video shows `uname`/`pidin` and the driver process on the guest [PLANNED; rule VERIFIED: `hackathon_brief.md` §5]. |
| Built with the DDK | libcan driver; a README "Category fit" paragraph. Do not copy the Pi-4-specific can-mcp2515 sample (clm_s5s0_0042), and keep SDK/DDK source out of the repo (X1) [VERIFIED: `L1_screen_S7.md`]. |
| New public repo, open-source licence | Create the repo in the submission window with an OSI licence shown in About. The QEMU patch directory carries GPL-2.0 with its own licence file; the build script fetches QEMU at the pinned base 2bfbe39 and applies the patch (X2) [VERIFIED: `L1_screen_S7.md`; base SPIKE: ev.245]. |
| Video under 3 minutes | Public YouTube, QEMU footage, no logos or music (X3, Z7) [VERIFIED: `zero_floor_audit_s5.md`]. |
| QEMU allowed | "any target hardware QNX supports, including QEMU" [VERIFIED: `hackathon_brief.md` §7]. |
| AI-tool disclosure | Required free-text form field. List the tools honestly. Not on the primary rule pages (Z12) [VERIFIED: `zero_floor_audit_s5.md`]. |
| Free reproducibility until Jan 29, 2027; English only | Free tools only; the README notes the free myQNX account (M3, M4) [VERIFIED: `zero_floor_audit_s5.md`]. |
| **Publishing benchmark numbers: OPEN** | Licence v6 treats "performance data, benchmark results" as BlackBerry Confidential Information unless public (Z11, clm_s5s0_0021) [VERIFIED: `zero_floor_audit_s5.md`]. Our numbers are QEMU bus-time measurements of our own driver, but **ask the organizers in writing on Day 1** (`L1_screen_S7.md` Q4) and paste the answer into the README. Also ask Q2: is a shipped QEMU device-model patch in scope? |
| Provenance | All code is new in the window. The spike ran 2026-11-24 inside the window [VERIFIED: log ev.1]. No rival or benchmark code is reused. |

### 8. Mechanism, kill-shot, spike results
**Mechanism.**
1. QEMU patch: a `bit-time-ns` property on can-bus. A transmit request leaves the SJA1000 TX buffer pending. An arbiter in can_core picks the lowest ID at each arbitration point in virtual time. Delivery and TX-complete happen at end of frame, followed by a 3-bit intermission. CMR 0x02 aborts a pending frame (not one already on the wire). `bit-time-ns=0` keeps the old behaviour [SPIKE: ev.245].
2. QNX libcan driver for kvaser_pci (vendor 0x10e8, device 0x8406, I/O-space BARs [VERIFIED: `cand_1_03_L2_unblock.md`]). Transmit discipline is FIFO or a priority queue with single-buffer abort-and-swap, Tindell's published design [PLANNED].
3. Davis 2007 response-time calculator, extended with driver-latency terms [calculator SPIKE; driver terms PLANNED].

**Kill-shot.** Remove QNX, and the QEMU patch and bound check still work with any guest, because the bus is OS-agnostic [INFERENCE; the spike recorded no kill_shot field]. What remains QNX-specific is the driver under test and the claim that its latency fits inside the bound. That claim is the core of the entry and it is unmeasured. Remove the timed bus and the experiment disappears: on stock QEMU the TX buffer is never pending, so there is nothing to abort [VERIFIED: `cand_1_03_L2_unblock.md`, "Design consequence"].

**Spike results, model-level.** The message set is synthetic: 34 messages, 3 nodes, 500 kbit/s, utilisation 0.605 at worst-case stuffing; brake ID 0x010 has a 5 ms period and a 2 ms deadline. It is **not** the published SAE benchmark, which the sandbox could not obtain [SPIKE: ev.72, ev.93].

| Run set | n | Brake over bound | Any ID over bound (95% Wilson CI) | Brake over 2 ms deadline | Bit-identical reruns |
|---|---|---|---|---|---|
| FIFO, worst-case stuffing, zero-latency driver | 60 | 53 | 55 [0.8193, 0.9639] | 38 | 60/60 |
| Priority+abort, same | 60 | 0 | 0 [0, 0.0602] | 0 | 60/60 |
| FIFO, CRC-exact stuffing | 30 | 20 | 21 [0.5212, 0.8334] | 12 | 30/30 |
| Priority+abort, CRC-exact stuffing | 30 | 0 | 0 [0, 0.1135] | 0 | 30/30 |

run.py output sha256 16eee8de… [SPIKE: ev.246].

**Driver-latency sweep** (priority+abort, 30 seeds each) [SPIKE: ev.98]. Runs over the textbook bound, by swap/ISR latency: 0/0 µs gave 0 runs; 40/60 µs gave 9; 200/0 µs gave 18; 200/200 µs gave 28. A heuristic driver-aware bound cut these to 0, 0, 0 and 2. **"0 of 60" holds only for a zero-latency driver.** The real QNX driver needs a bound with driver terms, and the spike's heuristic is not yet sound.

**Hostile inputs** [SPIKE: ev.93]. A duplicate CAN ID is rejected. An overload set (utilisation 1.685) makes the calculator return "unschedulable" for 29 IDs instead of looping.

**QEMU level** [SPIKE: ev.231, 236, 246]. The patch against QEMU master 2bfbe39 (11.1.91) touches 4 files, adds 172 lines and compiles. The test put four kvaser_pci controllers on one bus under `-accel qtest` (no guest OS). All 9 directed checks pass: legacy path unchanged; an 8-byte frame arrives after 132 bit-times; arbitration order; abort of a pending frame; abort on the wire ignored; abort-and-swap order 0x300→0x050→0x400; a request made during intermission wins the next arbitration. 40 of 40 seeded schedules match a Python mirror bit-exactly over 463 frames (sha256 92e5e575…). The negative control (`bit-time-ns=0`) mismatches, as expected.
Limits: the same agent wrote the patch and the mirror, so this is a self-consistency check, not independent proof. Also: PeliCAN mode only; one pending frame per controller; worst-case stuffing only; no ACK or error frames; pending frames not saved in vmstate; checkpatch reports 6 errors and 7 warnings; guest-driven determinism needs -icount, which is unverified [SPIKE: ev.245].

**Not yet run on QNX:** booting a QNX guest on patched QEMU, -icount, the libcan driver, driver latency, and the campaign. The spike artifacts (patch, cansim.py, run.py, qtest_can.py, verify.sh) are not in the local export, which holds only `spikes/cand_1_10/`. No spike-result JSON was written before the budget stop [VERIFIED: folder listing; ev.247 `budget_reached`]. Rebuild them from the log.

### 9. Receipt stack
1. **Live demo.** A QNX 8.0 guest on patched QEMU with three sender nodes and an observer. The driver is switched from FIFO to priority+abort, and each ID's worst response is plotted against the bound [PLANNED].
2. **Benchmark vs baseline.** At least 60 seeded QNX runs per discipline, with Wilson CIs, a bit-identical rerun count and a sha256 of all traces. Baselines: the FIFO driver and stock QEMU (`bit-time-ns=0`) [PLANNED; the shape is in §8].
3. **External receipt.** Tindell's real-board demonstration of the same inversion and fix, and Zephyr #26541 [VERIFIED: `cand_1_03_L2_unblock.md`]. These support the stake, not our numbers. Planned: post the patch as an RFC to qemu-devel and record any reply; ask a QNX Discord user to rerun verify.sh and report the hash.
4. **One disclosed limit, stated after the strengths.** QEMU virtual time is not silicon time. We claim bus-time response and ordering, not hardware latency.

### 10. Live ablation
- **Toggle 1 (the core).** A driver devctl `txq=fifo|prio` (name planned), with the same seed and schedule. Expected: under FIFO the brake frame exceeds its bound in most runs (spike: 53/60); under priority+abort no run exceeds a driver-aware bound [SPIKE expectation; QNX PLANNED].
- **Toggle 2 (why the patch matters).** `bit-time-ns=0`. Expected: both disciplines look identical, because transmission is instant and nothing is ever pending [INFERENCE from the verified synchronous TX path; measure it].

### 11. Distance report (nearest distance 4, kill threshold 5; "vs thin corpus")
| Neighbour | Distance (hunter/auditor) | Gene-wise delta |
|---|---|---|
| IFS_vHIL VhilCanBus, https://github.com/isc-fs/IFS_vHIL/pull/178 | 2 / 3 | Same idea (timed, arbitrated, deterministic bus with cancel), but on Renode/STM32 FDCAN. No QNX driver, no analytic bound. G1–G4 and G8 adjacent. |
| Tindell 2020, https://kentindell.github.io/2020/06/29/can-priority-inversion/ ; Zephyr #26541 | 3 / 3 | Same stake (G1) and the same driver fix, shown on real boards. Missing: a deterministic emulated timeline, a bound check and QNX. |
| NikhilGogu/qnx-ctucanfd (current entry), https://github.com/NikhilGogu/qnx-ctucanfd | 3 / **4** | Same event, DDK and QEMU device family (G5, G7). Its TX-order test with a negative control "breaks order 996 times in 1000 frames", but it has no bus time and no bound. puranikyashaswin/qnx-ctucanfd is a fork: one codebase. |
| CANopy (current entry), https://github.com/Mizzen-Studios/canopy-qnx | 3 / 3 | Same event and device family; its mechanism is supervised restart. Details unchecked (claim _008). |
| Davis et al., Real-Time Systems 35:239–272 (2007); reference found in https://arxiv.org/html/1302.1306 | 1 / 1 | Our part 3 is this textbook analysis. We add nothing to the analysis itself. |
| Stevie1704/sil #153, https://github.com/Stevie1704/sil/issues/153 | 0 / 0 | A timed-CAN FMU, planned only. Shows that the step is obvious. |

Sources: `distance/cand_1_03.json`, `cand_1_03_L2_unblock.md` §4. Not searched: the qemu-devel archive and out-of-tree forks.

### 12. Backwards build plan (estimate, assumption: team of 3, tier T3)
Roles: Builder = QNX driver; Prover = QEMU patch, calculator, campaign, receipts; Narrator = README, video, champion kit, organizer questions.

| When (ET) | Block |
|---|---|
| Tue Dec 15, until 14:00 | No new work. Diff the rules, check links and licence. The entry was already submitted by Mon Dec 14, 18:00. |
| Dec 13–14 | Final video under 3 minutes; Devpost form (category; QNX 8.0, QEMU and toolchain named; AI tools); repo frozen. |
| Dec 10–12 | Final campaign: at least 60 seeds × 2 disciplines, plus the stock-QEMU ablation. Hashes, plot, recorded fallback run, README file map. |
| Dec 6–9 | Measure driver latency on the guest, add it to the calculator, rerun the sweep until 0 violations or publish the remainder. Hostile inputs: overload, duplicate ID, abort too late. External receipts. |
| Dec 2–5 | Priority queue + abort-and-swap; resource manager with the devctl switch; seeded traffic generator; first 30-seed QNX campaign. |
| **Nov 24–Dec 1 (first third: top risk retired)** | **Nov 24 (6 h):** send organizer questions Q2/Q4; get the licence and install the SDP; rebuild the patch and scripts from the log; rebuild patched QEMU and rerun qtest (expect sha256 92e5e575…). **Nov 25 (8 h):** mkqnximage x86_64 boots; can it use a custom QEMU binary (unknown); four kvaser_pci devices on a timed can-bus; pci-server lists 10e8:8406; boot under -icount (unknown). **Nov 26–27 (16 h):** minimal libcan driver: I/O BAR, PeliCAN mode, TX and RX of one frame, TX-complete interrupt via InterruptAttachThread. **Nov 28–29 (16 h):** FIFO driver + radio burst gives the first QNX-level inversion. **Nov 30–Dec 1 (16 h):** 30 seeded runs under -icount; are they bit-identical? **Go/no-go: Dec 1, 18:00.** |

Fallbacks: if -icount fails, drop the bit-identical claim and report distributions with CIs. If libcan cannot drive a PCI port-I/O device, ask on Discord. As a last resort, write a resmgr driver backed by the S7 "Category fit" argument (this weakens L1).

### 13. Not-Build list
- CAN FD; BasicCAN timing; ACK, error frames, TEC/REC and bus-off; per-payload stuffing in QEMU; vmstate for pending frames.
- Multi-guest setups over can-host-socketcan; an upstream merge before Dec 15; physical hardware; dashboards beyond one plot; AI features without a job; ISO 26262 claims.
- Claims we must not make: SAE-benchmark claims (unless the table is obtained); "no public patch exists"; "nobody can catch it in emulation"; "two rival CAN entries"; any claim about whether an SJA1000 QNX driver already exists.
- Bonus codelab: only after Dec 12, and only if the campaign is done.

### 14. Demo script (under 3 minutes)
- **0:00–0:20 Result.** The plot of brake-frame worst response, with the FIFO bar above the bound line and the priority bar below it, captioned with the counts *measured on QNX*. "Same QEMU bus, same seed, one driver switch."
- **0:20–0:40 Why.** The three-line synchronous TX path in QEMU master: "on this bus the bug cannot appear."
- **0:40–1:35 Hard part, uncut terminal capture.** Start patched QEMU with `bit-time-ns=2000`; on the QNX guest run `uname -a` and `pidin` to show the driver; run seed 7 under FIFO (brake over its bound); devctl to priority (under the bound); show the abort-and-swap counter.
- **1:35–2:00 Ablation 2.** With `bit-time-ns=0`, both modes look perfect.
- **2:00–2:30 Proof.** The 60-seed table with CIs, the sha256 matching on rerun, and the bound with its driver terms.
- **2:30–2:50 Credit and limit.** Tindell's fix; IFS_vHIL for Renode; QEMU time is not silicon time.
- **2:50–2:58** The claim line.

Disclosed fallback: a run labelled "recorded run, seed 7, <date>". Never show spike numbers as QNX numbers.

### 15. Champion kit (20 seconds)
"QEMU sends CAN frames instantly, so a QNX CAN driver that queues in the wrong order looks fine in emulation. This team gave QEMU's SJA1000 a bus clock, ran their QNX libcan driver on it, and checked every message against the published CAN response-time bound: FIFO broke it in *k* of 60 runs, priority-with-abort in none. That covers Technological Implementation with measured latency and Impact on automotive CAN. The fix is Tindell's; making it measurable on QEMU is new."

### 16. Kill-Shot Q&A
1. **"Isn't this Tindell's fix plus IFS_vHIL's bus?"** Yes for the parts, and we credit both [VERIFIED: `cand_1_03_L2_unblock.md`]. What is new: QEMU (QNX's documented emulator), a QNX libcan driver, and a check of every run against a bound with driver terms. Nearest distance is 4, under the kill threshold of 5. Analogy: Tindell filmed the bug on a bench with a CAN analyzer; we put the bench and the analyzer inside QEMU, so the bug reproduces on every seed.
2. **"Compared to what?"** The same seed and bus with the FIFO driver, plus stock QEMU. Model-level result: 53/60 vs 0/60 [SPIKE: ev.246]. QNX numbers [PLANNED].
3. **"May you publish QNX benchmark numbers?"** Licence v6 treats benchmark results as Confidential Information unless public [VERIFIED: `zero_floor_audit_s5.md` Z11]. We ask the organizers in writing on Day 1. If the answer is no, we publish the method and hashes, not the numbers [PLANNED].
4. **"QEMU time isn't real time, and the message set is synthetic."** Bus time comes from `bit-time-ns` on QEMU's virtual clock and does not depend on host speed [SPIKE: ev.231]. We claim ordering and bound compliance, not silicon latency. The synthetic set will be published; the SAE set was not obtained [SPIKE: ev.72].
5. **"Is QNX decoration? Wouldn't Linux do the same?"** The bus patch is OS-agnostic. The QNX work is the driver: priority transmit, abort-and-swap, interrupt threads, real-time priorities. Its latency is the term that broke the textbook bound in 18 of 30 runs at 200 µs swap latency [SPIKE: ev.98]. A bounded-latency RTOS driver is what makes the bound hold [INFERENCE].

### 17. Stakes
- **Driver authors who test on QEMU.** A FIFO driver passes every emulated test, and the inversion shows up only on a bench or in a car. Evidence: Zephyr's CAN drivers delayed "urgent frames ... arbitrarily", and IFS_vHIL's firmware tests showed "a full TX FIFO drops heartbeats uncounted" [VERIFIED: `cand_1_03_L2_unblock.md`].
- **Size.** QNX Everywhere passed 30,000 free licences by Nov 2026, and QNX is in 275 million+ vehicles [VERIFIED: `hackathon_brief.md` appendix].
- **In the model.** The brake frame missed its 2 ms deadline in 38 of 60 FIFO runs [SPIKE: ev.93].
- **Stakes receipt** from a real, consenting CAN driver author: [PLANNED], not obtained.

### 18. Hedges and uncontrollables
- **Eliminated:** a wording kill (we adopt the auditor's text); a DDK-class doubt (CAN is listed).
- **Reduced:** the -icount risk (fallback above); bound soundness (driver latency is measured, and any remainder is disclosed); licence risk (written question on Day 1).
- **Strongest dissent:** the hard host-side piece was quick to clone. The agent went from "Write the patch" (10:48 UTC) to 40/40 seeded passes (11:04 UTC) [SPIKE: ev.121, ev.231]. The driver fix is also public. L5 is therefore weak, and the defensible core is the QNX driver plus a sound driver-aware bound.
- **Uncontrollable:** judges who favour real hardware (past winners: "real hardware, real-time features used on purpose", `hackathon_brief.md` appendix); rival CAN entries adding timing; scoring from the video alone or by automated analysis (`zero_floor_audit_s5.md` M9); the organizers' answers.

### 19. Evidence Auditor conditions still to meet
From `cand_1_03_L2_unblock.md` §3 and §5, `cand_1_03_stage4.md` §6 and `contract_acceptance_sessionA.md`:
1. Use the G1 qualifier quoted in §1. Say "master has no bus timing", never "no public patch exists".
2. Remove "two communities that rarely meet". Position: "first on QEMU + QNX libcan, with a response-time-bound check".
3. Present Tindell 2020 as the source of the abort-and-swap design.
4. Say "the free QNX Everywhere DDK guide lists a CAN DDK (page updated 2026-09-24)", not a January-2026 window.
5. Say "one hackathon CAN FD driver codebase (and a fork)".
6. Label the 135-bit and ~4 ms figures "derived from the Davis formula, not measured".
7. Cite the Davis journal paper, not the arXiv link.
8. Stay silent on whether an SJA1000 QNX driver exists (claim _008 unchecked).
9. Close the open L1 check: does the CAN DDK accept a PCI-attached controller?
10. Label spike levels (A5.2), print verify.sh hashes (A5.3), mark L3 "conditional" with its day-one checks (A5.4), print "L4 planned, no external confirmation" (A6.1) and "team advantage unknown" (A6.5).

## Sources
Files (base `C:\Users\LOUJAN B\Workspace\grandmaster\`):
- `inputs\qnx-global-hackathon\hackathon_brief.md`
- [Build specification](../../../docs/spec/build-file.md) (Parts 1.2–1.4)
- `skills\dossier-template\SKILL.md`
- `rubrics\level6-dossier.md`
- `client\runs\sesn_01URhNys9ke1LgALWYmxs9hZ\workspace\workspace\candidates\distance\cand_1_03.json`
- `...\candidates\audit\cand_1_03_stage4.md`
- `...\candidates\audit\cand_1_03_L2_unblock.md`
- `...\candidates\audit\L1_screen_S7.md`
- `...\corpus\staging\stage4_cand_1_03.claims.jsonl`
- `...\workspace\workspace\state\contract_acceptance_sessionA.md`
- `client\runs\sesn_01URhNys9ke1LgALWYmxs9hZ\threads\sthr_012ugMLfbkG9y5UwEczw3b1s.jsonl` (spike log)
- `inputs\qnx-global-hackathon\prior-run-1\state\stage0_feasibility_facts.md`
- `...\prior-run-1\state\zero_floor_audit.md`
- `...\prior-run-1\state\zero_floor_audit_s5.md`

URLs, as recorded in those files (not re-fetched for this dossier): https://qnx.devpost.com/ ; https://qnx.devpost.com/rules ; https://github.com/isc-fs/IFS_vHIL/pull/178 ; https://kentindell.github.io/2020/06/29/can-priority-inversion/ ; https://github.com/zephyrproject-rtos/zephyr/issues/26541 ; https://github.com/NikhilGogu/qnx-ctucanfd ; https://github.com/puranikyashaswin/qnx-ctucanfd ; https://github.com/Mizzen-Studios/canopy-qnx ; https://github.com/Stevie1704/sil/issues/153 ; https://arxiv.org/html/1302.1306 ; https://gitlab.com/qemu-project/qemu.git ; https://gitlab.com/qnx/projects/drivers/can-mcp2515 ; https://www.newswire.com/news/qnx-embedded-technology-now-powering-more-than-275-million-vehicles-on-the-road ; https://www.newswire.com/news/qnx-launches-global-developer-hackathon-with-50-000-in-prizes-to-accelerate ; https://discord.gg/Jj4EkkrFTT
