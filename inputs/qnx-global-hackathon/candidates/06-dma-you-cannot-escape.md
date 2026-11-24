# Candidate 06: DMA you cannot escape

Source: the team's study "Winner Benchmarks & Studies" (Nov 23, 2026), section "Exceptional directions", group "Infrastructure directions". A direction, not a finished idea; the study pairs one device or infrastructure direction with two evidence layers. Category in mind: Low-level Software.

## Direction (verbatim)
Thesis. A DMA-capable driver whose device can touch only the buffers it was granted, proven by an adversarial device that tries Thunderclap-style attacks and is blocked and logged every time.
- Parts: DMA buffers from a typed-memory pool; per-client zero-copy buffers handed out as sealed, revocable shared-memory handles; smmuman grants for the device; a consumer for smmuman's log of rejected DMA that resets the device and revokes its buffers; an adversarial device model in QEMU that issues DMA outside its grants, overlapping descriptors and stale addresses after revocation; a least-privilege security policy.
- Proof that wins: every malicious DMA attempt blocked and logged across thousands of trials; canary memory in other processes never touched; the throughput cost of IOMMU translation; the time from revocation to the client losing access.
- Bar to clear: Thunderclap defeated IOMMU setups in four major operating systems; no QNX entry uses smmuman or shared-memory handles.
- Risks: whether smmuman is in the free SDP, and whether a QNX guest runs on QEMU's emulated VT-d; check both on day one.

## From the study's comparison table
- Group: Infrastructure
- Strongest proof: Every malicious DMA attempt blocked and logged
- QNX mechanisms it shows: smmuman, typed memory, sealed and revocable buffer handles, secpol
- Hardware: QEMU with an emulated IOMMU, or a board with an ARM SMMU
- Biggest risk: Whether smmuman is in the free SDP
- Criteria it lifts most: Innovation, Technological Implementation
