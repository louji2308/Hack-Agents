# Candidate 01: Zonal Ethernet on one SPI link

Source: the team's study "Winner Benchmarks & Studies" (Nov 23, 2026), section "Exceptional directions", group "Device directions". A direction, not a finished idea; the study pairs one device or infrastructure direction with two evidence layers. Category in mind: Low-level Software.

## Direction (verbatim)
Thesis. Bring 10BASE-T1S, the multidrop Ethernet that zonal vehicles use to reach sensors and actuators, to QNX 8.0 through an OPEN Alliance TC6 MAC-PHY driver.
- Parts: a TC6 transport on QNX's SPI driver kit (data chunks, control transactions, status and interrupt handling); the MAC-PHY register model; an io-sock network driver so every socket program works unchanged; an interrupt service thread for the MAC-PHY's interrupt line; collision-avoidance (PLCA) settings exposed through devctl(); PTP hooks through io-sock's PTP module if the chip timestamps.
- Proof that wins: frames exchanged with a Linux node running the mainline LAN865x driver on the same pair; zero loss over hours; throughput against the 10 Mb/s line rate with SPI overhead shown; bounded medium-access delay measured on the wire; the driver restarted under traffic with the link recovering on its own.
- Bar to clear: Linux's TC6 framework and LAN865x driver, merged in 2024. No QNX support turned up in this research.
- Risks: the board, and SPI throughput on a Raspberry Pi.

## From the study's comparison table
- Group: Device
- Strongest proof: Interoperates with Linux nodes on one pair, zero loss, bounded access delay
- QNX mechanisms it shows: SPI driver kit, io-sock, PTP module, interrupt threads, restart
- Hardware: A 10BASE-T1S MAC-PHY board per node, plus a Pi
- Biggest risk: Board cost and SPI throughput
- Criteria it lifts most: Potential Impact, Technological Implementation
