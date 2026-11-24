# Incumbent teardown (RE-8): mmiotrace (Linux kernel, built for Nouveau)

Thread: refs_test_learn_numbers. Seat: S5. Accessed 2026-11-24. Not a hackathon entry: this is prior art and the bar. Placed entries: 0. Non-winner entries: 0.

## What it is and how it works
Hooks __ioremap(), marks the mapped pages not-present so every MMIO access faults, single-steps the instruction, decodes it, and writes a text record (R/W, width, timestamp, physical address, value, PC). Markers can be injected from user space to align trace and action (clm_s1rtln_mmi02, mmi03).

## Figures the team study quotes, checked against the primary source
| Team study says | Primary source says | Status | Claim ids |
|---|---|---|---|
| Logs every MMIO read and write of a driver as text | Text log with R/W records; but only for areas ioremapped while tracing is active, x86/x86_64 only, and events can be lost silently on SMP | PARTLY VERIFIED: 'every' is too strong | clm_s1rtln_mmi02, mmi03 |
| Built to reverse engineer devices that only had binary drivers | 'built for reverse engineering any memory-mapped IO device with the Nouveau project as the first real user'; the doc never says 'binary drivers' | WORDING NOT ON PAGE (the gloss is plausible for Nouveau, not stated) | clm_s1rtln_mmi01, mmi04 |

## Where it breaks (limits and failure modes)
x86 only; page-fault single-stepping is slow and loses events with more than one CPU online; no user-space MMIO (PID always zero); you must check the 'lost events' count before trusting a trace (clm_s1rtln_mmi03).

## What it leaves open for a QNX 8.0 driver built in 3 weeks on QEMU (labelled inference unless a claim id is given)
- mmiotrace cannot run on QNX (x86 Linux only; inference from clm_s1rtln_mmi01). On QEMU the equivalent is host-side: --trace 'memory_region_ops_*' logs device-model register reads and writes with value and size for any guest, including QNX (clm_s1rtln_mmi05). I did not run it, so whether it captures the specific devices the team will use is untested; this needs a spike.
- Open and cheap: record the same scenario script on a Linux guest with the mature reference driver and on QNX with the team's driver, normalise the two traces, and diff; the diff table is the receipt.
- Important caveat for the QEMU-only claim: a trace diff shows the driver matches the emulated device, not real silicon.

## Transferable principle
A plain-text, line-per-event trace with human markers and a lost-event check makes behaviour comparable and diffable. Declare trace completeness before diffing.

## Commoditized versus still fails
Commoditized: trace normalisation and diff scripting. Still fails: proving equivalence on real hardware; QEMU models may differ from silicon.

## Counterfactual (would the result stand without the headline mechanism?)
The diff is only as good as the reference driver; without a mature reference the technique collapses to logging.

## What I could not reach
Userspace tools (Nouveau wiki MmioTrace page) not opened. No QEMU trace run performed in this thread.
