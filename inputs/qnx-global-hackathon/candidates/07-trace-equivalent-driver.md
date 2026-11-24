# Candidate 07: Trace-equivalent driver

Source: the team's study "Winner Benchmarks & Studies" (Nov 23, 2026), section "Exceptional directions", group "Evidence layers". A direction, not a finished idea; the study pairs one device or infrastructure direction with two evidence layers. Category in mind: Low-level Software.

## Direction (verbatim)
Thesis. Prove a new QNX driver drives the hardware exactly like a mature reference driver, register by register, instead of only showing that it works.
- Parts: one QEMU device model used by two guests (Linux with the reference driver, QNX with yours); MMIO and DMA trace capture for both; identical scenario scripts (initialization, normal I/O, injected errors, reset); a normalizer that names registers, collapses polling loops and allows reordering the device permits; a diff that classes every divergence as benign, timing or semantic; a hardware leg that records SPI or I2C bus traffic of both systems with a logic analyzer.
- Proof that wins: equivalence across every scenario, each divergence explained or fixed, and the bugs found in either driver listed.
- Bar to clear: SymDrive found interface violations by comparing Linux and FreeBSD drivers; Asahi and mmiotrace used traces to learn hardware. No QNX entry checks behavior against a reference.

## From the study's comparison table
- Group: Evidence
- Strongest proof: Register-level equivalence to a reference driver
- QNX mechanisms it shows: Correct driver-kit use, tracing
- Hardware: QEMU, plus a logic analyzer for the hardware leg
- Biggest risk: Finding a device QEMU models and QNX lacks
- Criteria it lifts most: Technological Implementation
