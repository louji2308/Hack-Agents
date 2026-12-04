# BUILD_REPORT

> Historical implementation report, originally written on 2026-11-24. The early status and
> risk statements below describe that point in the build; the later operations log records
> subsequent SDK installation and real sessions. For current instructions, use
> [Getting started](getting-started.md) and [Operations](operations.md).
>
> Organization update (2026-12-04): this file was `BUILD_REPORT.md`; the specification is now
> [spec/build-file.md](spec/build-file.md), builder prompts are
> [spec/builder-prompts.md](spec/builder-prompts.md), and QNX inputs/results are consolidated in
> [the case study](../case-studies/qnx-global-hackathon/README.md).
> Paths and account/session details in the historical log remain as originally recorded.
> `BUILD_REPORT D2`-style references elsewhere retain the decision IDs below.

Build file **v1.2** (2026-11-24). Status: **Phases 1–3 done; Phase 4 (MVP) applied on 2026-11-24** (16 resources, IDs in `claude-lock.json`).
Installed: `ant` 2.13.0 (`~/.local/bin`, checksum-verified). Not yet done: SDK install, corpus seeding, any session, any commit.

Numbering: D1–D21 and B1–B15 are this report's decisions (the build file's 12.2 "decision D2" refers
to this numbering). They are unrelated to the build file's own Appendix D (Design Dissent Log).

## 1. Verification

| Command | Result |
|---|---|
| `python tests/validate.py` | **186 passed, 0 failed**, 3 notes (the recorded adaptations), 32 checks |
| `python tests/test_client.py` | **104 passed, 0 failed** (offline; a fake SDK replays scripted session events; includes a regression test for every finding of the independent review, §7) |
| Mutation test of the validator (13 deliberate breakages on a temp copy) | **13 / 13 caught**: one changed word in a seat card, a paraphrased Law, a seat with a `multiagent` block, a decimal budget, a custom tool named `bash`, a missing skill folder, web turned on for the Judge Simulator, an edited rubric line, a stale bundled schema, bash without the `auto` policy, a leaked API key, a non-MVP seat in the MVP lead, a removed `git push` deny rule |

What `validate.py` checks: frontmatter of all 18 agents, 7 skills, 2 memory stores and the
environment against the vendored `ant apply` schemas (`tests/platform_schemas/`); the multiagent
rules; each of the 16 seats against its Part 12.4 table row; every skill reference; all 32 tagged
blocks of the build file (28 word for word, 2 `[CONFIG]` blocks after declared substitutions, the
12.4 template instantiated in 15 seats, the 12.9 client sketch as 30 required elements of
`client/run.py`); the 12.4 worked example and both 12.8 custom-tool blocks; the 12 Laws of the
Part 12.3 block in both lead prompts, and each lead body exactly equal to the 12.3 block (MVP: plus
its one line); custom tool names; whole-cent budgets; bash on `auto`; seat preamble and FILES/Return
lines; JSON Schemas valid and identical in `skills/schemas/`; one inference geography; a secrets
scan; the hidden-checks guard; client compilation; and the client offline tests.

## 2. File map

| File | Source in the build file |
|---|---|
| `agents/orchestrator.md` | 12.3 `[CONFIG]` frontmatter (adapted: X1, B9, D16, B1) + 12.3 `[SYSTEM:lead]` block, verbatim (D1) |
| `agents/orchestrator-mvp.md` | Same, lists cut to the six MVP seats; body = the MVP line + the 12.3 block (Phase 4) |
| `agents/seats/bottleneck-mathematician.md` … `cold-reader.md` (16) | 12.4 template `[CONFIG]` filled from the 12.4 table + Part 2 seat preamble + 6.3 card (verbatim) + FILES / Return lines derived from Parts 6, 7, 9.2, Appendix A. `prior-art-hunter.md`: 12.4 worked example. `meta-reviewer.md` tools: both 12.8 blocks |
| `agents/bench/` | 12.2 layout; empty (B8) |
| `skills/funnel-protocol/SKILL.md` | Part 2 (full) + 4.4 + Part 7 (12.7, D1) |
| `skills/long-running-ops/SKILL.md` | Part 9 |
| `skills/reverse-engineering/SKILL.md` | Part 5 |
| `skills/certification/SKILL.md` | Part 8 |
| `skills/expert-lenses/SKILL.md` | 6.4 |
| `skills/dossier-template/SKILL.md` | Part 10 |
| `skills/schemas/SKILL.md` + `*.schema.json` | Appendix A + the converted JSON Schemas (D18) |
| `rubrics/level6-dossier.md` | 12.5 `[RUBRIC:level6-dossier]` |
| `rubrics/hidden-checks.md` | 12.5 "Hidden checks" note — private draft, never uploaded |
| `environment.yaml` | 12.2 Environment `[CONFIG]` (adapted: D15) + marked PER EVENT section |
| `memory/grandmaster-corpus.yaml`, `memory/grandmaster-lessons.yaml` | 12.8 (+ X2); lessons store per 9.4 |
| `templates/hackathon_brief.md`, `templates/winner_benchmarks.md` | 4.1, 4.2 |
| `schemas/*.schema.json` (10) | Appendix A.1–A.10 → JSON Schema 2020-12 (B6) |
| `client/run.py` | 12.9 `[CONFIG]` sketch + event-loop rules; 12.2 D2 paragraph; 12.8 custom tools; 9.8 reconnection |
| `client/score.py` | 8.2–8.4 metrics |
| `client/apply_lessons.py` | 9.4 / 12.8 lesson review |
| `client/seed_corpus.py` | 12.8 "Seed before the first run" (refuses answer keys) |
| `config.example.env`, `client/requirements.txt`, `.gitignore` | Client configuration; CLAUDE.md rule 4 |
| `tests/validate.py`, `tests/test_client.py`, `tests/platform_schemas/` | Phase 3 |

## 3. Deviations from the build file (docs win)

| # | Build file | Docs | Repo |
|---|---|---|---|
| X1 | Skills as `{type: custom, skill_id: <…>}` placeholders | `ant apply` takes relative paths wherever an ID is expected and pins `{type: custom, skill_id, version}` | `../skills/<name>` (lead), `../../skills/<name>` (seats) |
| X2 | Memory stores in `memory/` | `ant apply` infers memory stores from `memory_stores/`; an unclassifiable YAML file is an error | Kept `memory/`; `type: memory_store` added (allowed by the schema) |
| X3 | Seats in `agents/seats/` | Directory walking infers agents only directly in `agents/` | Every `ant apply` command names its files; never `ant apply .` |
| X4 | "Sonnet (high effort)" | Effort lives in the model object | `model: {id: claude-sonnet-5-5, effort: high}` |
| X5 | Opus seats for depth | Claude Opus 5.5 defaults to effort `medium` | See B9 |
| X6 | Advisor `claude-opus-5-5`, optional | Its advice reaches the lead; the client sees a `redacted` placeholder; billed at advisor rates | Kept |
| X7 | `ant apply` | Needs `ant` ≥ 1.30.0; paths under `predefined_agents` need ≥ 1.40.0 | `ant` is not installed here |
| X8 | 12.9 sketch logs the session stream for `audit_log` | The session stream carries child threads' start/end and blocking calls only, not their reads/writes/fetches | `audit_log` reads each matching thread's events with `threads.events.list` on demand and caches them locally |
| X9 | Answer `requires_action` with `user.tool_confirmation` | `{tool_use_id: <agent.tool_use event id>, result: allow\|deny, deny_message?}`; answer each `ask` call when its own event arrives; server `auto` denials can't be overridden | Implemented; late answers (400) are logged |
| X10 | Outputs via Files API by `scope_id` | Needs the beta on the request: `client.beta.files.list(scope_id=…, betas=[…])`; download with `client.files.download` | Implemented |
| X11 | `user.custom_tool_result` | Also takes `is_error` | Set on failed tool calls |
| X12 | MVP: "candidates supplied in /workspace/candidates/" | File resources mount only under `/mnt/session/uploads/` | `run.py --candidates DIR` mounts them at `/mnt/session/uploads/candidates/` and the kickoff tells the lead to copy them (the MVP line itself is unchanged) |

Confirmed unchanged against the docs: beta headers; model IDs; the `multiagent_20261001` shape and
limits (one level, ≤ 25 child threads, ≤ 20 unique agents per list); workflow-run limits (64 working
threads, 1,000 agents, 24 h, 10 open runs); outcomes (default 3 / max 20 iterations; allowed in
`initial_events`); memory limits and mount paths; skills (500 per session); budget `amount` in whole
US cents as a string; environment networking rules; custom-tool calls and approvals from child
threads are relayed to the session stream.

## 4. Decisions

### Taken by you (v1.2)

| # | Decision | Where |
|---|---|---|
| D1 | 12.3 is the only `[SYSTEM:lead]` block; Parts 2 and 4.4 go to `funnel-protocol` | Lead body = 12.3 block (validated exactly); skill = Part 2 + 4.4 + Part 7; the Laws check compares against the 12.3 block |
| D2 | `bash` on `auto`; the client answers approvals per 12.2 | Every agent with bash; `bash_policy()` + `Runner.answer_confirmation()`; log in `client/runs/<session>/approvals.jsonl` |
| D8 | `audit_log` custom tool; no logs copied into the session | Meta-reviewer tool (12.8 verbatim); `ThreadAudit` returns paths, hosts and counts, never contents (tested) |

### Taken by me after review (you delegated D3–D21 and later all decisions)

Rows marked **changed** differ from what the build file says or implies.

| # | Decision | Why |
|---|---|---|
| B1 changed | The lead also gets `auto` on bash (12.2 says "on seats") | The lead reads seat outputs that can carry injected text; its bash is the most privileged |
| B2 changed | Evidence-auditor: `web_fetch` on, `web_search` off | 6.1 lever "registry + source fetch only"; it verifies given sources, it does not discover |
| B3 changed | `schemas` skill also on principal-engineer and demo-engineer (12.4 table omits it); not on cold-reader | They write `gates.json`, `matches.jsonl`, `claims.jsonl` (12.7: schemas for "all seats that write files"); the cold reader must stay isolated |
| B4 changed | Answer keys only in `client/keys/` (9.2 says a read-only memory store) | 8.2, 9.4, 12.8 and Appendix D8: anything mounted is readable by every seat |
| B5 changed | Unnamed paths: candidate genomes `/workspace/corpus/genomes/gn_<id>.json`; RE-6 `/workspace/corpus/problems/<id>.md`; quarantine `/workspace/quarantine/`; spike code `/workspace/candidates/spikes/<id>/`; other unnamed outputs where `contracts/stage_<n>.md` says | 9.2 has one genomes folder and A.3 allows `source: candidate`; 7.2 makes stage contracts name outputs |
| B6 changed | Schemas require `created_by`, `stage`, `ts` (examples omit them) | Appendix A intro: every object carries them; provenance is what Law 1 and Law 8 audit |
| B7 changed | Judge-simulator and cold-reader don't read `world_model.md`; S1–S3 do read `event.json` | The world model shows the top-5 (anchoring the judge, Law 3); generators need the rules and tier (Law 10, L1) — their decorrelation lever is the source diet |
| B8 changed | `agents/bench/` empty (8.5 asks for one variant per seat) | The build file specifies only two variants (Haiku crawl, Haiku kill-scope); relegation is MVP step 7, so bench work belongs there |
| B9 changed | Effort `high` on the lead, judge-simulator and principal-engineer; generators stay at the default | Opus 5.5 defaults to `medium`; these three are the depth roles; generators are breadth and run many parallel threads |
| B10 changed | Bash approvals. **Allow:** read/compute/write inside `/workspace`, `/mnt/session/outputs`, `/mnt/session/uploads`, `/mnt/memory`, `/tmp`. **Deny:** `git … push` (any options), scp/sftp/ftp/rsync-to-host, package or image publishing, cloud-storage uploads, curl/wget upload flags (incl. clusters like `-sd`), inline code (`python -c`, `bash -c`, heredocs) that POSTs/uploads, any environment dump (`printenv`, bare `env`, `export -p`, `/proc/*/environ`), a credential-named variable written to a file (any case). **Ask (attended) / deny (unattended):** network commands in command position, `..`, `$HOME`/`~`, a bare `/`, other absolute paths. Quoted arguments count as data unless the command runs inline code | 12.2 names only `/workspace` and outputs; read-only mounts and scratch are local too. Text rules cannot see inside a script file, so a script under `/workspace` that calls the network is approved; egress stays bounded by `allowed_hosts`, and the server's `auto` check runs first |
| B11 changed | Unattended: up to 3 "continue with defaults" nudges if the lead stops before the outcome finishes | Otherwise an unattended session can wait forever at a checkpoint |
| B12 | `/outcome` at the attended prompt sends the rubric outcome (refused in MVP mode); unattended runs use a client-written outcome description | 12.9 attended/unattended modes; the MVP never reaches Stage 9 |
| B13 | `cert_score` scores detection (S6, S7, S13), estimate (S9), probability (S10), pick (S14), retrodiction (S8) keys with 8.2 thresholds; S1–S4 retro-generation is scored by hand | Gene matching is semantic; per-event retrodiction returns `pass: null` because certification needs ≥ 2 of 3 events |
| B14 | `audit_log` stage filter applies to workflow-run threads (by run name) | Only runs carry a name; subagent threads are returned unfiltered and marked |
| B15 | `client/seed_corpus.py` added | MVP step 3 needs sealed held-out packages in the corpus store (8.2, 8.3, 12.8); the script refuses key files and key-shaped JSON |
| B16 | `cert_score`: one scored attempt per (action, seat, test) per session; repeats return the first result; a local ledger warns when a test is answered again in a later session. Gauntlet keys must name their seat; thresholds follow the key's seat | Unlimited attempts let a seat rebuild a key one item at a time (review finding 9); 8.2 requires answers the seat cannot see |
| B17 | Retrodiction scoring: unranked entries count as tied for last; top-3 uses only entries certainly in the real top 3, and predicted ties get a fair share of slots | A partial or all-tied answer must not beat the baselines (review findings 7, 8, 10) |
| B18 | Lessons: control, bidi and zero-width characters are escaped as `\uXXXX` when queued and when shown; an edit is saved before the write; a write whose response was lost is detected on retry | A reviewer must approve exactly what gets stored (11.2 memory poisoning; review findings 13, 14) |
| B19 | Event loop: HTTP 408/409/429/5xx reconnects (the replay re-answers waiting calls); `retries_exhausted` keeps following while a run is open; a refused send re-prompts | Part 12.9: work is done only when every run has ended; a crash would leave run threads unanswered (review findings 4–6) |
| D5 | No domain allowlist on paper-translator | "Consider" only; `allowed_hosts` already limits it |
| D12 | prior-art-hunter stays workflows-only (7.1 lists it at Stage 6) | The lead can run a one-thread workflow; `[CONFIG]` lists unchanged |
| D13 | Followed 12.3 lists, not the 12.1 diagram | `[CONFIG]` wins over a diagram |
| D15 changed | `allow_mcp_servers: false` | Its own comment: "only if an agent declares an MCP server"; none does (least privilege) |
| D16 changed | Lead web tools off | The lead routes and never researches; keeps untrusted pages away from the most privileged agent |
| D18 changed | JSON Schemas bundled in the `schemas` skill | 9.5 asks the lead to verify artifacts "parse against its schema"; the sandbox installs `jsonschema` |
| D19 | Parallel writes to single JSON files (`window_ledger.json`, `gates.json`, `claims.jsonl` audits) | Watch in the first run; prompts stay verbatim |
| D20 | Cold Reader: fresh thread per persona | In its description |
| D21 | `hidden-checks.md` never reaches a session | `run.py` refuses to upload it; the validator checks no agent or skill references it |

## 5. MVP subset (Part 12.10 steps 1–3)

| Step | Component | Repo pieces |
|---|---|---|
| 1 | Claim Registry + Evidence Auditor | `evidence-auditor`, `schemas` skill (Claim schema) |
| 2 | Reverse Engineer + genomes + Prior-Art Hunter | `reverse-engineer`, `prior-art-hunter`, `reverse-engineering` skill |
| 3 | Judge Simulator + retrodiction | `judge-simulator`, `meta-reviewer` (`cert_score`, `audit_log`), `certification` skill, sealed packages seeded with `seed_corpus.py`, keys in `client/keys/` |
| — | Deliberation utility | `cold-reader` |
| — | Lead | `orchestrator-mvp.md`: Stages 0, 1, 4 and the Stage 7 tournament; lists only the six seats |

## 6. Phase 4 — applied

Applied with the command below (with `--yes` after the dry run was reviewed) to Loki's Individual Org,
workspace "Claude Code" (`wrkspc_014bS2bQ23DzVbrLVgFQa9qv`), profile `grandmaster`. The dry run planned exactly
16 creates and nothing else; the apply created those 16. The client reads the IDs from `claude-lock.json`.

Resources one MVP apply creates (16): 1 environment, 2 memory stores, 6 skills (funnel-protocol,
long-running-ops, schemas, dossier-template, reverse-engineering, certification), 7 agents (six seats +
the MVP lead), plus `claude-lock.json`. Every file is named (X3):

```sh
ant --version                      # needs >= 1.40.0
ant auth login                     # or ANTHROPIC_API_KEY
ant apply --dry-run -v \
  environment.yaml memory/grandmaster-corpus.yaml memory/grandmaster-lessons.yaml \
  skills/funnel-protocol skills/long-running-ops skills/schemas skills/dossier-template \
  skills/reverse-engineering skills/certification \
  agents/seats/evidence-auditor.md agents/seats/reverse-engineer.md agents/seats/prior-art-hunter.md \
  agents/seats/judge-simulator.md agents/seats/meta-reviewer.md agents/seats/cold-reader.md \
  agents/orchestrator-mvp.md
# then the same command without --dry-run (it asks before creating); commit claude-lock.json
```

Then, before the first session:

1. Add the event's hosts to the PER EVENT section of `environment.yaml` and re-apply it.
2. Put sealed retrodiction keys in `client/keys/` (Prompt 2 Task C `keys_<event>.json`) and the
   stripped packages in a seed folder; `python client/seed_corpus.py <folder> --dry-run`, then without.
3. `pip install -r client/requirements.txt`, `cp config.example.env .env`.
4. `python client/run.py start --mvp --event <slug> --brief brief.md --benchmarks bench.md
   --candidates candidates/ --create-run-store --budget-cents <cents>` (attended; it shows the plan
   and asks before creating anything).

## 7. Independent review (read-only, separate agent; given the code and docs, not my conclusions)

14 findings. Each was reproduced before fixing, and each now has a regression test in
`tests/test_client.py`.

| # | Severity | Finding | Disposition |
|---|---|---|---|
| 1 | high | `git -C … push` and inline `requests.post(...)` were approved | Fixed (B10) |
| 2 | medium | `printenv \| sort > f`, `env \| grep token > f`, `echo $api_key > f` were approved | Fixed (B10) |
| 3 | medium | `cd / && cat etc/passwd`, `$HOME/.netrc`, `..;` slipped through; `grep "git push"` was denied; `curl -sd` only escalated | Fixed (B10) |
| 4 | medium | `retries_exhausted` stopped the client while a run was open | Fixed (B19) |
| 5 | medium | 429/5xx crashed the client | Fixed (B19) |
| 6 | low | A refused send left the attended prompt hanging; `/outcome` without a rubric | Fixed (B19) |
| 7 | medium | Top-3 hit rate compared group numbers to 3 (worst ranking scored 1.0) | Fixed (B17) |
| 8 | medium | Ranking 2 of 8 entries scored perfectly | Fixed (B17) |
| 9 | medium | Repeated `cert_score` calls could rebuild a key | Fixed (B16) |
| 10 | low | All-tied answers were scored in key order | Fixed (B17) |
| 11 | low | Pass thresholds depended on the caller's seat spelling | Fixed (B16) |
| 12 | — | Recall, FPR, Brier, Spearman with ties, pairwise accuracy correct | No change |
| 13 | medium | Hidden characters could hide lesson text from the reviewer | Fixed (B18) |
| 14 | low | A failed write lost an edit; a lost response blocked retries | Fixed (B18) |
| 15 | — | Agent config: no defects (all frontmatter valid, multiagent rules met, table matched) | No change |

## 8. Open risks

- The client has not run against the real SDK or API (SDK not installed). Shapes come from the docs;
  the first session is the integration test. Start attended with a small budget.
- Built-in tool input field names are not documented; `audit_log` reads `file_path`/`path` and `url`
  and reports `inputs_not_parsed` when it cannot.
- D19 concurrency on shared JSON files.
- `tests/platform_schemas/` are a snapshot from 2026-11-24; re-download before each build.

## 9. Operations log

| Date | Event |
|---|---|
| 2026-11-24 | `ant` 2.13.0 installed (checksum-verified); `anthropic` 2.13.0 installed; every SDK method the client uses verified against the installed SDK |
| 2026-11-24 | MVP applied to Loki's Individual Org / "Claude Code" (16 resources); environment later updated with 34 event hosts (QNX, GitLab, cited sources) |
| 2026-11-24 | Web probe session: web_search OK, web_fetch OK for an allowed host, blocked for an unlisted host; cost $0.04 |
| 2026-11-24 | MVP run 1 (`sesn_013yd2JWKhk4tT8hXJtuuRgw`), unattended, $20 cap: Stage 0 complete, Stage 1 workflow run one-third done when the budget paused it at $20.95. Session left paused (no cost while paused) |
| 2026-11-24 | Run 1 exported at no token cost (`client/export_session.py`): 56 files from 3,760 events, saved in `inputs/qnx-global-hackathon/prior-run-1/` |
| 2026-11-24 | Private repository created: github.com/louji2308/level6-hackathon-grandmaster; `.gitattributes` keeps LF so `ant apply` hashes stay stable |

Run 1 findings worth carrying forward (details in `prior-run-1/state/stage0_feasibility_facts.md`):
QEMU-only fit is strongest for directions 05, 08 and 07; minidrivers (needed by 03) are discontinued in QNX 8.0;
the High Availability Manager is deprecated in 8.0 (replaced by QPLMS); current competitors already show a CAN FD
driver with a restart supervisor, hot-swap, a fault-injection lab and trace tools; the free licence may restrict
publishing benchmark data (unverified; ask the organizers).

Account strategy: the system is defined entirely by this repository. Each account gets its own lockfile
(`ant apply --lock-file claude-lock.<account>.json`, client `GM_LOCK_FILE`). Sessions are staged and exported between
stages (`export_session.py`, `run.py start --prior`), so a budget or account change never loses work.
| 2026-11-24 | Second account ("backup"): full system deployed (27 resources, `claude-lock.backup.json`) |
| 2026-11-24 | Session A (`sesn_01URhNys9ke1LgALWYmxs9hZ`), $40 cap: restored run 1, minimal Stage 1, Stage 3 blind generation (12 candidates), Stage 4 prior art (17 of 21 reports) before the cap at $40.70. Exported to `inputs/qnx-global-hackathon/session-a/` |
| 2026-11-24 | Found: the Stage 4 workflow failed once because the lead's plan used `red-team` (L1 screen) in a workflow, and 12.3 lists red-team only under subagents. The lead re-planned (L2-only workflow). **Open fix:** add `red-team` to the orchestrator's workflow list before the next new session |
| 2026-11-24 | Session A resumed with a higher budget at the team's request: Stage 4 finished (20 reports), 4 finalists chosen by evidence score (cand_1_06, 1_10, 1_13, 1_03), L2 unblocked with reworded pitches, one Stage 5 spike per finalist. Stopped by the team at $65.50 (budget lowered to $65.52) before Stages 6–9. Re-exported; the four spike logs were copied to `session-a/spike-logs/` |
| 2026-11-24 | Four Level-6 dossiers plus a comparison and recommendation were written outside the platform from the recorded evidence, in `results/qnx-global-hackathon/`. Every number was spot-checked against the spike logs. No tournament or Cold Reader test ran, so the recommendation is the builder's judgment. Local dossier subagents failed on a billing error, so they were written by hand |
