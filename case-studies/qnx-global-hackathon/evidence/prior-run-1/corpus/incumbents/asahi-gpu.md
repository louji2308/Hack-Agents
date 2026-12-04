# Incumbent teardown (RE-8): Asahi Linux GPU driver (Apple M1)

Thread: refs_test_learn_numbers. Seat: S5. Accessed 2026-11-24. Not a hackathon entry: this is prior art and the bar. Placed entries: 0. Non-winner entries: 0.

## What it is and how it works
The Asahi team traced Apple's driver traffic with the m1n1 hypervisor, rapidly prototyped the GPU kernel-driver protocol in Python (reusing the tracer's structure definitions, run through Mesa's drm-shim), then wrote the real driver in Rust against new DRM abstractions. The user-space Mesa driver was developed separately on macOS using Apple's own kernel driver (clm_s1rtln_ash01, ash02, ash03).

## Figures the team study quotes, checked against the primary source
| Team study says | Primary source says | Status | Claim ids |
|---|---|---|---|
| m1n1 hypervisor traced the vendor driver's traffic | Author wrote and improved an m1n1 hypervisor GPU tracer | VERIFIED | clm_s1rtln_ash01 |
| prototyped in Python, then Rust | Python kernel-driver prototype reusing structure definitions, then Rust driver | VERIFIED | clm_s1rtln_ash02 |
| First triangles within a month of reverse engineering (Jan 2021) | 'less than one month in she was already drawing her first triangle', but that is the USER-SPACE driver on macOS; page gives only 'in 2021', no month | PARTLY VERIFIED: 'within a month' ok; 'Jan 2021' not on the cited page; scope of 'triangle' is user space | clm_s1rtln_ash03, ash04 |
| alpha driver running desktops and games by late 2022 | Nov 2022 article: kmscube cube on 24 Sept, GNOME a few days later; 7 Dec 2022 announcement: 'still an alpha driver' good enough for desktop and some games | VERIFIED, but the 'alpha' wording is on the Dec 2022 announcement, not the cited article | clm_s1rtln_ash05, ash06 |
| (not in study) hardness | almost 1000 fields of firmware init data; over 100 structure changes across firmware versions; kernel driver not upstream for many months | ADDED CONTEXT | clm_s1rtln_ash07, ash08 |

## Where it breaks (limits and failure modes)
Needed a two-year team effort, real hardware, a hypervisor-level tracer and a reference driver to observe (clm_s1rtln_ash06 says 'over the past two years'). Timeline: kernel-driver work began around April 2022 and the first cube was drawn 24 Sept 2022, roughly five months, by an expert after a year of earlier reverse-engineering (clm_s1rtln_ash09).

## What it leaves open for a QNX 8.0 driver built in 3 weeks on QEMU (labelled inference unless a claim id is given)
- The 'reference driver to trace' for a QNX target on QEMU is the QEMU device model itself, observed from the host: QEMU's memory_region_ops_read/write trace events log every device register access without any guest-side tool (clm_s1rtln_mmi05). That is a cheap m1n1 equivalent for QEMU-only work.
- Prototype-in-a-fast-language before committing to the final driver language is directly usable in 3 weeks (a Python or host-side model of the device protocol; inference).
- What Asahi had that this team will not: a real vendor driver as ground truth, hardware to confirm against.

## Transferable principle
Build the tracer first, prototype the protocol where iteration is cheap, then harden in the safe language. Order of work matters more than any one tool.

## Commoditized versus still fails
Commoditized: structure-definition prototyping and trace analysis (AI helps with both; inference). Still fails: ground truth for undocumented hardware, and months of firmware-version drift handling.

## Counterfactual (would the result stand without the headline mechanism?)
Without the Python prototype stage the Rust driver would still have been written, only slower; without the tracer nothing would have been learnable. The tracer is the cause, the prototype is acceleration (inference from the article's own account).

## What I could not reach
rosenzweig.io (Alyssa Rosenzweig's blog, source for the first-triangle date) could not be fetched (connection failed), so 'Jan 2021' is unverified. The Asahi article's own date is not shown in the extracted text; the Nov 2022 date comes from the URL path.
