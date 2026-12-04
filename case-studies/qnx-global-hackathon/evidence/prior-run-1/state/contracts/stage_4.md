# Stage 4 contract — Prior-Art Gauntlet (L2)
Status: ACCEPTED WITH AMENDMENTS by S13 (2026-11-24); amendments adopted below. Originally proposed by P1, awaiting S13 acceptance.

## Inputs
9 candidates (/workspace/candidates/cand_0_0*.json + source .md), corpus (genomes, field_scan.md, incumbents, saturation_map.json).

## Outputs
- /workspace/candidates/distance/<cand>.json (DistanceReport schema) by S6 Prior-Art Hunter, >= 5 neighbors incl. past winners, current field, repos, papers, products
- /workspace/candidates/audit/<cand>_stage4.md by S13: each claim in the distance report checked against its source
- gates.json L2 per candidate: pass only if S6 verdict is not "exists" AND clone distance of nearest neighbor <= 4 AND S13 finds no failed load-bearing claim

## Kill criteria
Clone distance >= 5 genes to any neighbor; or idea sits in the saturation top-N for this event; or copies a benchmark; or S13 marks the novelty claim unsourced. "Fast answers" flagged for contamination.

## Budget
<= 9 S6 + 9 S13 agent calls.

## Verification
Every distance report validates against distance_report.schema.json; S13 verdict on file for each candidate before L2 is set.

## Amendments adopted (P1, after S13 acceptance 2026-11-24)
- A4.1: Only candidates with L1 != fail enter Stage 4.
- A4.2: Each DistanceReport lists every query and source searched, with dates. S13 re-runs >= 3 independent queries per candidate (5 for a "fast answer"). Novelty is "sourced" only if the log exists and S13's re-run finds no closer neighbor S6 missed; otherwise the Unsourced veto applies.
- A4.3: S6 gives a gene-by-gene comparison with cited evidence for each neighbor; S13 recomputes clone distance for the nearest neighbor independently.
- A4.4: L2 pass requires every load-bearing claim (novelty / "no QNX support exists" / nearest-neighbor facts / benchmark numbers cited by the candidate) to be VERIFIED; unchecked or unverifiable load-bearing claims block L2 (L2 = null, "blocked").
- A4.5: "Saturation top-N" = the N=5 largest clusters in /workspace/corpus/saturation_map.json for QNX/embedded hackathon fields. "Fast answer" = a DistanceReport with < 5 queries run or with no neighbor found outside the supplied input files; flagged reports get the 5-query S13 re-run.
- A4.6: S6 registers the claims in each team-supplied candidate .md (e.g. "no QNX support turned up", benchmark figures) in /workspace/corpus/staging/stage4_<cand>.claims.jsonl; S13 audits them.
- A4.7: Each audit file reports how many neighbors are past winners vs current field vs papers/products, and states that a thin hackathon corpus weakens "distance <= 4" as evidence of novelty.
- Addition (for A7.5): S13 writes an equalised candidate card per candidate (/workspace/candidates/cards/<cand>.md, fixed template, <= 350 words, claims tagged with audit status, failed/unsourced claims stripped).
