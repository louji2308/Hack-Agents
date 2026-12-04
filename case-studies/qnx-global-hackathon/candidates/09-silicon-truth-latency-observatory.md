# Candidate 09: Silicon-truth latency observatory

Source: the team's study "Winner Benchmarks & Studies" (Nov 23, 2026), section "Exceptional directions", group "Evidence layers". A direction, not a finished idea; the study pairs one device or infrastructure direction with two evidence layers. Category in mind: Low-level Software.

## Direction (verbatim)
Thesis. Measure a driver's full path, from the device pin to the client thread, with an external instrument, for 100 million events or more under a described load, on QNX and on Linux PREEMPT_RT on the same board.
- Parts: an external stimulus and timestamp (a signal generator or second microcontroller toggling a pin, and a logic analyzer catching the driver's answering pin); three QNX paths compared (interrupt thread only, interrupt thread to client by pulse, client via MsgDeliverEvent()); a described load suite (lower-priority CPU hogs, memory bandwidth, storage, network flood); the equivalent Linux path on the same board; proactive tracing that saves the kernel trace whenever a sample crosses a threshold.
- Proof that wins: worst case and tail percentiles at 1 µs resolution over 24–72 hours, for both systems, with the worst QNX sample explained from its kernel trace.
- Bar to clear: OSADL's long-term monitoring; every latency number in the hackathon field comes from QEMU.
- Risks: Pi 5 GPIO sits behind the RP1 chip on PCIe, which adds latency; report it as a finding, and repeat on a Pi 4 if possible.

## From the study's comparison table
- Group: Evidence
- Strongest proof: 100 million samples, worst case explained from the kernel trace
- QNX mechanisms it shows: Interrupt-thread priorities, pulses, proactive tracing
- Hardware: Pi, a logic analyzer, a signal source
- Biggest risk: RP1 latency on the Pi 5; a fair Linux setup
- Criteria it lifts most: Potential Impact ("why QNX"), Technological Implementation
