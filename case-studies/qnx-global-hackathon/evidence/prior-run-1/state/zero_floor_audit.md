# Zero-Floor Audit (Stage 0, P1 draft; S5 to verify against official pages; S13 to grade)

| # | Disqualifier | Source | How the plan complies |
|---|---|---|---|
| Z1 | Eligibility (18+, not in excluded jurisdictions, no BlackBerry/QNX/Devpost/judge ties) | rules s3 | Team must confirm on the form; not verifiable by swarm |
| Z2 | No financial/preferential support or commercial QNX license from Sponsor | rules s4 | Team must confirm; if any member builds QNX under a commercial license at work, ask organizers on Discord |
| Z3 | New work 2026-11-02..2026-12-15 (or significantly updated) | rules s4 | New repo, all code written in-window; git history kept (multi-commit) |
| Z4 | Must genuinely build for / run on QNX 8.0 | rules s5, clm_000009 | qcc/CMake QNX toolchain, buildfile/mkifs image, QEMU run in video |
| Z5 | Low-level Software = built with QNX DDK | rules s2, clm_000005 | Driver must use a DDK framework (SPI/I2C/char/io-sock/libcan/etc.) — candidates that are pure tooling or measurement must still ship a DDK driver |
| Z6 | Public repo + detectable OSS license; third-party code only per its license | rules s4/s5 | Pick license compatible with any borrowed code; GPL-2.0 driver code linked with QNX libs is a risk (cand_0_04) |
| Z7 | Video < 3 min, public YouTube, shows project functioning on its device, no unlicensed music/trademarks | rules s5 | QEMU screen capture; no music or licensed track |
| Z8 | Build/run instructions naming QNX version, target (QEMU), toolchain | rules s5 | README section |
| Z9 | Submission frozen at 2026-12-15 14:00 ET | rules s1 | Submit early (hedge) |
| Z10 | Uncommon hardware -> sponsor may ask for physical access | team report | QEMU-only avoids this |
| Z11 | QNX Everywhere non-commercial license terms | qnx.software licensing | Non-revenue project; no redistribution of SDP binaries in repo beyond what license allows |
| Z12 | AI tools disclosure on form | form | Honest list |
| Z13 | Law 10: borrow principles from benchmarks, never their code | protocol | Provenance log in repo |

Per-candidate rule risks (to be verified by S5/S13):
- 01 zonal Ethernet, 02 TPM, 03 instant-on, 09 silicon latency: proofs as written need boards/instruments -> must show a QEMU form (emulated device model) or rank lower (team decision).
- 04 foreign drivers: license (GPL-2.0) risk; "built with the DDK" interpretation risk if the product is a shim.
- 06 DMA: availability of smmuman in the free SDP and of a QNX guest on QEMU emulated VT-d/SMMU unverified.
- 07, 08, 09 evidence layers: need a DDK driver underneath to qualify for Low-level Software.
