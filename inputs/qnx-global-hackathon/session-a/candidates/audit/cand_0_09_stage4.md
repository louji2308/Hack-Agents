# S13 Stage-4 audit: cand_0_09 Silicon-truth latency observatory

Seat S13 (Evidence Auditor), 2026-11-24. Order followed (A4S.2): record + genome read first, own queries run before anything else.
Tool limit: no web_search; web_fetch refused every URL not already shown to this seat. All checks are against the local corpus.

## 1. Report status
No distance report and no claims file exist: /workspace/candidates/distance/cand_0_09.json and /workspace/corpus/staging/stage4_cand_0_09.claims.jsonl are both missing (glob over /workspace for *cand_0_09* finds only the candidate record and genome). Cause: S7 graded L1 = fail, so under A4.1 the candidate skipped S6. L2 recommendation: BLOCKED (no hunter report; nothing to audit; unaudited is never a pass).

## 2. My own queries (5, local corpus, for the record)
1. grep field_scan.md for latency|jitter|PREEMPT|cyclictest|logic analy|worst-case|ipcbench|IRQ|interrupt -> a dense timing cluster: jitterscope (QNX vs Linux, same source), ipcbench ("whether your emulator is lying to you"), Deadline CI, PulseGuard RT, qnx-top, DeadlineLens, KEV Doctor, rtcollector, ChronoQNX, PulseGuard, QNX-Pulse, rt-arm (QNX vs Linux under CPU load, 1 kHz arm, QEMU), rt-probe, relais.
2. Read incumbents/osadl-qa-farm.md -> OSADL cyclictest histograms at 1 us on real racks (the candidate's bar); S5 notes cyclictest measures timer wakeup, not pin-to-client; on QEMU a credible report calibrates the host-jitter floor and claims no microsecond bound.
3. grep field_scan.md for external-instrument terms (logic analyzer, oscilloscope, pin-to, GPIO timestamp, hardware timestamp) and for MsgDeliverEvent/IST wording -> no entry uses an external instrument or compares IST delivery paths. (Absence in a one-pass scan only.)
4. Read saturation_map.json: top-5 cluster S1 "Timing, deadline, kernel-trace and IPC-wait analysers and latency profilers" (32 members, includes ipcbench, jitterscope, rt-arm, ChronoQNX, Deadline CI). Example genes: G2 "QEMU timing harness (SCHED_FIFO, pulses, ClockCycles)", G3 "jitter histograms; labelled trace where the tool names the culprit", with caution "a new entry here needs a different input or a different receipt".
5. grep corpus/benchmarks (past QNX winners) for latency|jitter|real-time|PREEMPT|cyclictest|oscilloscope -> 8 files with generic real-time wording (ECU, ACC, digital-twin projects); none is a latency-measurement observatory.
Nearest neighbors (corpus-level, my own): jitterscope, rt-arm, ipcbench in the current field; OSADL QA Farm as product. Past winners: 0 close; current field: >= 3; products: 1.

## 3. Distance (my own estimate, no S6 comparison available)
QEMU-only form (the only form the arena allows): nearest = jitterscope (QNX loop jitter, same source on Linux, QEMU). G1 adjacent, G2 adjacent (in-guest timestamps of QNX paths), G3 adjacent (jitter histograms vs worst-case-from-trace), G4 different, G5 same, G6 different, G7 adjacent, G8 adjacent -> 1 same + floor(5/2) = 3. Recomputed nearest distance 3 (recompute_agrees: not applicable, no S6 figure; reported false in the result record only because there is nothing to agree with). The silicon form is far from every neighbor (no external-instrument entry), but it is not buildable here (see L1).

## 4. Saturation check
No hunter claim. My reading: in the QEMU-only form, G2 (in-guest timestamping of three QNX delivery paths under emulator jitter) matches the S1 example G2 and G3 (histograms, worst sample explained from a trace) overlaps the S1 example G3, so a saturation hit in S1 is probable for that form; in the silicon form it is not a hit. Membership of the S1 cluster for the named neighbors is confirmed in saturation_map.json (ipcbench, jitterscope, rt-arm are listed members). Because no S6 claim exists and the decisive form is the QEMU remainder, I mark saturation as not_checked rather than verified; it would not be needed for a kill since L1 already fails.

## 5. Claims
Nothing registered by S6 for this candidate, so load-bearing checked 0, failed 0, unchecked 0 (none registered). Claims in the candidate text that would need checking if it ever returned: "every latency number in the hackathon field comes from QEMU" (field_scan row 28 says these are QEMU-based latency numbers, ipcbench flags emulator timing; the 'every' is universal and is not proven by a one-pass scan), "OSADL long-term monitoring" (S5 teardown: VERIFIED with caveats, secondary), "Pi 5 GPIO behind RP1 on PCIe adds latency" (not sourced in the corpus).

## 6. L1 co-sign: AGREE with S7 'fail', with a stated caveat
Rules snapshot: a Project may be an application, driver, library, component, or host tool, and may run on QEMU; so a measurement project is not barred by the rules as such. The fail is justified by three things together: (1) the arena is fixed to Low-level Software, defined as "board support components or device drivers built with the QNX Driver Development Kit", and Stage One is a pass/fail on reasonably applying those APIs; the artefact measures a driver and ships none; (2) the headline (external logic analyzer and signal source, a Pi, 100 M samples over 24-72 h on silicon, QNX vs Linux PREEMPT_RT on the same board) needs hardware and instruments that the QEMU-only team decision (clm_000011) excludes, and the rules let the Sponsor ask for physical access to hardware not widely available; (3) the only QEMU remainder is the in-guest timestamp comparison the candidate itself calls worthless. Caveat: the rules text does not ban a measurement tool, so the fail rests on the arena/category decision plus feasibility, not on a prohibition. A rescue (a DDK-built driver with three instrumented delivery paths and a virtual-time comparison) would be a different idea.

## 7. L2 recommendation: BLOCKED
No distance report, no claims, L1 fail; nothing to verify, so L2 cannot pass. Recommend L2 = null "blocked: no S6 report (L1 fail)". If the L1 fail is overturned, a full S6 run is required first.
