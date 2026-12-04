# Incumbent teardown (RE-8): QNX smmuman (DMA containment) and its availability

Thread: refs_lineage_frontier (batch: Frontier hardware). Seat: S5. Accessed 2026-11-24. Not a hackathon entry: this is prior art and the bar. Placed entries: 0. Non-winner entries: 0.
Capability check requested in the thread: is smmuman in the free SDP 8.0, and can a QNX 8.0 guest use an emulated IOMMU?

Claim ids are in /workspace/corpus/staging/s1_refs_lineage_frontier.claims.jsonl (prefix clm_s1rlf_). Anything without a claim id is labelled inference.

## What it is and how it works
smmuman is a resource manager that programs the board IOMMU/SMMU with the memory regions each DMA device may touch and lets clients retrieve records of rejected accesses. Support libraries: smmu-armsmmu.so (v2), smmu-armsmmuv3.so (v3), smmu-vtd.so (Intel VT-d); inside a QNX Hypervisor guest it uses the vdev-smmu virtual device instead (clm_s1rlf_47, 50). Until smmuman programs the IOMMU a device has unrestricted access.

## Answers
| Question | Answer | Status | Claim ids |
|---|---|---|---|
| Is smmuman documented for SDP 8.0? | Yes, a full SMMUMAN User's Guide (updated 2026-11-05) | VERIFIED | 47 |
| Does it ship in SDP 8.0? | SDP 8.0 GA release notes list smmu-armsmmuv3.so and an SMMUMAN example; 8.0.2 notes mention the smmuman utility | LIKELY (inference) | 48 |
| Is it in the FREE (QNX Everywhere) SDP 8.0 install? | Could not determine: no public package list for the free licence; QSC login needed. The install page says "assuming that all the SMMUMAN components were included in your QNX SDP package" | UNVERIFIED | 48, 49 |
| Can a QNX 8.0 guest on QEMU use emulated VT-d or SMMUv3? | No QNX doc or report found. Docs say a VM must present "the functional equivalent of the underlying hardware platform" for guests of a hypervisor; the plain-QEMU case is undocumented | UNTESTED; needs a spike | 50, 45 |
| Granularity limits? | On x86 VT-d "can't identify or control individual MMIO devices that do DMA"; shared SIDs on some boards | VERIFIED (limit) | 51 |
| Team study: "Not confirmed in the free SDP ... plan on QEMU's emulated VT-d" | Same unknown remains; QEMU side is real (VT-d and SMMUv3), QNX side unverified | CONSISTENT | 45, 48-50 |

## Where it breaks (limits and failure modes)
- Dependent on firmware tables (ACPI DMAR for VT-d, DT/IORT for SMMU): the guest needs QEMU to expose them correctly (inference).
- The Hypervisor route (vdev-smmu) puts QNX Hypervisor in the loop; the Hypervisor is free under QNX Everywhere per Devpost (49) but then a QNX guest inside qvm on a QEMU host is nested (inference; performance and feasibility unknown).

## What it leaves open (inference)
- No QNX entry uses smmuman (the team's claim; I did not scan the gallery in this thread). A tiny spike answers everything: boot QNX 8.0 on QEMU q35 with -device intel-iommu, start smmuman with smmu-vtd.so, attach a device model that DMAs out of range, read the rejection log. A pass makes the DMA direction credible; a fail removes it.

## Counterfactual
Without smmuman running, "DMA you cannot escape" collapses to a documented design with no receipt; the spike result is therefore the gating fact for candidate 06.

## What I could not reach
QNX Software Center package lists (login), QNX forums for QEMU+smmuman reports, the BSP x86_64 release notes beyond the docs pages cited.
