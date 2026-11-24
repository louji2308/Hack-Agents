# Incumbent teardown (RE-8): Rust null_blk (rnull) and Rust NVMe drivers (Rust for Linux)

Thread: refs_test_learn_numbers. Seat: S5. Accessed 2026-11-24. Not a hackathon entry: this is prior art and the bar. Placed entries: 0. Non-winner entries: 0.

## What it is and how it works
Rust re-implementations of the Linux null block driver and the NVMe driver, benchmarked against the C twins with fio, and reported as (Rust - C) / C. The null_blk figure team-quoted comes from the May 2023 RFC cover letter; later rebases publish per-kernel-version plots with 40 samples and confidence intervals (clm_s1rtln_rus01, rus04, rus05).

## Figures the team study quotes, checked against the primary source
| Team study says | Primary source says | Status | Claim ids |
|---|---|---|---|
| null_blk read IOPS between +6.8% and -11.8% of C, averaging +0.2% | RFC cover letter: 'between 6.8 and -11.8 percent with an average of 0.2 percent better for reads' over 432 configurations | VERIFIED, but NOT at the cited URL (rust-for-linux.com/nvme-driver has no such text); source is LWN/LKML May 2023 | clm_s1rtln_rus01, rus04 |
| (not in study) writes | +16.8% to -4.5%, average +0.9% | ADDED CONTEXT | clm_s1rtln_rus02 |
| measured against C twins 'on every kernel release' | per-rebase plots exist for both drivers, but the headline range is one-off (2023 RFC); current page warns results may be misleading because they are not normally distributed | PARTLY VERIFIED | clm_s1rtln_rus04, rus05 |
| (not in study) conditions | fio PSYNC (queue depth 1) in a QEMU/KVM VM on an i5-12600, 4 GiB memory-backed | ADDED CONTEXT; QEMU-measured driver comparison has precedent | clm_s1rtln_rus03 |

## Where it breaks (limits and failure modes)
The 2023 range is stale for current kernels: LWN (Sep 2026) reports single-thread and higher-queue-depth Rust a little worse, most setups statistically indistinguishable (clm_s1rtln_rus06). The NVMe driver is 'not currently suitable for general use' (clm_s1rtln_rus07). Quoting the 2023 range as current performance would be wrong.

## What it leaves open for a QNX 8.0 driver built in 3 weeks on QEMU (labelled inference unless a claim id is given)
- A Rust (or any second-language) driver for QNX 8.0 measured against its C twin, on the same QEMU device, is a direct, cheap application of the method. The team study says Rust on QNX 8.0 is tier 3 with incomplete std (study text, not checked here); two implementations double the work for a 3-week team.
- The rnull measurement was itself done inside QEMU/KVM (clm_s1rtln_rus03), which supports a QEMU-based comparison, as long as the claim is relative and gives the spread, not only the mean.

## Transferable principle
Report the spread (min, max, mean) of (new - reference) / reference over a stated configuration grid, with the conditions, and say when the distribution is not normal.

## Commoditized versus still fails
Commoditized: writing a null/stub driver in Rust and the fio harness. Still fails: parity on real devices and tail behavior; the confidence-interval discipline.

## Counterfactual (would the result stand without the headline mechanism?)
The range-with-mean reporting is the receipt; a single 'Rust is as fast' number would have been unfalsifiable.

## What I could not reach
The 432-cell table itself (in the RFC) was not parsed. The cited nvme-driver page's plots are images, so no NVMe numbers were read.
