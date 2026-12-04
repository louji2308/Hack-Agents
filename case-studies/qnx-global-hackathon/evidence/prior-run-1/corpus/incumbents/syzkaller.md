# Incumbent teardown (RE-8): syzkaller (Google)

Thread: refs_test_learn_numbers. Seat: S5. Accessed 2026-11-24. Not a hackathon entry: this is prior art and the bar. Placed entries: 0. Non-winner entries: 0.

## What it is and how it works
An unsupervised coverage-guided kernel fuzzer. It generates syscall programs from descriptions, runs them in worker VMs (QEMU among others), collects kernel coverage, and minimizes and reports crashes. syzbot is the separate hosted deployment (clm_s1rtln_syz01, syz03).

## Figures the team study quotes, checked against the primary source
| Team study says | Primary source says | Status | Claim ids |
|---|---|---|---|
| Continuous, coverage-guided kernel fuzzing | README: 'unsupervised coverage-guided kernel fuzzer'; 'continuous' belongs to syzbot, which the README only links | PARTLY VERIFIED (wording) | clm_s1rtln_syz01, syz03 |
| Public bug lists for Linux, FreeBSD, NetBSD, OpenBSD, Windows and Darwin | README 'Found bugs' links: Darwin/XNU, FreeBSD, Linux, NetBSD, OpenBSD, Windows | VERIFIED | clm_s1rtln_syz02 |
| (not in study) supported OSes | FreeBSD, Fuchsia, gVisor, Linux, NetBSD, OpenBSD, Windows; QNX absent | ADDED CONTEXT | clm_s1rtln_syz01 |

## Where it breaks (limits and failure modes)
No QNX target. Adding an OS target means syscall descriptions, a coverage source and a VM harness, which is far more than 3 weeks of side work (inference). The DIFUZE ablation shows base syzkaller found no bugs on Android drivers without interface information (clm_s1rtln_dif03).

## What it leaves open for a QNX 8.0 driver built in 3 weeks on QEMU (labelled inference unless a claim id is given)
- QNX is not a supported syzkaller OS (clm_s1rtln_syz01). I did not find a QNX syzkaller port; the search for one returned only Linux setup pages.
- Open: a small, honest, grammar-driven fuzzer aimed at the team's own driver, run as a repeatable job with a published findings list, rather than an OS-level fuzzer.

## Transferable principle
Fuzzing as a standing job with a public found-bugs list. The artifact judges can inspect is the list and the reproducer for each entry.

## Commoditized versus still fails
Commoditized: coverage-guided mutation fuzzing on Linux/QEMU. Still fails: a QNX target with kernel coverage.

## Counterfactual (would the result stand without the headline mechanism?)
The Found-bugs lists are the receipt; without them syzkaller is just a tool README.

## What I could not reach
Per-OS found-bug pages were not opened. Bug counts were not collected, so none are quoted.
