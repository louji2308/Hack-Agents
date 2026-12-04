# Candidate 02: Hardware root of trust

Source: the team's study "Winner Benchmarks & Studies" (Nov 23, 2026), section "Exceptional directions", group "Device directions". A direction, not a finished idea; the study pairs one device or infrastructure direction with two evidence layers. Category in mind: Low-level Software.

## Direction (verbatim)
Thesis. A TPM 2.0 driver over SPI that measures the boot image and every driver as it starts, so a remote verifier can prove which drivers a QNX system is running.
- Parts: the TCG SPI transport on QNX's SPI driver kit; a resource manager at /dev/tpm0 that accepts TPM command buffers; a port of tpm2-tss through its platform-independent SPI helper or a device-file interface; boot-script hooks that hash the image and each driver binary into PCRs with an event log; a host verifier that checks quotes; secpol rules so only named processes reach the TPM; pathtrust for executables.
- Proof that wins: attestation passes for the golden image and fails when one driver binary changes by one byte; the event log replays to the PCR values; boot-time cost of measurement in milliseconds; the TPM driver restarts without losing the log.
- Bar to clear: Linux's tpm_tis_spi driver and tpm2-tss. No QNX TPM support turned up; QNX itself cites ISO/SAE 21434 cybersecurity for its safety OS, so the story fits the market.
- Risks: a TPM module for the Raspberry Pi header; the depth of the tpm2-tss port.

## From the study's comparison table
- Group: Device
- Strongest proof: Attestation fails when one driver byte changes
- QNX mechanisms it shows: SPI driver kit, resource manager, secpol, pathtrust, boot image
- Hardware: An SPI TPM 2.0 module
- Biggest risk: Depth of the tpm2-tss port
- Criteria it lifts most: Potential Impact, Innovation
