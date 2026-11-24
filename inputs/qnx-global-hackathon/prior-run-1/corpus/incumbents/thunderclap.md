# Incumbent teardown (RE-8): Thunderclap (NDSS 2019)

Thread: refs_lineage_frontier (batch: Frontier hardware). Seat: S5. Accessed 2026-11-24. Not a hackathon entry: this is prior art and the bar. Placed entries: 0. Non-winner entries: 0.
Claim ids are in /workspace/corpus/staging/s1_refs_lineage_frontier.claims.jsonl (prefix clm_s1rlf_). Anything without a claim id is labelled inference.

## What it is and how it works
An open-source FPGA research platform (University of Cambridge, with Rice and SRI) that plays a malicious PCIe peripheral. It started with raw memory probing of IOMMU windows, then ran a software model of an Intel 82574L (QEMU e1000e) on the FPGA CPU so that real drivers bind to it and expose shared I/O memory; attacks include sniffing VPN plaintext and hijacking kernel control flow within seconds (clm_s1rlf_32, 35).

## Figures the team study quotes, checked against the primary source
| Team study says | Primary source says | Status | Claim ids |
|---|---|---|---|
| An FPGA that plays a malicious DMA device | "Thunderclap, an open-source FPGA research platform we built" | VERIFIED | 32, 37 |
| Defeated IOMMU protection setups in Windows, macOS, Linux and FreeBSD | Compromises of macOS, FreeBSD and Linux, which "notionally utilize IOMMUs"; Windows "only uses the IOMMU in limited cases and remains vulnerable": most Windows versions had no IOMMU use at all, Windows 10 Enterprise used it only for VBS with one shared I/O page map | OVERSTATED for Windows (nothing to defeat on most builds) | 32, 33 |
| Cambridge, NDSS 2019 | NDSS 2019, San Diego, 24-27 Feb 2019 | VERIFIED | 32 |
| Which OSes, which IOMMU setups (asked in the thread) | Intel VT-d and AMD IOMMU; macOS 10.10-10.13, Ubuntu 16.04, Fedora 25, RHEL 7.1, FreeBSD 11, PC-BSD/TrueOS 10.3, Windows 7/8.1/10; Linux could use the IOMMU but did not enable it by default; Arm SMMU explicitly not studied | VERIFIED. QNX was not tested | 34, 36 |

## Where it breaks (limits and failure modes)
- Requires real PCIe/Thunderbolt hardware and an FPGA; the platform is not a QEMU artifact (35 notes it ran QEMU's model on the FPGA, not the reverse).
- Vendors responded: macOS 10.12.4 pointer blinding, Windows Kernel DMA Protection (37); the paper's 2016-2018 OS versions are dated.
- Windows 'defeat' is an unprotected default; quoting it as an IOMMU bypass would be wrong in front of a security-literate judge.

## What it leaves open for a QNX 8.0 driver built in 3 weeks on QEMU (inference unless a claim id is given)
- Thunderclap did not study QNX or Arm SMMU (34). A QNX smmuman result would be new ground, if smmuman works on an emulated IOMMU at all, which no source shows (clm_s1rlf_50). QEMU has VT-d and SMMUv3 models (45, 46).
- A device model in QEMU that issues out-of-grant DMA is a plausible adversary; Thunderclap's own richer attacks relied on a device model (35). But QEMU's IOMMU emulation fidelity for QNX's smmu-vtd.so is untested.

## Transferable principle
Attack your own containment with an adversary that behaves like a real device (driver-binding, descriptor games), not just random DMA addresses; and report which OS defaults leave the IOMMU off.

## Commoditized versus still fails
Commoditized: FPGA/PCILeech-class DMA attack tooling; QEMU as a device-model source. Still fails: a QNX result, and any independent verification that QEMU's vIOMMU enforces what smmuman programs.

## Counterfactual
Without the Windows row the paper's message is unchanged (IOMMU on != IOMMU used safely, shown on macOS/FreeBSD/Linux). Without the device model (stage 2), the paper reduces to prior-art memory scanning, so the device-model step is the load-bearing contribution.

## What I could not reach
thunderclap.io (unreachable), the paper's follow-ups, and any QNX-specific DMA-attack material.
