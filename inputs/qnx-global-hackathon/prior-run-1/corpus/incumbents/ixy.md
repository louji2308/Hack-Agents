# Incumbent teardown (RE-8): ixy (TU Munich)

Thread: refs_test_learn_numbers. Seat: S5. Accessed 2026-11-24. Not a hackathon entry: this is prior art and the bar. Placed entries: 0. Non-winner entries: 0.

## What it is and how it works
A user-space 10 GbE (Intel 82599-class) driver implemented in about 1000 lines per language, rewritten in several languages and measured by the same forwarder benchmark: 20 Gbit/s of 64-byte packets, single core, throughput versus batch size, plus a second latency setup that captures every packet with taps to catch garbage-collector spikes (clm_s1rtln_ixy01, ixy03, ixy04).

## Figures the team study quotes, checked against the primary source
| Team study says | Primary source says | Status | Claim ids |
|---|---|---|---|
| about 1,000 lines | 'the implementations are about 1000 lines of code each' | VERIFIED | clm_s1rtln_ixy01 |
| rewritten in 10 languages | table lists C plus 10 others = 11 implementations | VERIFIED if C is the baseline | clm_s1rtln_ixy02 |
| one benchmark; throughput by batch size on one core; Rust against C | 20 Gbit/s / 29.76 Mpps forwarder, one core, batch-size sweep; Rust: 65% more instructions but 6% (batch 32) to 11% (batch 8) more cycles | VERIFIED | clm_s1rtln_ixy03, ixy05 |
| (not in study) VirtIO leg | ixy C and Python also include a VirtIO driver for testing in VMs | ADDED CONTEXT | clm_s1rtln_ixy06 |

## Where it breaks (limits and failure modes)
Real NIC, real load generator, hardware timestamping at 12.8 ns; none of it reproducible on QEMU without losing the point. Languages that cannot sustain the offered load are excluded from the latency graphs (clm_s1rtln_ixy04).

## What it leaves open for a QNX 8.0 driver built in 3 weeks on QEMU (labelled inference unless a claim id is given)
- A QNX driver on QEMU can reproduce the method (same workload, batch-size sweep, one reference) but not the absolute numbers: QEMU timing includes host scheduling noise (inference). The claim has to be relative: QNX driver versus a Linux reference driver for the same QEMU device, same host, same load.
- ixy's own VirtIO driver (clm_s1rtln_ixy06) is a ready Linux-hosted reference for a virtio-net device; whether it runs against the specific device the team picks is untested.
- Tail latency: capture all events, not a sample (ixy's tap method), and say when the offered load exceeds capacity.

## Transferable principle
One benchmark, one load, everything else held fixed, a sweep over one parameter, and an explicit rule for excluding overloaded runs. Apples to apples before any ranking.

## Commoditized versus still fails
Commoditized: writing the benchmark harness. Still fails: hardware timestamps and tap-based all-packet capture (no analogue on QEMU).

## Counterfactual (would the result stand without the headline mechanism?)
The cross-language comparison is the receipt, but the batch-size sweep is the reusable method; ranking languages without a fixed workload would have no value.

## What I could not reach
The research papers (net.in.tum.de PDFs) and the Rust-vs-C counter table beyond the section read were not opened in full; thesis-level numbers are not quoted.
