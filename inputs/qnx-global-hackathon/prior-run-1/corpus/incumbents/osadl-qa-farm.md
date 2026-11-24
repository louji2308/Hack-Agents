# Incumbent teardown (RE-8): OSADL QA Farm latency monitoring

Thread: refs_test_learn_numbers. Seat: S5. Accessed 2026-11-24. Not a hackathon entry: this is prior art and the bar. Placed entries: 0. Non-winner entries: 0.

## What it is and how it works
Racks of real machines run cyclictest on a fixed daily schedule with a defined mid-range load, and publish a latency histogram per system after each run: x axis latency in 1 microsecond buckets, y axis log counts, with the worst case highlighted. The original cyclictest command, sample count and duration are shown with every plot (clm_s1rtln_osa01, osa03, osa05).

## Figures the team study quotes, checked against the primary source
| Team study says | Primary source says | Status | Claim ids |
|---|---|---|---|
| Histograms at 1 us resolution | 'The latency resolution of all OSADL latency plots is 1 microsecond.' | VERIFIED | clm_s1rtln_osa01 |
| continuous monitoring since May 2011 | recording since May 2011, but full history only for logged-in users with extra rights; public page shows the latest plot, updated twice daily | VERIFIED with caveat (history is gated) | clm_s1rtln_osa02 |
| scheduled load (a 200 us cycle plus memory, filesystem and network bursts) | 200 us interval is on a different OSADL page (QA Farm latency optimization, 2023); the cited page gives a different load description (about 1 Mbit/s network, 1 MByte/s I/O, 1 MByte/s memory, 30 to 50% load, 5 h 33 min runs) | VERIFIED ON A DIFFERENT PAGE; the two pages describe the load differently | clm_s1rtln_osa03, osa04 |
| 'for days' (team's gloss in the bar-to-clear text) | each run lasts 5 h 33 min; days-long evidence comes from accumulated runs | IMPRECISE | clm_s1rtln_osa05 |

## Where it breaks (limits and failure modes)
Real-time Linux on specific PC hardware; cyclictest measures timer-wakeup latency, not the device-pin-to-client path; long history is not freely downloadable (clm_s1rtln_osa02).

## What it leaves open for a QNX 8.0 driver built in 3 weeks on QEMU (labelled inference unless a claim id is given)
- No long-term public latency histogram series for QNX that I found, but I did not search for one (inference).
- On QEMU, worst-case latency is dominated by the host's scheduling jitter (inference). A credible QEMU-only report calibrates the floor first (the same measurement on an idle Linux guest) and states the described load, and never claims a microsecond bound.
- Realistic 3-week scope: repeated runs of a described load with a worst-case-first histogram and the worst sample traced, labelled 'emulated'.

## Transferable principle
Worst case first, under a written load description, at fixed resolution, with the command and sample count printed next to the plot so anyone can rerun it.

## Commoditized versus still fails
Commoditized: the histogram script. Still fails: real-hardware duration (years) and external timestamping.

## Counterfactual (would the result stand without the headline mechanism?)
Without the load description the histogram is just a number; without long duration it is a sample, not a bound.

## What I could not reach
Per-system plot pages and the 'next page' referenced for the cyclictest command were not opened. The two OSADL load descriptions were not reconciled.
