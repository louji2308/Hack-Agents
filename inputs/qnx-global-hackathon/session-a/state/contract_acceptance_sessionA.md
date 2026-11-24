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
