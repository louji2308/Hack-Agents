# QNX Global Hackathon: the four finalist ideas and which one to build

Category: Low-level Software. QEMU only, no hardware. Deadline: Dec 15, 2026, 14:00 ET.
Written 2026-11-24, after the swarm run was stopped at the team's request.

This is a historical research case study, not a completed QNX implementation or a record of a hackathon win. Dates, recommendations, and open questions below reflect the original run.

## Navigate this case study

- [Event brief](brief.md) and [winner benchmarks](benchmarks.md)
- [Nine supplied candidate directions](candidates/)
- [Finalist dossiers](finalists/)
- [Exported evidence and provenance](evidence/README.md)
- [Hack-Agents project overview](../../README.md)

## How these were produced, and what that means
- The swarm generated 21 candidates. Most came from blind generation by four seats, plus the 9 directions the team supplied. All 21 went through prior-art search and an evidence audit (Stages 3–4). Four finalists were chosen by an evidence score: distance to the nearest existing work, QEMU-only feasibility and DDK fit (`state/finalists.md`, recorded in the session log).
- Each finalist's riskiest assumption was then tested with real code in a Linux sandbox (Stage 5 spikes). **Nothing has run on QNX yet**, because the sandbox has no QNX SDP.
- The run stopped after the spikes, at $65.50 on account 2 (run 1 had cost $20.95 on account 1). Stages 6–9 (tribunal, tournament, Cold Reader test) **did not run**. I wrote the four dossiers from the recorded evidence, with every number traced to a file or log line. The recommendation below is my engineering judgment. It is not a tournament result.

## The four ideas in plain language

| | Idea | What it is | Best evidence today | Biggest unknown |
|---|---|---|---|---|
| A | [Hardened virtio-input driver](finalists/finalist-hardened-virtio-input-driver.md) (cand_1_06) | A QNX keyboard and mouse driver for QEMU's virtio-input device, built on the HID DDK. It is attacked by a lying device, and a QEMU plugin proves the driver never reads shared memory twice. | QEMU-level checker on a synthetic guest: 800/800 bad reads flagged, 0/480 false alarms, identical across 40 seeds | Whether io-hid accepts a non-USB device through libhiddi, and whether the plugin can follow a QNX driver process |
| B | [Timed CAN bus](finalists/finalist-timed-can-bus.md) (cand_1_03) | Gives QEMU's CAN controller real bus timing, so a QNX CAN driver that queues frames in the wrong order can finally be caught, and checks every frame against the published CAN worst-case bound. | A working 172-line QEMU patch (9/9 directed checks, 40/40 seeded runs matching a model); in the model, the brake frame over its bound 53/60 runs with FIFO vs 0/60 with priority+abort | Whether the CAN DDK (libcan) drives a PCI SJA1000 on QNX; whether -icount gives repeatable runs |
| C | [Self-testing serial driver](finalists/finalist-self-testing-serial-driver.md) (cand_1_10) | A QNX serial driver that tests itself at power-on, while running and on request. Faults are fired into a patched QEMU UART, and it reports how many it catches per failure mode. | QEMU fault injector works (9/10 faults visible to the guest); model: 1,418/1,680 caught, 0.844 [0.826, 0.861], 0/600 false alarms | Innovation is the weakest line; QNX already ships a 16550 driver |
| D | [TPM broker](finalists/finalist-tpm-broker.md) (cand_1_13) | A QNX resource manager that lets many processes share one TPM safely, cleans up after killed clients, adds boot measurement, and uses secpol to gate who may run which TPM command. | Host prototype on a software TPM: 0 leaked handles in 40/40 runs vs 3/3 slots stuck without it | No DDK class (Stage-One risk); evidence is a Python prototype on Linux |

## Side-by-side on what decides a win
| Factor | A virtio-input | B CAN | C serial BIT | D TPM |
|---|---|---|---|---|
| DDK class (Stage One) | HID, listed; "best DDK fit of the 21" | CAN, listed; PCI attach open | Char/UART, listed | None (at-risk) |
| Nearest existing work (clone distance, lower = newer) | 2 | 4 (a current CAN entry) | 3 | 2 public, 4 internal |
| Evidence level today | QEMU, checker only | QEMU patch + model | QEMU injector + model | Host-level only |
| Fills a real gap | Yes, as far as we found (no QNX 8.0 guest driver for QEMU virtio-input) | The test bench, yes; the driver fix is public (Tindell 2020) | No; the gap is the self-test | Partly |
| Story for QNX judges | Microkernel containment: the driver dies, QNX lives | Automotive CAN, QNX's core market | Functional safety (QNX OS for Safety) | Security; uses 4 bonus technologies |
| Best Use of QNX bonus | Moderate | Moderate | Moderate | Strongest |
| Scope risk in 21 days | High (driver + adversary + plugin on QNX) | Medium | Low | Medium |

## Recommendation
**Build A, the hardened virtio-input driver, if two checks pass by Nov 26. Otherwise build B, the timed CAN bus.**

Why A: the team report's Low-level playbook says judges look for "a driver or board component that fills a real gap, built with the DDK, robust under errors and well documented". A is the only finalist that meets all four parts, and it has the most white space (distance 2). Its unknowns sit in two checks that take one or two days:
1. A QNX 8.0 x86_64 guest under QEMU TCG sees `-device virtio-keyboard-pci` (`pci-tool -v` shows 1af4:1052).
2. A libhiddi client, following QNX's hid-input-demo, can push key events into io-hid without a USB device.

Then keep the driver first in the README and the video. The plugin is the proof, not the product, because the plugin itself knows nothing about QNX.

Why B is the fallback: it has the most working evidence today (a tested QEMU patch), and the clearest story for automotive judges ("the brake frame stuck behind eight radio frames"). It ranks second because a current hackathon entry is already close (distance 4), the driver fix is published, and the patch was quick to write, so rivals could copy it.

C is the safe choice if the team wants the lowest risk, but it is the least new. D has the best bonus fit, but without a DDK class it risks failing Stage One. Its evidence is a Linux prototype only.

## Before anything else (Nov 24–26, any choice)
- Install QNX SDP 8.0 and boot `mkqnximage --type=qemu --arch=x86_64`.
- Send the organizers the written questions from [L1_screen_S7.md](evidence/session-a/candidates/audit/L1_screen_S7.md) §4:
  - Q1: does a resmgr or startup component count as "built with the DDK"?
  - Q2: is a shipped QEMU device-model patch in scope?
  - Q3: what are the rules for third-party code?
  - Q4: may benchmark numbers be published under the free licence?
- Use only the reworded pitches in each dossier's §1 and §19. Never say "first" or "only" in public material.

## Files
- `finalists/finalist-hardened-virtio-input-driver.md`, `finalists/finalist-timed-can-bus.md`, `finalists/finalist-self-testing-serial-driver.md`, `finalists/finalist-tpm-broker.md`: one Level-6 dossier each, in 19 sections, with sources.
- Evidence in the repo:
  - [evidence/session-a/](evidence/session-a/): the exported workspace (distance reports, audits, claims).
  - [evidence/session-a/spike-logs/](evidence/session-a/spike-logs/): copies of the four spike logs.
- Evidence only on this machine: `client/runs/sesn_01URhNys9ke1LgALWYmxs9hZ/`, the full session log that the dossiers' Sources sections point to. It is git-ignored.
