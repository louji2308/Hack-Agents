# Incumbent teardown (RE-8): Agamotto (UC Irvine / TU Berlin / KAIST, USENIX Security 2020)

Thread: refs_test_learn_numbers. Seat: S5. Accessed 2026-11-24. Not a hackathon entry: this is prior art and the bar. Placed entries: 0. Non-winner entries: 0.

## What it is and how it works
A patched QEMU/KVM creates lightweight VM checkpoints dynamically while a fuzzer runs and, when the next test case shares a prefix with a checkpointed one, restores the checkpoint and skips the repeated prefix. It wraps an unmodified input generator (Syzkaller for USB, an AFL-based PCI fuzzer) (clm_s1rtln_aga02).

## Figures the team study quotes, checked against the primary source
| Team study says | Primary source says | Status | Claim ids |
|---|---|---|---|
| Syzkaller 66.6% faster on 8 USB drivers | improved Syzkaller by 66.6% on average on 8 USB drivers | VERIFIED (abstract) | clm_s1rtln_aga01 |
| an AFL-based PCI fuzzer 21.6% faster on 4 PCI drivers | improved an AFL-based PCI fuzzer by 21.6% on 4 PCI drivers | VERIFIED (abstract) | clm_s1rtln_aga01 |
| (not in study) what it needs | patched host Linux kernel (CONFIG_KVM_AGAMOTTO), patched QEMU x86_64-softmmu, patched guest kernel, patched Syzkaller | ADDED CONTEXT | clm_s1rtln_aga03 |

## Where it breaks (limits and failure modes)
The speedups are averages and are throughput gains, not bug counts; the setup is Linux and x86 only and relies on a patched KVM host. The full PDF could not be fetched (files.usenix.org returned a redirect that curl could not follow and the system path returned a redirect with no body), so per-driver speedups, new-bug counts and overhead sections were not read.

## What it leaves open for a QNX 8.0 driver built in 3 weeks on QEMU (labelled inference unless a claim id is given)
- QEMU's stock savevm/loadvm snapshots could give a crude form of the same idea for a QNX guest without Agamotto's patches (inference; not tested; speed may be much worse than Agamotto's dirty-page checkpoints).
- The honest receipt is a measured ratio: executions per second with restart-from-boot versus restart-from-snapshot on the same QNX guest. That ratio, not Agamotto's 66.6%, is what a judge should see.
- Because QEMU is the team's only platform, a snapshot-based fuzz loop is native to its constraint rather than a workaround.

## Transferable principle
State reuse is a throughput lever: skip the repeated prefix instead of rebooting. Report speedup against a stated baseline on the same drivers.

## Commoditized versus still fails
Commoditized: scripting QEMU snapshot reset around a fuzz loop. Still fails: Agamotto's fine-grained dirty-page checkpoints and prefix matching; any claim to match its speedup without measuring.

## Counterfactual (would the result stand without the headline mechanism?)
Without checkpoints the fuzzers still find the same bugs, only slower; the mechanism's effect is throughput, so it is a supporting receipt, never the core of a driver entry (inference).

## What I could not reach
Full paper PDF (usenix.org/system/files/sec20-song.pdf redirected and failed; files.usenix.org/s3fs-public/cdn/sec20-song.pdf returned no body). Only the USENIX abstract page and the GitHub README were read.
