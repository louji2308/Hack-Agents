# Incumbent teardown (RE-8): QEMU emulated devices the frontier directions need (TPM-on-SPI, CAN, 10BASE-T1S, VT-d / SMMUv3)

Thread: refs_lineage_frontier (batch: Frontier hardware). Seat: S5. Accessed 2026-11-24. Not a hackathon entry: this is prior art and the bar. Placed entries: 0. Non-winner entries: 0.
This is a capability check rather than a product teardown; it answers which QEMU devices exist as of QEMU master 11.1.91 (HEAD 2bfbe39d, 2026-11-23, clm_s1rlf_38).

Claim ids are in /workspace/corpus/staging/s1_refs_lineage_frontier.claims.jsonl (prefix clm_s1rlf_). Anything without a claim id is labelled inference.

## Results
| Need | In QEMU master? | Evidence | Claim ids |
|---|---|---|---|
| SPI-attached TPM (TIS over SPI) | NO. TIS exists as ISA (pc/q35), sysbus (Arm virt) and I2C (aspeed boards; TPM 2 only); CRB and SPAPR also exist | hw/tpm/meson.build; docs/specs/tpm.rst; grep for tis+spi finds nothing | 39 |
| swtpm backend | YES (socket/chardev backend; used with TIS/CRB/I2C front ends) | swtpm README; docs/specs/tpm.rst examples | 39, 40 |
| CAN controller on SPI (MCP2515/MCP251x/MCP2518) | NO | grep over hw, include, docs returns 0 files | 42 |
| Any CAN device | YES, none on SPI: SJA1000 (kvaser_pci, pcm3680_pci, mioe3680_pci), CTU CAN FD (ctucan_pci), xlnx-zynqmp-can, xlnx-versal-canfd, flexcan; can-bus + can-host-socketcan | hw/net/can/meson.build; docs/system/devices/can.rst | 41 |
| 10BASE-T1S / TC6 MAC-PHY | NO | grep for lan865x, lan8650, oa_tc6, OPEN Alliance, ADIN2111/1110 returns 0 files | 43 |
| SPI controllers to hang a custom device on | YES: bcm2835_spi (Raspberry Pi), pl022, imx_spi, xilinx, sifive, stm32f2xx and others; peripherals must be written | hw/ssi/meson.build | 44 |
| Emulated VT-d | YES: hw/i386/intel_iommu.c, only on -machine q35 | QEMU source and manual | 45, 46 |
| Emulated SMMUv3 | YES: hw/arm/smmuv3.c, -machine virt,iommu=smmuv3 (one machine-wide instance) | docs/system/arm/virt.rst | 45 |
| QNX 8.0 guest able to use them | UNTESTED. smmuman's documented targets are real hardware or a guest under the QNX Hypervisor with vdev-smmu | QNX smmuman guide | 47, 50 |

## What this means for the directions (inference, from the table above)
- Zonal Ethernet on SPI (cand 01): needs a self-written TC6 MAC-PHY SSI model; the Linux driver and the QNX driver can both bind to that one model, which is also the trace-equivalent idea.
- Hardware root of trust (cand 02): no SPI TPM. The in-tree TIS options are MMIO (sysbus on Arm virt) or I2C (aspeed). A TPM-over-SPI story on QEMU needs a new TIS-SPI front end over the existing TIS core and swtpm; a QNX driver over MMIO or I2C is possible without new QEMU code but then does not use the SPI framework. tpm2-tss has had a QNX build since 2019 (clm_s1rlf_53).
- Instant-on / CAN (cand 03): QNX's sample CAN driver targets MCP2515 over SPI on a Raspberry Pi 4 (clm_s1rlf_25); QEMU only offers PCI/SoC CAN cores, so a QEMU run needs a different driver (SJA1000/CTU CAN FD) or a custom MCP2515 model. A rival entry already uses ctucan_pci (clm_s1rlf_54).
- DMA containment (cand 06): QEMU has both IOMMU models, QNX documents smmu-vtd.so and smmu-armsmmuv3.so, but the pairing is unproven; run a spike before committing (see qnx-smmuman.md).
- QNX 8.0 on QEMU is a known path: community qemu-virt BSP and the generic x86_64 BSP (clm_s1rlf_52).

## What I could not reach
QEMU release notes for planned features (no search of the mailing list for a pending TIS-SPI or MCP2515 patch series); results above describe master only.
