# Incumbent teardown (RE-8): LionsOS (UNSW, seL4-based, arXiv 2501.06234 v2)

Thread: refs_test_learn_numbers. Seat: S5. Accessed 2026-11-24. Not a hackathon entry: this is prior art and the bar. Placed entries: 0. Non-winner entries: 0.

## What it is and how it works
A static, highly modular seL4 Microkit-based OS where each device driver is a small protection domain communicating through shared-memory queues with notifications. Performance is evaluated with a UDP echo benchmark, reporting throughput, CPU utilisation (a low-priority idle thread per core) and round-trip time against Linux, Genode and a commercial microkernel OS (clm_s1rtln_lio03, lio05).

## Figures the team study quotes, checked against the primary source
| Team study says | Primary source says | Status | Claim ids |
|---|---|---|---|
| On 10 Gb/s x86, about 20% CPU to spare while Linux maxed out the CPU at 4 Gb/s | 'about 20% CPU to spare, while Linux maxes out the CPU at 4 Gb/s load' and throughput deteriorates above that | VERIFIED | clm_s1rtln_lio01 |
| Reports CPU headroom and round-trip time, not just throughput | 1 Gb/s Arm: one third CPU spare, Linux plateaus near 500 Mb/s, RTT 3 to 10 times lower; x86 RTT also lower | VERIFIED (extra figures) | clm_s1rtln_lio02 |
| (not in study) context | UDP echo, unicore; Linux kernels 6.1.0 and 6.6.15 with the standard in-kernel stack; real boards | ADDED CONTEXT, limits generalisation | clm_s1rtln_lio03 |

## Where it breaks (limits and failure modes)
The headroom gap compares a minimal static OS against general-purpose Linux on one workload; the authors themselves note cross-core costs on x86 nearly doubled LionsOS CPU use in the multicore case (paper text). Numbers are from real hardware (clm_s1rtln_lio04).

## What it leaves open for a QNX 8.0 driver built in 3 weeks on QEMU (labelled inference unless a claim id is given)
- QNX is a commercial microkernel RTOS; LionsOS's table shows the type of comparison judges respect (CPU and latency beside bandwidth) but contains no QNX data point (the commercial microkernel OS in the paper is anonymised as 'CEOS', so do not assume it is QNX; the paper says licensing conditions do not allow identifying it).
- On QEMU, absolute CPU headroom is not comparable to real hardware (inference). A relative headroom figure (QNX guest driver versus Linux guest driver, same virtual device, same host load) is possible and should be labelled as emulation.
- LionsOS ships VirtIO drivers for QEMU (clm_s1rtln_lio04), so QEMU-hosted performance reporting has precedent, but its headline numbers do not rely on it.

## Transferable principle
Publish CPU headroom and latency beside throughput, at an offered load below saturation, so the reader sees cost, not just speed.

## Commoditized versus still fails
Commoditized: building a UDP echo benchmark with idle-thread CPU accounting. Still fails: matching real-hardware numbers on QEMU; anonymised commercial baselines cannot be reused.

## Counterfactual (would the result stand without the headline mechanism?)
Without the CPU-headroom axis the result would be 'both reach line rate', which is no story; the headroom axis carries the claim.

## What I could not reach
Figures 4 and 5 were read only through extracted text, not as images; the specific RTT magnitudes beyond '3 to 10 times' were not read off the plots.
