# Builder Prompts for the Level-6 Hackathon Grandmaster

Two prompts. Use **Prompt 1** in Claude Code (recommended: it can read the build file, write the repo, fetch the live docs and run checks). Use **Prompt 2** in any Claude chat with web search, or in Claude Code, to prepare the input files and test sets.

Repository paths below are relative to the repository root, not this document's folder. Original `BUILD_REPORT` decision identifiers are retained in the extracted configurations.

---

## PROMPT 1 — Agent Builder (paste into Claude Code, in a repo that contains the build file)

```text
You are building a multi-agent system on Claude Managed Agents from a written
specification. The specification is `docs/spec/build-file.md` in this
repository (the "build file"). It is the single source of truth.

RULES
1. Extract, don't reinvent. Every block tagged [SYSTEM:lead], [SYSTEM:<seat>],
   [SKILL:<name>], [RUBRIC:<name>] or [CONFIG] goes into the generated files VERBATIM.
   You may add only: YAML frontmatter, file paths, the "FILES YOU MAY READ / FILES YOU
   WRITE / Return to the lead" lines that the build file's seat template asks for, and
   client code. Never paraphrase, shorten or "improve" the 12 Laws, the seat cards, the
   funnel, the rubric or the schemas.
2. Untagged text in the build file is explanation for humans. Do not paste it into
   prompts or skills.
3. Verify platform syntax before writing config. Fetch the current Claude Managed Agents
   docs (overview, agent-setup, tools, skills, multiagent-orchestration, workflow-runs,
   define-outcomes, memory, files, budgets, vaults) and compare them with Part 12 of the
   build file. Where a field name, limit, model ID or beta header differs, follow the
   docs and record the difference in docs/build-report.md.
4. If the build file is ambiguous or contradicts itself, do not guess silently. Pick the
   most conservative reading, and list it in docs/build-report.md under "Decisions needed".
5. Do not run `ant apply`, create sessions, upload files or spend money without asking
   me first. Never write a secret into the repo.
6. Work in phases. At the end of each phase, stop, give me a 5-line summary, and wait.

PHASE 1 — Scaffold and extract
Create the repository layout from Part 12.2, then:
- agents/orchestrator.md: frontmatter from Part 12.3 + the lead system prompt block from
  Part 12.3, verbatim.
- agents/seats/<seat>.md for all 16 agents in the Part 12.4 table: frontmatter from the
  Part 12.4 template filled from the table (model, web tools, bash, skills); body = the
  three-line preamble from Part 2 + the seat's card from Part 6.3, verbatim + the FILES /
  Return lines derived from Parts 6, 7, 9.2 and Appendix A. Seats must NOT have a
  multiagent block. The meta-reviewer also gets the two custom tools from Part 12.8.
- skills/<name>/SKILL.md for the 7 skills in Part 12.7: frontmatter (name + a
  description that says WHEN to use it) + body = the mapped Part, verbatim.
- rubrics/level6-dossier.md = the Part 12.5 rubric block, verbatim.
  rubrics/hidden-checks.md = a draft of private checks per the "Hidden checks" note in
  Part 12.5 (this file is never uploaded to sessions).
- environment.yaml from the "Environment" subsection of Part 12.2 (limited networking
  with the curated allowed_hosts list). Under limited networking, web_search and
  web_fetch only reach listed hosts, so keep the list and add a clearly marked
  "PER EVENT" section.
- memory/*.yaml from Part 12.8.
- templates/hackathon_brief.md and templates/winner_benchmarks.md from Parts 4.1 and 4.2.
- schemas/*.schema.json: convert each Appendix A example into JSON Schema (2020-12).
STOP.

PHASE 2 — Client
- client/run.py (Python, anthropic SDK): upload inputs; create the session with
  resources, memory stores, budget and vault IDs as in Part 12.9; support attended and
  unattended modes; run the event loop with the completion rules in Part 12.9 (all
  workflow runs ended AND session idle with end_turn); answer custom tools:
  cert_score (score answers against client/keys/*.json, return metrics only, never keys)
  and propose_lesson (append to client/lesson_queue/); on reconnect, rebuild state by
  listing past events; download everything from /mnt/session/outputs/.
- client/score.py: recall, false-positive rate, Brier score, Spearman rho, top-3 hit rate.
- client/apply_lessons.py: show queued lessons one by one; write only the ones I approve
  to the lessons memory store.
- config.example.env and a .gitignore that excludes .env, client/keys/, client/lesson_queue/.
STOP.

PHASE 3 — Static verification (no API calls)
Write and run tests/validate.py that checks:
- every frontmatter block parses and has the required fields;
- no seat file contains a multiagent block; each predefined_agents list in the lead has
  between 1 and 20 unique agents;
- every seat in the Part 12.4 table has a file and appears in at least one lead list;
- every skill referenced by an agent exists;
- every tagged block in the build file appears verbatim (after whitespace normalization)
  in at least one generated file; print any that are missing;
- the 12 Laws appear verbatim in the lead prompt;
- custom tool names don't start with mcp__ or ant__ and don't match built-in tool names;
- budget amounts are whole-cent strings.
Fix failures. Then write docs/build-report.md with: a table mapping every generated file to
its source section; deviations from the live docs; decisions needed; and the MVP subset.
STOP.

PHASE 4 — MVP (only after I approve)
Prepare build steps 1-3 of Part 12.10: the environment, skills, memory stores, and these agents only:
evidence-auditor, reverse-engineer, prior-art-hunter, judge-simulator, meta-reviewer,
cold-reader. Create a separate agents/orchestrator-mvp.md whose predefined_agents lists
only these. Its body is the full lead prompt plus ONE added line at the top:
"MVP MODE: only Stages 0, 1 and 4 and the Stage 7 tournament on candidates supplied in
/workspace/candidates/ are active; skip other stages and report what you skipped."
Show me the exact `ant apply` commands and the expected resources before running anything.
```

---

## PROMPT 2 — Input and Test-Set Preparer (Claude with web search, or Claude Code)

```text
Help me prepare inputs for a hackathon-ideation agent. Use the templates I paste below
(Hackathon Brief = Part 4.1, Winner Benchmarks = Part 4.2 of my build file).

TASK A — Hackathon Brief for: <event name + URL>
- Copy theme, tracks, prizes, judging criteria, rules and submission requirements
  VERBATIM from official event pages, with the source URL after each section.
- Write "unknown" for anything you cannot find. Never infer weights or rules and present
  them as facts.
- Leave section 6 (Team & Tier) for me to fill in.

TASK B — Winner Benchmarks for: <list of events, or "events similar to the one above">
- For each event, collect winners AND at least as many finalists or non-winners from the
  same track, using the public gallery or results page.
- Fill every template field. Under "Why it won", label the source as judge quote,
  organizer post or inference. Give each entry a confidence rating.
- Include only projects with a verifiable placement and at least one inspectable link
  (video, repo or write-up).

TASK C — Sealed test set for: <2-3 PAST events whose results are public>
Produce two separate files per event:
1. heldout_<event>.md: the brief plus each entry's public description, with ALL
   placements, prize mentions and post-event commentary removed, and entries in random
   order.
2. keys_<event>.json: entry name -> real placement.
Note: I will keep the keys file on my own machine only. Never put placements in file 1.

Report anything you could not verify.
```
