# Run 2 (Claude Code session, no Managed Agents spend) — field scan and shortlist

Date 2026-11-24. Category Low-level Software, QEMU only, 21 days to the Dec 15 deadline (team decisions in the brief).
This is a Stage 1/4/7-style pass done in one session. It is **not** a certified run: no Judge Simulator retrodiction,
no blind multi-seat generation, no spikes (no QNX SDP here). Every idea below is **L1–L2 at best** until the day-one
spikes run on a machine with QNX SDP 8.0. Evidence: `field_scan_broad_2026-11-24.txt`, `field_scan_targeted_2026-11-24.txt`.

## 1. What changed since run 1: the field

GitHub search, repos created since 2026-11-01 matching "qnx": **365**. Most are hackathon entries. Saturation by direction:

| Direction | Entries already public (examples) | L2 status |
|---|---|---|
| Kernel-trace analyzers / deadline / priority-inversion tools | ~20 (kevscope ×3, deadline-ci, qnx-trace-studio, pathfinder-qnx, qtrace, sendgraph, replique…) | Saturated |
| Porting assistants / linters / buildfile checkers / MCP servers | ~20 (qnx-porter, portpilot ×2, port8, qnxcheck, buildfile-lint ×3, qnx-mcp…) | Saturated |
| Driver crash → restart / hot-swap / record-replay | ≥6: `atss0/qnx-hotswap`, `Class-now/qshim` (fault injection + record/replay in front of an unmodified resmgr via `_RESMGR_FLAG_BEFORE`), `wongang2/qnx-phoenix-driver`, `Mizzen-Studios/canopy-qnx`, `SeongRaeNoh/cellguard`, `NikhilGogu/qnx-ctucanfd` | **Crowded** — candidate 05's core is now shown by others |
| Resource-manager fuzzing / contract checking | `itulo/resfuzz`, `mignoncharly/resmgrcheck`, `tgg49099-dotcom/qnx-qx-probe`, `Mariana-Codebase/qsplintnx` (virtual patching) | Crowded |
| virtio drivers | virtio-9p ×3, virtio-gpu (`Tradoooo/toile`), virtio I2C + SPI masters (`Marc-Dvci/Patchbay`) | Crowded |
| PCI / DMA on QEMU `edu` | `Mizzen-Studios/qnx-edu-kit` (codelab, no IOMMU) | Partly taken |
| **TPM / measured boot / driver attestation** | **0** (`qnx tpm`: 0 results; one camera-frame attestation app, not a TPM) | **Open** |
| **IOMMU / smmuman / DMA containment** | **0** | **Open** |
| **Rust or machine-checked (Kani/CBMC) QNX driver** | **0** | **Open** |
| **io-sock network driver** | **0** | **Open** |
| TC6 / 10BASE-T1S | 0 (but no QEMU model: run 1, 01) | Open but infeasible QEMU-only |

## 2. Tournament of the nine directions (QEMU-only, updated with the field)

Scores 1–5 are this session's judge-panel estimates against the four equal criteria, **uncertified** (Law 2: the
Judge Simulator was never certified). TI = Technological Implementation, D = Design, PI = Potential Impact, IN = Innovation.

| # | Direction | QEMU feasibility (run 1) | Field (now) | TI | D | PI | IN | QNX-bonus fit | Verdict |
|---|---|---|---|---|---|---|---|---|---|
| 02 | Hardware root of trust (TPM) | MED-HIGH (QEMU tpm-tis + swtpm) | **empty** | 4 | 4 | 5 | 4 | High (boot/mkifs, secpol, pathtrust, resmgr) | **Finalist (lead)** |
| 06 | DMA you cannot escape | MED, gated on smmuman | **empty** | 5 | 3 | 4 | 5 | Very high (microkernel, security) | **Finalist (gated)** |
| 08 | Proof-carrying driver | HIGH (proof layer) | **empty** | 5 | 3 | 3 | 4 | Medium | Evidence layer, pair with 02 or 06 |
| 07 | Trace-equivalent driver | MED-HIGH | empty for MMIO equivalence; trace tools saturated | 4 | 2 | 3 | 4 | Low | Evidence layer, pair with 02 |
| 05 | Zero-loss resurrection | HIGH | **crowded (≥6)** | 4 | 4 | 4 | 2 | High | Drop as headline; zero-loss is a delta over qshim/hotswap, not a category |
| 04 | Foreign drivers as processes | MED | io-sock already reuses FreeBSD | 3 | 3 | 4 | 3 | Medium | Drop (novelty + GPL risk) |
| 01 | Zonal Ethernet TC6 | LOW (no QEMU model) | empty | – | – | – | – | – | Infeasible under QEMU-only |
| 03 | Instant-on | LOW (minidrivers discontinued in 8.0) | — | – | – | – | – | – | Dead |
| 09 | Latency observatory | LOW (proof lost in QEMU) | — | – | – | – | – | – | Dead under QEMU-only |

## 3. Recommended idea (provisional, L2): **"Attested Driver Set" — a TPM 2.0 driver that proves which drivers a QNX system is running, and with which privileges**

**One sentence.** The first TPM 2.0 driver for QNX 8.0: it measures the boot image, every driver binary *and its
security policy* each time it starts or restarts, so a remote verifier can prove exactly which isolated drivers are
running — and a one-byte change to any of them turns attestation red, by name.

Built as the study's winning recipe: **one device direction (02) + two evidence layers (08 proofs, 07 trace
equivalence)**, all in the only white space that is both open in the field and keeps its strongest proof in QEMU.

- **Device.** QEMU `tpm-tis` (x86 q35, MMIO at 0xfed40000) backed by `swtpm` (run 1 claims 0039/0040). A QNX resource
  manager at `/dev/tpm0` (`secpol_resmgr_attach()`), interrupt via `InterruptAttachThread()`, TIS locality/burst-count
  state machine, command/response buffers through `devctl()`/`read`/`write`.
- **QNX-unique backbone (bonus prize).** A launcher in the mkifs boot script hashes the IFS and each driver binary into
  PCRs with a TCG-format event log before it starts; **re-measures on every restart** (drivers are processes on QNX —
  a property a monolithic kernel cannot offer per driver); measures each driver's **secpol policy** so the verifier
  attests privileges, not just code; pathtrust blocks unmeasured executables; only named processes may open `/dev/tpm0`.
- **Evidence layer 1 — proofs (08).** The TIS state machine and buffer handling as a portable core (C with CBMC, or
  no_std Rust with Kani) with harnesses for bounds, legal state transitions and "every receive gets exactly one reply".
- **Evidence layer 2 — trace equivalence (07).** Linux's mainline `tpm_tis` driver and the QNX driver drive the *same*
  QEMU device model; record MMIO traces of both for identical command scripts, normalize, diff, explain each divergence.
  Cheap here because the reference driver and the device model already exist.
- **Host verifier + dashboard (Design).** Checks quotes against the golden image; shows each driver green/red with its
  hash, policy hash and restart count.
- **Demo moment.** Flip one byte in one driver binary → reboot → verifier names that driver red. Then `kill -9` the TPM
  driver mid-quote → it restarts, the event log is intact (TPM state lives in the TPM), the next quote verifies.

**Why now (dated, sourced).** EU Cyber Resilience Act reporting obligations apply from 11 Sep 2026, main obligations
from 11 Dec 2027 ([Freshfields](https://www.freshfields.com/en/our-thinking/blogs/technology-quotient/cyber-resilience-act-reporting-obligations-take-effect-on-11-september-2026-102nzmk), [EC](https://digital-strategy.ec.europa.eu/en/policies/cra-reporting)).
UN R155 vehicle cybersecurity: **unverified in this session** — do not quote until sourced. QNX itself cites ISO/SAE 21434 (team study).

**Nearest neighbours (distance, unmeasured).** Linux `tpm_tis` + IMA (measures modules into one kernel; no per-driver
restart or per-driver privilege attestation); wolfTPM, whose v2.2 notes mention a QNX SPI HAL ([wolfSSL](https://www.wolfssl.com/wolftpm-v2-2-release/)) — a library talking to the chip, not a QNX
TPM driver or measured boot; a QNX Neutrino 7 product brief lists TPM among security features without detail
([brief](https://blackberry.qnx.com/content/dam/bbcomv4/qnx/software-solutions/embedded-software/qnx-neutrino-rtos/pdf/QNX-Neutrino-Product-Brief-v7.pdf)) — **must be resolved: if QNX ships TPM support privately, the "first" claim dies.**

**Hardest question and the honest answer.** "Isn't this Linux IMA on QNX?" — IMA attests *what code* loaded into one
kernel; this attests *each isolated driver's code and privileges, across restarts*. If a judge does not accept that
delta, the entry still stands as "the TPM driver QNX lacks" with proofs and register-level equivalence.

**Biggest risks.** (1) Stage One DDK fit: TIS-MMIO has no DDK guide (free DDKs: Char, I2C, SPI, HID, Touch, Network,
CAN) — frame it as a character-device resource manager per the DDK model, or ask organizers on Discord. (2) "Software
TPM" — the hardware root is swtpm in QEMU; say so plainly (Law 11). (3) tpm2-tss port depth — avoid by speaking raw
TPM2 commands for PCR_Extend/Quote, or port only the TCTI device layer.

## 4. Runner-up and hedge: **06 "DMA you cannot escape" + 08 proofs**

Higher Innovation ceiling and the purest microkernel story, and the field is empty. Gated by one fact: QNX's docs have
an "Installing SMMUMAN" page ([docs](https://qnx.com/developers/docs/8.0/com.qnx.doc.smmuman.user/topic/use/install.html)),
which suggests a separate package that may not be in the free licence. **Day-one spike decides:** if `smmuman` and
`smmu-vtd.so` are in the free SDP *and* a QNX 8.0 guest on QEMU q35 with `-device intel-iommu` starts smmuman and logs a
rejected DMA from a modified `edu` device, 06 becomes co-favourite. Otherwise 02 stands.

## 5. Day-one spikes (need a machine with QNX SDP 8.0; Law 5)

1. Boot `mkqnximage --type=qemu --arch=x86_64` on q35 with `-tpmdev emulator` + `-device tpm-tis` (swtpm); `pci-server`/ACPI sees the TIS region; read `TPM_DID_VID` from 0xfed40f00 with `mmap_device_memory()`.
2. Send TPM2_Startup + TPM2_PCR_Read by raw TIS from a QNX process; time it.
3. Same QEMU command line with a Linux guest; capture `-trace` MMIO for both; confirm the diff pipeline works on one command.
4. `find $QNX_TARGET -name 'smmu*'` and `which smmuman` (decides 06).
5. Ask on QNX Discord: does QNX ship TPM support (any version)? Does a TIS-MMIO resource manager count as "built with the DDK"?

## 6. What this session did not do (Law 12)

No certified Judge Simulator, no blind seats, no red team cross-examination, no spikes, no measured distance reports.
The Managed Agents swarm (Stages 3–9) should re-test this recommendation once a key is available; seed it with this
file and the scans via `run.py start --prior`.
