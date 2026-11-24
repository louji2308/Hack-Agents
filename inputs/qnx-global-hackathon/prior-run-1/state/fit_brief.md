# Fit Brief, Judging Router and Tier profile (Stage 0, P1 draft; S13 to audit)

Arena (Stage 2 skipped in MVP; default from team decision): **Low-level Software category x QEMU-only technology/completion proof**, positioned multi-prize: Best of Low-level ($4k) -> Grand Prize ($10k) path + **Best Use of QNX-specific Technologies** bonus ($3.5k) + optional Best Codelab bonus. [clm_000005, clm_000007, clm_000008, clm_000011]

## Per rubric line (stated weight 0.25 each; revealed weights pending Stage 1)
| Line | Where points come from | Proof type rewarded | Rule that could zero it |
|---|---|---|---|
| Technological Implementation (tie-break #1) | Non-trivial DDK driver that genuinely builds/runs on QNX 8.0; QNX APIs doing real work (resmgr, InterruptAttachThread, secpol, pulses); measured numbers | Code + measured results visible in a <3-min video and README map to files | Repo does not show it builds/runs on QNX 8.0 (clm_000009); Stage One fails "required APIs/SDKs"; Low-level not "built with the DDK" (clm_000005) |
| Design | A complete product experience: a user (driver integrator / safety engineer) gets a visible result end-to-end; CLI/dashboard; failure states on screen | Coherent end-to-end demo, one-command QEMU setup | Bare proof of concept; half-finished features |
| Potential Impact | Named QNX market (SDV, robotics, medical, industrial), named user, sized problem, explicit why-RTOS/why-QNX (fault isolation, determinism, certification path) | Credible specific case; external data or standards citations | "Could run anywhere"; nothing needs an RTOS |
| Innovation & AI Creativity | Non-obvious use of QNX; deep domain understanding; purposeful disclosed AI use | Something QNX has not shown before; distance from samples and field | Clone of a QNX sample; AI bolted on |

## Judging Router (funnel-protocol 7.10)
Mechanism = **rubric scoring by a sponsor-picked expert panel, async on video + README + repo**, possibly AI-assisted reading (clm_000012), judges need not run the code (clm_000003).
Emphasize: line-by-line rubric mapping in the submission text; first 20 s of video carry the claim; numbers on screen; "How it uses QNX" map to files/functions; Champion Kit for internal deliberation among QNX staff.
De-emphasize: unmapped brilliance; anything only provable by running it; hardware theatre (team is QEMU-only).

## Tier profile
Tier: **T3 assumed** (unattended; team asks for maximum engineering depth and sets tier-1 systems engineering as its bar). Tier edge = hardest shipped thing + one notch: unknown -> treat a full DDK driver + one evidence layer (fault injection, model checking or trace diff) as T3 core and a second evidence layer as the stretch. T1 variant to be produced for the winner.

## L1 gate table (A0.1) — one row per judging stage/criterion; every cell cites claim ids
| Row | Point source | Proof type | Zeroing rule |
|---|---|---|---|
| Stage One (pass/fail) | Project fits theme and applies required APIs/SDKs: QNX 8.0 + DDK driver [clm_000017, clm_000005] | Repo genuinely builds/runs on QNX 8.0 [clm_000009] | Fails pass/fail if QNX use is nominal [clm_000017, clm_000009]; Low-level entry not built with DDK [clm_000005] |
| Technological Implementation | Non-trivial working implementation using QNX 8.0 effectively [clm_000001] ; decides ties [clm_000018] | Code + video showing function on its device (QEMU) [clm_000010, clm_000016] | Video not showing project functioning on its device [clm_000010] |
| Design | Complete, coherent product experience [clm_000001] | Video + README; judges may not run code [clm_000003] | Not a hard zero; scored low if only a PoC [clm_000001] |
| Potential Impact | Credible specific case in a QNX market + why real-time QNX [clm_000001] | Description + video within 3 min [clm_000003] | Not a hard zero |
| Innovation & AI Creativity | Creative non-obvious use of QNX + domain understanding [clm_000001] | Description + video [clm_000003] | Not a hard zero; AI disclosure required on form [clm_000012 context; event.json rules.ai_disclosure] |
