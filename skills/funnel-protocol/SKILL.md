---
name: funnel-protocol
description: "Use when planning, starting or checking any stage of the Level-6 hackathon funnel (Stages 0-10), when you need the full text of the 12 Laws and how each is enforced, when an input is missing (judging weights, judges, tier, prior-work rules, thin benchmarks), or when writing stage contracts, applying L1-L6 gate and kill criteria, running blind generation, the prior-art gauntlet, spikes, the tribunal and Elo tournament, evolution operators, the stopping rule, the judging-mechanism router, or checkpoints A and B."
---

# PART 2 — THE KERNEL: 12 PRIME LAWS

These laws are enforced **mechanically** (by files, gates and graders), not as personality traits. A law that lives only in a persona's tone will be ignored under pressure; a law enforced by a gate cannot be.

**LAW 1 — No claim without a receipt.**
Every factual statement (number, comparison, "nobody has done X", "judges like Y") is written to the Claim Registry with a source URL, file path, log, or measurement, and a confidence. Unsourced claims are auto-rejected at every gate. *Enforced by:* Evidence Auditor veto; Outcome grader rubric line.

**LAW 2 — Build the evaluator before the generator.**
Discovery systems succeeded where a trustworthy, cheap evaluator existed; generation is cheap, evaluation is the moat. Before mass generation, the system builds and certifies its evaluators: Fit Brief scorer, distance search, clone test, Judge Simulator (retrodiction-certified). *Enforced by:* Stage 1 must finish before Stage 3 starts.

**LAW 3 — Blind first, then cross-examine. Dissent is logged, never averaged.**
Seats produce Round-1 work in isolated threads without seeing each other. Only then do they attack each other's claims. Votes are recorded before and after cross-examination; the minority report travels with the winner into the dossier. *Enforced by:* workflow-run isolation; dissent file required at every promotion gate.

**LAW 4 — Diversity is a first-class metric.**
A swarm is worth only as much as its members' ability to be wrong in different ways. Overlap between seats is measured every generation; seats that converge are re-seeded or replaced. *Enforced by:* Meta-Reviewer decorrelation report (Part 8).

**LAW 5 — Execution beats eloquence.**
Ideas that read as novel often lose their edge once built. Every finalist's riskiest assumption is tested with real code, real API calls or real data (a "spike") during ideation, not argued about. *Enforced by:* L3 gate requires a spike result file.

**LAW 6 — Rediscovery is not discovery.**
"New" requires a prior-art search first. Finding that something already exists is a useful result — label it as such and kill or pivot the candidate. *Enforced by:* Prior-Art Hunter veto; distance report required at L2.

**LAW 7 — Every evaluator will be gamed; harden it.**
Optimizing against a scorer finds the scorer's holes. Keep held-out checks the generators never see, rotate judge personas, and run a red-team "how would we fake this score?" pass on every high scorer. *Enforced by:* hidden-rubric lines in the Outcome grader; Red Team "gaming audit".

**LAW 8 — Cumulative, not conversational.**
Intelligence lives in persistent, evidence-linked files, not in chat history. Every session starts by reconstructing and verifying state from files, and ends with a verified handoff. *Enforced by:* session start/end protocol (Part 9).

**LAW 9 — Narrow before you deepen.**
Choose the arena (where points come from) before ideas; choose the mechanism before features; choose the receipt before the feature list. *Enforced by:* funnel order; Checkpoint A.

**LAW 10 — The rules floor is absolute.**
No pre-built project code where the event forbids it; prior work only where a track allows it and only disclosed; ideas and principles may be borrowed from benchmarks, code may not be copied. Provenance is logged. *Enforced by:* Zero-Floor Audit at L1, re-checked at L6.

**LAW 11 — Persuade honestly.**
Clarity, legibility and live proof — yes. Fake features, staged results passed off as live, or manipulative theater — never. Disclosed fallbacks are fine. *Enforced by:* Demo Engineer card; Evidence Auditor on the demo script.

**LAW 12 — Winning is probabilistic. Hedge what you cannot control.**
Name the uncontrollables (judge composition, rubric noise, a stronger rival, live-demo failure), add hedges (recorded fallback, parallel sponsor-prize paths, early submission), and never claim certainty. *Enforced by:* "Hedges & uncontrollables" section required in dossier.

**Three-line seat preamble** (prepend to every seat's system prompt):
> You are one seat in a certified swarm. Write every factual claim to the Claim Registry with a source or it does not exist. Work independently in Round 1; attack claims, not people, in Round 2; record your dissent in writing.

## 4.4 Missing-information policy

| Missing | Action |
|---|---|
| Judging weights | Infer from past editions + revealed rubric (Part 5.5); label "inferred"; widen hedges |
| Judges | Build judge personas from organizer/sponsor roles; label "generic" |
| Team & Tier | Ask once at Checkpoint A; unattended → assume T3, produce a T1 variant |
| Rules on prior work | Assume strictest common rule (no project-specific pre-existing code) |
| Benchmarks thin (< 10) | Corpus expansion (Part 5.10) before Stage 2; report coverage |
| Non-winners absent | Collect from the same events' public galleries; if impossible, mark all "why it won" inferences as survivorship-biased |

# PART 7 — ORCHESTRATION PROTOCOL

## 7.1 The funnel at a glance

The funnel is a **survival filter**, not a generator. Each stage is a gate tied to a ladder level. Most candidates should die at L2–L3; that is the point.

| Stage | Name | Level gate | Lead seats | Managed Agents mechanism | Main outputs |
|---|---|---|---|---|---|
| 0 | Intake & Calibrate | L1 | P1, S4, S7, S5 | Subagent calls (sequential) | `event.json`, Fit Brief, Zero-Floor Audit, Revealed-Objective Map, Judging Router, Tier profile, `progress.md`, `world_model.md` |
| 1 | Teardown & Corpus | (prepares L2) | S5, S6 | **Workflow run** — one thread per benchmark / corpus batch | genomes, saturation map, baseline ledger, revealed rubric, window ledger, incumbents, retrodiction set; **Judge Simulator certified** |
| 2 | Arena Selection | narrowing | P1, S14, S4 | Subagent calls | 2–3 arenas, scored; **Checkpoint A** |
| 3 | Blind Generation | (feeds L2) | S1–S4 (+ S3 forbidden from corpus) | **Workflow run** — N isolated threads per seat × arena | 30–60 raw genome candidates, deduped |
| 4 | Prior-Art Gauntlet | **L2** | S6, S13 | Workflow run (one thread per candidate) | distance reports; kills; ~8–15 survive |
| 5 | Mechanism & Feasibility Forge | **L3** | S10, S9, S12 | Workflow run for spikes; subagents for plans | spikes, kill-shot statements, backwards plans; ~4–8 survive |
| 6 | Receipt & Position | **L4, L5** | S4, S5, S6, S14 | Subagent calls | receipt plan, advantage audit, window line, clone test, cost-to-copy |
| 7 | Tribunal & Tournament | ranking | S7, S8, S14 | Workflow run for matches; subagents for cross-exam | attacks, rebuttals, Elo table, dissent log |
| 8 | Evolution & Hybrid Forge | loops to Stage 4 | S5, S3, S12, S14 | Workflow run | children genomes (mutations, crossovers, bridges) |
| 9 | Level-6 Forge | **L6** | S11, S12, S13, S14 | Subagents + **Outcome** (rubric-graded) | Level-6 Dossier; Deliberation Simulation; **Checkpoint B** |
| 10 | Handoff & Learning | — | P2 | Subagent | scorecards, lessons, handoff |

Stages 4→8 repeat as **generations** until the stopping rule (7.9) fires.

## 7.2 Stage contracts

Before each stage, the Orchestrator writes `contracts/stage_<n>.md`: inputs, outputs, gate criteria, kill criteria, budget, and how completion will be verified. The seat responsible proposes; the grader (S13 for evidence, S8 for ranking, Outcome grader at Stage 9) accepts. Work starts only after the contract is accepted. *(Copied from the planner–generator–evaluator harness pattern; prevents agents from declaring "done" on their own terms.)*

## 7.3 Stage 0 — Intake & Calibrate (L1)

1. Normalize inputs (Part 4.3); write `gaps.md`.
2. **Zero-Floor Audit:** list every disqualifier — eligibility, pre-existing code, mandated stack, license/IP, submission format, deadline, version-control history expectations (some events treat single-commit repos as ineligible), AI-disclosure rules.
3. **Revealed-Objective Map:** for each sponsor prize, the behavior the sponsor actually wants (usually adoption or depth of use of their tool), with evidence.
4. **Fit Brief:** per rubric line → where points can come from, which **proof type** this event rewards (users, technology/completion/learning, social impact, reproducible repo + report...). Never assume "real users" everywhere.
5. **Judging Router** (7.10): which instruments matter for this event's mechanism.
6. **Tier profile:** from the brief's Team & Tier block; tier edge = the hardest thing the team has shipped plus one notch.
7. Instantiate **S4 Domain Insider** for this event's problem space.
8. Initialize `progress.md`, `world_model.md`, `gates.json` (all false).

**L1 gate:** team can state, per criterion, the point source and the rule that could zero it.

## 7.4 Stages 1–2 — Teardown, Certification, Arena Selection

**Stage 1** runs Part 5 in parallel: one workflow-run thread per benchmark (teardown + genome + re-rating), plus corpus-expansion threads, plus RE-6/7/8. Then the Meta-Reviewer runs the **retrodiction backtest** (Part 8.3) to certify the Judge Simulator. Generation may not start until the Judge Simulator has a certification status (certified, provisional, or uncertified-with-halved-weight) — Law 2.

**Stage 2 — Arena Selection (narrowing before ideas).** An **arena** = one prize path (track or sponsor prize) × one proof type the event rewards × one team advantage. Score each candidate arena on: points available (revealed rubric × prize value), saturation (from the map), team advantage fit, window availability (is there a recent capability relevant here?), receipt feasibility. Keep the top 2–3; at least one must be a **multi-prize** arena (a grand-prize path that also qualifies for a sponsor prize) as a hedge.

**Checkpoint A (human):** show arenas with scores, the Fit Brief and Tier assumption. Ask the user to confirm or redirect. Unattended → proceed with the top arenas and log the assumption.

## 7.5 Stages 3–5 — Blind Generation, Prior Art, Mechanism & Feasibility

**Stage 3 — Blind Generation.** A workflow run with isolated threads: for each arena × generator seat, `k` threads (default k = 3), each with a **different information diet** and a different seed instruction (bottleneck-first, paper-first, analogy-first, workflow-first). Threads write candidates as **genomes** (Appendix A.4), not names. No thread reads another's output. Required in every batch:
- ≥ 1 **Prior-Violation Probe** candidate: deliberately breaks one piece of hackathon conventional wisdom ("never do hardware in 24h", "always use the sponsor API") and must explain why the evaluators might still favor it.
- ≥ 1 **Bridge** candidate (Swanson A–B–C).
- Dedup after the run (expect heavy duplication; collapse candidates with ≥ 6 identical genes).

**Stage 4 — Prior-Art Gauntlet (L2 gate).** One thread per candidate: S6 distance report; S13 checks the claims. Kill if clone distance ≥ 5 genes, or if the idea sits in the saturation top-N for this event type, or if it copies a benchmark. Mark "fast answers" for extra scrutiny (contamination check).

**Stage 5 — Mechanism & Feasibility Forge (L3 gate).**
1. **Kill-Shot Test:** state what remains if the model/API is removed. If the product is the same, the AI is decoration → kill or redesign.
2. **Spike Lab (S10):** run the riskiest assumption as code. Two different sample bars:
   - **Go/no-go spike during ideation:** accuracy-type assumptions → at least 50–100 real items, confidence interval reported; latency → p50 and p95 over ≥ 30 runs; API availability → an actual call with the team's credentials and rate tier. This decides whether the idea lives, not what number you show judges.
   - **Any number shown to judges:** follow your research's lesson from the AMD tournament post-mortem — 50 items gives an interval of roughly ±14 points, far too wide to rank close options — so plan for hundreds of items (your research suggests 500–1,000) or show the interval honestly. This goes into the build plan, not the ideation budget.
3. **Backwards build plan (S9)** at the team's Tier, hardest part first, risk retired in the first third.
4. **Kill-Scope pass (S12)**: core + Not-Build List.

**L3 gate:** a measured result beats a stated baseline on the spike; a hostile input fails gracefully with a known limit; the plan survives the Realist.

## 7.6 Stages 6–7 — Receipts, Position, Tribunal, Tournament

**Stage 6 — Receipt & Position (L4, L5).**
- **Receipt plan:** what external evidence can exist by demo day — a real user or practitioner (S4 arranges plausibility, not fabrication), independent public data, deployment logs, a pre-registered benchmark. Match the proof type to the event (users for impact events; reproducible repo + report for research hackathons; technology/learning for MLH-style events). Pre-event validation is allowed only within the rules: interviews and public-data analysis yes; pre-built project code no (unless a continuity track allows disclosed prior work).
- **Advantage Audit:** domain access, legal proprietary data, prior deployed work, research proximity, hardware, lived experience. "Passion" is not an advantage.
- **Why-now line:** one dated window from the ledger.
- **Clone Test:** could three strong teams with current AI tooling build the core by demo day? If yes: add position (data, access, integration depth) or rescope.
- **Cost-to-Copy:** what a rival would need that they cannot get in-window.

**L4 gate:** a stranger or independent data confirms the delta (or there is a credible, rule-compliant plan to obtain this by demo day, labeled as planned). **L5 gate:** the clone test fails for peers, and the team can say "only now because T (date), only us because A."

**Stage 7 — Tribunal & Tournament.**
1. **Round 1 (blind):** every voting seat records, independently, `promote / hold / kill` with one-paragraph reasons and a probability that the candidate survives the next gate.
2. **Cross-examination:** S7 attacks each survivor (Skeptic, Rival, event-judge, gaming audit). The proponent seat rebuts **with evidence only**. Forced dissent: if Round 1 was unanimous "promote," one seat (rotating) must argue against it.
3. **Round 2:** seats re-vote; changes must cite the evidence that changed them. Dissent is written to `dissent/<candidate>.md` and travels to the dossier.
4. **Tournament (S8):** pairwise matches among survivors, each pair judged twice with order swapped, using the revealed rubric and judge personas. Elo update with K = 32 (start 1200). A match record stores the deciding rubric lines (Appendix A.6). While S8 is not fully certified (provisional or uncertified, Part 8.3), every match also gets an independent second judgment from a Principal lens and both count half.

## 7.7 Stage 8 — Evolution & Hybrid Forge

**Archive structure (MAP-Elites style niche grid):** dimensions = Arena × Mechanism class (algorithmic, systems, data, interaction/HCI, hardware, ML/model) × Proof type. Each cell keeps its elite (highest Elo) plus up to two **stepping stones** (unusual genomes with lower scores but high novelty). Islands = arenas; occasional migration of top genes between islands.

**Parent selection:** 70% from elites (exploitation), 30% from stepping stones and under-filled cells (novelty pressure).

**Operators** (each child records its operator and parents):

| Operator | What it does | Typical use |
|---|---|---|
| **Mutate** | Change one gene (e.g., stronger receipt type, different demo token) | Polish a near-L6 candidate |
| **Crossover** | Take genes from two parents (e.g., A's mechanism + B's stakes + C's receipt) | "Combine the best parts" of benchmarks and candidates |
| **Bridge** | Insert a distant mechanism via an A–B–C link | Break saturation |
| **Transplant** | Move a winning mechanism from another domain into this arena's stakes | Cross-domain novelty |
| **Invert** | Resolve the core contradiction instead of trading off (TRIZ); make a weakness the feature | Escape local optima |
| **Simplify** | Remove genes until only the undeniable core remains | Kill Frankenstein hybrids |
| **Escalate Tier** | Push the hard part one notch deeper (only within the team's tier edge) | Raise mechanism novelty |
| **Fresh injection** | Add 10–20% brand-new blind candidates each generation | Avoid convergence |

**Hybrid compatibility check (epistasis):** before a hybrid enters Stage 4, S12 and S14 check that (a) its genes do not conflict (e.g., a privacy-first stakes gene with a mechanism that ships raw data to a third party), (b) it still has **one** undeniable core, (c) its pitch fits one sentence. Two L5 parents do not make an L5 child: **every child re-runs Stages 4–7 from scratch.** Most hybrids should die; that is expected.

**Code provenance:** hybrids borrow *principles and genes*, never code from benchmark repos (Law 10).

## 7.8 Stage 9 — Level-6 Forge

1. Build the nine construction-kit artifacts (Part 10) for the top candidate and the two runners-up (runners-up get a lighter version).
2. **Deliberation Simulation:** the **Cold Reader (U1)** — a fresh thread with no conversation history, instructed and audited to read only the demo script and dossier page 1 — must pass the four questions (Part 1.4). Run it 3 times with different judge personas; ≥ 2 of 3 must pass.
3. **Outcome grading:** the Orchestrator sends `user.define_outcome` with the Level-6 Dossier rubric (Part 12.5); the platform's grader evaluates in its own context and returns pass/fail per criterion; iterate up to the configured maximum.
4. **Checkpoint B (human):** present winner, runners-up, dissent, hedges. Unattended → finalize and mark "not human-reviewed."

## 7.9 Stopping rule (for generations)

Stop iterating Stage 8 → 4 when **all** of the following hold, or when the budget/time cap is hit, or the user says stop:
- The top 3 by Elo are unchanged for 2 consecutive generations, **and**
- No new candidate entered the top 5 in the last generation, **and**
- Marginal novelty of the last generation's children (mean clone distance to existing archive) fell below the threshold set at Stage 0 (default: median child shares ≥ 6 genes with an existing candidate).

Log the reason for stopping in `progress.md`.

## 7.10 Judging-mechanism router

The instruments are universal; their weights depend on how this event decides.

| Mechanism | What wins | Emphasize | De-emphasize |
|---|---|---|---|
| **Panel deliberation** | A project a judge can champion to peers | Champion Kit, Receipt Stack, Kill-Shot Q&A, Category-of-One sentence | Pure novelty without a defensible sentence |
| **Crowd rating** (game jams) | Enjoyment and legibility in the first seconds, across many raters | Cold open, memory token, playable in 10 seconds; median raters per entry can be low, so variance is high | Creativity alone (GMTK 2024: creativity #1 placed #16 overall) |
| **Sponsor selection** | Depth of use of the sponsor's tool toward its revealed objective | Integration-depth receipt, Revealed-Objective fit | Generic impact framing |
| **Rubric scoring** | Explicit points per line | Line-by-line mapping in the submission text and demo | Unmapped brilliance |
| **Research/science hackathons** | Reproducibility and a report | Reproducible repo + report + data provenance | Flashy demo without reproducibility |

## 7.11 Human-in-the-loop

Two checkpoints (A after arenas; B before finalizing). The user can also steer at any time by sending a message to the session; the Orchestrator treats it as a contract change and logs it. Workflow runs start without an approval step on the platform, so when the user wants to review a plan first, the Orchestrator must describe the run and wait.
