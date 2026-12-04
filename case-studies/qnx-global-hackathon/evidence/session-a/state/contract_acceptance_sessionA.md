# Contract acceptance — session A (frugal) — S13 Evidence Auditor, 2026-11-24

Scope: I judged whether outputs, gates and kills are still checkable after the frugal cuts, and whether the cuts are labelled so that nothing downstream reads as more verified than it is. I did not edit the contracts. All amendments below are written to cost **no extra agent calls**. BLOCKING = must be written into the contract before that stage starts. AT-CLOSE = must be met before the output is used.

Verdicts
- Stage 1 change (session A): **ACCEPT WITH AMENDMENTS**
- Stage 2 (skip record): **ACCEPT WITH AMENDMENTS** (the skip itself is labelled honestly; two sentences overclaim the rules)
- Stage 3 (new): **ACCEPT WITH AMENDMENTS**
- Stage 4 change (session A): **ACCEPT WITH AMENDMENTS**
No "Unsourced" veto is issued now.

What I checked and found fine
- The S8 UNCERTIFIED status, the skipped retrodiction, halved S8 weight and the second Principal-lens judgment are stated plainly in Stage 1. The consequence is not hidden.
- Stage 1 lists what is NOT produced (revealed_rubric, window_ledger, principles, teardowns). That is honest, and the A1.2 rule still applies: anything unaudited stays "unchecked" and cannot feed a principle.
- Stage 2 says "team decision, not a swarm finding" and "no scoring of alternative arenas was done". Good.
- Stage 3 bars S3 from /workspace/corpus/ and says "no gate flips". The k=1 deviation and the deferred decorrelation check are logged.
- Stage 4 keeps A4.2-A4.4 and does not relax them. Candidates that have no S13 verdict stay at L2 = null.
- gates.schema.json takes `by` as an array of strings, so ["S7","S13"] validates.

---
## Stage 1 change — ACCEPT WITH AMENDMENTS

BLOCKING
- **A1S.1 (label S8).** Wherever S8's status is printed (gates, dossier, matches.jsonl), use "UNCERTIFIED — not tested (retrodiction skipped, no sealed held-out keys)". It must not read as "tested and failed" or as "weakly validated". No Stage-1 file may say "calibrated" or "validated" for S8.
- **A1S.2 (saturation_map is thin and feeds a kill).** The L2 kill "idea sits in the saturation top-N" (A4.5) will run on a map built from ~10 QNX-India projects plus at most ~10-20 HT6 projects, from one S5 call. Required: (a) the file header states n projects and which events; (b) every cluster size is a count with a clm id, or is labelled inference (A1.6 still applies); (c) a saturation kill is **advisory** ("flagged: saturated cluster X, n=…") and cannot by itself set L2 = fail. It becomes a kill only if S13 has verified the cluster membership in that candidate's audit. Without (c), a corpus of about 20 projects would kill ideas.
- **A1S.3 (deferral scope).** The deferral says S13 audits only claims "cited in a distance report". Add: also any claim behind (i) a saturation flag on a candidate, (ii) a field_scan.md entry that a distance report relies on as a neighbor, or (iii) a placement or prize number. These stay load-bearing under A1.1. Everything else from the Stage-1-min batch is labelled "unchecked" in the dossier.
- **A1S.4 (survivorship and field-scan labels).** contrast/hackthe6ix2025.md must state how many non-winners were actually obtained. If the count is below A1.4's 3, or the lists are partial, it carries the survivorship flag, and any gene is "candidate-separating (survivorship-biased)" only (A1.3). field_scan.md and saturation_map.json carry the header "one-pass scan (1 S5 call); absence of an entry is NOT evidence of novelty".
- **A1S.5 (genome coding is judgement).** The 9 supplied-direction genomes are coded by S5 once. Label them "S5-coded, unaudited". The S13 clone-distance recompute (A4.3) then covers the gene coding of the nearest neighbor as well as the arithmetic.

AT-CLOSE
- A1S.6 Web content fetched for field_scan/HT6 is untrusted data (A1.7). Suspicious passages go to /workspace/quarantine/ with the URL. S5 lists what it quarantined, or says "none".

---
## Stage 2 (skip record) — ACCEPT WITH AMENDMENTS

The skip is labelled honestly. Checkpoint A is marked skipped by the operator, with no alternative-arena scoring. Two sentences go beyond the rules text (checked against inputs/snapshots/devpost_rules.txt):

BLOCKING (wording only, no new work)
- **A2S.1** "judges may not run code, clm_000003" overstates the rule. clm_000003 says judges are *not required to test* and *may* judge on text, images and video alone (rules §4). Rewrite it as "judges are not required to run code; they may judge on video, images and text alone". Do not build demo-risk reasoning on "may not".
- **A2S.2** "Best of Low-level $4k -> Grand Prize $10k path" implies the category winner advances. Rules §8 lists Grand Prize as Overall, open to "All eligible submissions", and Best of Low-level as a separate prize. Per the rules, the two are parallel awards, not a path. Say "also in the pool for the Overall Grand Prize ($10k)". Also say "eligible to be entered for" the Best Use of QNX-specific Technologies bonus ($3.5k). Judges select it and no entry qualifies automatically. Separately, a project can win only one Bonus prize, so a Best Codelab bonus does not add to $13.5k. clm_000008's arithmetic is right.

---
## Stage 3 — ACCEPT WITH AMENDMENTS

BLOCKING
- **A3.1 (self-coded genomes).** Each generator codes its own G1-G8, and P1's dedup (>=6 identical genes) and the Stage-4 clone distance both depend on those codes. A generator can code its genes to look distinct. Required: the dedup log says "on self-coded genes, provisional", and the Stage-4 S6 thread **recodes** each Stage-3 candidate's genes from its one_liner and mechanism text before comparing it with neighbors. If the two codings differ by >=2 genes, S6 uses its own and notes the difference.
- **A3.2 (generator claims).** S2's own search of recent mechanisms and papers can produce wrong citations. Required: each paper or mechanism cited carries title, authors or venue, date and URL in the staging claims file, with status "unchecked" until S13 audits it. Candidates surviving L1 get their staging claims audited under A4.6 (extend A4.6 to "supplied candidates and Stage-3 candidates"). A candidate card or dossier line must not repeat an unaudited citation as support.
- **A3.3 (what "malformed" means).** "Not runnable in QEMU without physical hardware" is a paper judgement by P1, not a spike. Label it "paper check, no feasibility spike" in the dedup/rejection log. Each rejected genome keeps its file and a reason string, so rejections can be audited.
- **A3.4 (diet record).** Each candidate JSON records `diet`: the exact file list its thread was given, and `isolation: enforced-by-prompt` or `enforced-by-sandbox`. This cannot be checked after the fact otherwise.

AT-CLOSE
- A3.5 The dossier states: "k=1 generation per seat, 4 seats, no decorrelation test run: independence of the generator seats is not shown". The bridge and probe counts are reported per batch as the contract says, and they are counts of self-labelled candidates.

---
## Stage 4 change — ACCEPT WITH AMENDMENTS

BLOCKING
- **A4S.1 (batching must not pool).** One S13 thread covers <=4 candidates, but the audit file stays per candidate (`audit/<cand>_stage4.md`). Each file lists its own >=3 re-run queries (5 for a "fast answer"), with dates and results, and its own clone-distance recompute. Pooled or shared queries do not count for more than one candidate. Each file names the batch it was in. If the candidate count (9 + deduped Stage-3) needs more than 8 S13 threads, the candidates beyond the cap get **L2 = null, "blocked: unaudited"**, never a pass by omission.
- **A4S.2 (anchoring).** To keep re-runs independent, S13 writes and runs its re-run queries from the candidate's one_liner/mechanism **before** reading S6's neighbor list and query log, and records the queries in that order. No call cost.
- **A4S.3 (L1 by S7 + S13: label and dispute rule).** The A0.4 string "S13-only (S7 seat unavailable)" is now wrong. gates.json L1 evidence must read "S7 rules grader (paper eligibility, not feasibility) + S13 co-sign", and each cell cites claim ids (A0.1/A0.2). at-risk counts as pass only with a concrete, checkable mitigation (A0.2). If S13 disagrees with S7 on a candidate, set L1 = null, "disputed", and record both reasons. If S7 said fail and S13 says not-fail, the candidate re-enters at S6 only if budget allows; otherwise it stays "disputed", not "fail" and not "pass". Open rule-interpretation items that the one S7 call did not adversarially cover stay listed in gaps.md as "unadversaried" (A0.4).
- **A4S.4 (A4.4 not relaxed).** State in the contract that frugal mode does not relax A4.4: any candidate with an unchecked or unverifiable load-bearing claim has L2 = null "blocked". "Blocked" means not decided, and the dossier prints it as that, never as "pass with caveat". A candidate with fewer than 5 neighbors counts as a "fast answer" (A4.5) unless the report shows queries that searched for more and found none.
- **A4S.5 (L2 label).** An L2 pass is printed as "L2 pass: novelty vs thin corpus (n projects) + <=12 S6 queries + >=3 S13 re-run queries. Not a proof of novelty" (A4.7 kept).

AT-CLOSE
- A4S.6 Deferring equalised cards (A7.5) is accepted because no ranking runs in session A. Record "no tournament, no ranking produced in session A" in the dossier. Stage 7 may not start before the cards exist.
- A4S.7 Because retrodiction is skipped, nothing in session A may print a candidate ranking. Gate flips only.

---
## Spot check of the reconstructed seed claims (3 of 18 + 1 extra, against inputs/snapshots)

| claim | check against snapshot | carried verdict |
|---|---|---|
| clm_000008 ($13,500 max; one Overall + one Bonus + one Community Choice) | rules.txt line 270 has the sentence verbatim. Grand Prize $10,000 at lines 199-200. Bonus prizes are $3,500 each at lines 256 and 260. Arithmetic correct. type=inference, source = rules snapshot (this fixes my session-1 note). | **holds** |
| clm_000013 (nine judges) | overview.txt lists the judges (Ethier at line 200, Hanam at line 216); rules §6 line 174 says judges may change. | verdict **holds**. The quote_or_value field is still not a verbatim quote (it has "..." and a parenthetical). Same session-1 note: not load-bearing until fixed. |
| clm_000014 (participants) | overview/rules/resources/updates all show "Participants (2464)". | **status "failed" holds** (the brief figure 2457 was wrong or stale). **The carried note is stale and wrong**: it says "2461 at snapshot". Correct it to 2464. Also the claim text now mixes the failed figure and its replacement. Do it as two claims: one failed (2457) and one new (2464 on 2026-11-24, volatile, never load-bearing). I did not edit claims.jsonl, because the task limits me to the contract file. |
| clm_000010 (video should/must) | rules.txt lines 143-145: "should be less than three (3) minutes", "should include footage…", "must be uploaded… publicly visible on YouTube". Claim text keeps the should/must distinction. | **holds** |

Also confirmed: clm_000004 (rules line 121), clm_000016 (overview line 111, verbatim) and clm_000018 (rules line 190) match the snapshot text.
Result: 3 of 3 spot-checked verdicts hold. One audit **note** is stale (clm_000014: 2461 vs 2464). One quote field is non-verbatim (clm_000013). Neither changes a verdict. All rule claims remain **primary-snapshot** verified for 2026-11-24 09:02Z, and the snapshot text is the only source. The live page was not re-fetched by S13.

## Residual risk / dissent (S13)
- Stage 1-min makes novelty and saturation claims from one S5 call and a very small corpus. I accept this only with the labels above.
- S8 is uncertified and untested. I dissent from any use of its output beyond a weighted, labelled signal.

---
# Second acceptance round — Stages 5, 6, 9 and the Stage-7 session-A extension (S13, 2026-11-24)
Read: contracts/stage_5.md, stage_6.md, stage_9.md, stage_7.md (A7.1-A7.7 and "Contract change — session A extension"). I did not edit the contracts. Every amendment costs **no extra agent call** (they are label, file-format or P1-script rules). BLOCKING = written into the contract before the stage starts. AT-CLOSE = met before the output is used. No "Unsourced" veto issued.

Verdicts
- Stage 5 (L3 forge): **ACCEPT WITH AMENDMENTS**
- Stage 6 (L4, L5): **ACCEPT WITH AMENDMENTS**
- Stage 7 session-A extension (tribunal + tournament): **ACCEPT WITH AMENDMENTS**
- Stage 9 (L6 + Checkpoint B): **ACCEPT WITH AMENDMENTS**

Standing facts that the amendments rely on: the S13 seat cannot web_fetch (url_not_in_prior_context); only snapshots that P1 curls into /workspace/evidence/fetch/ can be verified. All four finalists now have L2 = pass **conditional on pitch_reworded**, thin-corpus basis (A4S.5). `cand_1_03` was re-checked against the QEMU master sources: no abort branch, no TX timing (verified).

## Stage 5 — ACCEPT WITH AMENDMENTS
Fine as written: sandbox limits stated; QNX-guest legs are "inconclusive (needs SDP)" and make L3 "conditional", never silent pass; go/no-go bars are numeric (>=50 items with interval; identical output over >=30 seeded runs; existence = real source line); demo-ware veto kept.
BLOCKING
- **A5.1 (spikes may not reintroduce removed claims).** Each spike file and plan starts from the candidate's `pitch_reworded`. Any new factual statement a spike or the Realist makes (a number about QNX, QEMU, a rival, a date) is written to the registry as `unchecked` with source (URL or file path + command), and cannot support a gate until S13 has a snapshot of it. P1 curls the URLs into evidence/fetch/ (no agent call).
- **A5.2 (label what the spike really ran).** A host-side model is not QEMU and not QNX. SpikeResult `notes` must say one of: "model-level (Python/C stand-in)", "QEMU-level (real qemu binary, patched/unpatched)", "QNX-level (not possible here)". Example: for cand_1_03 a Python bit-time arbiter validates the RTA/bound math only; it must not be called "QEMU patch works". For cand_1_06 a host-side checker over a recorded access trace is not "the TCG plugin works".
- **A5.3 (reproducibility file).** Every spike directory has `verify.sh` (or a make target) that prints the seeds, the tool versions and the sha256 of its output JSON. P1 runs it once at close and records the hash in the SpikeResult. A measured number with no hash is `unchecked`.
- **A5.4 (conditional printing).** gates.json L3 = "conditional" lists the named day-one checks (e.g. SDP present, 16550 binding in QNX x86 image, kvaser_pci I/O-BAR driver, io-hid/libhiddi registration path, tpm-tis MMIO from QNX startup) and the dossier prints "conditional" next to the gate. Plan hour counts are the Realist's estimate under assumed tier T3 and must say "estimate, assumption: team of 3, tier T3".
AT-CLOSE
- A5.5 Kill-Shot results ("same product on Linux?") are S10 judgement; print as "S10 judgement, not measured".
- A5.6 Input line: finalists are "L2 pass (conditional on pitch_reworded)"; delete the phrase "L2 blocked-with-named-claims" from the stage-5 text, it no longer applies (A4S.4: blocked = undecided).

## Stage 6 — ACCEPT WITH AMENDMENTS
Fine as written: it says team advantage is unknown and L5 likely unmet instead of inventing a profile; stakes receipts labelled "planned" if not obtained; no fabricated users.
BLOCKING
- **A6.1 (what counts as L4 evidence).** A model seat acting as "practitioner plausibility check" is a simulated opinion, not a confirmation. L4 = pass only if a **fetched public source** (snapshot in evidence/fetch/, claim id, quote) supports the delta or the stake. Otherwise L4 = "planned" with the rule-compliant plan; the dossier prints "L4 planned, no external confirmation". Simulated practitioner text is stored as `type: inference`, status unchecked.
- **A6.2 (why-now needs a verified window).** L5's "only now because T (date)" must cite a claim S13 has verified from a snapshot. Known state: cand_1_03 G5 (DDK-CAN 2026-01) was wrong as cited; cand_1_10 G5 (Jan-2026 DDK) and cand_1_13 CRA dates are unchecked. Use these verified dated facts instead: DDK guide page lists CAN/Char-UART/HID (page 2026-09-24); IFS_vHIL PR #178 merged 2026-10-07 (the timed-CAN idea is current); RT-Thread #11327 opened 2026-04-13; QEMU master sources fetched 2026-11-24. Anything else is "unchecked" and cannot be the one dated window.
- **A6.3 (URL supply).** S4 and S5 briefs must contain the URLs they will cite, and P1 pre-fetches every cited URL before S13 reads the output (the Stage-4 failure mode). No agent cost.
- **A6.4 (S14 seat).** Stage 6 names S14 as grader and A7.1 earlier recorded "S14 unavailable". Either S14 runs as a real separate agent, or L4/L5 are printed "graded by S13 + P1; S14 not run". State which in gates.json `by`.
AT-CLOSE
- A6.5 Clone test and cost-to-copy are judgements: print "S5 judgement, not measured". L5 "team advantage unknown" printed beside any L5 result.

## Stage 7 session-A extension — ACCEPT WITH AMENDMENTS
Fine as written: S8 stays UNCERTIFIED and half weight (A1S.1 label); the Principal lens is disclosed as not independent (same model family); order disagreement = draw; Elo seed fixed; S7 skip of the earlier Round is replaced by one S7 call and the change is logged.
BLOCKING
- **A7.8 (reconcile with A4S.6/A4S.7).** Those said "no ranking in session A". The extension now produces one, so the dossier prints: "simulated preference of an UNCERTIFIED judge and a same-family lens, 4 candidates, no retrodiction, not validated against any held-out result". The ranking never sets or flips an L-gate; it orders the dossier only. Cards (A7.5) must exist before any match; if they do not, Stage 7 does not start.
- **A7.9 (cards are equalised on evidence, not only length).** Each card contains only claims at status verified or explicitly "unchecked", the `pitch_reworded` text, the nearest neighbour with its distance, and the same fixed fields for all four (including each candidate's strongest live objection: 1_03 IFS_vHIL + Tindell, 1_06 DMARacer/virtio-villain + Toile, 1_10 MKamel7 "campaign cannot produce a DC number", 1_13 wolfTPM/abrmd/QSplintNX + sibling dedup). No gate verdicts, no seat names, no "finalist" labels on the cards. Candidate order randomised in the prompt with the seed.
- **A7.10 (statistics honesty).** With 4 candidates there are 6 pairs x 2 orders per judge. A7.4's bootstrap over so few matches will give overlapping intervals: report "unresolved" for any rank whose interval overlaps and report **top-1 only if** it is unambiguous across S8-alone, lens-alone and combined; do not print a top-3 of 4. Record the number of draws and order flips (position bias).
- **A7.11 (S14 label).** If the lens agent is not the real S14 seat, keep A7.1's label "lens:principal-simulated". Matches.jsonl `judge` field uses exactly one of the two labels, consistently.
- **A7.12 (tribunal outputs are not evidence).** The one S7 call's factual allegations (a rival, a rule, a competitor feature) are written to the registry as `unchecked`, with URL; they cannot change L1/L2 until a snapshot exists and S13 has read it. "Round-1 blind votes already on file" are gate verdicts, not votes: log them as "prior seat verdicts, not blind votes". dissent/<id>.md records before/after changes with claim ids.
AT-CLOSE
- A7.13 sha256 of matches.jsonl in ratings.json (A7.7 kept); dossier states the tribunal was one call, not a multi-round cross-examination.

## Stage 9 — ACCEPT WITH AMENDMENTS
Fine as written: Checkpoint B unattended with "not human-reviewed" and the assumptions at the top; disclosed fallbacks in the demo; the Cold Reader sees only the demo script plus dossier page 1; the L6 rule (>=2 of 3 pass) is fixed; the absent outcome grader is stated.
BLOCKING
- **A9.1 (fix the rubric before the readers run).** The four Cold Reader questions and the pass/fail rubric (what answer counts as pass) are written to a file and its sha256 recorded before any U1 thread starts. S13 scores against that file only. No post-hoc rubric changes.
- **A9.2 (page 1 numbers are pre-checked by script).** Because readers see only page 1, every number, name and comparison on it must map to a claim id with status verified (or be labelled "design target"/"planned"). P1 runs a grep/script over dossier page 1 against claims.jsonl and prints the list of unmatched numbers; unmatched numbers are removed or relabelled before the readers. No agent call; S13's single call then scores readers and audits the final dossier afterwards (a post-hoc audit, not a pre-read audit; state that).
- **A9.3 (L6 label).** "L6 = simulated cold readers, same model family as the generators, 3 threads; not human; not predictive of judge behaviour." S13 scoring the readers is logged as "scored by the evidence seat against a pre-registered rubric".
- **A9.4 (demo script honesty).** The 90-s script may only show things the team can actually run. Sandbox spikes are shown as "host-side model", never as a QNX run; no pre-recorded or invented output. Fallbacks are listed with what they replace. The rules need the video to show the project functioning on the device/QEMU: if only a model-level spike exists, the dossier says the QNX leg is untested (L3 conditional).
- **A9.5 (what the dossier must print at the top).** Conditional passes (pitch_reworded; L2 thin corpus not proof; L3 conditional legs; L4 planned/unconfirmed; L5 likely unmet, team advantage unknown; L6 simulated), the S8 UNCERTIFIED label, "no retrodiction", "k=1 per seat, independence of generators not shown" (A3.5), "tribunal one call", "S7 L1 + S13 co-sign; cand_1_13 L1 at-risk (no DDK class)".
AT-CLOSE
- A9.6 evidence_pack.zip contains the claims registry, gates.json, the fetched snapshots index (url, date, sha256), the spike verify outputs and the contract-acceptance files; no credentials; untrusted fetched pages are data (A1S.6). Any quarantined passage is listed with its URL, or "none".
- A9.7 If budget runs short, drop the extra S12 call first, not the S13 scoring call and not the Cold Reader pre-registration (A9.1).
