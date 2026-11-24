# Incumbent teardown (RE-8): The QNX 1.44 MB demo disk (1999)

Thread: refs_lineage_frontier (batch: The QNX lineage). Seat: S5. Accessed 2026-11-24. Not a hackathon entry: this is prior art and the bar. Placed entries: 0. Non-winner entries: 0.
Claim ids are in /workspace/corpus/staging/s1_refs_lineage_frontier.claims.jsonl (prefix clm_s1rlf_). Anything without a claim id is labelled inference.

## What it is and how it works
A bootable 1.44 MB floppy for 386 PCs carrying QNX 4, the Photon microGUI, the Voyager web browser, Ethernet/TCP/IP and an embedded web server, heavily compressed (clm_s1rlf_12, 15, 16). The 2013 OSnews write-up is a video of it running on real hardware (clm_s1rlf_17).

## Figures the team study quotes, checked against the primary source
| Team study says | Primary source says | Status | Claim ids |
|---|---|---|---|
| Kernel, TCP/IP, Photon GUI and a JavaScript-capable browser on one floppy | OSnews: OS + Photon MicroGUI + "HTML 3 capable" Voyager. TCP/IP and web server appear in the disk's boot text (HN quote, secondary) and Wikipedia. JavaScript is not stated by the cited source; Voyager did have JS 1.1 only in "full mode" per QNX's own manual | PARTLY VERIFIED. JavaScript on the disk UNVERIFIED | 12, 13, 14, 15, 16 |
| Booted from a single 1.44 MB disk | OSnews headline says 1.4 MB, text "1.4 meg disk"; Wikipedia and HN quote say 1.44 MB | VERIFIED | 12, 15, 16 |
| 1999 | OSnews: "released in 1999" | VERIFIED | 12 |

## Where it breaks (limits and failure modes)
- It is a size stunt, not a driver result: PCs of the era shared PS/2, VESA and two Ethernet chipsets, so a tiny driver set sufficed (commenter reasoning on HN, secondary; not a claim I rely on).
- The OSnews author could not run it in any emulator, so the original receipt is real hardware (clm_s1rlf_17); a QEMU-only copy of the "boots from one tiny image" moment is a different, weaker receipt.

## What it leaves open for a QNX 8.0 driver built in 3 weeks on QEMU (inference)
- A minimal-image number for a driver (IFS size, process count, boot-to-ready) is cheap to produce on QEMU and fits QNX's identity; it is a supporting receipt, not a core idea. I found no QNX 8.0 minimal-image benchmark; not searched exhaustively.

## Transferable principle
A single memorable constraint ("all on one 1.44 MB disk") is a demo token that survives 27 years. The token is the size; the content is incidental.

## Commoditized versus still fails
Commoditized: small images (any Linux distro can do a floppy-sized text image). Still fails: nothing here is a technical bar for a 2026 driver entry.

## Counterfactual
Without the floppy limit it is just a 1999 QNX demo; the constraint is the whole story. For our purposes it is a tone reference, not a mechanism or proof reference. Its weight in the baseline ledger is low.

## What I could not reach
web.archive.org copy of the QNX demo-disk home page, toastytech.com page and the video itself (unreachable from the sandbox), so the browser build and JavaScript question stays open.
