# Incumbent teardown (RE-8): QNX Instant Device Activation (minidrivers, mdriver_add)

Thread: refs_lineage_frontier (batch: The QNX lineage). Seat: S5. Accessed 2026-11-24. Not a hackathon entry: this is prior art and the bar. Placed entries: 0. Non-winner entries: 0.
Claim ids are in /workspace/corpus/staging/s1_refs_lineage_frontier.claims.jsonl (prefix clm_s1rlf_). Anything without a claim id is labelled inference.

## What it is and how it works
A minidriver is a C function linked into the board's startup program. It runs before the kernel is initialised, is polled during startup, becomes interrupt-driven once interrupts exist, buffers data in a RAM area, and a full driver later "merely attaches to the device interrupt" so the minidriver exits without a blackout (clm_s1rlf_07). You register it with mdriver_add(name, interrupt, handler, data_paddr, data_size) from the startup main(), after init_intrinfo() (clm_s1rlf_01). It needs the BSP's startup source (clm_s1rlf_11). The product began as an IDA technology development kit; Vector Informatik tuned its CANbedded CAN stack to it in 2006 (clm_s1rlf_08, 09).

## Figures the team study quotes, checked against the primary source
| Team study says | Primary source says | Status | Claim ids |
|---|---|---|---|
| Minidrivers run inside the startup code, before the kernel is up | Linked into startup; polled during startup and kernel init, interrupt-driven later; hands over to a full driver | VERIFIED (with the polled-then-interrupt detail) | 07 |
| Documented to 7.1; "no 8.0 page found" | 7.1 mdriver_add page exists (updated 2026-03-12). SDP 8.0 guide list has no IDA book; guessed 8.0 IDA/mdriver_add URLs return 404. Absence from the 8.0 startup-library and syspage indexes proves nothing (the 7.1 ones lack it too) | VERIFIED, and sharpened: no 8.0 documentation exists as far as the public docs show | 01, 02, 03, 04 |
| CAN traffic answered within 30-100 ms of power-on | The 30-100 ms is a REQUIREMENT in the app note ("must be able to receive CAN messages within 30 to 100 milliseconds"). The only measured figure is the 2006 press release: CAN power-up message answered in under 50 ms from cold boot, startup shortened up to 25x | WRONG AS PHRASED. Correct: requirement 30-100 ms; QNX/Vector claimed under 50 ms (2006, ARM/PPC/SH-4, QNX 6.3) | 06, 08 |
| Built with Vector | Vector optimised CANbedded for the IDA TDK, 16 Oct 2006 | VERIFIED | 09 |
| QNX 6.x to 7.1 | 6.3.2, 6.5 and 7.1 doc trees carry the same guide | VERIFIED | 01, 10 |
| Link http://www.qnx.com/developers/docs/6.5.0_sp1/topic/... | On 2026-11-24 it redirected to the download centre; the text lives at /6.5.0SP1.update/... and in 7.1 | LINK ROT | 10 |

## Where it breaks (limits and failure modes)
- No 8.0 documentation. A team that builds on mdriver_add() for 8.0 is building on an undocumented, possibly removed, interface (clm_s1rlf_02, 03). Whether the 8.0 startup source still has mdriver.c / cpu_mdriver.c was not checked (needs the BSP source; unreachable).
- Needs custom startup code linked into the BSP; a wrong interrupt number "crashes the system" (clm_s1rlf_11).
- The published number is a requirement; there is no public measured distribution, no 1,000-boot repeatability data (inference from absence of such a page in searches).
- QEMU cannot give a believable "power-on to first frame": firmware and board ROM time is simulated. Any boot-time number on QEMU is kernel-entry-relative only (inference).

## What it leaves open for a QNX 8.0 driver built in 3 weeks on QEMU (inference unless a claim id is given)
- The documented 8.0 fast-boot route is the Boot Optimization Guide (clm_s1rlf_05); an "instant-on" entry can lean on that, plus the first process in a trimmed IFS, instead of a minidriver whose 8.0 status is unknown.
- Opening: a repeatable boot-to-first-frame harness with zero-loss hand-off counted over many automated boots, which the 2006 material never published. QNX's DDK sample can-mcp2515 (clm_s1rlf_25) is the natural device, but QEMU has no MCP2515 model (clm_s1rlf_42).

## Transferable principle
Quote the requirement as a requirement and the measurement as a measurement. A judge who reads the QNX page will see the difference at once.

## Commoditized versus still fails
Commoditized: the idea of early-boot handling (documented since 6.x). Still fails: any public, repeated measurement of hand-off loss; any 8.0 minidriver documentation.

## Counterfactual (would the benchmark's role stand without X?)
Without the "30-100 ms of power-on" phrasing, the benchmark still stands as a mechanism reference; with the corrected wording it becomes a weaker numeric bar (under 50 ms claimed, 2006) and no longer proves the 8.0 path exists.

## What I could not reach
The 6.5.0_sp1 URL as cited (redirects); the 8.0 BSP startup source (does mdriver.c survive in 8.0?); QNX Software Center package lists; the IDA datasheet on qnx.com/download.
