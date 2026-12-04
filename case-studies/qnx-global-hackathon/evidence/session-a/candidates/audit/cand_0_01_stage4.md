# S13 Stage-4 audit: cand_0_01 Zonal Ethernet on one SPI link (OA-TC6 / 10BASE-T1S MAC-PHY)

Seat S13 (Evidence Auditor), 2026-11-24. Order followed (A4S.2): record + genome read first, own queries run, THEN the S6 report and claims opened.
Tool limit (stated honestly): this seat had no web_search, and web_fetch refused every URL not already shown to it (qnx.devpost.com, docs.kernel.org, github.com/Marc-Dvci/Patchbay all returned url_not_in_prior_context). All my checks are against the local corpus (field_scan.md, saturation_map.json, incumbents/*.md, benchmarks/, genomes/, staging claims). Anything that needs a live external page is therefore left UNCHECKED, not passed.

## 1. My own queries (before opening the S6 report)
All run on 2026-11-24 against the local corpus (not pooled with other candidates).
1. grep field_scan.md for TC6|LAN86|T1S|10BASE|MAC-PHY|SPI-ethernet -> only the S5 summary line 15 and gap-table row 20 ("none for TC6/10BASE-T1S"); no entry text mentions TC6.
2. grep field_scan.md for io-sock|NIC|ethernet|SPI -> Patchbay (virtio I2C+SPI masters, DDK, line 195), EtherQ (EtherCAT on io-sock-bpf, line 193), CAN-FD drivers; nothing network-MAC-over-SPI.
3. Read incumbents/oa-tc6-lan865x.md and incumbents/qemu-emulated-devices.md (S5 teardowns) -> Linux oa_tc6.c + LAN865x, Zephyr eth_lan865x, Microchip oa-tc6-lib exist (other OSes); S5 reports no QEMU TC6/LAN865x model and no QNX TC6 driver (negative searches only).
4. grep /workspace (all files except stage4_cand_0_0x) for TC6|T1S|LAN865|MAC-PHY -> only S5 notes, the candidate's own files, and generated candidates citing the S5 "empty directions" list as a disclosed diet leak; no generated sibling is a TC6 driver.
5. grep corpus/benchmarks (QNX India 2026, Hack the 6ix 2025) for ethernet|SPI|io-sock|network driver -> 0 relevant past-winner hits (substring matches only: "inspired", "spins"; one real: 6ixenality vendors an rpi_spi helper).
Own nearest neighbors found: ctucanfd (restart-driver demo, same hackathon), Patchbay (SPI master + modelled peripheral on DDK, same hackathon), EtherQ (io-sock). Plus non-QNX Linux/Zephyr/Microchip TC6. Closer neighbor than S6's nearest? NO. (This was a 5-query re-run; S6's report is not a fast answer: 11 web queries + corpus greps.)

## 2. S6 report opened afterwards
/workspace/candidates/distance/cand_0_01.json: verdict 'adjacent', nearest = CAN FD for QNX in QEMU (qnx-ctucanfd) at clone distance 4; Patchbay 3, EtherQ 3, Linux/Microchip/Zephyr/hermes-tc6/tsnlab 2 each. Saturation: no hit. fast_answer false.

## 3. Recompute of the nearest-neighbor distance
Neighbor: qnx-ctucanfd. Source checked: field_scan.md line 189 and S5 claim clm_s1ht6_042 (README quote: "Kill the driver and ctucan-supervisor starts a new one ... Frames in the dead driver's queues are lost"; QEMU's shipped ctucan_pci model). Repo itself not opened (tool refusal).
My coding vs candidate genome gn_cand_0_01:
- G1 stakes adjacent (automotive in-vehicle network driver; CAN vs zonal 10BASE-T1S Ethernet)
- G2 mechanism adjacent (DDK driver for a QEMU-modelled device + supervisor restart; no TC6/SPI/io-sock/model authoring)
- G3 receipt adjacent (kill driver, consumer keeps count vs Linux-interop on shared model + restart with link recovery; the interop receipt is absent)
- G4 different; G5 same (same hackathon window); G6 adjacent (kill-driver moment shared, ping-to-Linux part not); G7 same (Low-level/DDK)
- G8 different (ctucan uses QEMU's shipped model; candidate must author SSI model + SPI controller)
Count: 2 same + floor(4 adjacent / 2) = 2 -> 4. AGREES with S6 (4). Sensitivity: 4 is at the edge; if G3 were coded 'same' the distance becomes 5. I see no source basis for that (ctucan has no cross-OS interop receipt), so I keep 4. Patchbay re-coded: G8 plausibly 'same' (QNX-drivable SPI master + modelled peripheral on QEMU is exactly the candidate's scaffold) -> 3 same (G5,G7,G8) + floor(1/2)=0 -> 3; still <= 4.
Nearest by my recompute: 4 (ctucanfd). Verdict 'adjacent' (not 'exists'): the protocol and stakes exist on Linux/Zephyr/Microchip, but no QNX or QEMU instance is found in the corpus.

## 4. Neighbor mix
Past winners: 0. Current field (this hackathon): 3 (ctucanfd + CANopy sibling, Patchbay, EtherQ). Papers/products/repos: 5 (Linux oa_tc6/LAN865x, Microchip oa-tc6-lib, Zephyr eth_lan865x, hermes-tc6, tsnlab 10base-t1s-sdk). Any pass here is "vs thin corpus, not proof of novelty" (one-pass field scan of a field that is still growing until 2026-12-15; absence is not evidence).

## 5. Saturation check
S6 claims no hit (clm_s4_0_01_014). I read saturation_map.json: top-5 = S3 supervisors, S1 trace/timing analysers, S2 linters, S5 QEMU run harness/MCP, S4 medical. Candidate G2 (TC6 SPI transport + io-sock NIC + authored SSI model) and G3 (Linux-interop on shared model, restart under traffic) match no top-5 example gene. Only partial overlap with S8 / SUB-restart, which are not top-5. Saturation membership: verified_no_hit.

## 6. Claims (file /workspace/corpus/staging/stage4_cand_0_01.claims.jsonl; registry not edited)
Load-bearing set (novelty, 'no QNX support', nearest-neighbor facts, field/benchmark numbers): 12. Checked 4, failed 0, unchecked 8.
| claim | status | note |
|---|---|---|
| clm_s4_0_01_001 'no QNX TC6 support exists' | unchecked | negative result; my 5 local queries also found none, but QNX Foundry/customer BSPs and the live web cannot be searched by this seat. Treat as 'no public QNX TC6 driver found', never 'none exists'. |
| clm_s4_0_01_002 Linux oa_tc6 + 9.4 Mbps iperf3 | unchecked | external pages (docs.kernel.org, LWN) not reachable; consistent with S5 teardown (itself unchecked) |
| clm_s4_0_01_003 'merged in 2024' | unchecked | S5 teardown says commits dated 2024-09-11, docs from 6.12; merge date not read; not reachable here |
| clm_s4_0_01_004 Microchip oa-tc6-lib | unchecked | external |
| clm_s4_0_01_005 Zephyr PR 81271 | unchecked | search snippet only per S6; merge status unknown |
| clm_s4_0_01_008 tsnlab spec-only TC6 model | unchecked | external PR text; AI-assisted per S6 |
| clm_s4_0_01_009 no QEMU TC6 model | unchecked | S5 grep of QEMU master 11.1.91 not re-runnable here; no QEMU source in sandbox |
| clm_s4_0_01_010 Patchbay | VERIFIED (existence/tagline) | field_scan.md line 195 matches; repo not opened; coded from tagline |
| clm_s4_0_01_011 EtherQ | VERIFIED (existence/tagline) | field_scan.md line 193 matches |
| clm_s4_0_01_012 ctucanfd + CANopy | VERIFIED | field_scan lines 189, 194 and S5 clm_s1ht6_042/040 quotes agree |
| clm_s4_0_01_013 field empty for TC6 | unchecked | field_scan lines 15, 20 do say so, and my queries 1,2,4 found no TC6 entry, but absence in a one-pass scan is not verifiable novelty |
| clm_s4_0_01_016 no past-winner TC6/SPI-NIC | VERIFIED | my grep of benchmarks/ (query 5) agrees; the hits are substrings except 6ixenality's rpi_spi helper |
Non-load-bearing, not counted: 006, 007, 014 (checked, see section 5), 015 (io-sock/FreeBSD lineage is S6's unfetched assumption: flag), 017 (wording; 'zonal' is the team's gloss per S5).
No quarantine needed: no suspicious instruction text met (no pages fetched).

## 7. L1 co-sign
AGREE with S7 'at-risk'. Rules snapshot: QEMU is an allowed target ("on any target hardware QNX supports, including QEMU"); Low-level = "board support components or device drivers built with the QNX Driver Development Kit"; Stage One is "reasonably fits the theme and reasonably applies the required APIs/SDKs"; repo must be public with a detectable open-source licence (a QEMU patch is GPL-2.0-derived, so licence it visibly); video <3 min showing the project functioning; judges are not required to test. SPI + Network DDK are both on the free DDK guide list. The risk is the driver targeting a device that exists only in the entrant's own QEMU patch; S7's mitigation (ship the patch series + build script, no wire claims, video shows frames and driver restart) is checkable and sufficient.

## 8. L2 recommendation: BLOCKED
Nearest distance 4 (<= 4), verdict adjacent (not exists), no saturation hit; but 8 of 12 load-bearing claims are unchecked (A4.4 / A4S.4: unchecked blocks, it never passes). If an auditor with live web access verifies 001-005, 008, 009, 013 this would be 'pass vs thin corpus, not proof of novelty'. Watch-point for a later stage: a driver validated only against the team's own QEMU model shares one reading of the spec (hermes-tc6's README says this about its own emulator, per S6 claim 007, unchecked).
