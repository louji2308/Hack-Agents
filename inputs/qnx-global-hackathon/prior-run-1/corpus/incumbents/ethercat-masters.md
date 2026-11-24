# Incumbent teardown (RE-8): EtherCAT masters (IgH EtherCAT Master, SOEM)

Thread: refs_lineage_frontier (batch: Frontier hardware). Seat: S5. Accessed 2026-11-24. Not a hackathon entry: this is prior art and the bar. Placed entries: 0. Non-winner entries: 0.
Claim ids are in /workspace/corpus/staging/s1_refs_lineage_frontier.claims.jsonl (prefix clm_s1rlf_). Anything without a claim id is labelled inference.

## What it is and how it works
EtherCAT is a cyclic fieldbus where a master sends one frame that slaves process on the fly; distributed clocks (DC) synchronise slave time. IgH is a Linux kernel-module master (GPL v2) that needs patched Linux NIC drivers; Intel's ECI ships it for Linux with Xenomai 3 and PREEMPT_RT support (clm_s1rlf_27, 29). SOEM is a C library with OS layers for Linux, rtk and Windows only, dual-licensed GPL v3 / commercial (30, 31).

## Figures the team study quotes, checked against the primary source
| Team study says | Primary source says | Status | Claim ids |
|---|---|---|---|
| A vendor test reports +/-4 us jitter at 1 ms cycles | Intel ECI doc page: "note the jitter +/-4us within 1ms per cycle", measured from Wireshark timestamps on a KUNBUS TAP CURIOUS; no duration, sample count, load or RT setup given on the page | VERIFIED as an Intel documentation note, not an independent benchmark | 27 |
| Clock sync below 1 us | Not on the cited Intel page. Wikipedia: DC gives "very low jitter, significantly less than 1 us" (slave clock sync, a different quantity) | NOT ON CITED PAGE (generic EtherCAT claim, secondary source) | 28 |
| IgH, SOEM | Both exist; IgH Linux-only kernel stack; SOEM has no QNX OS layer | VERIFIED | 29, 30 |
| Cyclic fieldbus for robots, DC-synchronised | Intel's examples use servo/CNC/ROS | VERIFIED (context) | 27, 29 |

## Where it breaks (limits and failure modes)
- IgH cannot be reused on QNX: it is a Linux kernel module with patched NIC drivers (29). SOEM needs a new osal/oshw layer (raw Ethernet, timing, threads) (30).
- The jitter figure measures master transmit timestamps at a tap, so it says nothing about slave-side DC accuracy or about worst case; and there is no stated test length (27).
- On QEMU the physical wire timing does not exist, so a "+/-N us" receipt would measure the emulator host, not real-time behaviour (inference). QEMU's mention of EtherCAT slave models was not checked.

## What it leaves open for a QNX 8.0 driver built in 3 weeks on QEMU (inference)
- No QNX EtherCAT master in the open-source set I could see (SOEM: none; IgH: Linux-only). acontis EC-Master search returned only its Linux atemsys page; QNX support for it is unchecked.
- The study's lesson "deterministic cyclic I/O as visible proof" would transfer as a latency histogram with a stated load, which OSADL-style reporting already models.

## Transferable principle
State what was timed, where (tap vs host), for how long, and under what load; a bare "+/-4 us" invites the question the Intel page cannot answer.

## Commoditized versus still fails
Commoditized: open-source masters for Linux with RT patches. Still fails: a QNX master and any independent, long-run, loaded measurement.

## Counterfactual
Without the Intel +/-4 us line the benchmark is just "EtherCAT exists". The number is the receipt but it is the weakest kind (vendor doc, no n); it should not be quoted as a bar to beat without the caveat.

## What I could not reach
The KUNBUS manual, any acontis or QNX EtherCAT product pages, and the original IgH documentation (not fetched); the SOEM docs site (docs.rt-labs.com) was not opened.
