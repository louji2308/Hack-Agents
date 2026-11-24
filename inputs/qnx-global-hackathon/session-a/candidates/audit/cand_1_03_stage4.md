# S13 Stage-4 L2 audit: cand_1_03 Bit-time CAN (timed QEMU CAN bus + priority-correct libcan driver vs response-time bound)

Auditor: S13 Evidence Auditor. Date 2026-11-24. Hunter report: /workspace/candidates/distance/cand_1_03.json (S6). Claims: /workspace/corpus/staging/stage4_cand_1_03.claims.jsonl.
Pass is "vs thin corpus, not proof of novelty". The field scan is one-pass; absence in it is not evidence of novelty.

## 0. Tool limit (read first)
Every `web_fetch` I tried returned `url_not_in_prior_context` (qnx.devpost.com, twinbench, SymDrive, arxiv). I have no web_search, so I could not fetch can_sja1000.c (the hunter's own request, clm_012) or the IFS_vHIL pull request. My own queries are local-corpus and internal-candidate queries; every claim sourced to an external web page stays `unchecked`. Tooling block, not evidence the claims are false.

## 1. My own queries (run BEFORE opening the report or claims file; A4S.2)
Seen first: cand_1_03.json and gn_cand_1_03.json only. (I did not open the memory note s6_stage4_cand_1_03.md until after the queries; a keyword grep showed only that it exists.)
1. `grep -i "bit-time|bit time|arbitration|response-time|icount|virtual time|QEMU_CLOCK_VIRTUAL|sja1000|kvaser"` over /workspace/corpus -> field_scan: no entry models CAN bus time or arbitration; hits only in saturation_map SUB-can ("libcan driver for ctucan_pci / dev-can-linux on kvaser_pci under QEMU, supervised restart") and incumbents/qemu-emulated-devices.md (SJA1000 and CTU CAN FD models exist; "a rival entry already uses ctucan_pci").
2. Read qemu-emulated-devices.md and the field_scan CAN rows: qnx-ctucanfd (restart, libcan), CANopy (dev-can-linux under SLM), CANSHIELD (CAN firewall, S3), SafeDash (CAN-FD broker), PHANToM GRID (CAN-FD telemetry), Kuksa native CAN feeder, plus section 4 `jeongsemin/raspberrypi-qnx-cluster` (CAN gateway); none does timing.
3. `grep` over corpus/benchmarks for CAN -> QNX India nw_poojith_ecu (real CAN heartbeat between simulated ECUs, /dev/can0) and nw_autoguard; application-level, no bus-time model.
4. Candidate-list scan -> no sibling with the same mechanism; cand_0_03 and cand_0_05 share the CAN device family only.
5. Web attempts refused (section 0).
Not a fast answer (hunter ran 13 queries; neighbors outside the inputs: IFS_vHIL, Tindell, Davis, Stevie1704/sil).

**Did my queries find a neighbor closer than the hunter's nearest (3)? No.** Locally I found no timed-CAN model in the field; the hunter's external finds (IFS_vHIL VhilCanBus, Tindell 2020) are things my tools could not reach, and I could not confirm them either.

## 2. Recompute of clone distance
| neighbor | same | adjacent | recompute | hunter |
|---|---|---|---|---|
| IFS_vHIL VhilCanBus (Renode) | 0 | G1,G2,G3,G4,G8 | 2 | 2 |
| Tindell 'CAN Priority Inversion' + Zephyr #26541 | G1 | G2,G3,G4,G6 | 1+2 = 3 | 3 |
| NikhilGogu/qnx-ctucanfd | G5,G7 | G2,G4,G8 | 2+1 = 3 | 3 |
| puranikyashaswin/qnx-ctucanfd | G5,G7 | G2,G4,G8 | 3 | 3 |
| CANopy | G5,G7 | G2,G4 | 2+1 = 3 | 3 |
| Davis et al. 2007 RTA | 0 | G1,G2,G3 | 1 | 1 |
| Stevie1704/sil #153 | 0 | G2 | 0 | 0 |

Maximum = **3**; arithmetic agrees. Source check on the nearest neighbors: for the three QNX CAN entries the corpus has field_scan rows (qnx-ctucanfd "native QNX 8.0 driver for QEMU's CTU CAN FD controller... SIGKILL the driver, supervisor restarts it"; CANopy "libcan... slm") and the SUB-can cluster; these agree with G2 adjacent / G5, G7 same. The IFS_vHIL and Tindell coding rests on the hunter's quotes (not fetchable by me). Sensitivity for the key find IFS_vHIL: if G1 and G2 are coded 'same' (same stake and same timed-arbitrated-bus mechanism, different emulator) with G3, G4, G8 adjacent the distance is 2+1 = 3; with G3 also same, 3+1 = 4; still <= 4. Tindell: with G2 same (he prescribes the exact abort-and-swap driver), 2 same + 3 adjacent = 3. No route to 5.
Verdict 'adjacent' stands.

## 3. Neighbor mix
Past winners: 0. Current field: 3 (two qnx-ctucanfd repos, CANopy). Papers/products/repos: 4 (IFS_vHIL, Tindell/Zephyr, Davis 2007, Stevie1704/sil). Basis is **vs thin corpus, not proof of novelty**.

## 4. Load-bearing claims
Hunter did not list them; all 14 claims are novelty, neighbor-fact or number claims (001-014). Checked 3 / failed 0 / unchecked 11.

| claim | status | note |
|---|---|---|
| clm_s4_1_03_001 no public QEMU timed-CAN patch found | unchecked | Absence claim; qemu-devel archive not searched by hunter, not searchable by me. The candidate's own assumption clm_s3s1_055 remains an assumption. My local greps found no field entry with CAN timing (consistent, weak). |
| 002 IFS_vHIL PR #178 timed arbitrated CAN bus in virtual time (Renode) | unchecked | **Key claim** (it removes "nobody has built a timed CAN bus" except "in QEMU"). PR not fetchable by me. |
| 003 IFS_vHIL issue #174 states the same problem | unchecked | |
| 004 Tindell 2020 prescribes queue-by-ID + single buffer + abort | unchecked | Blog not fetchable. Moves the driver design from "new" to "known fix". |
| 005 Zephyr #26541 / mbed #4090 | unchecked | |
| 006 NikhilGogu/qnx-ctucanfd README: no bit/bus timing in QEMU 6.2 | unchecked | README not fetchable. Field_scan has the entry but not that sentence. |
| 007 puranikyashaswin/qnx-ctucanfd README, 41/41 tests | unchecked | Not in field_scan at all (second repo found only by the hunter). |
| 008 CANopy runs dev-can-linux on kvaser_pci; an SJA1000 QNX driver already exists | unchecked | Field_scan row 04 ("CANopy runs QNX's libcan dev-can-linux under SLM") and SUB-can's example gene agree on dev-can-linux, but kvaser_pci/Deniz-Eren is not read by anyone first-hand in our files (stage0 [0035] "seen as search result only"). Load-bearing for "the driver half is a variant of existing work". |
| 009 candidate's G5 DDK-CAN citation (clm_s3s1_006) is inconsistent with stage-0 | verified, with correction | Local check: two claims quote the **same URL** at different page dates: clm_s3s1_006 (page updated 2026-01-29) lists Char/UART, I2C, SPI, HID, Input, Network and **no CAN**; clm_s5s0_0027 (page updated 2026-09-24) lists "Controller Area Network (CAN) DDK". These reconcile as two page versions, not a contradiction. Consequence: the candidate's G5 line "DDK guide updated 2026-01 documents CAN-class drivers" is **wrong as cited** (its own quote has no CAN; CAN appears only in the later version), and the "window" is not a January-2026 event. The CAN-listed fact itself rests on clm_s5s0_0027, which I could not re-fetch. |
| 010 other CAN entries are app-level, none models bus time | unchecked | Cites a QNX India repo; not fetchable. My local greps agree for this hackathon's field. |
| 011 not a saturation hit; nearest cluster SUB-can | verified_no_hit | saturation_map: SUB-can has 2 members and `in_saturation_top5: false` (verified). G2 (QEMU device-model patch + libcan driver + RTA calculator) and G3 (measured worst-case response vs analytic bound) match no top-5 example G2+G3 pair (S1's "PASS/FAIL in CI" is the closest G3 shape; its G2 is kernel-trace analysis). |
| 012 QEMU SJA1000 "no abort-transmission handling" (clm_s3s1_030) not re-verified | unchecked | Load-bearing for G2 part (1): the whole abort-swap design assumes the model needs an abort added. Both hunter and I were refused the raw source. The candidate's quoted code line (CMR bit 0 "Send transmission request" -> can_bus_client_send) does not itself show absence of an abort branch. Needs a fetch of hw/net/can/can_sja1000.c. |
| 013 135 bits worst case; k=16 -> ~2,160 bit-times, ~4 ms at 500 kbit/s | verified (arithmetic) | Recomputed: 11-bit frame, 8 data bytes: 34 + 64 + 13 + floor((34+64-1)/4) = 135; 16 x 135 = 2160 bit-times; at 500 kbit/s (2 us/bit) = 4.32 ms. Matches. These are derived numbers, not measurements (the claim says so). The Davis 2007 citation details were not fetched. |
| 014 Stevie1704/sil #153 planned timed-CAN FMU | unchecked | |

## 5. L1 co-sign (S7: pass)
**Agree**, with a flag. Rules snapshot: category = DDK-built drivers; CAN DDK is a listed class per clm_s5s0_0027 (page version 2026-09-24); the project "runs on QNX 8.0 ... including QEMU"; the QEMU timing patch is host-side GPL-2.0-derived software needing an open-source licence and build script in the repo; the video must show the Project functioning on the device and must not include third-party trademarks (QEMU, Linux names as text only). Flag: S7's pass depends on clm_s5s0_0027 (CAN listed), which I could not re-fetch, while the candidate's own cited page version shows no CAN. Two other hackathon repos already use libcan on QNX, which supports eligibility in practice. The "does the CAN DDK accept a PCI-attached controller" feasibility check S7 mentions is still open.

## 6. L2 recommendation
**blocked.** Max distance 3, verdict not 'exists', no verified saturation hit: no fail grounds. But 11 load-bearing claims are unchecked, including the two that decide how novel the candidate is (002 IFS_vHIL timed bus, 004 Tindell fix) and the one its G2 design depends on (012 SJA1000 model has no abort). To clear: fetch IFS_vHIL PR #178, Tindell's post, the two ctucanfd READMEs, dev-can-linux, and hw/net/can/can_sja1000.c.
Flags for the lead: (a) reword "nobody can catch it in emulation" to "not in QEMU"; (b) the G1 stake and the driver design are public (Tindell 2020, Zephyr #26541), so the delta is QEMU timing + QNX libcan + RTA check, not the idea; (c) fix the G5 citation (CAN docs appear only in the 2026-09-24 page version).
