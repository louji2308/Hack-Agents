# Incumbent teardown (RE-8): OPEN Alliance TC6 framework and the Linux LAN865x driver

Thread: refs_lineage_frontier (batch: Frontier hardware). Seat: S5. Accessed 2026-11-24. Not a hackathon entry: this is prior art and the bar. Placed entries: 0. Non-winner entries: 0.
Claim ids are in /workspace/corpus/staging/s1_refs_lineage_frontier.claims.jsonl (prefix clm_s1rlf_). Anything without a claim id is labelled inference.

## What it is and how it works
OPEN Alliance 10BASE-T1x MAC-PHY serial interface: Ethernet frames (data chunks of 4 bytes overhead + 64 bytes payload) and register access (control transactions) share one SPI link; a TC6 framework in the Linux kernel (net/ethernet/oa_tc6.c) is used by the Microchip LAN8650/1 driver (clm_s1rlf_22). PLCA (Clause 148) gives bounded medium-access delay on the multidrop 10BASE-T1S bus (22). Other implementations: Microchip's bare-metal oa-tc6-lib and Zephyr's eth_lan865x.c / oa_tc6.c (23).

## Figures the team study quotes, checked against the primary source
| Team study says | Primary source says | Status | Claim ids |
|---|---|---|---|
| Documented in Linux 6.12 and later | docs.kernel.org has the page for 6.12, 404 for 6.11 | VERIFIED | 18 |
| Linux, 2024 | Commit timestamps 2024-09-11 on torvalds/linux for the framework, docs and the LAN865x driver; Linux 6.12 released 2024-11-17 | VERIFIED. Merge date into Linus's tree not read directly; commits are net-next dated 2024-09-11, kernel 6.12 | 18, 19, 20 |
| Ethernet frames and register access over one SPI link, built for zonal vehicles | Kernel doc says "industrial and automotive environment"; "zonal" is not in it | WORDING: "zonal" is the team's (reasonable) gloss | 22 |
| No QNX support found; fits the SPI driver kit and io-sock | My searches also found none (negative result only). QNX 8.0 SPI framework supports DMA, SMMU, secpol; io-sock has a documented driver-writing guide | CONSISTENT, not proof | 24, 26 |
| (the plan) "Linux's TC6 framework ... merged in 2024" | Still moving in 2026: protected mode, reset-gpios, error recovery (July-Oct 2026) | VERIFIED, plus a moving target | 21 |

## Is there a QEMU model? (the question the thread asked)
No. QEMU master 11.1.91 (2bfbe39d, 2026-11-23) has no file mentioning lan865x, lan8650, 10base-t1, oa_tc6, OPEN Alliance, ADIN2111 or ADIN1110 under hw, include or docs (clm_s1rlf_43). QEMU has SPI controllers (bcm2835_spi for Raspberry Pi, pl022, imx_spi and others) but no TC6 peripheral (44). So a QEMU-only TC6 entry must also write the MAC-PHY as an SSI device model: that is a second deliverable, and a QNX driver tested only against the team's own model proves conformance to the team's reading of the spec (inference).

## Where it breaks (limits and failure modes)
- The framework is Linux-only in kernel form; the portable pieces are the protocol and the Microchip/Zephyr code (23).
- Interop with a Linux node, the strongest proof in the team's direction, needs two real nodes; on QEMU it becomes Linux guest + QNX guest on the same emulated bus or a shared model (inference; not tested).
- The chip's silicon errata appear in Linux as init-step fixes (Rev.B0/B1 timer increment, PHY quirks; commit titles in clm_s1rlf_20/21), which a spec-only model would not reproduce.

## What it leaves open for a QNX 8.0 driver built in 3 weeks on QEMU (inference unless a claim id is given)
- No QNX driver surfaced (24); a first QNX TC6 transport on io-spi plus io-sock glue would be new for QNX, but the QEMU device model has to come with it.
- The DDK includes an SPI-attached CAN sample (can-mcp2515, clm_s1rlf_25) as pattern for the SPI-driver shape.

## Transferable principle
Build the reference-model-plus-trace pair first; the driver is checked against the Linux driver's register trace (this is the trace-equivalent direction's core and the thing that makes a self-written device model credible).

## Commoditized versus still fails
Commoditized: protocol framing and register maps (Linux, Zephyr, Microchip code to read). Still fails: a QNX target, a QEMU device model, and hardware-accurate timing (PLCA delay) on QEMU.

## Counterfactual
Without the LAN865x hardware, the Linux driver is still the bar for "framework quality"; without a QEMU model, a QNX port has no runnable receipt. The device model is the load-bearing piece for a no-hardware team.

## What I could not reach
git.kernel.org (merge commit into Linus's tree and the pull-request date), kernelnewbies.org, the OPEN Alliance spec PDF, and any Microchip datasheet numbers (SPI clock limits), so no throughput figure is claimed.
