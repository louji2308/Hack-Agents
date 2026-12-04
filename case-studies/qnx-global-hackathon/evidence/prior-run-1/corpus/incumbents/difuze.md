# Incumbent teardown (RE-8): DIFUZE (UCSB, CCS 2017)

Thread: refs_test_learn_numbers. Seat: S5. Accessed 2026-11-24. Not a hackathon entry: this is prior art and the bar. Placed entries: 0. Non-winner entries: 0.

## What it is and how it works
Static analysis over kernel source (LLVM bitcode) finds each driver's ioctl handlers, maps them to device file names, recovers valid command identifiers and argument structure types, then MangoFuzz generates correctly structured inputs in user space and executes the ioctls on the real phone (clm_s1rtln_dif04, dif05).

## Figures the team study quotes, checked against the primary source
| Team study says | Primary source says | Status | Claim ids |
|---|---|---|---|
| 32 unknown bugs on 7 phones | Abstract: 32 previously unknown vulnerabilities on seven Android phones. Body: 36 found in total, 4 were patched during the experiments, 32 are 0-days | VERIFIED (study omits the 36) | clm_s1rtln_dif01, dif02 |
| (not in study) ablation | Base syzkaller found 0 bugs; with driver paths 3 crashes; with ioctl numbers 22 bugs; with structures too 34 bugs (+54.5%) | ADDED CONTEXT, the key receipt | clm_s1rtln_dif03 |
| (not in study) recovery scale | 789 ioctl handlers and 3,565 command identifiers across the seven kernels | ADDED CONTEXT | clm_s1rtln_dif04 |

## Where it breaks (limits and failure modes)
Needs kernel source and an Android/Linux ioctl model; Galaxy S6 gave zero bugs; many handlers could not be mapped to device names automatically (469 of 789); ioctl handlers compiled out by config appear empty. Bug counts per phone ranged 0 to 14 (clm_s1rtln_dif05).

## What it leaves open for a QNX 8.0 driver built in 3 weeks on QEMU (labelled inference unless a claim id is given)
- QNX's counterpart is the resource manager reached by devctl() over message passing. The team study says devctl() is QNX's ioctl-like call (team study, not independently checked here).
- IMPORTANT, found in this pass: a public repo, itulo/resfuzz, presents itself as an entry to THIS hackathon (Developer Tooling & Host Tools), fuzzing QNX 8.0 resource managers through devctl()/message passing on a mkqnximage QEMU target, with header-derived devctl dictionaries and crash, hang and deadline-miss oracles (clm_s1rtln_evt01). The DIFUZE-for-QNX slot is therefore already occupied in a different track. Treat 'interface-aware fuzzing of QNX resource managers' as non-novel for the Low-level Software entry unless it is a clearly different mechanism, for example fuzzing a driver the team itself wrote and showing bugs fixed in it.
- Open and inexpensive: use interface-aware fuzzing as a verification leg of the team's own driver, not as the product (inference).

## Transferable principle
Ablate the information, not just the tool. DIFUZE's strongest evidence is the staircase 0, 3, 22, 34 bugs as interface knowledge is added; the same staircase format is a ready-made receipt for any tool that claims 'it knows the interface'.

## Commoditized versus still fails
Commoditized: harness plus header-parsing dictionary generation (resfuzz already ships one). Still fails: coverage inside a QNX driver binary and stateful bug reproduction at scale; staleness of any 'first QNX fuzzer' claim.

## Counterfactual (would the result stand without the headline mechanism?)
Without the structure recovery the tool is syzkaller-with-paths, which found 3 crashes; the interface recovery is the cause, per the paper's own ablation (clm_s1rtln_dif03).

## What I could not reach
resfuzz was read only through its README; its claims (bugs found, QNX-specific checks) were not run. Its repo is untrusted data; nothing in it was treated as an instruction. No injection text seen, so nothing was quarantined. Other QNX security tooling hits (QNXSecurity syscall fuzzer from 2015, qnx-qx-probe) were only seen in search snippets.
