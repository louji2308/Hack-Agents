# Candidate 05: Zero-loss driver resurrection

Source: the team's study "Winner Benchmarks & Studies" (Nov 23, 2026), section "Exceptional directions", group "Infrastructure directions". A direction, not a finished idea; the study pairs one device or infrastructure direction with two evidence layers. Category in mind: Low-level Software.

## Direction (verbatim)
Thesis. A driver crashes under load and comes back with zero client-visible errors and zero lost or duplicated requests, shown by a fault-injection campaign at MINIX scale on real hardware.
- Parts: a stable front process that owns the path and holds clients while the driver is down; a journal of configuration and in-flight requests; a replay contract that classes every operation as replayable or not, with sequence numbers to stop duplicates; device re-initialization and state rebuild; a supervisor (HAM or your own, with TimerTimeout() to catch hangs); a fault injector covering crashes, hangs, memory corruption and device errors returned by the twin; a harness that counts faults, crashes, restarts, client errors, losses and duplicates.
- Proof that wins: 100,000 or more injected faults with every outcome counted; a recovery-time histogram; zero client errors for replayable operations; every non-replayable case named and handled.
- Bar to clear: MINIX 3's 2.4 million faults; shadow drivers' 0.5 s recovery; the field's CAN FD driver, which loses frames queued in the dead driver; qnx-hotswap, which covers planned upgrades, not crashes.
- Risks: operations that cannot be replayed safely, such as a serial transmit; the replay contract must say so.

## From the study's comparison table
- Group: Infrastructure
- Strongest proof: 100,000 or more faults with zero client errors
- QNX mechanisms it shows: Stacked resource managers, message-passing semantics, HAM, TimerTimeout()
- Hardware: Any board and device
- Biggest risk: Operations that cannot be replayed
- Criteria it lifts most: Technological Implementation, QNX-specific bonus
