# Candidate 08: Proof-carrying driver

Source: the team's study "Winner Benchmarks & Studies" (Nov 23, 2026), section "Exceptional directions", group "Evidence layers". A direction, not a finished idea; the study pairs one device or infrastructure direction with two evidence layers. Category in mind: Low-level Software.

## Direction (verbatim)
Thesis. The driver's core (rings, descriptors, state machine, register access) ships with machine-checked properties, the way Firecracker's virtio code does, and still runs on QNX 8.0 as a normal resource manager.
- Parts: typed register accessors generated from a machine-readable register description, so driver logic never shifts or masks raw values; a portable core with no OS calls, in no_std Rust (supported on QNX 8.0) or C; a thin QNX shim for the resource manager, interrupt thread and typed memory; proof harnesses for bounds, overflow, ring ownership, legal state transitions and QNX API rules (every receive gets exactly one reply); proofs in CI on every commit; a second implementation to track performance as (Rust − C) / C on hardware.
- Proof that wins: a list of harnesses and the properties they prove; the bugs the prover caught during development; performance parity on silicon.
- Bar to clear: Kani on Firecracker; Pancake's verified Ethernet driver; nothing comparable in the field. Rust on QNX 8.0 is tier 3 with incomplete std, so a working Rust driver is itself pioneering.

## From the study's comparison table
- Group: Evidence
- Strongest proof: Machine-checked properties plus performance parity
- QNX mechanisms it shows: no_std Rust on QNX 8.0, resource-manager rules
- Hardware: Any
- Biggest risk: Toolchain and proof effort
- Criteria it lifts most: Technological Implementation, Innovation
