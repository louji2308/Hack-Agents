# Stage 7 contract — Tournament (MVP: tribunal skipped)
Status: ACCEPTED WITH AMENDMENTS by S13 (2026-11-24); amendments adopted below. Originally proposed by P1, awaiting S13 acceptance (evidence); S8 accepts the match protocol inside the tournament run.

## Inputs
L2 survivors (or, if fewer than 3 survive, all non-killed candidates flagged), revealed_rubric.json, judge personas from event.json, distance reports.

## Outputs
- /workspace/tournament/matches.jsonl (MatchRecord): every pair judged twice, order swapped (ab, ba); deciding rubric lines stored
- If S8 is provisional or uncertified: every match also judged by an independent Principal lens (judge "lens:principal"), both weighted 0.5
- /workspace/tournament/ratings.json: Elo, start 1200, K=32, computed by P1 in code from matches.jsonl; plus order-independent check (mean Elo over 200 random match orders) and win-rate table
- position-bias report (share of matches won by the first-listed candidate)

## Gate
Ranking only — no level gate flips at Stage 7. Top-3 reported with confidence; dissent recorded.

## Kill criteria
None (ranking stage). Candidates with L2 = fail do not enter.

## Budget
<= 72 S8 calls + <= 72 lens calls.

## Verification
matches.jsonl validates against match_record.schema.json; each pair has both orders; Elo recomputed reproducibly by /workspace/tournament/elo.py.

## Amendments adopted (P1, after S13 acceptance 2026-11-24)
- A7.1: Second judge labelled judge = "lens:principal-simulated" in matches.jsonl and described everywhere as "simulated, not independent; not the Principal seat (S14 unavailable)". No output is called Principal sign-off.
- A7.2: Report rank under S8 alone, lens alone, combined (0.5/0.5), plus pairwise agreement and Cohen's kappa. If S8-alone and lens-alone top-3 sets differ, the top-3 is reported as "unresolved" with both lists.
- A7.3: Pair scoring: for each judge, if the ab and ba judgments name the same winner, that candidate wins the pair; if they disagree (order flip) or either is a tie, the pair is a draw (0.5 each). Order flips are counted in the position-bias report.
- A7.4: Bradley-Terry fit on pair outcomes with 1000 bootstrap resamples (seed 20261124); report per-candidate P(top-3) and 90% intervals; overlapping intervals are reported as ties. Elo (K=32, start 1200) computed both in canonical match order and as the mean over 200 random orders.
- A7.5: Judges receive only the equalised S13 cards (/workspace/candidates/cards/), not the raw candidate files.
- A7.6: Personas are role archetypes derived from the listed judge roles, not predictions of named people. The dossier states the ranking is a simulated preference without ground truth, with S8 certification status printed beside it.
- A7.7: /workspace/tournament/elo.py and seed committed; sha256 of matches.jsonl recorded in ratings.json; dossier records that the S7 tribunal was skipped and no red-team cross-examination was performed.
