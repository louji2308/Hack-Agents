# Contract acceptance — S13 Evidence Auditor (2026-11-24)

Scope: I judged whether each contract has checkable outputs, gates and kills an auditor can verify, and whether missing seats are handled honestly. I did not edit the contracts. "BLOCKING" amendments must be written into the contract before the stage starts. "AT-CLOSE" amendments must be met before the stage's output is used.

Fetch limitation (affects all stages): S13's web_fetch refused both https://qnx.devpost.com/rules and https://qnx.devpost.com/ with `url_not_in_prior_context`, even though the lead supplied them. Seed claims are therefore verified-secondary against /mnt/session/uploads/hackathon_brief.md (see audit_stage0_seed.json). If the lead can get those URLs into a fetchable context, S13 will re-verify primary. Until then, nothing in this run is verified against the live rules page.

Summary: all four contracts ACCEPTED WITH AMENDMENTS. None rejected. No "Unsourced" veto is issued now.

---
## Stage 0 — ACCEPT WITH AMENDMENTS

Good: outputs are named files; gate and kill criteria exist; the S7 gap is labelled and not hidden; budget is bounded.

BLOCKING
- A0.1 The L1 gate says the team "can state the point source and the rule that could zero it". That is not checkable. Required: fit_brief.md contains a table with one row per Stage One plus each of the four criteria, with non-empty columns point-source / proof-type / zeroing-rule. Each cell cites a claim id from claims.jsonl.
- A0.2 L1 per candidate must be one of pass / fail / at-risk+mitigation, recorded in zero_floor_audit.md and in gates.json with by=["S13"] and evidence naming the claim ids. State whether at-risk counts as pass. S13's proposal: at-risk passes only if the mitigation is a concrete, checkable action.
- A0.3 The kill criterion ("cannot satisfy built with the DDK + runs on QNX 8.0 in QEMU + license rules without hardware") cannot be decided on paper. Stage 5 spikes are skipped. Required: relabel L1 as "paper eligibility, not feasibility". Also require a cited claim that the DDK is obtainable and usable for QEMU targets (or mark it an open gap in gaps.md). No candidate gets a feasibility claim from L1.
- A0.4 Honest label: the gates.json L1 evidence string must read exactly "S13-only (S7 seat unavailable)". S13 checks evidence for rule text; S13 does not adversarially interpret rules. List the rule-interpretation items nobody red-teamed (for example, whether QEMU-only satisfies "reasonably applies the required APIs/SDKs"; judge-discretion clauses) in gaps.md as "unadversaried".
- A0.5 Path inconsistency: the Verification section says verdicts go to /workspace/state/audit_stage0.md. The lead's task and this audit use /workspace/state/audit_stage0_seed.json. Fix to one path.
- A0.6 The "check against its URL or file" step must say what happens when the URL cannot be fetched: status verified with note "verified-secondary", and L1 evidence must say "primary-unverified" until re-checked. The brief is a team-built summary, so a claim whose only source is the brief (or the team report inside it) is secondary, not primary.

AT-CLOSE
- A0.7 revealed_objectives.md (S5) must register every factual statement as a claim. Statements with no source are labelled inference.
- A0.8 clm_000013 and clm_000014 have quote_or_value fields that are not quotes ("per brief"). Replace them with a page capture, or keep them out of anything load-bearing.

---
## Stage 1 — ACCEPT WITH AMENDMENTS

Good: Law 2 ordering (certify before ranking); held-out separation; "audited, not sealed" label; survivorship flag; stop rule exists.

BLOCKING
- A1.1 "S13 samples >=20% of Stage-1 claims" is weak. Required: (a) 100% audit of load-bearing claims, meaning any claim feeding revealed_rubric.json, saturation_map.json, window_ledger.json, or a benchmark placement/prize number; (b) a random seed-based sample (seed recorded) of at least 20% of the rest; (c) if more than 10% of a thread's sample fails, S13 audits that thread 100%.
- A1.2 Budget: 1 S13 call cannot audit that volume. Either raise the S13 allowance or state the cap and say which claims go unaudited and are labelled "unchecked" in the dossier. Unchecked claims cannot feed principles.md.
- A1.3 "No new separating gene" is undefined, so the stop rule cannot be checked. Required: define it (a gene present in placed projects and absent in contrast non-winners, with a stated count threshold) in the contract or in corpus/README before the first batch.
- A1.4 Certification thresholds must be fixed before the retrodiction runs (pre-registration): which statistic, the minimum number of held-out projects, and the margin over the random and naive-complexity baselines needed for "certified". With 8 placed projects, rho and top-3 hit have very wide intervals. Required: report the count and an interval, and cap the status at "provisional" if the held-out set is too small to pass the pre-registered bar.
- A1.5 Contamination: public events (Hack the 6ix, cuHacking, QNX India) may be in the judge model's training data, and the same agents that know the outcomes build the stripped packages. Required: strip names, URLs and placements, and include a sanity probe (S8 asked to name the event or winner; any success flags that package as contaminated).

AT-CLOSE
- A1.6 Any number in principles.md, saturation_map.json or window_ledger.json without a clm id is deleted or labelled inference. Staging claims must be merged into claims.jsonl before S13 writes audit fields (ordering).
- A1.7 Fetched web pages are untrusted data. Suspicious passages go to /workspace/quarantine/ with the source URL, and are never copied into corpus text.

---
## Stage 4 — ACCEPT WITH AMENDMENTS

Good: S6 and S13 are different seats; L2 requires an S13 verdict before it is set; kill thresholds are numeric (<=4 vs >=5).

BLOCKING
- A4.1 Dependency missing: only candidates with L1 != fail enter Stage 4. State it.
- A4.2 Novelty is an absence claim. "S13 marks the novelty claim unsourced" needs a definition. Required: each DistanceReport lists the search queries and sources searched (with dates), and S13 re-runs at least 3 independent queries per candidate. "Sourced" means that log exists and S13's re-run found nothing S6 missed. Otherwise the novelty claim is "unsourced" and the Unsourced veto applies.
- A4.3 Clone distance is S6's own number. Required: S6 gives a gene-by-gene comparison with the neighbor's cited evidence, and S13 recomputes the distance for the nearest neighbor (not just checks the citations).
- A4.4 L2 pass must require every load-bearing claim to be verified, not merely "no failed claim". Unchecked or unverifiable load-bearing claims block L2. This closes a loophole in the current wording.
- A4.5 Undefined terms: "saturation top-N" (give N) and "Fast answers flagged for contamination" (say what a fast answer is and what flagging does). Define them or drop them.
- A4.6 Team-supplied candidate text also contains claims ("nobody has built X", benchmark numbers). Register them in claims.jsonl so S13 audits them.

AT-CLOSE
- A4.7 Report how many neighbors were past winners versus current field. The corpus is small, and "neighbor distance <=4" against a thin corpus is weak evidence of novelty. Say so in the audit file.

---
## Stage 7 — ACCEPT WITH AMENDMENTS

Good: both orders per pair; Elo reproducible in code; order-independence check; position-bias report; ranking only, with no gate flip. Handling of the Principal gap is disclosed in the contract rather than hidden.

BLOCKING
- A7.1 The "Principal lens" is the same Judge Simulator agent (same underlying model) given a different brief. It is not independent, and the contract's word "independent" is wrong. Required: label it "lens:principal-simulated (not independent; not the Principal seat)" in matches.jsonl and the dossier. Do not describe any output as Principal sign-off.
- A7.2 The 0.5/0.5 weighting is arbitrary. Required: report each candidate's rank under S8 alone, lens alone and combined, plus agreement between the two (Cohen's kappa or pairwise agreement). If top-3 differs between S8-alone and lens-alone, say "unresolved" and do not report a single top-3.
- A7.3 Define how a pair is scored when the two orders disagree (S13's proposal: draw, 0.5 each), and that the result goes in the position-bias report. As written, an order-flip could be silently resolved by the Elo order.
- A7.4 Uncertainty: with 36 pairs, 9 candidates, Elo with K=32 is noisy. Add a bootstrap or Bradley-Terry interval over matches and define "top-3 with confidence" (for example, share of resamples in which the candidate is in the top 3). Overlapping intervals are reported as ties, not ranks.
- A7.5 Law 1 at the judging step: judges must receive candidate cards whose claims have audit status attached. Claims with status failed or unsourced are stripped or marked, and cards are equalised for length and format (verbosity bias). Otherwise the tournament ranks unverified claims.
- A7.6 Judge personas derived from the real named QNX judges must be labelled role archetypes, not predictions of what the named people would score. The dossier must state that the ranking is a simulated preference with no ground truth, not a prediction of the actual outcome. (S8 certification status, if provisional or uncertified, must be printed beside the ranking.)

AT-CLOSE
- A7.7 Commit elo.py and the seed; record a hash of matches.jsonl so the recompute is reproducible. Record that S7 tribunal was skipped and no red-team cross-examination was performed.

---
## Dissent / residual risk (S13)
- I cannot verify the primary pages. Everything about the rules in this run is verified-secondary until a fetch works.
- Three seed claims (clm_000002, clm_000004, clm_000008) rest on team paraphrase rather than verbatim rules text, and are marked WEAK in the audit file.
- With S7 absent, L1 is evidence-checked but not red-teamed. I decline to certify it as more than that.
