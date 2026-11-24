# Candidate 03: Instant-on device for QNX 8.0

Source: the team's study "Winner Benchmarks & Studies" (Nov 23, 2026), section "Exceptional directions", group "Device directions". A direction, not a finished idea; the study pairs one device or infrastructure direction with two evidence layers. Category in mind: Low-level Software.

## Direction (verbatim)
Thesis. Make a device useful within milliseconds of the kernel starting, before its full driver loads, then hand it to the full DDK driver without losing a single frame.
- Parts: the earliest start point available (a minidriver if 8.0's startup library still supports mdriver_add(), otherwise the first process in a trimmed boot image); a handoff region reserved at startup holding ring buffers and device state; a full driver that adopts the running device without resetting it, using sequence numbers; GPIO toggles at each boot stage, timed by an external analyzer; a relay that power-cycles the board for automated runs. A CAN controller on SPI, for which QNX publishes a sample driver, is a natural first device.
- Proof that wins: time from kernel entry, and separately from power-on, to the first frame handled; zero frames lost across the handoff over 1,000 or more automated boots.
- Bar to clear: QNX's own Instant Device Activation answered CAN within 30–100 ms of power-on, and the US rear-camera rule (FMVSS 111 <https://www.law.cornell.edu/cfr/text/49/571.111>) requires the image within 2.0 s of the start of a backing event.
- Risks: the Raspberry Pi firmware runs before the kernel, so the power-on number includes time you cannot control; access to BSP startup source.
