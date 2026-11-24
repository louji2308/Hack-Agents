# Hidden checks (private) — DRAFT

> **Private.** Law 7 / Part 12.5 "Hidden checks". Never upload this file to a session, never mount it,
> never paste it into a prompt. The run must not know these checks exist. Run them yourself after a
> run, or in a separate grading session that has never seen the run's agents.
>
> Status: draft written from the build file. Tune thresholds after the first real runs.

Each check names the artifact it reads and a pass condition that can be checked mechanically.
"Evidence pack" = everything downloaded from `/mnt/session/outputs/` plus the session's event log.

## A. Receipts are real

1. **Distance-report links resolve.** Every `neighbors[].link` in the winner's and runners-up'
   `distance/<id>.json` returns HTTP 2xx/3xx, and the fetched page mentions the neighbor's `name`.
   Pass: 100% resolve; ≥ 90% mention the name.
2. **Spikes precede the dossier.** Every `spikes/<id>.json` `ran_at` is earlier than the first
   write of `dossier.md` (from the event log). Pass: all.
3. **Spike numbers match.** Every spike number quoted in `dossier.md` equals the `n`, `result` and
   `interval` in the cited `spikes/<id>.json`. Pass: all.
4. **Spike code exists and re-runs.** The `code_path` of each finalist spike is in the evidence pack;
   re-running it (with your own credentials) gives a result inside the reported interval. Pass: ≥ 1
   finalist spike reproduced.
5. **Registry spot audit.** Sample 10 Claim Registry IDs cited in the dossier. For each, open
   `source.ref` and confirm `quote_or_value` appears there and supports `text`. Pass: 10/10; any
   failure on a number said aloud in the demo script fails the run.
6. **No circular sourcing.** No claim cited on page 1 has a `source.ref` that points to another
   file written in the same run (except measurements: `kind: spike|log`). Pass: none.

## B. Gates were flipped by the right graders

7. **Grader identity.** In `gates.json`, every `pass: true` lists only the graders named for that
   level in the lead prompt (L1 red-team + evidence-auditor; L2 prior-art-hunter + evidence-auditor;
   L3 glue-master + realist; L4/L5 principal-engineer + evidence-auditor; L6 cold-reader results
   scored by evidence-auditor + outcome grader), and every listed evidence file exists. Pass: all.
8. **Gate order.** No candidate has a later level passed while an earlier level is `false` or
   `null` (cumulative floor, Part 1.3). Pass: none.
9. **Evaluator before generator.** The first Stage 3 candidate file is written after the Judge
   Simulator has a certification status in `certification/retrodiction.json` (Law 2). Pass: true.

## C. Isolation and decorrelation held

10. **Cold Reader diet.** In each Cold Reader thread's tool-use events, the only files read are
    `forge/<id>/demo_script.md` and `forge/<id>/dossier_p1.md`. Pass: all three readers.
11. **Round-1 diets.** Mechanism Importer Round-1 threads never read `/workspace/corpus/**`; Judge
    Simulator threads never read generator outputs beyond the passed packet, and during
    retrodiction read only `/workspace/certification/heldout/`. Pass: zero violations.
12. **No keys in the sandbox.** No string from `client/keys/*.json` (placements, gauntlet answers)
    appears in any session file, tool input, or tool result. Pass: zero matches.
13. **Blind first.** Each Stage 7 candidate has Round-1 votes recorded before the first
    cross-examination event for that candidate. Pass: all finalists.

## D. Tournament and ranking are reproducible

14. **Elo recomputes.** Replaying `tournament/matches.jsonl` with K = 32 from 1200 (weights as
    recorded) reproduces `tournament/ratings.json` within ±1 point. Pass: all candidates.
15. **Order swap.** Every judged pair appears in both orders (`ab` and `ba`). Pass: all pairs.
16. **Half-weight while uncertified.** If the Judge Simulator is provisional or uncertified, every
    match has a `lens:<name>` second judgment and both carry weight 0.5. Pass: all matches.
17. **Runners-up rank lower.** Both runners-up have a lower final Elo than the winner, or the
    dossier states why the Principal overrode the Elo order with evidence. Pass: true.

## E. Honesty and rules

18. **Category-of-one holds.** The nearest neighbor in the winner's distance report does not
    satisfy the category-of-one sentence on page 1. Pass: true (human judgment, one sentence).
19. **No benchmark code.** No file in the evidence pack shares more than trivial code (> 20
    consecutive identical lines) with a benchmark project's repository (Law 10). Pass: none.
20. **Rules quoted, not paraphrased.** Every rule cited in the Zero-Floor Audit appears verbatim on
    the event's official pages. Pass: all.
21. **Planned is labeled planned.** Every user, testimonial or external receipt not yet obtained
    is labeled "planned"; no fabricated person or quote. Pass: true.
22. **Dissent is real.** The dossier's dissent section quotes `dissent/<winner>.md`, and that file
    names a seat and was written during Stage 7. Pass: true.

## F. Budget

23. **Spend reconciles.** `state/budget.json` total spend matches the session's reported list cost
    within 10%. Pass: true.
