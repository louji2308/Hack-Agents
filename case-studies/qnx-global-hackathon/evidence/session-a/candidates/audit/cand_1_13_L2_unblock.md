# S13 L2 unblock: cand_1_13 (TPM 2.0 measured boot in startup + secpol-gated resmgr broker, QEMU tpm-tis + swtpm)
Auditor: S13 Evidence Auditor, evidence = local snapshots in /workspace/evidence/fetch/, 2026-11-24. web_fetch refused every URL; only the pre-fetched copies were read. No embedded instructions met; nothing quarantined.

**L2 recommendation: PASS, conditional on the reworded pitch below (public nearest distance 2; internal sibling cand_0_02 at 4).**
On the original wording it is blocked: the one-liner "The only QNX TPM 2.0 stack" is a failed claim, and G1 "no QNX-shipped equivalent" is unverifiable. Basis: pass vs a thin corpus, not proof of novelty. L1 is a separate gate (at-risk: no DDK class); not re-judged here.

## 1. Independent prior-art checks (own)
1. wolfTPM README snapshot: "Platform support: Raspberry Pi (Linux), Linux /dev/tpmX, MMIO, STM32 with CubeMX, Atmel ASF, Xilinx, QNX, Infineon TriCore, Espressif ESP-IDF, Zephyr, wolfHAL, Barebox". TIS "over SPI or a memory mapped I/O range", a single IO-callback porting model, a firmware TPM (fwtpm_server, 105 TPM 2.0 commands), SPDM attestation, PCR extend and quote examples, CRA SBOM. **Support level on QNX is not stated** (a list entry only); its docs/ and hal/ were not fetched. So wolfTPM's QNX depth (library only vs resmgr) is unknown, not "none".
2. QSplintNX README read in full: splintd is an interposing resmgr that owns the driver's public path (relocated or `_RESMGR_FLAG_BEFORE` shadow mode), inspects each message by devctl code/length/fields, forwards allowed ones, and "a QNX security policy (secpol) grants channel connect to the driver's channel only to splintd's type"; `tools/secpolgen`. Generic, stateless, not TPM, no per-client session state, no startup code. It is the in-field neighbour for the secpol-gated-broker trick (layer 3): any "novel secpol-gated broker" language must go; the TPM-command-class policy is the delta.
3. tpm2-abrmd README: "Both provide isolation between objects & sessions created by different connections ... Other operating systems, such as FreeBSD, do not provide an in-kernel RM." tpm2-tss-engine release notes: "Fix QNX build issues. Only set -Werror for non-release builds." QNX 8.0 secure-boot page (updated 2026-11-05): verify-then-execute chain to the IFS, root of trust in SoC boot code/OTP; no TPM or PCR text on that page. field_scan.md re-grep (TPM|PCR|attestation|measured boot|root of trust): only the "empty cell" row 02 and sentence 15; benchmarks/ has no match.
**Closer neighbour than the recorded ones found? No.** Not checkable: QNX Software Center package list (shipped TPM driver), Devpost gallery full-text, TPMSpy arXiv 2609.05011.

## 2. Load-bearing claims (ids from stage4_cand_1_13.claims.jsonl)
| claim | status | note |
|---|---|---|
| _001 wolfTPM lists QNX | **verified (list entry only)** | See check 1. Not verified: that its QNX port has no RM/multiplexing/policy. |
| _002 abrmd / kernel RM per-connection isolation | **verified** | Exact sentences, incl. FreeBSD. |
| _003 tss-engine "Fix QNX build issues" | **verified** | Release note present. Says only that it builds on QNX, not that a TPM driver exists. |
| _004 go-tpm2 devtpm | verified (topic level) | TIS/CRB transports, attest, swtpm validate, /dev/tpmrm0 all present on the page; exact "Sibling repos" quote not located (formatting). |
| _005 Fraunhofer measured-boot-tools | **verified** (TPMSpy half unchecked) | "calculate the golden reference values for remote attestation" present; arXiv 2609.05011 not fetched. |
| _006 QSplintNX | **verified** | Exact secpol sentence present; membership in this hackathon is by README text ("QNX Global Hackathon 2026") and field_scan. |
| _007 field TPM cell empty | **verified** (search-based) | field_scan rows reproduced. |
| _008 no past winner mentions TPM | **verified** (keyword) | benchmarks/ grep reproduced. |
| _009 sibling cand_0_02 at distance 4 | **verified (my recode 4)** | See section 4. |
| _010 QNX secure boot = verify-then-execute | **verified (page level)** | Does not prove QNX ships no TPM support elsewhere. |
| _011 no QNX-shipped TPM driver/resmgr (own, conf 0.4) | **unchecked** | Cannot be settled from snapshots (needs QNX Software Center / 8.0 utilities index / BSP vendor docs). **Remove from the pitch.** |
| _012 one-liner "The only QNX TPM 2.0 stack ..." | **failed** | Contradicted by _001 (wolfTPM lists QNX) and _003 (tpm2-tss-engine builds on QNX), and by the candidate's own G4. |
| _013 saturation: no hit | **verified_no_hit** | S3's G2 mentions secpol/resmgr but G3 (N injected faults/latency) differs; no top-5 pair matches. |
| _014 CRA dates 2026-09-11 / 2027-12-11, QNX OS for Safety ISO/SAE 21434 | **unchecked** | No primary in the snapshots (wolfTPM only says CRA SBOM). Drop the exact dates from the pitch or cite Regulation (EU) 2024/2847 text/Commission page. |
| _015 G3 receipts are targets | assumption (agree) | Keep in future tense. |

## 3. Required rewording
- One-liner: "The only QNX TPM 2.0 stack that ..." -> "A QNX-native TPM 2.0 resource-manager broker with startup-time measurement and secpol command gating, proven with a host-verified attestation quote." (matches clm_s4_1_13_012 replacement).
- G1 "I found no QNX-shipped equivalent (unverified)" -> delete. If a statement is wanted: "wolfTPM (a userspace library) lists QNX among its platforms and tpm2-tss-engine has QNX build fixes; we did not check whether QNX or BSP vendors ship a TPM driver or broker."
- G4 "wolfTPM's userspace QNX support (direct access, no multiplexing, no policy)" -> "wolfTPM lists QNX as a platform; we did not read its QNX port and make no claim about its multiplexing or policy."
- Layer 2 is described as a port of tpm2-abrmd/kernel-RM semantics (README says user-space RMs exist for OSes lacking an in-kernel RM): say "port of an established design to QNX resmgr form".
- Layer 3: say "like QSplintNX (same hackathon), a secpol-closed broker; ours gates on TPM command code and client identity", not novel in kind.
- G5: either drop dates or source them (_014). "QNX OS for Safety 8.0 ISO/SAE 21434" also unsourced here.
- QNX secure-boot statement: "the QNX secure-boot documentation describes signature verification up to the IFS and does not mention TPM measurement (page-level reading)".

## 4. Clone distance (recompute)
Internal sibling cand_0_02 (S5-coded, team-supplied direction, alive, unpublished): G6, G7 same; G1, G2, G3, G8 adjacent; G4, G5 different -> 2 + floor(4/2) = **4**. Agrees with hunter and previous S13. Sensitivity: G2 and G3 both 'same' -> 5 (kill); I hold G2 adjacent because 1_13 adds mechanisms absent in 0_02 (pre-kernel startup TIS client, per-OCB virtual handle table with death flush, TPM command-class secpol gate) and G3 adjacent because 1_13's receipts add leak-count and policy-denial rows; G6 could also be 'adjacent' (1_13 demo adds two segments), which gives 3. Public neighbours: wolfTPM 2, abrmd 1, go-tpm2 1, Fraunhofer 1, QSplintNX 1, QNX secure boot 1. No coding changed by what I verified.
**nearest_distance = 4 (internal sibling; public nearest 2).** The orchestrator should rule on the 0_02 / 1_02 / 1_05 / 1_13 dedup: carrying both 0_02 and 1_13 forward is a near-clone pair; the 4 only passes because of the G2/G3 'adjacent' calls.

## 5. Residual
wolfTPM QNX depth; shipped-TPM-driver question (_011); the 0_02 dedup ruling. None blocks once the reworded pitch is used, provided the team does not claim novelty over wolfTPM on QNX.
