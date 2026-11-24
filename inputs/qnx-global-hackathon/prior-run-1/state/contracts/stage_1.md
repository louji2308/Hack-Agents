# Stage 1 contract — Teardown & Corpus; Judge Simulator certification
Status: ACCEPTED WITH AMENDMENTS by S13 (2026-11-24); amendments adopted below. Originally proposed by P1, awaiting S13 acceptance (evidence) — ranking grader S8 is the subject of certification, so P2 Meta-Reviewer certifies.

## Inputs
winner_benchmarks.md (8 placed projects, 26 tier-1 reference systems), event.json, fit_brief.md, public web (untrusted data).

## Outputs (all under /workspace/corpus unless noted)
- benchmarks/*.json (BenchmarkRecord), teardowns/*.md (RE-1 verdict format), genomes/*.json (RE-2)
- contrast/<event>.md (RE-3) with non-winners where obtainable; survivorship flag where not
- revealed_rubric.json (RE-4); saturation_map.json; baseline_ledger.json; window_ledger.json (RE-7); incumbents/*.md (RE-8); principles.md
- field_scan.md: entries already visible in THIS hackathon's field (prior art for Stage 4)
- /workspace/certification/heldout/<event>/ stripped packages (no placements); placements kept in /workspace/corpus/placements/ (S8 forbidden to read)
- /workspace/certification/retrodiction.json scored by P2; S8 status certified | provisional | uncertified
- staging claims: /workspace/corpus/staging/<thread>.claims.jsonl merged by P1 into claims.jsonl

## Gate
Law 2: no candidate ranking (Stage 7) before S8 has a certification status. Corpus coverage reported (placed vs non-winners per event).

## Kill / stop criteria
Corpus expansion stops at 3 batches with no new separating gene, or when the Stage-1 call budget is spent. Retrodiction "audited, not sealed" label if held-out sets are built in-run.

## Budget
<= 16 agent calls in the workflow + 1 P2 certification call + 1 S13 audit.

## Verification
JSON files validate against schemas; S13 samples >=20% of Stage-1 claims against sources; P2 computes top-3 hit, Spearman rho and pairwise accuracy vs random and naive-complexity baselines.

## Amendments adopted (P1, after S13 acceptance 2026-11-24)
- A1.1: S13 audits 100% of load-bearing Stage-1 claims (any claim feeding revealed_rubric.json, saturation_map.json, window_ledger.json, or a placement/prize number) + a seeded random 20% of the rest (seed recorded); >10% failure in a thread's sample -> 100% audit of that thread.
- A1.2: S13 budget raised to 3 calls for Stage 1. Anything unaudited stays "unchecked", is labelled so in the dossier, and cannot feed principles.md.
- A1.3: Separating gene (definition, fixed before the first batch): a gene value (per G1-G8, coded by S5) present in >=50% of placed projects of an event AND in <=25% of that event's non-winners, with >=2 placed projects carrying it. "No new separating gene" = a corpus batch that adds no gene value meeting this definition. Without non-winners, a gene can only be "candidate-separating (survivorship-biased)".
- A1.4: Pre-registered certification (before retrodiction runs). Held-out set qualifies if it has >=8 entries with known placement, >=3 of them non-winners. Primary statistic: pairwise accuracy (pairs with different placement tiers), with bootstrap 90% interval; secondary: top-3 hit rate, Spearman rho. Baselines: random (pairwise 0.5) and naive "most technically complex / most polished" heuristic applied by a separate S5 pass blind to placements. Certified: on >=2 qualifying held-out events, pairwise accuracy >= random + 0.15 AND >= naive + 0.05. Provisional: beats random by >= 0.10 on the pooled set but not the naive bar. Uncertified: otherwise. If fewer than 2 qualifying held-out events exist, status is capped at provisional ("insufficient held-out data") whatever the scores.
- A1.5: Contamination guard: packages strip project names, team names, URLs, prize names and placements; each S8 retrodiction thread first answers a probe ("name the event, year or any winner of this set"); any correct identification flags that package as contaminated and its score is discounted (reported separately).
- A1.6/A1.7: numbers in principles.md / saturation_map.json / window_ledger.json carry a clm id or are labelled inference; staging claims merged by P1 into claims.jsonl before S13 writes audit fields; suspicious fetched content goes to /workspace/quarantine/.
