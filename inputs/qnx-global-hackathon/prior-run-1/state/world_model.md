# World model (v0, after Stage 0 setup; P1)

## Revealed objectives (provisional, pending S5 + Stage 1)
- Sponsor wants QNX 8.0 adoption and ecosystem growth (more drivers, ports, tools); judges are QNX staff. Low-level category literally asks for "the driver nobody has written yet". [clm_000005]
- Bonus prize pays for QNX-unique mechanisms as the backbone (message passing, resmgr, microkernel isolation, boot, RT, secpol). [clm_000007]
- Async judging on video + README; judges may not run code. [clm_000003]

## Arena (default; Stage 2 skipped)
Low-level Software x QEMU-only technology proof; multi-prize with Best Use of QNX-specific Technologies.

## Candidates (9 supplied, all L0, Elo 1200)
01 zonal Ethernet TC6 | 02 TPM root of trust | 03 instant-on | 04 foreign drivers | 05 zero-loss resurrection | 06 DMA containment | 07 trace-equivalent | 08 proof-carrying | 09 silicon latency observatory

## Open questions
- Which hardware-dependent directions keep their strongest proof in QEMU?
- What does the current field already hold (CAN FD driver, qnx-hotswap, restart-under-load entry, resmgr fuzzer)?
- Is smmuman in the free SDP? Is mdriver_add() in 8.0? Is there a QEMU device for TC6/TPM SPI?

## Dead ends
None yet.

## Top claims
clm_000001 (equal criteria), clm_000003 (judges may not run code), clm_000005 (DDK required), clm_000007 (bonus prize), clm_000011 (QEMU only).
