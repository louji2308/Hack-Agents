# Candidate 04: Foreign drivers as isolated QNX processes

Source: the team's study "Winner Benchmarks & Studies" (Nov 23, 2026), section "Exceptional directions", group "Device directions". A direction, not a finished idea; the study pairs one device or infrastructure direction with two evidence layers. Category in mind: Low-level Software.

## Direction (verbatim)
Thesis. Run unmodified driver source from another OS as an isolated, restartable QNX process, the way io-sock already reuses FreeBSD network drivers, and grow QNX's driver catalog without rewrites.
- Parts: a thin shim for the source OS's driver API (memory, locks, timers, work queues, interrupts mapped to interrupt service threads, its DMA API mapped to typed memory, device discovery mapped to the PCI server or the device tree); build tooling that compiles driver sources untouched; a resource-manager front end that maps the driver's class to a QNX interface; one foreign driver per process with secpol and restart; the source project's own conformance tests.
- Proof that wins: two or three drivers running with zero lines changed; performance against a native QNX driver; a foreign driver crashing and restarting without affecting anything else.
- Bar to clear: io-sock, which QNX built on FreeBSD 13.2 for networking. Genode's driver environments and FreeBSD's LinuxKPI are known approaches, not reviewed here.
- Risks: licensing (GPL-2.0 driver code linked with QNX libraries needs advice, so dual-licensed or BSD drivers are safer); scope.
