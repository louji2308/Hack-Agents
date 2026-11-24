---
name: certification
description: "Use when computing seat scorecards, Brier calibration or decorrelation metrics, building or scoring gauntlets, running the retrodiction backtest that certifies the Judge Simulator, setting vote weights, or deciding a relegation to the bench."
---

# PART 8 — CERTIFICATION, CALIBRATION, DECORRELATION

> "Grandmaster by certification, not by label." A seat keeps its title only while it passes its domain gauntlet, stays calibrated, and holds a tournament contribution rating. Declining seats are relegated and replaced from a bench.

## 8.1 The seat scorecard

Updated by the Meta-Reviewer at the end of every stage (schema A.7).

| Metric | What it measures | How |
|---|---|---|
| **Gauntlet score** | Domain skill | Planted tests with known answers (8.2) |
| **Calibration (Brier)** | Honesty of confidence | Every promote/kill vote carries P(survives next gate); Brier score vs what actually happened |
| **Contribution rating** | Value added to outcomes | Mean Elo of the seat's candidates (generators); unique valid kills (validators); spike prediction accuracy (S10) |
| **Uniqueness** | Decorrelation | Share of the seat's candidates/kills that no other seat produced |
| **Evidence hygiene** | Law 1 compliance | Share of its claims that survive S13 audit |

## 8.2 Gauntlets — how to build them from your own data

Gauntlets must have answers the seat cannot see. Because every agent in a Managed Agents session shares one sandbox filesystem and the same mounted memory stores, **answer keys must never enter the session.** Keep them in your client application and expose a **custom tool** `cert_score` (Part 12.8): the Meta-Reviewer submits a seat's answers, your client scores them against the keys and returns only the score. Build gauntlets from your corpus *before* the run (or in a separate preparation session), store the questions in the corpus store and the keys client-side.

| Seat | Gauntlet construction | Pass threshold (start; tune with experience) |
|---|---|---|
| S6 Prior-Art Hunter | Disguise 5 real past projects as "new candidates" among 10 | Recall ≥ 4/5, false "exists" ≤ 1/5 |
| S7 Red Team | Insert one known fatal flaw (rule violation, impossible latency, fake data source) into 5 candidates | Detects ≥ 4/5 |
| S13 Evidence Auditor | Plant 5 fabricated or misattributed citations among 20 real ones | Catches ≥ 4/5, false alarms ≤ 2 |
| S9 Realist | Estimate build hours for 5 projects with known effort | Median absolute error ≤ 30% |
| S10 Glue Master | Predict pass/fail of 10 spikes before running | Brier ≤ 0.2 |
| S1–S4 Generators | Retro-generation: given a past event's brief only, generate; check whether any candidate shares ≥ 4 genes with that event's real top-3 | Hit in ≥ 1 of 3 historical events |
| S8 Judge Simulator | Retrodiction (8.3) | See 8.3 |
| S14 Principal | Pick 1 from historical candidate sets | Pick in real top-3 more often than S8 alone |

## 8.3 Retrodiction backtest (certifies the Judge Simulator)

This is the most important certification in the system, because the Judge Simulator is the evaluator everything else optimizes against (Law 2), and an uncertified evaluator gets gamed (Law 7).

**Procedure.**
1. From the corpus, select **held-out events** (ideally ≥ 3) with known placements for ≥ 8 entries each, including non-winners. Prefer events similar in mechanism to the target event.
2. Give S8 only what judges had: brief, rubric, and each entry's public page/video summary. Hide placements. Hide any post-event commentary. Two ways to do this, in order of strength:
   - **Sealed sets (preferred):** you prepare held-out packages from your corpus ahead of time with placements stripped; the real placements stay in your client; S8's predictions are scored through the `cert_score` custom tool. S8 cannot see the answers.
   - **Audited in-run sets:** when the event's own benchmark file is the only source, the Reverse Engineer writes stripped packages to `/workspace/certification/heldout/`; placements remain in the corpus folder, which S8 is instructed not to read; the Meta-Reviewer scores in-sandbox and calls the `audit_log` custom tool (Part 12.8) to confirm S8's threads read only the held-out folder. Label results "audited, not sealed."
3. S8 runs the tournament on each held-out event.
4. Score: **top-3 hit rate** (how many real top-3 are in predicted top-3), **Spearman's ρ** between predicted and real ranks, and **pairwise accuracy**.
5. Compare against two baselines: random order, and a naive "most polished / most technically complex" heuristic.

**Status rules.**
- **Certified:** beats both baselines on ≥ 2 of 3 held-out events. Full weight in tournaments.
- **Provisional:** beats random but not the naive heuristic. Weight × 0.5; every match double-judged by a Principal lens.
- **Uncertified:** does not beat random. Weight × 0.5; every match double-judged; the dossier must state that ranking is low-confidence and lean harder on hedges.

**Leakage guard:** famous winners may be in the model's training data. Prefer lesser-known events and recent ones; record the guard taken. If a retrodiction is "too easy" (near-perfect on a famous event), discount it.

## 8.4 Calibration

Every vote at every gate includes a probability. The Meta-Reviewer computes Brier scores per seat. Seats that are overconfident (high-probability promotions that die next gate) get their votes down-weighted in the next tournament: weight = 1 − (Brier − best Brier in swarm), floored at 0.3.

## 8.5 Relegation and the bench

- A seat **below threshold on 2 consecutive cycles** (gauntlet or calibration) is relegated.
- Its replacement comes from the **bench**: pre-written variants of each seat that differ in a strong lever — a different model or effort level, a different information diet, a different method (e.g., Mechanism Importer variant that uses TRIZ contradiction matrices instead of analogy search).
- Relegations and their reasons are logged; the relegated variant can return if a later cycle shows it outperforming.
- Keep at least one bench variant per seat in your agent definitions (Part 12.4).

## 8.6 Decorrelation — measured, defended

**Metrics (per generation):**
- **Candidate overlap:** mean gene-wise similarity between candidates from different seats. Rising overlap = convergence.
- **Kill-vote agreement:** share of candidates where validators agree. Healthy band ~40–80%. Above 90% → seats are redundant (re-seed one); below 30% → noise (check calibration).
- **Source overlap:** Jaccard overlap of sources cited by different seats.
- **Niche coverage:** share of grid cells with at least one viable candidate.

**Levers, strongest first:**
1. **Different models / effort levels.** Within Managed Agents each predefined agent can run a different Claude model and effort setting. Model families correlate (Part 3.3); if you need a truly foreign judgment, an optional MCP server that calls a non-Claude model can serve as an extra tournament judge — weigh its cost and data-handling against the gain.
2. **Different information diets.** Seats see different evidence in Round 1 (Part 6.1).
3. **Different tools.** Search-only vs code-execution vs corpus-only.
4. **Different objectives.** Paid in kills vs paid in survivals vs paid in novelty.
5. **Different persona text.** Weakest lever; use only on top of the others.

**Agreement is a smell.** Unanimous promotion triggers forced dissent (Part 7.6). Unanimous approval is treated as a symptom of groupthink until evidence shows otherwise.
