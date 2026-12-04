# TPM Broker for QNX 8.0: one TPM 2.0, many processes, nothing left behind

A QNX resource manager owns the TPM and gives each process that opens it a private, isolated session.
If a process is killed, the broker flushes everything it held, so the TPM returns to zero leaked handles.
A boot-time measurement log replays to the TPM's PCRs, a host tool checks the signed quote, and secpol decides who may run which TPM command.
Today this works only as a host-level prototype on a software TPM in a Linux sandbox. Nothing has run on QNX yet.

Citations in brackets use the short names listed under Sources.

## Page 1 — The verdict

### 1. Category of one
**Public pitch (the wording the Evidence Auditor requires):** "A QNX-native TPM 2.0 resource-manager broker with startup-time measurement and secpol command gating, proven with a host-verified attestation quote." [AUDL2 §3]

**Internal category sentence (scoped to the evidence):** the only TPM entry found in this hackathon's field scan that verifies, on a running TPM, that a killed QNX client leaves zero TPM handles behind, for QNX gateways and ECUs where several services share one TPM. "Only" refers to a search-based field scan where the TPM cell is empty, and absence is not proof [VERIFIED: AUDL2 §2, clm_s4_1_13_007]. Never put "only" in public material [AUD4 §7].

**Counterfactual.** Without a broker, processes share raw TPM access. In the spike, raw access leaked 3 of 3 transient slots after three kill -9s, and the surviving clients finished 0 of 70 operations [SPIKE: LOG, clm_s10_1_13_001]. On Linux the in-kernel RM (/dev/tpmrm0) or tpm2-abrmd does this job [VERIFIED: AUDL2 §1]. wolfTPM lists QNX as a platform. We did not read its QNX port and make no claim about its multiplexing or policy [AUDL2 §3].

### 2. Level verdict (Tier: T3 assumed, not confirmed. The brief does not state a Tier [BRIEF §6]; CAND G4 says the build needs T3 systems depth.)

| Gate | Status today | Evidence | What the build must prove |
|---|---|---|---|
| L1 Fit and Floor | **Conditional** (at-risk, medium) | L1S §3 cand_1_13; AUD4 §6 co-signs | A written organizer answer to Q1 (does a TPM resmgr or startup component count as "built with the DDK"?), a category-fit paragraph, named files, no QNX source in the repo, and the video showing QNX 8.0 on QEMU |
| L2 White space | **Conditional pass** | AUDL2 ("PASS, conditional on the reworded pitch"); public nearest distance 2 (wolfTPM), internal sibling cand_0_02 at 4 (5 under strict coding); no saturation hit; "pass vs a thin corpus" | Use the reworded pitch everywhere; get the lead's dedup ruling on 0_02/1_02/1_05; check the QNX Software Center for a shipped TPM driver (clm_s4_1_13_011, unchecked; if one exists, novelty dies) |
| L3 Demonstrated mechanism | **Not yet** | Host-level spike passed, but in Python on Linux [LOG] | The same seeded kill -9 test passing on QNX 8.0 in QEMU with a C resmgr (ocb_free flush), against a raw-access arm, plus hostile inputs, a secpol denial and a measured boot. The spike warns that its 0-leak result is "nearly structural (eager flush after every command)", so it is a weak test of difficulty [LOG] |
| L4 External validation | **Not yet** | Only an independent tool (tpm2_checkquote) agreed with the verifier [SPIKE: LOG] | Someone outside the team, or independent data, confirms the claim on the QNX build [PLANNED] |
| L5 Non-replicable | **Not yet** | Every layer already exists somewhere [DIST delta]; the team states no advantage [BRIEF §6]; one agent built the host prototype in about 25 minutes (10:39–11:04Z) [LOG] | Working QNX-native parts (pre-procnto measurement, OCB death flush, a per-command secpol gate) that take days of QNX-specific work to copy |
| L6 Inevitable choice | **Not yet** | No Deliberation Simulation has been run | At least 2 of 3 cold readers repeat the claim, cite a receipt, say why it is the only one and answer the hardest question [LADDER §1.4] |

**Level reached today: L2, conditional.** L1 and L2 both pass only once conditions that are not yet met are satisfied. L3 has host-level evidence only. A spike in a Linux sandbox is not proof on QNX, and swtpm is not a hardware root of trust.

### 3. Why now, and why us
**Window:** QNX 8.0 is free for non-commercial use [VERIFIED: BRIEF §2], and the DDKs arrived in QNX Everywhere in Jan 2026 (https://devblog.qnx.com/jan-2026-release-pi-5-images-ddks-developer-desktop-updates/, team report, a secondary source) [BRIEF appendix "Key dates"]. QNX's own secure-boot page (updated 2026-11-05) describes signature verification up to the IFS and does not mention TPM measurement (page-level reading) [VERIFIED: AUDL2 §1]. The CRA dates stay out until someone sources them [AUDL2 §2, clm_s4_1_13_014].
**Advantage:** the team has none on record. What the build itself creates is a seeded, hash-stamped receipt harness that already exists at host level (verify.sh prints the seeds and sha256 94c71025…dbae; two re-runs were identical [SPIKE: LOG]) and can be pointed at the QNX guest. If the startup hook works, the team also gets the QNX-native measurement, which can only be shown by someone who has rebuilt the BSP startup.

### 4. The receipt in one line
In 40 of 40 seeded runs on a real swtpm, the broker left 0 transient handles after three clients were kill -9'd, while raw shared access left 3 of 3 slots stuck and the survivors failed 70 of 70 operations [SPIKE: LOG, clm_s10_1_13_001].

### 5. Memory token
**"kill -9, zero left"**: a live handle counter falls back to baseline after a SIGKILL. CAND G6 proposed "Flip one bit, lose the quote", but that moment is the same as sibling 0_02's (G6 "same") and is "SHA-256 arithmetic (easy part)" [AUDL2 §4; LOG] [INFERENCE].

## Body

### 6. Fit to the judging criteria, the category and the bonus
- **Technological Implementation:** C resmgr, MMIO TIS client, startup hook, secpol policy and host verifier, each mapped to a file (startup/tpm_measure.c, drv/tpm_rm.c, policy/tpm.secpol, host/verify.py) [CAND G6–G7] [PLANNED]. A Python broker scores zero here: the rules require that the project "genuinely builds for or runs on QNX 8.0" [VERIFIED: BRIEF §5].
- **Design:** one-command build, a verifier CLI with clear OK/FAIL output, and a README file map [CAND G7] [PLANNED].
- **Potential Impact:** the market QNX serves (medical devices, factory floors, trains, robots, "more than 275 million vehicles") [VERIFIED: BRIEF §2]. Why QNX: one OCB per open() with cleanup on close, and secpol as least privilege per command [CAND G7]. The cleanup on client death is untested [SPIKE claim clm_s10_1_13_013].
- **Innovation & AI Creativity:** the weak line. Layer 2 is a "port of an established design to QNX resmgr form" [AUDL2 §3]. The innovation case rests on the QNX-native join: startup measurement + OCB-scoped sessions + a TPM-command secpol gate [DIST delta]. There is no AI in the product, so AI-tool use must be disclosed honestly [BRIEF §5].
- **Category (DDK).** The free DDK guide lists Char/UART, I2C, SPI, HID, Touch, Network and CAN [VERIFIED: FEAS §A, clm_s5s0_0027]. A TIS resmgr has no DDK class. The evidence treats this as at-risk, not fail, because QNX's guide says drivers "typically ... are implemented as resource managers" and the customizing-BSP guide treats startup as the main BSP component. Both of those come from search snippets the auditor did not check [L1S §1.3, §6]. Mitigation: a category-fit paragraph, named files, and Q1 sent to organizers with the answer pasted into the README [L1S §1.5]. A costly fallback is TIS over I2C with the I2C DDK, but that needs a QEMU Arm machine with an I2C controller QNX can drive (unverified) [FEAS §B 02].
- **Bonus:** Best Use of QNX-specific Technologies ($3,500) names resource managers, message passing, startup/boot customization and security policies, and the build uses all four [VERIFIED: BRIEF §3; CAND G7]. S7 rates this candidate "strongest" on that bonus [L1S]. A project may win only one bonus [BRIEF §3].

### 7. Zero-floor audit
| Rule | Plan |
|---|---|
| Genuinely builds for/runs on QNX 8.0 (Z4) | qcc build, mkifs image, `uname`/`pidin` and the broker process visible in the video [ZFA; L1S §1.5] |
| DDK requirement (Z5) | At-risk; mitigations in §6; ask Q1 in writing, as the rules require written clarification before the deadline [L1S §4; BRIEF appendix] |
| New public repo with a licence (Z3, Z6) | Repo created in the window; licence detectable in the About section; no SDK/DDK/BSP source committed; the build script fetches BSP parts (X1) [BRIEF §5; L1S §2] |
| Video under 3 minutes, public on YouTube, shown on its device, no logos or music (Z7) | Screen capture of QEMU only [BRIEF §5; L1S X3] |
| QEMU allowed | Yes: "on any target hardware QNX supports, including QEMU" [VERIFIED: BRIEF §7] |
| Build/run instructions (Z8) | README names QNX 8.0, QEMU x86_64 and the toolchain [BRIEF §5] |
| AI-tool disclosure (Z12) | Required free-text field; list the tools, including agent-written spike code [BRIEF §5] |
| Eligibility and no sponsor support (Z1, Z2) | The team confirms [ZFA] |
| Publishing numbers | The non-commercial licence treats "performance data, benchmark results" as BlackBerry Confidential Information (clm_s5s0_0021, unchecked) [S5CLM]. Our receipts are counts from our own code, not QNX performance figures, but **ask the organizers (L1S Q4)** before publishing anything |
| Provenance | All code is new, written in the window; the spike code was AI-written on 2026-11-24; no winner code reused [ZFA Z13] |

### 8. Mechanism, kill shot, spike results
**Mechanism (planned):** (1) a startup-time TIS client that extends PCRs with IFS digests and leaves an event log; (2) a resmgr with an OCB-scoped virtual handle table, ContextSave/Load/Flush around every command, and a flush on close or death; (3) a secpol check on the TPM command class; (4) a host verifier that replays the log against the quote [CAND G2].

**Kill-shot statement:** "Strip QNX and what is left is tpm2-abrmd/Linux tpmrm0 ... plus a boot-measurement-log verifier ... not new." If startup cannot host a TIS client, the measurement "degrades to 'first user process measures /proc/boot'", which is weaker because the measuring code itself goes unmeasured. "QNX is not decoration for the broker ... but the measured-boot half is decoration-adjacent unless startup integration works" [SPIKE: LOG kill_shot]. The product contains no ML model.

**Spike results** [SPIKE: LOG]. Linux sandbox, swtpm 0.7.3, tpm2-pytss 3.0.0, 2026-11-24. 8 clients × 6 objects against 3 transient slots:
| Run file (what it measures) | n | Result | Interval |
|---|---|---|---|
| out/leak_det.jsonl: handles left after 3 kill -9s at controlled hold points; 3 arms | 120 (40×3) | broker 0 (40/40), survivors 70/70; raw-greedy and raw-polite 3 (40/40), survivors 0/70 (0x902) | identical in every seed (structural) |
| out/leak_racy.jsonl: kills at random moments during a flood; 2 arms | 80 (40×2) | raw ≥1 leak in 33/40 (counts 0:7, 1:21, 2:11, 3:1); broker 0/40 | Wilson 95%: raw 68.0–91.3%; broker 0–8.8% |
| out/leak_brokerkill.jsonl: SIGKILL of the broker itself | 40 | 1 handle leaked in 36/40, 0 in 4/40; a restarted broker flushed exactly what had leaked in 40/40, leaving 0 | — |
| out/iso.jsonl: isolation and hostile input | 30 | cross-client handle use via the broker denied (0x18b) 30/30, raw allowed 30/30; Startup/Clear/ContextLoad/ContextSave/DA-reset denied 30/30 by a hard-coded allow-list, standing in for secpol; broker survived 20 malformed frames 30/30 | — |
| out/attest.jsonl: verifier verdicts | 40 seeds × 8 | golden accepted 40/40; one-byte tamper rejected and the exact component named 120/120; forged log, stale nonce and flipped signature byte each rejected 40/40; a changed **unmeasured** file was **accepted** 40/40 | named: 96.9–100% |
| out/broker_quote.jsonl: quote obtained through the broker | 30 | golden 30/30, tamper named 30/30 | — |
| baremetal QEMU probe (QEMU 8.2.2 tpm-tis) | 10 | bare-metal MMIO TIS PCR extend correct 10/10; SeaBIOS had already run Startup and extended PCR0 before the guest started | — |

**Not yet run on QNX:** TIS mmap from a QNX process (expect DID_VID 0x00011014); whether the BSP ships startup source that can be rebuilt; a TIS client before procnto; ocb_free on kill -9, including a client blocked inside the resmgr; secpol types and command gating (CAND's `secpol_check_permission` is unverified); HMAC/policy sessions (not implemented); a slow client stalling the single broker lock [LOG day_one_checks, hostile_input]. Design consequence: use PCRs 8–15 or replay the firmware log [SPIKE clm_s10_1_13_009].

### 9. Receipt stack
1. **Live demo:** on QNX in QEMU, the kill -9 counter returns to baseline and the verifier prints ATTEST OK/FAIL [PLANNED].
2. **Benchmark against baseline:** the 40-seed broker-vs-raw test re-run on QNX, with seeds and sha256 [PLANNED; host values in §8].
3. **External receipt:** tpm2_checkquote, an independent tool, run on the QNX-produced quote. In the spike it accepted golden 4/4 and rejected the forged log 4/4 [SPIKE]. Also the organizers' written Q1 answer [PLANNED].
4. **One disclosed limit, stated last:** swtpm is a software TPM, not a hardware root of trust; changes to unmeasured files pass; a broker crash drops every client's handles.

### 10. Live ablation
Toggle `BROKER=off`: same 8 clients, same seeds, same kill points, opening the TIS path directly. Expected, from the spike: **off** leaves 3 of 3 slots leaked and survivors 0/70 with TPM_RC_OBJECT_MEMORY; **on** leaves 0 leaked and survivors 70/70 [SPIKE]. The values must be re-measured on QNX. Second toggle, the policy: load a permissive secpol and a quote_t process's TPM2_Clear succeeds; load the real policy and it is denied and logged [PLANNED].

### 11. Distance report
Gene codes from DIST and AUDL2 §4 (S = same, A = adjacent, the rest different):
| Neighbour | Link | Distance | Gene-wise delta |
|---|---|---|---|
| cand_0_02 (internal, team direction 02) | internal file, unpublished | 4 (5 if G2 and G3 are coded "same") | G6, G7 S; G1, G2, G3, G8 A. 1_13 adds per-OCB handles, kill -9 flush and a command-class gate |
| wolfTPM | https://github.com/wolfSSL/wolfTPM | 2 | G1, G2, G4, G5 A. A library that lists QNX; its QNX depth is unknown |
| tpm2-abrmd / Linux RM | https://github.com/tpm2-software/tpm2-abrmd | 1 | G1, G2, G8 A. The same TAB/RM layer on Linux |
| go-tpm2 devtpm | https://github.com/go-tpm2/devtpm | 1 | G2, G3, G8 A. The quote+swtpm receipt is routine |
| Fraunhofer measured-boot-tools | https://github.com/Fraunhofer-AISEC/measured-boot-tools | 1 | G1, G2, G3 A. The verifier half already exists |
| **QSplintNX (this hackathon)** | https://github.com/Mariana-Codebase/qsplintnx | 1 | G2, G7 A. A secpol-closed, stateless broker gating on devctl codes, not TPM |
| **MD-Confirm RTOS (this hackathon)** | https://github.com/CenterDigitalTrust/MD-Confirm-RTOS | 0 | G1 A. Ed25519 attestation, TPM only as a listed feature (from the field scan, not re-fetched) |
| QNX 8.0 secure boot | https://www.qnx.com/developers/docs/8.0/com.qnx.doc.security.system/topic/manual/secure_boot.html | 1 | G1, G7 A. Verify-then-execute, no PCRs |

**Dedup.** cand_0_02's delta is "the port plus QNX-specific mechanisms, not the mechanism, the receipt or the demo" [DIST-0_02]. cand_1_02 adds deferral and a priority queue; it is "a refinement of supplied direction cand_0_02" [DIST-1_02]. cand_1_05 adds a TLA+ client-death model, "an instantiation delta" [DIST-1_05]. Carrying both 0_02 and 1_13 forward would be "a near-clone pair" [AUDL2 §4]. 1_13 absorbs the shared skeleton. The lead's ruling text was not among the files read for this dossier.

### 12. Backwards build plan (QEMU only; roles: builder = resmgr + startup, prover = harness + verifier, narrator = README + video)
- **Dec 15 (before 14:00 ET):** final check. No edits are possible after the deadline [BRIEF §5].
- **Dec 13–14:** submit early; three cold readers review page 1 and the video; fix what they miss.
- **Dec 11–12:** record the video, keep labelled fallback takes, publish on YouTube.
- **Dec 9–10:** README (category fit, build/run, file map, provenance, AI disclosure, limits), diagram, licence; verify.sh running against the guest.
- **Dec 6–8:** hostile inputs on QNX (malformed frames, quota flood, broker SIGKILL with flush-on-start under a supervisor, a client blocked in the resmgr, a per-command timeout for slow clients); ablation toggles.
- **Dec 3–5:** measurement: startup hook or fallback, event log, PCRs 8–15, host verifier on the QNX quote, one-byte flip.
- **Nov 30–Dec 2:** secpol: only the broker may reach the TIS; per-command-class gate; denials logged.
- **Nov 27–29 (top risk retired by day 6 of 21):** C resmgr with secpol_resmgr_attach, extended OCB, save/load/flush, ocb_free flush; the 40-seed kill -9 test on QNX against the raw arm.
- **Nov 25–26:** install the SDP; boot `mkqnximage --type=qemu` with tpm-tis + swtpm; read DID_VID from a QNX process; port tis_xfer; check the PCRs at boot; **decide startup hook or fallback by Nov 26**; send Q1 and Q4 in writing; create the public repo.
- **Nov 24 (today):** adopt the rewordings; dedup ruling; check the QNX Software Center (_011).

### 13. Not-Build list
No full TSS port (a thin client library only); no disk encryption or sealing; no ROM/bootloader chain or firmware measurement; no TPM 1.2, SPI TPM or PQC; no latency claims; no hardware [CAND G8]. Also: no brokering of HMAC/policy sessions (deny them and disclose it); no AK/EK enrolment [LOG]; no "hardware root of trust" or "only" wording [L1S; AUD4].

### 14. Demo script (2:50)
- **0:00–0:20** Split screen: QNX 8.0 console in QEMU (`uname`), 8 clients on the broker, three kill -9s, counter shows "leaked: 0"; host shows ATTEST OK. Caption: "QEMU + swtpm (software TPM)".
- **0:20–0:55** Ablation: BROKER=off, 3/3 slots stuck, survivors fail with 0x902; back on, 0 leaked.
- **0:55–1:25** The hard part, live: kill a client while its command is blocked inside the resmgr; slog2 shows ocb_free and the flush; `pidin` shows the broker alive.
- **1:25–1:55** A quote_t process tries TPM2_Clear: secpol denial, logged.
- **1:55–2:25** Flip one byte in the IFS, reboot: ATTEST FAIL names the component.
- **2:25–2:50** File map; the disclosed limits (software TPM, unmeasured files, broker crash); repo URL and the verify.sh sha256.
- **Fallback:** a labelled, timestamped recorded take of the same commands. If the startup hook fails, the screen says "measured by first boot process".

### 15. Champion kit (20 seconds)
"It's a QNX resource manager that lets many processes share one TPM safely. Kill a client with kill -9 and the TPM goes back to zero leaked handles. Without it, all three slots stay stuck and the other clients fail, 40 runs out of 40. It uses four of the QNX technologies the bonus names, and a host tool checks the quote. That's Technological Implementation and Best Use of QNX Technologies." Until the QNX run exists, the numbers are host-level.

### 16. Kill-shot Q&A
1. **"Isn't this just tpm2-abrmd?"** The broker layer is a port of an established design to QNX resmgr form [AUDL2 §3]. It works like /dev/tpmrm0, but the OS hands the broker the close when a client dies (to be shown on QNX). What QNX adds is the secpol command gate and the startup measurement [DIST].
2. **"wolfTPM already supports QNX."** wolfTPM lists QNX as a platform. We did not read its port and claim no novelty over it [AUDL2 §1, §3]. The broker governs sharing, which a client library does not address on its own [INFERENCE].
3. **"Is it built with the DDK?"** Not in one of the seven free classes [FEAS]. We argue driver = resmgr and BSP = startup, and we paste the organizers' written answer [L1S].
4. **"A software TPM proves nothing about trust."** Agreed for trust anchors: EK and AK enrolment are out of scope [LOG]. swtpm runs the real TPM 2.0 command semantics we test. The guest talks to QEMU's standard TIS at 0xFED40000 [VERIFIED: FEAS §B 02]. We make no hardware claim.
5. **"What if the broker dies or one client stalls?"** A broker SIGKILL leaked 1 handle in 36/40 runs, and flush-on-start recovered 40/40 [SPIKE]. Clients lose their handles, and we disclose that. The single lock lets one slow command stall everyone, which is why the build adds a per-command timeout (untested) [LOG].

### 17. Stakes
The person who loses is the product-security engineer on a QNX gateway or ECU who must share one TPM among the OTA client, key service, diagnostics and attestation agent, and who faces audit rework. The OEM loses if a compromised low-privilege service can issue TPM2_Clear-class commands. These stakes are qualitative; no cost figure is claimed [CAND G1]. The evidenced market is QNX's (275 million vehicles, medical, industrial) [VERIFIED: BRIEF §2]. **Real practitioner story: none obtained.** [PLANNED]: ask on the QNX Discord (https://discord.gg/Jj4EkkrFTT) for one consenting integrator. Nothing will be fabricated.

### 18. Hedges and uncontrollables
- **Eliminated:** overclaims ("only", "hardware", "no QNX-shipped equivalent"); hardware dependency; latency claims.
- **Reduced:** DDK fit (Q1, category paragraph, I2C fallback); startup (decided by Nov 26; the fallback is disclosed as weaker); broker crash (supervisor plus flush-on-start); the clone pair (drop 0_02).
- **Cannot control:** how judges read "built with the DDK"; when organizers reply; a TPM entry appearing later (the field scan is search-based); judges scoring only from the video [BRIEF §4]; how the licence is read on publishing numbers; a QNX-shipped TPM driver turning up (_011).
- **Strongest dissent:** "A judge will see a clean demo of well-known semantics; the novelty rests on QNX integration that this spike could not touch" [LOG demo_ware_risk]. It is overruled only if the Nov 27–29 QNX legs pass.

### 19. Evidence Auditor conditions still open
1. Use the required one-liner (§1) and never "only QNX TPM 2.0 stack" [AUDL2 §3; AUD4 §6].
2. Delete "no QNX-shipped equivalent". The optional replacement is: "wolfTPM (a userspace library) lists QNX among its platforms and tpm2-tss-engine has QNX build fixes; we did not check whether QNX or BSP vendors ship a TPM driver or broker."
3. wolfTPM: "lists QNX as a platform; we did not read its QNX port and make no claim about its multiplexing or policy."
4. Layer 2: "port of an established design to QNX resmgr form."
5. Layer 3: "like QSplintNX (same hackathon), a secpol-closed broker; ours gates on TPM command code and client identity."
6. Drop the CRA dates and the "QNX OS for Safety 8.0 ISO/SAE 21434" claim unless they are sourced (Regulation (EU) 2024/2847).
7. Secure boot: "the QNX secure-boot documentation describes signature verification up to the IFS and does not mention TPM measurement (page-level reading)."
8. Check for a shipped TPM driver (_011); get the lead's dedup ruling.
9. L1: category paragraph, named files, no SDK/BSP source (X1), Q1 asked.
10. Keep the G3 receipts in the future tense until they are measured on QNX (_015). Label the spike host-level [LOG].

## Sources
All paths are under `C:\Users\LOUJAN B\Workspace\grandmaster\`. RUN = `client\runs\sesn_01URhNys9ke1LgALWYmxs9hZ\workspace\workspace\`.
- BRIEF: `inputs\qnx-global-hackathon\hackathon_brief.md` (§1–7, plus the appendix sections "Key dates" and "Low-level Software")
- LADDER: [build specification](../../../docs/spec/build-file.md) §1.3–1.4; template `skills\dossier-template\SKILL.md`; rubric `rubrics\level6-dossier.md`
- CAND: `RUN\candidates\gen1\S4\tpm-measured-boot-broker.json`
- DIST: `RUN\candidates\distance\cand_1_13.json`; DIST-0_02, DIST-1_02, DIST-1_05: `RUN\candidates\distance\cand_0_02.json`, `cand_1_02.json`, `cand_1_05.json`
- AUD4: `RUN\candidates\audit\cand_1_13_stage4.md`; AUDL2: `RUN\candidates\audit\cand_1_13_L2_unblock.md`; L1S: `RUN\candidates\audit\L1_screen_S7.md`
- CLM: `RUN\corpus\staging\stage4_cand_1_13.claims.jsonl`
- FEAS: `inputs\qnx-global-hackathon\prior-run-1\state\stage0_feasibility_facts.md`; ZFA: `...\prior-run-1\state\zero_floor_audit.md`; S5CLM: `...\prior-run-1\corpus\staging\stage0_s5.claims.jsonl`
- LOG: `client\runs\sesn_01URhNys9ke1LgALWYmxs9hZ\threads\sthr_013L4LLAR9d2THfyg434mRcw.jsonl` (spike code, outputs, result JSON and claims clm_s10_1_13_001–013, all as recorded in the log; the sandbox files are not in the local snapshot). Session budget timing: `client\runs\sesn_01URhNys9ke1LgALWYmxs9hZ\events.jsonl`
- URLs, as recorded in the evidence files and not re-fetched: https://qnx.devpost.com/, https://qnx.devpost.com/rules, https://github.com/wolfSSL/wolfTPM, https://github.com/tpm2-software/tpm2-abrmd, https://github.com/tpm2-software/tpm2-tss-engine/releases, https://github.com/go-tpm2/devtpm, https://github.com/Fraunhofer-AISEC/measured-boot-tools, https://github.com/Mariana-Codebase/qsplintnx, https://github.com/CenterDigitalTrust/MD-Confirm-RTOS, https://www.qnx.com/developers/docs/8.0/com.qnx.doc.security.system/topic/manual/secure_boot.html, https://www.qnx.com/developers/docs/qnxeverywhere/com.qnx.doc.ddk/topic/about.html, https://www.qnx.com/developers/docs/qnxeverywhere/com.qnx.doc.qpg/topic/driver_Development.html, https://www.qnx.com/developers/docs/8.0/com.qnx.doc.neutrino.custom_bsp/topic/dev_process.html, https://support7.qnx.com/download/download/51624/BB_QNX_Development_License_Non-Commercial_License_Class_v6_2024-11-1.pdf, https://raw.githubusercontent.com/qemu/qemu/master/docs/specs/tpm.rst, https://devblog.qnx.com/jan-2026-release-pi-5-images-ddks-developer-desktop-updates/, https://discord.gg/Jj4EkkrFTT
